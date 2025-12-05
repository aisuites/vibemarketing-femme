"""
Serviço para construir contexto da base de conhecimento (BrandCore) 
em formato JSON otimizado para uso com LLMs.
"""

from typing import Optional
from ..models import BrandCore, TomVoz, IdentidadeVisual


def build_brandcore_context(brand_core: BrandCore) -> dict:
    """
    Constrói um dicionário JSON com todo o contexto do BrandCore
    para ser usado como contexto em prompts de IA.
    
    Args:
        brand_core: Instância do modelo BrandCore
        
    Returns:
        dict: Contexto estruturado em JSON
    """
    # Tons de voz
    tom_externo = brand_core.tons_voz.filter(tipo="EXTERNO").first()
    tom_interno = brand_core.tons_voz.filter(tipo="INTERNO").first()
    identidade = brand_core.identidade_visual.first()
    
    context = {
        "brand": {
            "name": brand_core.nome,
            "summary": brand_core.descricao_resumida,
            "mission": brand_core.missao,
            "vision": brand_core.visao,
            "purpose": brand_core.proposito,
            "pillars": [p.titulo for p in brand_core.pilares.all()],
            "differentials": [d.descricao for d in brand_core.diferenciais.all()],
        },
        "audience_segments": [
            {
                "name": s.nome_segmento,
                "description": s.descricao_segmento,
                "pain_points": [d.descricao for d in s.dores.all()],
                "goals": [o.descricao for o in s.objetivos.all()],
                "recommended_tone": s.linguagem_recomendada,
            }
            for s in brand_core.segmentos.all()
        ],
        "tone_of_voice": {
            "external": _build_tone_block(tom_externo),
            "internal": _build_tone_block(tom_interno),
        },
        "visual_identity": _build_visual_identity_block(identidade),
    }
    
    return context


def _build_tone_block(tom: Optional[TomVoz]) -> Optional[dict]:
    """
    Constrói bloco de tom de voz (externo ou interno).
    
    Args:
        tom: Instância de TomVoz ou None
        
    Returns:
        dict ou None: Dados do tom de voz
    """
    if not tom:
        return None
    
    return {
        "description": tom.descricao,
        "anchor_phrases": [f.texto for f in tom.frases_ancora.all()],
        "dont_use": [n.texto for n in tom.nao_usar.all()],
        "technical_level": tom.grau_tecnicidade or None,
        "transparency_level": tom.nivel_transparencia or None,
        "communication_objective": tom.objetivo_comunicacao or None,
    }


def _build_visual_identity_block(identidade: Optional[IdentidadeVisual]) -> Optional[dict]:
    """
    Constrói bloco de identidade visual.
    
    Args:
        identidade: Instância de IdentidadeVisual ou None
        
    Returns:
        dict ou None: Dados da identidade visual
    """
    if not identidade:
        return None
    
    primary_colors = []
    secondary_colors = []
    
    for cor in identidade.cores.all():
        target = primary_colors if cor.tipo == "PRINCIPAL" else secondary_colors
        target.append({
            "hex": cor.hex,
            "usage": cor.nome_uso,
        })
    
    return {
        "typography": {
            "titles": identidade.tipografia_titulos,
            "body": identidade.tipografia_texto,
        },
        "colors": {
            "primary": primary_colors,
            "secondary": secondary_colors,
        },
        "style_description": identidade.estilo_imagens_descricao,
        "reference_images": [
            {
                "url": img.url or (img.arquivo.url if img.arquivo else None),
                "description": img.descricao,
            }
            for img in identidade.imagens_referencia.all()
        ],
    }


def build_compact_context(brand_core: BrandCore, contexto: str = "EXTERNO") -> str:
    """
    Constrói uma versão compacta em texto do contexto do BrandCore
    para ser incluída diretamente em prompts.
    
    Args:
        brand_core: Instância do modelo BrandCore
        contexto: "EXTERNO" ou "INTERNO"
        
    Returns:
        str: Contexto formatado em texto
    """
    context = build_brandcore_context(brand_core)
    
    # Tom de voz apropriado
    tone = context["tone_of_voice"]["external"] if contexto == "EXTERNO" else context["tone_of_voice"]["internal"]
    
    compact = f"""
MARCA: {context['brand']['name']}

MISSÃO: {context['brand']['mission']}

PILARES ESTRATÉGICOS:
{chr(10).join(f"- {p}" for p in context['brand']['pillars'])}

DIFERENCIAIS:
{chr(10).join(f"- {d}" for d in context['brand']['differentials'])}

TOM DE VOZ ({contexto}):
{tone['description'] if tone else 'Não definido'}
"""
    
    if tone and tone.get('anchor_phrases'):
        compact += f"\nFRASES-ÂNCORA:\n{chr(10).join(f'- {f}' for f in tone['anchor_phrases'])}\n"
    
    if tone and tone.get('dont_use'):
        compact += f"\nNÃO USAR:\n{chr(10).join(f'- {n}' for n in tone['dont_use'])}\n"
    
    return compact.strip()
