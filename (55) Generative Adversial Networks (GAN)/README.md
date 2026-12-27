<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&color=0:0ea5e9,50:a855f7,100:f43f5e&height=300&section=header&text=GANs&fontSize=96&fontColor=ffffff&animation=twinkling&fontAlignY=36&desc=Deep%20Learning%20Part%2011&descSize=28&descAlignY=62&stroke=ffffff&strokeWidth=1" alt="GAN banner" width="100%"/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=3000&pause=900&color=A855F7&center=true&vCenter=true&width=780&height=50&lines=Generative+Adversarial+Networks;The+Thief+vs+the+Police+%F0%9F%95%B5%EF%B8%8F;Generator+%E2%80%A2+Discriminator+%E2%80%A2+Training;Train+a+GAN+on+CelebA+Faces" alt="Typing SVG" />
</a>

<br/>

<img src="https://img.shields.io/badge/Deep%20Learning-Part%2011-a855f7?style=for-the-badge"/>
<img src="https://img.shields.io/badge/GAN-Generative%20AI-f43f5e?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Dataset-CelebA-0ea5e9?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>
<img src="https://img.shields.io/badge/Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white"/>

</div>

<br/>

> [!NOTE]
> A **GAN** is a neural network setup that **generates fake data which looks like real data**. These notes walk through the idea, the two networks, their loss functions, and a **vanilla GAN trained on the CelebA face dataset**, including real output after the first epochs.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧭 Table of Contents

<div align="center">

