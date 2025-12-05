from django.contrib import admin
from .models import (
    BrandCore, PilarEstrategico, Diferencial,
    SegmentoPublico, SegmentoDor, SegmentoObjetivo,
    TomVoz, TomVozFraseAncora, TomVozNaoUsar,
    IdentidadeVisual, CorIdentidade, ImagemReferencia,
    Campanha
)


# ============================================
# INLINES para BrandCore
# ============================================

class PilarEstrategicoInline(admin.TabularInline):
    model = PilarEstrategico
    extra = 1
    fields = ['ordem', 'titulo', 'descricao']


class DiferencialInline(admin.TabularInline):
    model = Diferencial
    extra = 1
    fields = ['ordem', 'descricao']


class SegmentoPublicoInline(admin.StackedInline):
    model = SegmentoPublico
    extra = 0
    show_change_link = True
    fields = ['nome_segmento', 'descricao_segmento', 'linguagem_recomendada']


class TomVozInline(admin.StackedInline):
    model = TomVoz
    extra = 0
    show_change_link = True
    fields = ['tipo', 'descricao', 'grau_tecnicidade', 'nivel_transparencia', 'objetivo_comunicacao']


class IdentidadeVisualInline(admin.StackedInline):
    model = IdentidadeVisual
    extra = 0
    show_change_link = True
    fields = ['tipografia_titulos', 'tipografia_texto', 'estilo_imagens_descricao']


# ============================================
# INLINES para SegmentoPublico
# ============================================

class SegmentoDorInline(admin.TabularInline):
    model = SegmentoDor
    extra = 1
    fields = ['ordem', 'descricao']


class SegmentoObjetivoInline(admin.TabularInline):
    model = SegmentoObjetivo
    extra = 1
    fields = ['ordem', 'descricao']


# ============================================
# INLINES para TomVoz
# ============================================

class TomVozFraseAncoraInline(admin.TabularInline):
    model = TomVozFraseAncora
    extra = 1
    fields = ['ordem', 'texto']


class TomVozNaoUsarInline(admin.TabularInline):
    model = TomVozNaoUsar
    extra = 1
    fields = ['ordem', 'texto']


# ============================================
# INLINES para IdentidadeVisual
# ============================================

class CorIdentidadeInline(admin.TabularInline):
    model = CorIdentidade
    extra = 2
    fields = ['tipo', 'ordem', 'hex', 'nome_uso']


class ImagemReferenciaInline(admin.TabularInline):
    model = ImagemReferencia
    extra = 1
    fields = ['ordem', 'descricao', 'url', 'arquivo']


# ============================================
# ADMIN PRINCIPAL - BrandCore
# ============================================

@admin.register(BrandCore)
class BrandCoreAdmin(admin.ModelAdmin):
    list_display = ('nome', 'criado_em', 'atualizado_em', 'criado_por')
    search_fields = ('nome', 'descricao_resumida')
    readonly_fields = ('criado_em', 'atualizado_em')
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('nome', 'descricao_resumida', 'criado_por')
        }),
        ('Posicionamento Estratégico', {
            'fields': ('missao', 'visao', 'proposito')
        }),
        ('História (Opcional)', {
            'fields': ('historia_resumida',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    inlines = [
        PilarEstrategicoInline,
        DiferencialInline,
        SegmentoPublicoInline,
        TomVozInline,
        IdentidadeVisualInline,
    ]
    
    def save_model(self, request, obj, form, change):
        if not change:  # Se está criando
            obj.criado_por = request.user
        super().save_model(request, obj, form, change)


# ============================================
# ADMIN - SegmentoPublico
# ============================================

@admin.register(SegmentoPublico)
class SegmentoPublicoAdmin(admin.ModelAdmin):
    list_display = ('nome_segmento', 'brand_core', 'linguagem_recomendada', 'criado_em')
    list_filter = ('brand_core', 'linguagem_recomendada')
    search_fields = ('nome_segmento', 'descricao_segmento')
    readonly_fields = ('criado_em', 'atualizado_em')
    fieldsets = (
        (None, {
            'fields': ('brand_core', 'nome_segmento', 'descricao_segmento', 'linguagem_recomendada')
        }),
        ('Metadata', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    inlines = [SegmentoDorInline, SegmentoObjetivoInline]


# ============================================
# ADMIN - TomVoz
# ============================================

@admin.register(TomVoz)
class TomVozAdmin(admin.ModelAdmin):
    list_display = ('brand_core', 'tipo', 'grau_tecnicidade', 'nivel_transparencia', 'criado_em')
    list_filter = ('tipo', 'grau_tecnicidade', 'nivel_transparencia')
    search_fields = ('descricao',)
    readonly_fields = ('criado_em', 'atualizado_em')
    fieldsets = (
        (None, {
            'fields': ('brand_core', 'tipo', 'descricao')
        }),
        ('Configurações Específicas', {
            'fields': ('grau_tecnicidade', 'nivel_transparencia', 'objetivo_comunicacao')
        }),
        ('Metadata', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    inlines = [TomVozFraseAncoraInline, TomVozNaoUsarInline]


# ============================================
# ADMIN - IdentidadeVisual
# ============================================

@admin.register(IdentidadeVisual)
class IdentidadeVisualAdmin(admin.ModelAdmin):
    list_display = ('brand_core', 'tipografia_titulos', 'tipografia_texto', 'criado_em')
    search_fields = ('tipografia_titulos', 'tipografia_texto')
    readonly_fields = ('criado_em', 'atualizado_em')
    fieldsets = (
        ('Tipografia', {
            'fields': ('brand_core', 'tipografia_titulos', 'tipografia_texto')
        }),
        ('Estilo de Imagens', {
            'fields': ('estilo_imagens_descricao',)
        }),
        ('Metadata', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    inlines = [CorIdentidadeInline, ImagemReferenciaInline]


# ============================================
# ADMIN - Campanha
# ============================================

@admin.register(Campanha)
class CampanhaAdmin(admin.ModelAdmin):
    list_display = ('nome_campanha', 'tipo', 'status', 'periodo_inicio', 'periodo_fim', 'criado_por')
    list_filter = ('tipo', 'status', 'periodo_inicio')
    search_fields = ('nome_campanha', 'objetivo', 'publico_foco')
    readonly_fields = ('criado_em', 'atualizado_em')
    date_hierarchy = 'periodo_inicio'
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('brand_core', 'nome_campanha', 'tipo', 'status', 'criado_por')
        }),
        ('Detalhes da Campanha', {
            'fields': ('objetivo', 'publico_foco', 'mensagem_central', 'canais_principais')
        }),
        ('Período', {
            'fields': ('periodo_inicio', 'periodo_fim')
        }),
        ('Metadata', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not change:  # Se está criando
            obj.criado_por = request.user
        super().save_model(request, obj, form, change)
