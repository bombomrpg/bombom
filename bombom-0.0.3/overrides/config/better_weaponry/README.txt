Better Weaponry: definições das armas
=====================================

Esta pasta altera os atributos das armas do Better Weaponry em todos os teus mundos. Os teus ficheiros só contêm o que alteras: tudo o resto mantém os valores predefinidos do mod, mesmo depois de uma atualização.

Conteúdo desta pasta:
  weapons/          um ficheiro por tipo de arma: acrescenta os campos que queres alterar.
  rules.json        regras globais (combate com duas armas...).
  defaults/         os valores predefinidos do mod, reescritos a cada arranque. Lê-os e copia campos deles, mas não os alteres.
  *.schema.json     usados por editores de código como o VS Code: preenchimento automático, ajuda ao passar o rato sobre um campo, erros sublinhados.
  README.txt        este ficheiro, reescrito a cada arranque no idioma do jogo.

Exemplo: para tornar a katana mais rápida, abre weapons/katana.json e escreve:
  {
    "$schema": "../weapon.schema.json",
    "attack_speed": 1.8
  }
Depois escreve /reload no jogo ou volta a abrir o mundo. Só mudam os campos que escreves. Atenção: nos ficheiros, os números decimais escrevem-se com ponto (1.8), não com vírgula.

Ordem de prioridade, o último ganha:
  1. os valores predefinidos do mod;
  2. esta pasta (todos os mundos);
  3. os pacotes de dados de um mundo (<mundo>/datapacks), para definições só desse mundo.
     Caminho dentro de um pacote de dados: data/better_weaponry/better_weaponry/weapons/<arma>.json (e .../rules.json).
  4. o pacote de dados gravado pelo editor no jogo (/betterweaponry) para "este mundo": <mundo>/datapacks/better_weaponry_editor.

Se um valor for inválido (tipo errado, fora do intervalo), é ignorado e o valor anterior é mantido. Os erros são mostrados no chat aos operadores e ao anfitrião de um mundo de um jogador, e escritos em logs/latest.log. São permitidos comentários começados por // e chaves começadas por _ (por exemplo "_note").

Ficheiros das armas:
  broadsword.json   Espadas Largas
  spear.json        Lanças
  dagger.json       Adagas
  scythe.json       Gadanhas
  rapier.json       Rapieiras
  sickle.json       Foices
  katana.json       Katanas
  battleaxe.json    Machados de Batalha
  glaive.json       Glaives
  hammer.json       Martelos de Guerra
  claymore.json     Claymores
  chakram.json      Chakrams
  sai.json          Sais

Campos de um ficheiro de arma (todos opcionais):
  format_version — Versão do formato
      Versão do formato do ficheiro. Deixa em 1.
      Intervalo: 1 a 1 · Predefinição: 1

  attack_speed — Velocidade de ataque
      Ataques por segundo com a força máxima (espada vanilla: 1.6). Acima de 2, parte dos golpes no mesmo alvo perde-se por causa do tempo de invulnerabilidade dele.
      Intervalo: 0.1 a 20 · Predefinição: 1.6

  attack_reach — Alcance de ataque
      Distância em blocos a que podes atingir entidades (vanilla: 3).
      Intervalo: 0.5 a 64 · Predefinição: 3

  base_damage — Dano base
      Dano da versão de madeira, tal como aparece na descrição. Cada material multiplica-o pelo seu fator (pedra ×1.25, ferro ×1.5, diamante ×1.75, netherite ×2, ouro ×1) e arredonda-o ao meio ponto mais próximo.
      Intervalo: 0 a 1024 · Predefinição: 4

  material_damage — Dano por material
      Define o dano de alguns materiais, por exemplo { "golden": 6 }. Os materiais não indicados usam base_damage × o seu fator.
      Intervalo: 0 a 1024

Campos de compat.json:
  format_version — Versão do formato
      Não alteres este valor.
      Intervalo: 1 a 1 · Predefinição: 1

  reach_enabled — Alcance das armas
      Cada arma usa o seu próprio alcance. Também se desativa quando um mod da lista abaixo é carregado.
      Predefinição: true

  balance_abilities — Equilibrar habilidades
      Com o Combat Ascended, as armas com habilidades causam um pouco menos de dano.
      Predefinição: false

  reach_disabled_by_mods — Mods com alcance próprio
      Se um destes mods estiver carregado, as armas deixam de aplicar o seu alcance. Com Combat Ascended, Better Combat ou Epic Fight, a linha Alcance de ataque da dica fica a cargo deles.
      Exemplos: bettercombat, combat_reforged, epicfight

