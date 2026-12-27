---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The DaisyTuner API host (api.daisytuner.com) describes itself as the "performance profiling and optimization platform" API and advertises four route families: /v1/** (main API endpoints for performanc'
  name: Daisytuner API
  slug: daisytuner-api
- description: daisy-llm is Daisytuner's LLM inference engine on DOCC. "daisy-llm serve" starts a self-hosted, OpenAI-compatible API server with DOCC acceleration that serves /v1/chat/completions, /v1/completions an
  name: Daisy-LLM OpenAI-Compatible Server
  slug: daisy-llm-openai-compatible-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/daisytuner/rate-limits/daisytuner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daisytuner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daisytuner/plans/daisytuner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daisytuner-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/daisytuner/cli/daisytuner-cli.yml
  title: ''
  type: CLI
  url: cli/daisytuner-cli.yml
- group: operate
  href: https://artifacts.apis.io/daisytuner/changelog/daisytuner-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daisytuner-changelog.yml
- group: auth
  href: https://artifacts.apis.io/daisytuner/authentication/daisytuner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daisytuner-authentication.yml
- group: design
  href: https://artifacts.apis.io/daisytuner/lifecycle/daisytuner-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/daisytuner-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daisytuner/conformance/daisytuner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daisytuner-conformance.yml
- group: other
  href: https://artifacts.apis.io/daisytuner/hosts/daisytuner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daisytuner-hosts.yml
- group: build
  href: https://artifacts.apis.io/daisytuner/integrations/daisytuner-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/daisytuner-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/daisytuner/vendors/daisytuner-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daisytuner-vendors.yml
- group: build
  href: https://artifacts.apis.io/daisytuner/packages/daisytuner-packages.yml
  title: ''
  type: SDKs
  url: packages/daisytuner-packages.yml
- group: build
  href: https://artifacts.apis.io/daisytuner/packages/daisytuner-packages.yml
  title: ''
  type: Packages
  url: packages/daisytuner-packages.yml
- group: auth
  href: https://artifacts.apis.io/daisytuner/security/daisytuner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daisytuner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daisytuner.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.daisytuner.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.daisytuner.com/getting-started-cloud/install/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/daisytuner
- group: start
  title: ''
  type: Login
  url: https://app.daisytuner.com
- group: company
  title: ''
  type: Newsroom
  url: https://daisytuner.com/news
- group: company
  title: ''
  type: About
  url: https://daisytuner.com/about
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/jpQ2h3f8jN
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/daisytuner/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daisytuner.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daisytuner.com/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://daisytuner.com/imprint
- group: company
  title: ''
  type: Careers
  url: https://daisytuner.com/careers
- group: other
  title: ''
  type: Enterprise
  url: https://daisytuner.com/enterprise
- group: other
  title: ''
  type: Platform
  url: https://daisytuner.com/platform
- group: docs
  title: ''
  type: Documentation
  url: https://docc.docs.daisytuner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://daisy-llm.docs.daisytuner.com/
coverage:
  checked: '2026-12-17'
  detail: api.daisytuner.com advertises /v1, /mcp, /extension and /runner route families on its landing page but serves no OpenAPI/AsyncAPI/GraphQL contract (openapi.json, openapi.yaml, api-docs, redoc, asyncapi.yaml all 404; /mcp/v1 answers 401), and the self-hosted daisy-llm OpenAI-compatible server is documented only in prose (/v1/chat/completions, /v1/completions, /v1/models) with no published spec in the docs or the public daisytuner GitHub repos.
  evidence:
  - status: 200
    url: https://api.daisytuner.com/
  - status: 404
    url: https://api.daisytuner.com/openapi.json
  - status: 404
    url: https://api.daisytuner.com/openapi.yaml
  - status: 404
    url: https://api.daisytuner.com/asyncapi.yaml
  - status: 401
    url: https://api.daisytuner.com/mcp/v1
  - status: 404
    url: https://daisy-llm.docs.daisytuner.com/openapi.json
  - status: 200
    url: https://daisy-llm.docs.daisytuner.com/daisy-llm/serving/querying
  - status: 200
    url: https://docs.daisytuner.com/sitemap-index.xml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: 'Daisytuner (Daisytuner GmbH, Darmstadt, Germany) builds a performance optimization platform for modern compute: "more performance from the machines you run, more freedom to run the machines you choose." Its open-source DOCC compiler (pip install docc-compiler / docc-pytorch) compiles NumPy and PyTorch workloads into native code tuned for CPUs, GPUs (CUDA, ROCm) and accelerators such as Tenstorrent. The Daisytuner Platform adds benchmarking, a web IDE, a Performance Database and cloud or self-hosted runners through its Cloud Console; Daisytuner Enterprise offers it self-hosted with an SLA, and Daisyflow is a managed AI inference stack. Backed by Seedcamp.'
image: https://daisytuner.com/og-daisytuner.webp
layout: provider
modified: '2026-12-17'
name: Daisytuner
nav: Providers
network: true
overview: 'Daisytuner is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compilers, Performance Optimization, High Performance Computing, and Inference.


  Daisytuner''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, and 25 more developer resources.'
plans:
- name: Daisytuner Plans Pricing
  plan_count: 1
  slug: daisytuner-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Daisytuner Rate Limits
  slug: daisytuner-rate-limits
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 31.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 67.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Daisytuner Authentication
  slug: daisytuner-authentication
  summary_line: token/github-app · 3 schemes
- kind: domain-security
  name: Daisytuner Domain Security
  slug: daisytuner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: daisytuner
tags:
- Company
- Compilers
- Performance Optimization
- High Performance Computing
- Inference
- GPU
- Machine Learning
- Open Source
website: https://daisytuner.com
---
