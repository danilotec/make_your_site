
# 📘 Django Personal Page Builder

Sistema onde cada usuário pode criar **sua própria página profissional**, com título, conteúdo, imagem, link do Instagram e WhatsApp.

Caso o usuário queira algo personalizado, pode entrar em contato solicitando orçamento.

---

# 📌 Índice

1. [Descrição do Projeto](#descrição-do-projeto)
2. [Tecnologias Utilizadas](#tecnologias-utilizadas)
3. [Como Rodar o Projeto](#como-rodar-o-projeto)
4. [Estrutura do Projeto](#estrutura-do-projeto)
5. [Modelos (Models)](#modelos-models)
6. [Formulários (Forms)](#formulários-forms)
7. [Views — Funcionamento detalhado](#views--funcionamento-detalhado)
8. [Templates e Bootstrap](#templates-e-bootstrap)
9. [Uploads de Imagens](#uploads-de-imagens)
10. [Problemas enfrentados e como foram resolvidos](#problemas-enfrentados-e-como-foram-resolvidos)
11. [Melhorias Futuras](#melhorias-futuras)

---

# 📝 Descrição do Projeto

Este projeto é um **sistema de criação de páginas profissionais** no qual:

* O usuário cria uma conta
* Faz login
* Cria **apenas uma página**
* Pode editar sua página a qualquer momento
* Pode visualizar sua própria página pública
* Pode incluir:
  ✔ Título
  ✔ Conteúdo (HTML permitido)
  ✔ Imagem principal
  ✔ Link Instagram
  ✔ Número WhatsApp

A aplicação foi desenvolvida com foco em **estudo de Django, Bootstrap e manipulação de imagens**.

---

# 🛠 Tecnologias Utilizadas

* **Python 3**
* **Django 4+**
* **Bootstrap 5.3**
* **HTML / CSS / JS**
* **SQLite (padrão Django)**

---

# 🚀 Como Rodar o Projeto

```bash
# 1. Criar ambiente virtual
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

# 2. Instalar dependências
pip install django pillow

# 3. Criar projeto
django-admin startproject mysite .

# 4. Criar app
python manage.py startapp customer

# 5. Rodar migrações
python manage.py migrate

# 6. Criar superusuário (opcional)
python manage.py createsuperuser

# 7. Iniciar servidor
python manage.py runserver
```

---

# 📂 Estrutura do Projeto

```
mysite/
│
├── customer/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── apps.py        
│   └── templates/customer/
│       ├── base/
│       │   ├── base_login.html
│       │   └── base.html
│       ├── login/
│       │   ├── login.html
│       │   └── register.html
│       ├── user_page/
│       │   ├── create.html
│       │   ├── edit.html
│       │   └── page.html   
│       │
│       └── index.html
└── media/
    └── pages/

```

---

# 🧱 Modelos (Models)

Modelo `Page`, onde cada usuário pode ter **apenas uma** página:

```python
class Page(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name='page')
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='pages/', null=True, blank=True)
    instagram_link = models.URLField(null=True, blank=True)
    whatsapp_number = models.CharField(max_length=15, null=True, blank=True)

    def __str__(self):
        return self.title
```

---

# 📝 Formulários (Forms)

```python
class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        exclude = ["owner"]
```

---

# 🧠 Views — Funcionamento Detalhado

## 🔐 Registro

Cria usuário no Django:

```python
def register_view(request):
    ...
```

## 🔐 Login

Autentica e redireciona para criação/edição da página:

```python
def login_view(request):
    user = authenticate(...)
    login(request, user)
```

## ⚙️ Create/Edit Page

Se o usuário já tem página → abre para editar
Se não tem → cria nova

```python
def create_page(request):
    page, created = Page.objects.get_or_create(owner=request.user)
    form = PageForm(request.POST or None, request.FILES or None, instance=page)
```

⚠️ **IMPORTANTE**
O projeto só funcionou corretamente depois que você corrigiu:

```python
form = PageForm(request.POST, request.FILES)
```

Sem `request.FILES`, a imagem nunca carregava.

---

# 🎨 Templates e Bootstrap

Você estudou bastante:

✔ Navbar
✔ Sidebar responsiva
✔ Menu hamburguer
✔ Templates dedicados a login/register
✔ Template público do site com header usando a imagem como **background**

---

# 🖼 Uploads de Imagens

Configuração:

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

URL:

```python
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

# 🐞 Problemas enfrentados e como foram resolvidos

Aqui está o resumo fiel do que você realmente passou:

---

## ❌ 1. **Pasta migrations apagada**

**Problema:**
Django não reiniciava as migrações.

**Solução:**
Rodar:

```bash
python manage.py makemigrations
python manage.py migrate --fake-initial
```

---

## ❌ 2. `Manager isn't available; 'auth.User' has been swapped`

**Problema:**
Erro porque o projeto misturava `User` padrão e customizado.

**Solução:**
Voltar a usar o `django.contrib.auth.models.User`.

---

## ❌ 3. Usuário conseguia criar mais de uma página

**Problema:**
Relacionamento errado.

**Solução:**
Trocar `ForeignKey` para:

```python
owner = models.OneToOneField(User)
```

---

## ❌ 4. Dropdown mostrando todos usuários

**Problema:**
Form padrão exibia owner.

**Solução:**
Não exibir `owner` no form; definir automaticamente na view.

---

## ❌ 5. Imagem não era enviada

**Problema real:**
Faltava:

```python
request.FILES
```

Depois que você adicionou:

```python
form = PageForm(request.POST, request.FILES)
```

→ Funcionou.

---

## ❌ 6. Erro na tag do template:

```django
<img src="{% static {{ page.image.url }} %}">
```

**Solução:**
Remover static:

```django
<img src="{{ page.image.url }}">
```

---

## ❌ 7. Sidebar não aparecia no menu hamburguer

**Solução:**
Mover o HTML da sidebar para dentro do collapse no mobile.

---

## ❌ 8. Modo escuro do Bootstrap deixava só a área principal escura

**Problema:**
Você usava cores fixas (`#fff`, `#f4f7fb`, etc.)

**Solução:**
Trocar para variáveis Bootstrap:

```css
background-color: var(--bs-body-bg);
color: var(--bs-body-color);
```

---

# 📈 Melhorias Futuras

* Adicionar temas personalizados
* Adicionar SEO automático
* Criar modelos de páginas diferentes
* Permitir múltiplas seções dinamicamente
* Permitir expansão premium (planos pagos)

---

