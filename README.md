# Discord Lab Presence

Integração automatizada do Discord Rich Presence com laboratórios de redes e cibersegurança, utilizando Python, VMware Workstation e PNETLab.

## Funcionalidades

- Detecta a janela de uma máquina virtual configurável no VMware Workstation Player ou Pro.
- Exibe imagens personalizadas e um contador de tempo de estudo.
- Remove a atividade quando a janela correspondente deixa de ser detectada.
- Dispensa tokens pessoais do Discord, links de perfis e integração com a API do PNETLab.

## Instalação no Windows

1. Instale o Python 3.12 e o aplicativo do Discord para computador.
2. Crie uma aplicação chamada Cybersecurity Lab no [Portal de Desenvolvedores do Discord](https://discord.com/developers/applications).
3. Na seção Rich Presence, adicione suas imagens com as chaves `cybersecurity_lab` e `vmware`.
4. Abra o PowerShell na pasta do projeto e execute:

   ```powershell
   python -m pip install -r requirements.txt
   Copy-Item config.example.json config.json
   notepad config.json
   python discord_lab.py
   ```

5. Antes de executar o monitor, salve em `config.json` o ID da sua aplicação e o nome da máquina virtual. Habilite o compartilhamento de atividades no Discord.

## Exemplo de atividade

```text
Cybersecurity Lab
Studying Network & Cybersecurity
Redes | Fortinet | Palo Alto | SIEM
00:42 decorridos
```

Os textos e as imagens podem ser personalizados no arquivo de configuração.

## Inicialização automática e silenciosa (opcional)

Após validar o funcionamento, encerre o monitor executado no terminal e execute, na pasta do projeto:

```powershell
powershell -NoProfile -ExecutionPolicy RemoteSigned -File .\install-startup.ps1
```

Respeite a política de execução do seu ambiente. O script cria um atalho na pasta de inicialização do usuário, utilizando o `pythonw.exe`, sem exibir uma janela de terminal. Para desabilitar a inicialização automática, remova o atalho DiscordLabPresence da pasta acessível pelo comando `shell:startup`.

Evite executar duas instâncias do monitor simultaneamente.

## Segurança, privacidade e limitações

A detecção utiliza o título da janela do VMware, e não o estado de energia da máquina virtual. Uma janela renomeada, oculta ou fechada pode afetar a detecção mesmo que a máquina virtual continue ligada. O contador mede o tempo da sessão monitorada, não comprova o tempo efetivo de estudo.

O Discord controla a apresentação e a visibilidade da atividade. Mantenha o arquivo `config.json` local. O ID da aplicação não é um segredo, mas evitar a divulgação de identificadores pessoais reduz a possibilidade de correlação entre identidades. O projeto não contém links de perfis pessoais nem capturas de tela com dados pessoais. Utilize suas próprias imagens.

O protótipo original foi validado no Windows; esta versão generalizada ainda precisa de validação local.
