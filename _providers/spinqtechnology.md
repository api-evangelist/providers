---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    cli: na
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
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SpinQ Cloud quantum computing service, documented as the SpinQit SDK "cloud backend for accessing online quantum computing resources" (submit circuits to SpinQ cloud platforms, poll task status, fetch
  name: SpinQ Cloud (SpinQit SDK)
  slug: spinq-cloud-spinqit-sdk
- description: Protobuf (proto3) message definitions, copyright SpinQ Technology Co., Ltd. and Apache-2.0 licensed, used by SpinQ's spinqlablink and SpinQNMRLink Python libraries to exchange experiment, task and cha
  name: SpinQ Lab Device Link Protocol
  slug: spinq-lab-device-link-protocol
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/spinqtechnology/packages/spinqtechnology-packages.yml
  title: ''
  type: SDKs
  url: packages/spinqtechnology-packages.yml
- group: build
  href: https://artifacts.apis.io/spinqtechnology/packages/spinqtechnology-packages.yml
  title: ''
  type: Packages
  url: packages/spinqtechnology-packages.yml
- group: operate
  href: https://artifacts.apis.io/spinqtechnology/changelog/spinqtechnology-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spinqtechnology-changelog.yml
- group: auth
  href: https://artifacts.apis.io/spinqtechnology/authentication/spinqtechnology-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spinqtechnology-authentication.yml
- group: design
  href: https://artifacts.apis.io/spinqtechnology/lifecycle/spinqtechnology-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spinqtechnology-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/spinqtechnology/mcp/spinqtechnology-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spinqtechnology-mcp.yml
- group: other
  href: https://artifacts.apis.io/spinqtechnology/hosts/spinqtechnology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spinqtechnology-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.spinq.com/en/news
- group: company
  title: ''
  type: Website
  url: https://www.spinq.com/en/
- group: auth
  href: https://artifacts.apis.io/spinqtechnology/security/spinqtechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spinqtechnology-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://doc.spinq.com/doc/spinqit/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpinQTech
- group: start
  title: ''
  type: Console
  url: https://cloud.spinq.com
- group: company
  title: ''
  type: Blog
  url: https://www.spinq.com/en/news/blog
- group: operate
  title: ''
  type: Support
  url: https://www.spinq.com/en/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spinq.com/en/term
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spinq.com/en/private-policy
- group: company
  title: ''
  type: AboutUs
  url: https://www.spinq.com/en/about-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spinq-inc/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/SpinQ_Lab
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SpinQ_Quantum_Computer
created: '2026-12-22'
description: SpinQ Technology (Shenzhen SpinQ Technology Co., Ltd., 深圳量旋科技有限公司; brand SpinQ, also reached via spinquanta.com) is a Shenzhen-based quantum computing company founded in 2018. It builds industrial superconducting quantum computers and superconducting quantum chips, desktop and educational NMR (nuclear magnetic resonance) quantum computers, and a quantum cloud platform (SpinQ Cloud) with software such as the SpinQit quantum programming framework, serving research, education, finance, biomedicine and AI use cases.
image: https://static-cdn.spinq.cn/24-official-static/static/img/logo.png
layout: provider
mcp_servers:
- description: Official SpinQ Technology MCP server ("The MCP server for SpinQ Cloud"), published by SpinQ in its SpinQTech GitHub organization and on PyPI as spinqit-mcp-tools. A Python FastMCP server run locally o
  name: SpinQit MCP Tools
  slug: qasm-submit
modified: '2026-12-24'
name: SpinQ Technology
nav: Providers
network: true
overview: 'SpinQ Technology is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Superconducting Qubits, NMR Quantum Computers, and Quantum Cloud.


  SpinQ Technology''s developer surface includes changelog, authentication, documentation, developer console, engineering blog, support, YouTube channel, and 14 more developer resources.'
plans:
- name: SpinQ Technology Plans Pricing
  plan_count: 0
  slug: spinqtechnology-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: SpinQ Technology Rate Limits
  slug: spinqtechnology-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 41.9
    discoverability: 58.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SpinQ Technology Authentication
  slug: spinqtechnology-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SpinQ Technology Domain Security
  slug: spinqtechnology-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spinqtechnology
tags:
- Company
- Quantum Computing
- Superconducting Qubits
- NMR Quantum Computers
- Quantum Cloud
- Quantum Software
- Hardware
- China
website: https://www.spinq.com/en/
---
