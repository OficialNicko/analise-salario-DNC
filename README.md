# Desafio Escola DNC — Salários em profissões de dados

Projeto de portfólio para explorar diferenças salariais observadas por experiência, ocupação, localização da empresa, porte da empresa e ano.

## Status

Estrutura inicial. A base usada pelo exercício (`salario_profissionais_dados.csv`) não estava disponível na pasta quando este rascunho foi preparado. Portanto, não há resultados empíricos neste projeto ainda.

## Perguntas

- Como a distribuição salarial varia entre níveis de experiência?
- Quais cargos apresentam medianas mais altas, considerando apenas grupos com amostra mínima?
- Como as medianas observadas variam por localização, porte da empresa e ano?

## Dados esperados

Coloque a base autorizada em `data/salary_data.csv`. O script espera colunas `salary_in_usd`, `experience_level`, `job_title`, `company_location`, `company_size` e `work_year`. Atribua a fonte e confirme licença e período antes de compartilhar a base ou resultados.

## Executar

Requer Python 3.10+, `pandas` e `matplotlib`.

```bash
python -m pip install pandas matplotlib
python analysis.py
```

Os resultados são gravados em `outputs/`: resumo por experiência, ano e cargo, além de um boxplot.

## Cuidados de interpretação

As médias podem ser distorcidas por valores extremos; por isso o projeto reporta medianas junto das médias e usa distribuições para comparação. A análise é descritiva: diferenças não provam que experiência, país ou porte da empresa causem diferenças salariais. Comparações entre anos dependem da cobertura e do período da base; valores nominais em USD não ajustam inflação ou custo de vida. O corte de dez observações por cargo é um filtro inicial e deve ser documentado ao interpretar os resultados.

## Créditos

Código e documentação reescritos para fins de portfólio, usando o exercício e os gráficos existentes como referência de escopo. A base original ainda precisa ser localizada e sua licença verificada.


## Prévia do dashboard

![Prévia do dashboard — dados fictícios](dashboard_preview.svg)

[Abrir dashboard demonstrativo](dashboard_preview.html). Os valores mostrados são ilustrativos; os resultados reais dependem da validação dos dados e da fonte.


