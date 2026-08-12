# context-rainbow

`context-rainbow` extends OKF with one lightweight routing field: `color`.
It keeps OKF as a repository map and lets an agent progressively discover the
smallest relevant context. Source code remains outside OKF.

```yaml
---
type: Index
title: Authentication
color: amber
relationships:
  - type: applies_to
    target: /repositories/example.md
---
```

Colors identify sibling branches. Direct children of one splitter/index must
use distinct colors; different branches may reuse colors. Clinotes support is
optional and read-only at this layer: the adapter can expose project-memory
entries without making Clinotes a core dependency.
