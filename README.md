# gpu-gitops-demo

CI/CD 与 GitOps 实操项目：把一个 FastAPI 模拟 GPU 监控服务，从代码提交一路自动送进 3 节点 K3s 集群运行。

> 状态：进行中。Day 1–3 已完成（仓库建立、首次提交与推送），其余按计划逐日推进，做完一项勾一项。

## 目标链路

```mermaid
flowchart LR
    A[代码提交 push] --> B[GitHub Actions\n自动测试 pytest]
    B --> C[构建 Docker 镜像]
    C --> D[推送 GHCR\ncommit SHA 作 Tag]
    D --> E[更新 Git 部署配置\nKustomize newTag]
    E --> F[Argo CD 检测并同步]
    F --> G[K3s 运行新版本]
```

## 实验环境

| 角色 | 说明 |
| --- | --- |
| Master（192.168.140.137） | 写代码、Git、Docker 构建、kubectl、Argo CD |
| Worker ×2（.138 / .139） | 运行应用 Pod |
| GitHub Actions | 云端 Runner 跑测试与构建 |
| GHCR | 镜像仓库 |

环境为 VMware 虚拟机上的 K3s 集群；GPU 数据为模拟（Mock），不接真实驱动。

## 计划与进度

### Week 12：GitHub Actions + Docker

- [x] Day 1：理解 CI/CD，建立 Git 仓库并首次推送
- [x] Day 2：FastAPI 模拟 GPU 接口 + pytest 测试
- [x] Day 3：第一个 GitHub Actions workflow
- [ ] Day 4：自动测试 workflow（故意改错看变红）
- [ ] Day 5：Dockerfile，本地构建镜像
- [ ] Day 6：镜像推送 GHCR
- [ ] Day 7：K3s 手动部署 Deployment + NodePort，验证 Pod 自愈

### Week 13：Argo CD + GitOps

- [ ] Day 1：安装 Argo CD
- [ ] Day 2：Web UI、改初始密码、CLI 登录
- [ ] Day 3：Kustomize + Application 首次同步
- [ ] Day 4：配置漂移与 selfHeal 自愈
- [ ] Day 5：Actions 更新镜像 Tag 写回 Git，自动部署
- [ ] Day 6：版本发布与 git revert 回滚
- [ ] Day 7：多环境 overlay 与综合验收

## 核心概念

- **CI（持续集成）**：频繁合并代码，自动构建与测试，问题在提交时就暴露。
- **CD（持续交付/部署）**：通过验证的变更自动准备或发布到目标环境。
- **GitOps**：Git 是期望状态的唯一事实来源，Argo CD 持续把集群实际状态拉回期望状态。

## 说明

这是个人学习项目，命令与配置均在自有虚拟机环境实测；未完成部分在上方清单中如实标注，不冒充已实现。
