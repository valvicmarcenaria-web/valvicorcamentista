#!/usr/bin/env bash
# Monta o repositório de produção do Deivison a partir deste repositório.
#
#     bash montar-repo-producao.sh [destino]        (padrão: ../valvic-producao)
#
# Por que existe: o repositório principal contém remuneração nominal, custo, margem,
# comissão, apuração de ponto e documento disciplinar. Quem coordena a equipe não pode
# ter isso ao alcance. Este script monta uma cópia que contém SÓ o que é de produção.
#
# A segurança é por LISTA DE PERMISSÃO, não de exclusão — é a única que não falha quando
# alguém cria um arquivo novo. E, depois de copiar, o script RASTREIA DINHEIRO em tudo
# que foi copiado e aborta se achar.
set -euo pipefail

ORIGEM="$(cd "$(dirname "$0")" && pwd)"
DESTINO="${1:-$(dirname "$ORIGEM")/valvic-producao}"

# ── o que entra, nome a nome ────────────────────────────────────────────────
PAINEL=(
  # programação e painéis
  programacao-semana-01-04-12.html  programacao-segunda-30-11.html
  programacao-11-09.html            demandas-quarta-03-12.html
  painel-producao-a3.html           conferir-grade.js
  # escopo e formação
  apostila-escopos-funcao.html      feedback-deivison-obra.html
  # FORA, por carregarem valor — ver REVISADOS abaixo:
  #   trilha-formacao-marceneiro.html    (salário de entrada e benefícios da trilha)
  #   academy-modulo-06-acabamento.html  (custo por metro de filetagem)
  # POP, fichas e conferência
  pop-conferencia-de-peca.html      ficha-conferencia-producao.html
  matriz-conferencia.html           conferencia-saida-karla.html
  conferencia-final-obra-jonathan.html
  ficha-recebimento-material.html   ficha-medicao.html
  ficha-aquisicao-estoque.html      kit-montador-relatorios.html
  checklist-insumos-ferramentas.html checklist-pedido-compra.html
)
PASTAS=( producao )

# Arquivos que casam com o padrão de valor mas foram REVISADOS e liberados por decisão
# humana. Cada um precisa do motivo escrito — sem motivo, não entra.
REVISADOS=(
  "apostila-escopos-funcao.html"   # o R$ 500 é limite de alçada de cotação, não remuneração
)

# ── montagem ────────────────────────────────────────────────────────────────
echo "Montando repositório de produção em: $DESTINO"

# O script NÃO apaga nada — apagar a partir de um caminho vindo de argumento é perigoso
# demais. Em vez disso, exige destino limpo: assim, tirar um arquivo da lista PAINEL
# realmente o faz sumir do destino na próxima montagem.
if [ -e "$DESTINO/painel" ] && [ -n "$(ls -A "$DESTINO/painel" 2>/dev/null)" ]; then
  echo
  echo "✗ $DESTINO/painel já existe e tem conteúdo."
  echo
  echo "  Montar por cima deixaria sobreviver arquivo que você tirou da lista — e é"
  echo "  justamente esse o arquivo perigoso. Apague a pasta à mão e rode de novo:"
  echo
  echo "      rm -rf $DESTINO/painel $DESTINO/.claude"
  echo
  echo "  (se houver histórico git no destino, ele não é tocado por isso)"
  exit 1
fi

mkdir -p "$DESTINO/painel" "$DESTINO/.claude/skills"

echo "· skill Deive"
cp -r "$ORIGEM/.claude/skills/deive-gestao-producao" "$DESTINO/.claude/skills/"

echo "· documentos de produção"
for f in "${PAINEL[@]}"; do
  if [ -f "$ORIGEM/painel/$f" ]; then
    cp "$ORIGEM/painel/$f" "$DESTINO/painel/"
    # o PDF correspondente, casando sem ligar para maiúscula nem para separador
    chave=$(echo "${f%.html}" | tr 'A-Z' 'a-z' | tr -d '_-')
    for cand in "$ORIGEM/painel"/*.pdf; do
      [ -f "$cand" ] || continue
      base=$(basename "$cand" .pdf | tr 'A-Z' 'a-z' | tr -d '_-' | sed 's/^valvic//')
      [ "$base" = "$chave" ] && cp "$cand" "$DESTINO/painel/" && break
    done
  else
    echo "  ⚠ não encontrado: painel/$f"
  fi
done
for d in "${PASTAS[@]}"; do
  [ -d "$ORIGEM/painel/$d" ] && cp -r "$ORIGEM/painel/$d" "$DESTINO/painel/"
done

cat > "$DESTINO/README.md" <<'MDEOF'
# Valvic · Produção

Repositório de trabalho do **Deivison**, Gestor de Produção, com a skill **Deive**.

## O que tem aqui

Programação do dia e da semana, apostila de escopos de função, POPs e fichas de
conferência, checklists, abertura de produção e as ferramentas que geram tudo isso em PDF.

## O que NÃO entra aqui, nunca

Remuneração de qualquer pessoa, pró-labore, comissão, custo, margem, preço de fornecedor,
apuração de ponto, acerto de desligamento, documento disciplinar de colaborador e proposta
comercial.

## Como este repositório é atualizado

**É destino, não origem.** Documento novo nasce no repositório principal e vem para cá
pelo script `montar-repo-producao.sh`, que roda lá. Editar um documento aqui não volta
para lá — a próxima montagem sobrescreve.

A exceção é a skill: as referências da `deive-gestao-producao` também nascem no principal.

## Instalar a skill

    bash install-skills.sh      # no repositório principal
MDEOF

# ── rastreio de dinheiro ────────────────────────────────────────────────────
echo
echo "Rastreando valor de pessoa no que foi copiado…"
PADRAO='sal[áa]rio|pr[óo]-labore|pro-labore|comiss[ãa]o|holerite|remunera[çc][ãa]o|margem de contribui|pre[çc]o de custo|R\$ *[0-9]'
BRUTO=$(grep -rniE "$PADRAO" "$DESTINO" --include='*.html' --include='*.md' --include='*.py' -l 2>/dev/null || true)
ACHOU="$BRUTO"
for ok in "${REVISADOS[@]}"; do
  ACHOU=$(printf '%s\n' "$ACHOU" | grep -v "/$ok\$" || true)
done
ACHOU=$(printf '%s\n' "$ACHOU" | grep -v '^$' || true)
if [ -n "$ACHOU" ]; then
  echo
  echo "✗ ABORTADO — estes arquivos contêm padrão de valor e precisam ser revistos:"
  echo "$ACHOU" | sed "s|$DESTINO/|   |"
  echo
  echo "  Revise cada um. Se o valor NÃO for de pessoa nem de custo, acrescente o arquivo"
  echo "  ao array REVISADOS, com o motivo escrito ao lado. Caso contrário, tire-o de PAINEL."
  exit 1
fi

echo "✓ nenhum valor de pessoa encontrado."
echo
echo "Pronto. $(find "$DESTINO" -type f | wc -l) arquivos em $DESTINO"
echo "Próximo passo: cd $DESTINO && git init && git add -A && git commit -m 'Repositório de produção'"
