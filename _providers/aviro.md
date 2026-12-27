---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Aviro platform API used by the first-party aviro Python SDK: it receives traced agent spans (with marked responses, evaluators and loops) and serves stored prompt templates, authenticated with a B'
  name: Aviro Platform API
  slug: aviro-platform-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/aviro/security/aviro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aviro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aviro/authentication/aviro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aviro-authentication.yml
- group: design
  href: https://artifacts.apis.io/aviro/lifecycle/aviro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aviro-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/aviro/llms/aviro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aviro-llms.txt
- group: other
  href: https://artifacts.apis.io/aviro/hosts/aviro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aviro-hosts.yml
- group: other
  href: https://artifacts.apis.io/aviro/vendors/aviro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aviro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aviro/security/aviro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aviro.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aviro-ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aviro.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aviro.ai/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://www.aviro.ai/writeups
- group: start
  title: ''
  type: Login
  url: https://app.aviro.ai/login
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/aviro-ai
- group: operate
  title: ''
  type: Contact
  url: https://cal.com/aviro/demo
created: '2026-12-09'
description: Aviro is a Y Combinator-backed AI company that designs challenging worlds for AI models to explore and solve problems, delivered as post-training datasets and reinforcement learning environments for training frontier models. Its work spans coding, computer use, knowledge work and research, and it publishes public benchmarks such as C4 for grounded reasoning across enterprise documents and workflows. Aviro ships a thin Python SDK (aviro on PyPI) that traces agent spans and prompt templates to its platform API at api.aviro.ai; there is no public API documentation, and access is arranged through a demo with the founders.
image: https://3kmmvtzg84.ufs.sh/f/mO5oJdc0FCa2dUozSV19N8zEoaB1sUyunW2p3eTcbIj4MOPY
layout: provider
modified: '2026-12-09'
name: Aviro
nav: Providers
network: true
overview: 'Aviro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Reinforcement Learning, Training Data, and Benchmarks.


  Aviro''s developer surface includes authentication, engineering blog, and 13 more developer resources.'
plans:
- name: Aviro Plans Pricing
  plan_count: 0
  slug: aviro-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Aviro Rate Limits
  slug: aviro-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aviro Authentication
  slug: aviro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aviro Domain Security
  slug: aviro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aviro Trust Center
  slug: aviro-trust-center
  summary_line: trust center published
slug: aviro
tags:
- Company
- Artificial Intelligence
- Reinforcement Learning
- Training Data
- Benchmarks
- Agents
- Machine Learning
website: https://www.aviro.ai/
---
