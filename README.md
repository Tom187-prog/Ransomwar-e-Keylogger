# Ransomwar-e-Keylogger
Estudo prático em Python sobre análise comportamental e defesa contra ransomware e captura de entrada, conduzido em ambiente isolado com arquivos fictícios e foco em EDR, firewall, sandboxing e backups 3-2-1. Topics sugeridos: cybersecurity, blue-team, python, malware-analysis, edr, incident-response, portfolio
## Reflexão sobre Defesa e Prevenção

Este registro resume as camadas de proteção analisadas durante o estudo em ambiente isolado (sem uso de dados reais, furtividade ou exfiltração externa).

### 1. Antivírus e EDR (Detecção no Endpoint)
- *Ameaça mitigada:* alteração em massa de arquivos (comportamento típico de ransomware) e captura indevida de entrada do teclado.
- *Como atua:* combina assinaturas conhecidas com análise heurística e comportamental (ex.: picos de escrita/renomeação de arquivos e processos sem assinatura digital monitorando eventos de teclado).
- *Boa prática:* manter proteção em tempo real ativa, regras de acesso controlado a pastas e registro centralizado de alertas.

### 2. Firewall e Controle de Rede
- *Ameaça mitigada:* tentativa de envio externo de dados coletados ou comunicação com servidores de comando e controle.
- *Como atua:* aplica filtragem de tráfego de saída (egress filtering), liberando apenas portas, protocolos e destinos necessários para cada aplicação.
- *Boa prática:* bloquear conexões SMTP/HTTP inesperadas originadas por scripts ou processos de usuário comum e monitorar logs de rede.

### 3. Sandboxing e Isolamento de Ambiente
- *Ameaça mitigada:* impacto no sistema operacional principal e acesso lateral a arquivos pessoais ou compartilhamentos de rede.
- *Como atua:* separa testes em máquina virtual descartável ou contêiner sem pastas compartilhadas, usando usuário sem privilégios administrativos.
- *Boa prática:* criar snapshot limpo antes de cada experimento, desativar rede quando não for necessária e restaurar o estado inicial ao finalizar.

### 4. Backups e Recuperação
- *Ameaça mitigada:* indisponibilidade permanente de arquivos após criptografia ou corrupção.
- *Como atua:* aplica a regra *3-2-1* (3 cópias dos dados, em 2 mídias diferentes, sendo 1 cópia offline ou imutável).
- *Boa prática:* testar periodicamente a restauração dos arquivos, já que um backup não testado pode falhar no momento crítico.

### 5. Conscientização e Higiene Digital
- *Ameaça mitigada:* execução inicial por engenharia social, anexos maliciosos ou scripts de origem desconhecida.
- *Como atua:* reduz a superfície de erro humano com verificação de remetentes, extensões de arquivo e origem de pacotes/bibliotecas.
- *Boa prática:* usar autenticação multifator (MFA), senhas únicas em gerenciador e manter sistema e dependências atualizados.

### Resumo das Camadas

| Camada | Foco principal | Sinal de alerta típico |
| :--- | :--- | :--- |
| Antivírus / EDR | Processo e comportamento | Escrita rápida em vários arquivos ou hook suspeito |
| Firewall | Tráfego de saída | Script abrindo conexão externa incomum |
| Sandboxing | Contenção | Tentativa de acessar pastas fora do diretório de teste |
| Backup 3-2-1 | Continuidade | Perda ou alteração inesperada de arquivos |
| Conscientização | Prevenção inicial | Anexo inesperado ou pedido urgente para rodar código |
