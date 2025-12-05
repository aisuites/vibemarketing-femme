from django.db import models
from django.contrib.auth.models import User


# ============================================
# CONTEXTOS E ENUMS
# ============================================

class ContextoComunicacao(models.TextChoices):
    EXTERNO = 'EXTERNO', 'Externo (Mercado)'
    INTERNO = 'INTERNO', 'Interno (Colaboradores)'


class StatusConteudo(models.TextChoices):
    RASCUNHO = 'RASCUNHO', 'Rascunho'
    EM_REVISAO = 'EM_REVISAO', 'Em Revisão'
    APROVADO = 'APROVADO', 'Aprovado'
    REPROVADO = 'REPROVADO', 'Reprovado'


class GrauTecnicidade(models.TextChoices):
    BAIXO = 'BAIXO', 'Baixo'
    MEDIO = 'MEDIO', 'Médio'
    ALTO = 'ALTO', 'Alto'


class NivelTransparencia(models.TextChoices):
    BAIXO = 'BAIXO', 'Baixo'
    MEDIO = 'MEDIO', 'Médio'
    ALTO = 'ALTO', 'Alto'


# ============================================
# BRAND CORE - Núcleo da Base de Conhecimento
# ============================================

class BrandCore(models.Model):
    """
    Entidade central da base de conhecimento FEMME.
    Contém informações institucionais e estratégicas da marca.
    """
    nome = models.CharField(max_length=200, unique=True, help_text="Ex: FEMME Global")
    descricao_resumida = models.TextField(help_text="1-2 parágrafos sobre o FEMME")
    missao = models.TextField(blank=True)
    visao = models.TextField(blank=True)
    proposito = models.TextField(blank=True)
    
    # Campos Nível 2 (opcional no MVP)
    historia_resumida = models.TextField(blank=True)
    
    # Metadata
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    criado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='brandcores_criados')
    
    class Meta:
        verbose_name = "Brand Core"
        verbose_name_plural = "Brand Cores"
        ordering = ['-criado_em']
    
    def __str__(self):
        return self.nome


class PilarEstrategico(models.Model):
    """Pilares estratégicos do FEMME (3-7 itens)"""
    brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name='pilares')
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    ordem = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Pilar Estratégico"
        verbose_name_plural = "Pilares Estratégicos"
        ordering = ['ordem', 'id']
    
    def __str__(self):
        return f"{self.brand_core.nome} - {self.titulo}"


class Diferencial(models.Model):
    """Diferenciais principais do FEMME"""
    brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name='diferenciais')
    descricao = models.CharField(max_length=300)
    ordem = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Diferencial"
        verbose_name_plural = "Diferenciais"
        ordering = ['ordem', 'id']
    
    def __str__(self):
        return self.descricao[:50]


# ============================================
# PÚBLICOS & JORNADAS
# ============================================

class SegmentoPublico(models.Model):
    """
    Segmentos de público-alvo do FEMME.
    Ex: Gestantes, Mulheres 25-45, Planos de Saúde, etc.
    """
    brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name='segmentos')
    nome_segmento = models.CharField(max_length=200, help_text="Ex: Gestantes")
    descricao_segmento = models.TextField()
    linguagem_recomendada = models.CharField(
        max_length=100,
        blank=True,
        help_text="Ex: acolhedora, técnica, objetiva"
    )
    
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Segmento de Público"
        verbose_name_plural = "Segmentos de Público"
        ordering = ['nome_segmento']
    
    def __str__(self):
        return f"{self.brand_core.nome} - {self.nome_segmento}"


class SegmentoDor(models.Model):
    """Principais dores de um segmento de público"""
    segmento = models.ForeignKey(SegmentoPublico, on_delete=models.CASCADE, related_name='dores')
    descricao = models.CharField(max_length=300)
    ordem = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Dor do Segmento"
        verbose_name_plural = "Dores do Segmento"
        ordering = ['ordem', 'id']
    
    def __str__(self):
        return self.descricao[:50]