| | | |
|:---:|:---:|:---:|
| **🎭 01**<br/>[Introduction to GANs](#-1-introduction-to-gans) | **🧩 02**<br/>[GAN Architecture](#-2-gan-architecture) | **🎨 03**<br/>[Generator Network](#-3-generator-network) |
| **📂 04**<br/>[Setting Up CelebA](#-4-setting-up-the-celeba-dataset) | **🔧 05**<br/>[Generator Implementation](#-5-generator-implementation) | **🔍 06**<br/>[Discriminator Network](#-6-discriminator-network) |
| **🔨 07**<br/>[Discriminator Implementation](#-7-discriminator-implementation) | **🔥 08**<br/>[Training the GAN](#-8-training-the-gan) | **🌄 09**<br/>[Generated Fake Images](#-9-generated-fake-images) |
| **📈 10**<br/>[Output After Epoch 1 and 2](#-10-output-after-the-1st-and-2nd-epoch) | **🆚 +**<br/>[DCGAN vs Vanilla GAN](#-dcgan-vs-vanilla-gan) | **🗺️ +**<br/>[Quick Summary](#-quick-summary) |

</div>

### 🧭 Methodology at a glance

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#f3e8ff','primaryBorderColor':'#a855f7','lineColor':'#a855f7','fontSize':'15px'}}}%%
flowchart LR
    A["📂 1. Prepare<br/>CelebA data"] --> B["🎨 2. Build<br/>Generator"]
    B --> C["🔍 3. Build<br/>Discriminator"]
    C --> D["⚖️ 4. Define<br/>losses (BCE)"]
    D --> E["🔥 5. Train<br/>G and D in turns"]
    E --> F["🌄 6. Show fake<br/>images each epoch"]
    F --> G(["📈 7. Inspect<br/>losses and output"])
    style A fill:#fde68a,stroke:#f59e0b
    style E fill:#fecaca,stroke:#ef4444
    style G fill:#bbf7d0,stroke:#22c55e
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎭 1. Introduction to GANs

> **GAN (Generative Adversarial Network)** is a neural network that **generates fake data which looks like real data.**

<div align="center">

| 🎨 Examples | ⚠️ Disadvantages |
|:---|:---|
| **Ghibli-style image trend** | **Training is unstable** |
| **Deepfakes** | **Hard to evaluate** (no single score tells you the images are good) |

</div>

### 💡 The core idea

Two networks play a game. One tries to **create convincing fakes**, the other tries to **catch them**. Because each one pushes the other to get better, the fakes slowly become more realistic.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧩 2. GAN Architecture

A GAN has **2 neural networks**: the **Generator (G)** and the **Discriminator (D)**.

<div align="center">
  <img src="assets/gan-architecture.svg" alt="GAN architecture: generator and discriminator" width="95%"/>
</div>

<div align="center">

| Network | Job | Analogy |
|:---:|:---|:---:|
| 🎨 **Generator (G)** | **Creates fake data** from random noise | 🦹 **Chor (thief)** |
| 🔍 **Discriminator (D)** | **Tries to identify** whether data is real or fake | 👮 **Police** |

</div>

> [!TIP]
> **Both improve through competition.** The thief gets better at faking, so the police get better at spotting, and the cycle repeats.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎨 3. Generator Network

The generator takes a **noise vector** (random values) and **expands** it step by step into an **image** of size **64 x 64 x 3**. This is called **upsampling (expansion)**.

<div align="center">
  <img src="assets/generator-vs-discriminator.svg" alt="Generator upsampling and discriminator downsampling" width="95%"/>
</div>

<div align="center">

| Stage | Size | Layer type |
|:---:|:---:|:---|
| Input noise `z` | **100** | Random values |
| Hidden 1 | **256** | Fully connected (Dense): `y = Wz + b` |
| Hidden 2 | **512** | Fully connected (Dense) |
| Hidden 3 | **1024** | Fully connected (Dense) |
| Output | **64 x 64 x 3** | Generated image |

</div>

### 🧱 DCGAN: Deep Convolutional GAN

**DCGAN** improves the generator by using **convolutions** instead of only dense layers:

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#f3e8ff','primaryBorderColor':'#a855f7','lineColor':'#a855f7','fontSize':'15px'}}}%%
flowchart LR
    N(["🎲 Noise"]) --> D1["Dense<br/>(fully connected)<br/>x = Wz + b"]
    D1 --> R["Reshape into<br/>feature map"]
    R --> T1["Transposed Conv<br/>+ ReLU<br/>16 x 16"]
    T1 --> T2["Transposed Conv<br/>+ ReLU<br/>32 x 32"]
    T2 --> O(["🖼️ Generated image<br/>64 x 64 x 3"])
    style N fill:#fde68a,stroke:#f59e0b
    style O fill:#bbf7d0,stroke:#22c55e
```

### 🆚 DCGAN vs Vanilla GAN

<div align="center">

| | 🧪 Vanilla GAN | 🧱 DCGAN |
|:---|:---|:---|
| **Layers** | Dense (fully connected) layers | Convolution and **transposed convolution** layers |
| **Best for** | Basic image generation | **Better suited to images** |
| **Used in this notebook** | ✅ `vanilla_gan.ipynb` | Covered as the next step |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📂 4. Setting Up the CelebA Dataset

**CelebA** (CelebFaces Attributes) is a large dataset of **celebrity face photos**. It is a popular choice for learning face generation.

<div align="center">

| Step | What to do |
|:---:|:---|
| **1** | Download the CelebA images |
| **2** | **Resize and crop** every image to **64 x 64** |
| **3** | Convert to tensors and **normalize pixels to [-1, 1]** |
| **4** | Load in **batches** with a `DataLoader` |

</div>

> [!NOTE]
> The code in sections 4 to 9 is a **clear, illustrative PyTorch version** that follows the architecture in these notes. Adapt names, paths and hyperparameters to your own notebook.

```python
import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

transform = transforms.Compose([
    transforms.Resize(64),
    transforms.CenterCrop(64),
    transforms.ToTensor(),
    transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5)),   # pixels -> [-1, 1]
])

# ImageFolder expects at least one sub-folder: data/celeba/images/xxxx.jpg
dataset = datasets.ImageFolder("data/celeba", transform=transform)
loader = DataLoader(dataset, batch_size=128, shuffle=True)

device = "cuda" if torch.cuda.is_available() else "cpu"
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔧 5. Generator Implementation

The generator follows the notes: **100 → 256 → 512 → 1024 → 64 x 64 x 3** with dense layers.

```python
import torch.nn as nn

class Generator(nn.Module):
    def __init__(self, z_dim=100, img_shape=(3, 64, 64)):
        super().__init__()
        self.img_shape = img_shape
        out_dim = 3 * 64 * 64
        self.net = nn.Sequential(
            nn.Linear(z_dim, 256),   nn.LeakyReLU(0.2),
            nn.Linear(256, 512),     nn.LeakyReLU(0.2),
            nn.Linear(512, 1024),    nn.LeakyReLU(0.2),
            nn.Linear(1024, out_dim),
            nn.Tanh(),               # matches the [-1, 1] normalization
        )

    def forward(self, z):
        return self.net(z).view(-1, *self.img_shape)

G = Generator().to(device)
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔍 6. Discriminator Network

The discriminator is a **binary classifier**. It receives a **real** or a **fake** image and outputs **0 or 1**:

<div align="center">

| Output | Meaning |
|:---:|:---|
| **0** | ❌ Fake |
| **1** | ✅ Real |

</div>

**Generator = upsampling**, **Discriminator = downsampling.** The discriminator shrinks the image down to a single probability:

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#dbeafe','primaryBorderColor':'#3b82f6','lineColor':'#3b82f6','fontSize':'15px'}}}%%
flowchart LR
    I(["🖼️ Real or Fake<br/>64 x 64 x 3"]) --> F["Flatten"] --> L1["Linear + LeakyReLU<br/>1024"] --> L2["Linear + LeakyReLU<br/>512"] --> L3["Linear + LeakyReLU<br/>256"] --> S["Sigmoid"] --> O(["0 / 1"])
    style I fill:#fde68a,stroke:#f59e0b
    style O fill:#bbf7d0,stroke:#22c55e
```

### 📉 Generator loss

$$G_{loss} = -\log\big(D(G(z))\big)$$

`D(G(z))` is the **probability that the generated data is real**. The generator **wants this probability to be close to 1**.

<div align="center">

| If `D(G(z))` is | Then `G_loss` | Meaning |
|:---:|:---:|:---|
| **0** | `-log(0)` = **∞** | The discriminator **easily identified** the generated image as fake |
| **1** | `-log(1)` = **0** | The generator **finally fooled** the discriminator |

</div>

### 📉 Discriminator loss

$$D_{loss} = -\Big[\log\big(D(x)\big) + \log\big(1 - D(G(z))\big)\Big]$$

- `log(D(x))`: reward D for calling **real** images real.
- `log(1 - D(G(z)))`: reward D for calling **fake** images fake.

> [!IMPORTANT]
> Both losses are **Binary Cross Entropy (BCE)**. That is why BCE is added to the discriminator network in the notes.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔨 7. Discriminator Implementation

Follows the notes: **64 x 64 x 3 → 1024 → 512 → 256 → Sigmoid (0 / 1)**, with Linear + LeakyReLU layers.

```python
class Discriminator(nn.Module):
    def __init__(self, img_dim=3 * 64 * 64):
        super().__init__()
        self.net = nn.Sequential(
            nn.Flatten(),
            nn.Linear(img_dim, 1024), nn.LeakyReLU(0.2),
            nn.Linear(1024, 512),     nn.LeakyReLU(0.2),
            nn.Linear(512, 256),      nn.LeakyReLU(0.2),
            nn.Linear(256, 1),
            nn.Sigmoid(),             # probability that the image is real
        )

    def forward(self, x):
        return self.net(x)

D = Discriminator().to(device)
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔥 8. Training the GAN

Every batch has **two small training steps**: first the discriminator, then the generator.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#f3e8ff','primaryBorderColor':'#a855f7','lineColor':'#a855f7','fontSize':'15px'}}}%%
flowchart TD
    A["📦 Take a real batch<br/>and sample noise z"] --> B["🎨 Generate fake = G(z)"]
    B --> C["🔍 Train D<br/>real → label 1<br/>fake → label 0"]
    C --> D["🎨 Train G<br/>pass fake to D<br/>target label 1 (fool D)"]
    D --> E["📝 Log G-loss and D-loss"]
    E --> A
    style C fill:#dbeafe,stroke:#3b82f6
    style D fill:#fce7f3,stroke:#ec4899
```

```python
criterion = nn.BCELoss()
opt_g = torch.optim.Adam(G.parameters(), lr=2e-4, betas=(0.5, 0.999))
opt_d = torch.optim.Adam(D.parameters(), lr=2e-4, betas=(0.5, 0.999))

EPOCHS = 5
for epoch in range(1, EPOCHS + 1):
    for i, (real, _) in enumerate(loader, 1):
        real = real.to(device)
        b = real.size(0)
        ones  = torch.ones(b, 1, device=device)
        zeros = torch.zeros(b, 1, device=device)

        # ---- 1) Train the Discriminator ----
        z = torch.randn(b, 100, device=device)
        fake = G(z)
        d_loss = criterion(D(real), ones) + criterion(D(fake.detach()), zeros)
        opt_d.zero_grad(); d_loss.backward(); opt_d.step()

        # ---- 2) Train the Generator ----
        g_loss = criterion(D(fake), ones)        # = -log(D(G(z)))
        opt_g.zero_grad(); g_loss.backward(); opt_g.step()

        if i % 50 == 1:
            print(f"for epoch: {epoch}/{EPOCHS} ... batch: {i} "
                  f"... G-loss: {g_loss.item():.4f} ... D-loss: {d_loss.item():.4f}")
```

<div align="center">

| 🔑 Training detail | Why |
|:---|:---|
| `fake.detach()` in the D step | Stops D's update from changing G |
| `criterion(D(fake), ones)` in the G step | Same as `-log(D(G(z)))`, the generator loss from the notes |
| Adam with `betas=(0.5, 0.999)` | A common, stable choice for GANs |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🌄 9. Generated Fake Images

After each epoch, feed fresh random noise to the generator and **plot the faces as a grid**.

```python
import matplotlib.pyplot as plt
from torchvision.utils import make_grid

def show_fake_images(epoch, n=8):
    G.eval()
    with torch.no_grad():
        z = torch.randn(n, 100, device=device)
        imgs = G(z).cpu()
    G.train()

    imgs = (imgs + 1) / 2                      # [-1, 1] -> [0, 1]
    grid = make_grid(imgs, nrow=4)             # 8 faces in a 4 x 2 grid
    plt.figure(figsize=(8, 5))
    plt.imshow(grid.permute(1, 2, 0))
    plt.title(f"epoch {epoch}")
    plt.axis("off")
    plt.show()
```

Call `show_fake_images(epoch)` at the end of every epoch to watch the generator improve.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📈 10. Output After the 1st and 2nd Epoch

Real output from the `vanilla_gan.ipynb` Colab notebook (5 epochs planned).

### 🖼️ Generated faces after epoch 1

<div align="center">
  <img src="assets/epoch1-generated-faces.png" alt="Faces generated by the vanilla GAN after epoch 1" width="75%"/>
  <br/>
  <sub><i>Eight faces generated after epoch 1 (photo of the Colab output)</i></sub>
</div>

> [!NOTE]
> After just one epoch the faces are **blurry and noisy**, but the generator has already learned a face layout: head shape, eyes, nose, mouth and hair position. Quality improves with more training.

### 🧾 Logged losses

<div align="center">

| Epoch | Batch | G-loss | D-loss |
|:---:|:---:|:---:|:---:|
| 1 / 5 | 1201 | 3.7285 | 0.2460 |
| 1 / 5 | 1251 | 5.4614 | 0.2041 |
| 1 / 5 | 1301 | 3.7949 | 0.3452 |
| 1 / 5 | 1351 | 3.2373 | 0.2913 |
| 1 / 5 | 1401 | 3.8227 | 0.2338 |
| 1 / 5 | 1451 | 3.8364 | 0.3025 |
| 1 / 5 | 1501 | 2.1737 | 0.5776 |
| 1 / 5 | 1551 | 3.0833 | 0.2638 |
| **2 / 5** | 1 | 3.1223 | 0.1461 |
| **2 / 5** | 51 | 1.8481 | 0.3513 |
| **2 / 5** | 101 | 2.8171 | 0.2623 |
| **2 / 5** | 151 | 2.4852 | 0.2517 |
| **2 / 5** | 201 | 3.4844 | 0.2548 |

</div>

<div align="center">
  <img src="assets/loss-curve.png" alt="Generator and discriminator loss values from epochs 1 and 2" width="90%"/>
</div>

### 🔍 How to read it

- **D-loss stays low** (about 0.15 to 0.58): the discriminator is doing well at telling real from fake.
- **G-loss is higher** (about 1.8 to 5.5): since `G_loss = -log(D(G(z)))`, a value like 3.73 means `D(G(z))` is only about **0.02**, so the discriminator catches most fakes.
- The generator's loss **moves up and down** because both networks keep adapting to each other. This is normal, and it is why GAN training is called **unstable**.

> [!WARNING]
> GAN losses are **not a quality score**. Because GANs are hard to evaluate, always **look at the generated images** as well as the numbers.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🗺️ Quick Summary

```mermaid
mindmap
  root((GAN))
    Idea
      Generates fake data
      Looks like real data
      Ghibli trend
      Deepfakes
    Generator
      Noise 100
      Dense layers
      Upsampling
      Image 64x64x3
    Discriminator
      Real or fake
      Downsampling
      Sigmoid 0 or 1
    Losses
      G loss = -log D of G z
      D loss uses real and fake
      BCE
    Training
      Train D then G
      CelebA faces
      5 epochs
    Variants
      Vanilla GAN
      DCGAN
    Limits
      Unstable training
      Hard to evaluate
```

<br/>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0ea5e9,50:a855f7,100:f43f5e&height=140&section=footer" width="100%"/>

### ✍️ Made with ❤️ by **Sayan Pal**

<a href="https://www.linkedin.com/in/sayanpal04/">
  <img src="https://img.shields.io/badge/Connect%20on%20LinkedIn-Sayan%20Pal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
</a>

<br/><br/>

<sub>⭐ If these notes helped you, drop a star on the repo and share it with a friend!</sub>

</div>
