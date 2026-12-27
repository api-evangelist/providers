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
    agent_skills: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/refactor/hosts/refactor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/refactor-hosts.yml
- group: other
  href: https://artifacts.apis.io/refactor/vendors/refactor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/refactor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/refactor/security/refactor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refactor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://refactor.co
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/refactor-company
coverage:
  checked: '2026-12-23'
  detail: Refactor's only owned host, refactor.co (and www.), answers every request with Vercel's 402 'Payment required / DEPLOYMENT_DISABLED', and its YC profile describes custom AI-agent engagements for enterprises with no public API, docs or SDK.
  evidence:
  - status: 402
    url: https://refactor.co
  - status: 402
    url: https://www.refactor.co
  - status: 402
    url: https://refactor.co/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Refactor is a San Francisco company (Y Combinator Summer 2024) that works with large organizations in healthcare, retail and logistics to deploy secure, reliable AI agents, building autonomous systems that call, click and navigate legacy software systems. It publishes no public API, developer documentation, SDK or machine-readable contract; its website refactor.co currently returns a hosting-platform 'deployment disabled' response.
layout: provider
modified: '2026-12-23'
name: Refactor
nav: Providers
network: true
overview: Refactor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Healthcare.
random_paper: 14
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Refactor Domain Security
  slug: refactor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: refactor
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Healthcare
- Retail
- Logistics
website: https://refactor.co
---