class SegmentoObjetivo(models.Model):
    """Principais objetivos de um segmento de público"""
    segmento = models.ForeignKey(SegmentoPublico, on_delete=models.CASCADE, related_name='objetivos')
    descricao = models.CharField(max_length=300)
    ordem = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Objetivo do Segmento"
        verbose_name_plural = "Objetivos do Segmento"
        ordering = ['ordem', 'id']
    
    def __str__(self):
        return self.descricao[:50]


# ============================================
# TOM DE VOZ & DIRETRIZES DE COMUNICAÇÃO
# ============================================

class TomVoz(models.Model):
    """
    Tom de voz para comunicação EXTERNA ou INTERNA.
    Cada BrandCore pode ter múltiplos tons (externo, interno, etc.)
    """
    brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name='tons_voz')
    tipo = models.CharField(
        max_length=10,
        choices=ContextoComunicacao.choices,
        help_text="Externo (mercado) ou Interno (colaboradores)"
    )
    descricao = models.TextField(help_text="Descrição geral do tom")
    grau_tecnicidade = models.CharField(
        max_length=10,
        choices=GrauTecnicidade.choices,
        blank=True,
        help_text="Apenas para tom EXTERNO"
    )
    nivel_transparencia = models.CharField(
        max_length=10,
        choices=NivelTransparencia.choices,
        blank=True,
        help_text="Apenas para tom INTERNO"
    )
    objetivo_comunicacao = models.TextField(
        blank=True,
        help_text="Ex: engajamento, alinhamento, cultura (para INTERNO)"
    )
    
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Tom de Voz"
        verbose_name_plural = "Tons de Voz"
        unique_together = ['brand_core', 'tipo']
    
    def __str__(self):
        return f"{self.brand_core.nome} - Tom {self.get_tipo_display()}"


class TomVozFraseAncora(models.Model):
    """Frases-âncora que representam o tom de voz"""
    tom_voz = models.ForeignKey(TomVoz, on_delete=models.CASCADE, related_name='frases_ancora')
    texto = models.CharField(max_length=300)
    ordem = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Frase Âncora"
        verbose_name_plural = "Frases Âncora"
        ordering = ['ordem', 'id']
    
    def __str__(self):
        return self.texto[:50]


class TomVozNaoUsar(models.Model):
    """Palavras/abordagens vetadas para um tom de voz"""
    tom_voz = models.ForeignKey(TomVoz, on_delete=models.CASCADE, related_name='nao_usar')
    texto = models.CharField(max_length=300)
    ordem = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Não Usar"
        verbose_name_plural = "Não Usar"
        ordering = ['ordem', 'id']
    
    def __str__(self):
        return self.texto[:50]


# ============================================
# IDENTIDADE VISUAL
# ============================================

class IdentidadeVisual(models.Model):
    """
    Identidade visual da marca (cores, tipografia, estilo).
    """
    brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name='identidade_visual')
    
    # Tipografia
    tipografia_titulos = models.CharField(max_length=100, blank=True, help_text="Ex: Montserrat")
    tipografia_texto = models.CharField(max_length=100, blank=True, help_text="Ex: Open Sans")
    
    # Estilo de imagens
    estilo_imagens_descricao = models.TextField(
        blank=True,
        help_text="Ex: realista, clean, médico, poucas cores"
    )
    
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Identidade Visual"
        verbose_name_plural = "Identidades Visuais"
    
    def __str__(self):
        return f"Identidade Visual - {self.brand_core.nome}"


class TipoCor(models.TextChoices):
    PRINCIPAL = 'PRINCIPAL', 'Principal'
    SECUNDARIA = 'SECUNDARIA', 'Secundária'


class CorIdentidade(models.Model):
    """Cores da paleta da marca"""
    identidade_visual = models.ForeignKey(IdentidadeVisual, on_delete=models.CASCADE, related_name='cores')
    tipo = models.CharField(max_length=15, choices=TipoCor.choices, default=TipoCor.PRINCIPAL)
    hex = models.CharField(max_length=7, help_text="Ex: #00A4EF")
    nome_uso = models.CharField(max_length=100, help_text="Ex: principal, fundo suave, destaque")
    ordem = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Cor da Identidade"
        verbose_name_plural = "Cores da Identidade"
        ordering = ['tipo', 'ordem', 'id']
    
    def __str__(self):
        return f"{self.hex} - {self.nome_uso}"