Campos de gear.json (escudos, saque):
  format_version — Versão do formato
      Versão do formato do ficheiro. Deixa em 1.
      Intervalo: 1 a 1 · Predefinição: 1

  replace_vanilla_gear — Substituir equipamento vanilla (saque, trocas)
      true: saque e aldeões dão as versões do mod em vez do item vanilla.
      Predefinição: true

  loot_upgrade_chance — Probabilidade de material melhor no saque
      No saque, a partir da madeira, probabilidade em % de passar ao material seguinte (ouro, pedra, ferro, diamante, netherite). Sorteada de novo a cada etapa.
      Intervalo: 0 a 100 · Predefinição: 20

  enchanted_book_chance — Probabilidade de livro encantado em baús
      Probabilidade em % de um baú do Nether ou do End ter um livro com um encantamento do mod.
      Intervalo: 0 a 100 · Predefinição: 20

  projectile_speed_multipliers — Velocidade dos projéteis por material
      Multiplicador da velocidade dos projéteis de arcos e bestas, por ID do material, ex.: {"iron": 1.2}. O dano da flecha depende desta velocidade: 1 é o arco vanilla, o de pedra. Materiais não listados usam o seu multiplicador de dano menos 0,34.
      Intervalo: 0.1 a 5

  projectile_speed_cap — Velocidade máxima dos projéteis
      Multiplicador máximo de velocidade, seja qual for o material. O dano da flecha depende da velocidade: isto mantém materiais de mods muito fortes sob controlo.
      Intervalo: 0.1 a 5 · Predefinição: 2

  golden_draw_time — Tempo de puxada do ouro
      Tempo de puxada ou carga de arcos e bestas de ouro em relação ao vanilla. 0,5: duas vezes mais rápido.
      Intervalo: 0.1 a 1 · Predefinição: 0.5

  shurikens — Shurikens
      Definições dos shurikens. Cada lançamento gasta 1 de durabilidade, apanhá-lo devolve-a. O material muda a velocidade, como nos arcos.

  shurikens.throw_speed — Velocidade de lançamento
      Velocidade de um shuriken de pedra. Uma flecha totalmente puxada voa a 3. O dano depende da velocidade.
      Intervalo: 0.1 a 5 · Predefinição: 2

  shurikens.base_damage — Dano base
      Multiplicado pela velocidade no impacto e arredondado para cima. Uma flecha tem 2.
      Intervalo: 0 a 20 · Predefinição: 1.5

  shurikens.cooldown_seconds — Intervalo entre lançamentos
      Tempo até poder lançar este shuriken de novo, em segundos.
      Intervalo: 0 a 10 · Predefinição: 0.6

  mobs — Mobs
      Armas e comportamento dos mobs. Não há mais mobs armados que no vanilla: só um mob que receberia uma arma ou ferramenta vanilla pode receber uma arma do mod em vez disso.

  mobs.upgrade_chance — Probabilidade de material melhor
      Probabilidade em % de passar ao material seguinte, sorteada a cada etapa e 1,5 vezes maior em Difícil. Limitado a ferro no Overworld, diamante no Nether e no End, um nível a mais em Difícil (não no End).
      Intervalo: 0 a 100 · Predefinição: 9.5

  mobs.modded_weapon_chance — Probabilidade de arma do mod
      Probabilidade em % de uma arma ou ferramenta vanilla de um mob hostil se tornar uma arma do mod. 0: os mobs mantêm as armas vanilla.
      Intervalo: 0 a 100 · Predefinição: 50

  mobs.dual_wield_chance — Probabilidade de duas armas
      Entre os mobs com arma do mod, probabilidade em % de ter uma em cada mão. A arma da mão secundária nunca é largada.
      Intervalo: 0 a 100 · Predefinição: 5

  mobs.ninja_skeleton_chance — Probabilidade de esqueleto ninja
      Probabilidade em % de um esqueleto lançar shurikens em vez de disparar com o arco.
      Intervalo: 0 a 100 · Predefinição: 5

  mobs.captain_shield — Escudos dos capitães
      true: capitães de patrulhas e invasões transportam um escudo do mod na mão secundária. Nunca é largado.
      Predefinição: true

