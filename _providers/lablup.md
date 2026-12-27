---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Backend.AI is Lablup's AI infrastructure platform offering cloud‑native GPU‑as‑a‑Service and tools for scaling AI workloads.
  name: Backend.AI API
  slug: backendai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lablup/hosts/lablup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lablup-hosts.yml
- group: other
  href: https://artifacts.apis.io/lablup/vendors/lablup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lablup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lablup.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lablup.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lablup.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.lablup.com/about/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lablup
- group: company
  title: ''
  type: Blog
  url: https://www.lablup.com/blog
- group: auth
  href: https://artifacts.apis.io/lablup/security/lablup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lablup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lablup.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lablup/backend.ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lablup/backend.ai-webui
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.lablup.com
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Lablup builds Backend.AI, an open-source AI infrastructure platform that simplifies the deployment and scaling of AI workloads. The company offers cloud‑native services, GPU‑as‑a‑Service, and tools that enable researchers and enterprises to run large‑scale models without managing complex hardware. Lablup’s mission is to make AI accessible by abstracting infrastructure complexity, providing a composable platform for data preparation, model training, and serving. Their solutions target both small teams and large institutions, supporting on‑premise, hybrid, and public‑cloud environments.
image: https://cdn.lablup.com/lablup_logo_thumbnail_391f38c696.png
layout: provider
modified: '2026-12-05'
name: Lablup
nav: Providers
network: true
overview: 'Lablup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Infrastructure, Cloud, and GPU.


  Lablup''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lablup/lablup-2026-12-08T223759.png
security:
- kind: domain-security
  name: Lablup Domain Security
  slug: lablup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lablup
tags:
- Company
- Artificial Intelligence
- Infrastructure
- Cloud
- GPU
website: https://www.lablup.com
---