class ImagemReferencia(models.Model):
    """Imagens de referência da identidade visual"""
    identidade_visual = models.ForeignKey(IdentidadeVisual, on_delete=models.CASCADE, related_name='imagens_referencia')
    descricao = models.CharField(max_length=200)
    url = models.URLField(blank=True, help_text="URL externa da imagem")
    arquivo = models.ImageField(upload_to='identidade_visual/', blank=True, null=True)
    ordem = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Imagem de Referência"
        verbose_name_plural = "Imagens de Referência"
        ordering = ['ordem', 'id']
    
    def __str__(self):
        return self.descricao


class TipoFonte(models.TextChoices):
    GOOGLE = 'GOOGLE', 'Google Fonts'
    UPLOAD = 'UPLOAD', 'Upload (TTF)'


class UsoFonte(models.TextChoices):
    TITULO = 'TITULO', 'Títulos (H1)'
    SUBTITULO = 'SUBTITULO', 'Subtítulos (H2)'
    TEXTO = 'TEXTO', 'Texto corrido'
    BOTAO = 'BOTAO', 'Botões'
    LEGENDA = 'LEGENDA', 'Legendas'


class FonteIdentidade(models.Model):
    """Fontes tipográficas da identidade visual"""
    identidade_visual = models.ForeignKey(IdentidadeVisual, on_delete=models.CASCADE, related_name='fontes')
    tipo = models.CharField(max_length=10, choices=TipoFonte.choices, default=TipoFonte.GOOGLE)
    nome_fonte = models.CharField(max_length=100, help_text="Nome da fonte (ex: Quicksand, Montserrat)")
    variante = models.CharField(max_length=50, blank=True, help_text="Ex: Bold, Regular, SemiBold")
    uso = models.CharField(max_length=15, choices=UsoFonte.choices, help_text="Onde será usada")
    arquivo_ttf = models.FileField(upload_to='fontes/', blank=True, null=True, help_text="Arquivo .ttf (apenas para upload)")
    ordem = models.PositiveIntegerField(default=0)
    
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Fonte da Identidade"
        verbose_name_plural = "Fontes da Identidade"
        ordering = ['ordem', 'id']
        unique_together = ['identidade_visual', 'uso']
    
    def __str__(self):
        return f"{self.nome_fonte} {self.variante} - {self.get_uso_display()}"


# ============================================
# CAMPANHAS (estrutura básica MVP)
# ============================================

class TipoCampanha(models.TextChoices):
    EXTERNA = 'EXTERNA', 'Externa'
    INTERNA = 'INTERNA', 'Interna'
    MISTA = 'MISTA', 'Mista'


class StatusCampanha(models.TextChoices):
    PLANEJADA = 'PLANEJADA', 'Planejada'
    ATIVA = 'ATIVA', 'Ativa'
    ENCERRADA = 'ENCERRADA', 'Encerrada'


class Campanha(models.Model):
    """
    Campanhas de comunicação (externa, interna ou mista).
    """
    brand_core = models.ForeignKey(BrandCore, on_delete=models.CASCADE, related_name='campanhas')
    nome_campanha = models.CharField(max_length=200)
    tipo = models.CharField(max_length=10, choices=TipoCampanha.choices)
    objetivo = models.TextField()
    publico_foco = models.CharField(max_length=300)
    periodo_inicio = models.DateField(blank=True, null=True)
    periodo_fim = models.DateField(blank=True, null=True)
    mensagem_central = models.TextField()
    canais_principais = models.TextField(help_text="Ex: Instagram, E-mail, TV interna")
    status = models.CharField(max_length=15, choices=StatusCampanha.choices, default=StatusCampanha.PLANEJADA)
    
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    criado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='campanhas_criadas')
    
    class Meta:
        verbose_name = "Campanha"
        verbose_name_plural = "Campanhas"
        ordering = ['-criado_em']
    
    def __str__(self):
        return f"{self.nome_campanha} ({self.get_status_display()})"
