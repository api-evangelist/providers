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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/engineai/hosts/engineai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engineai-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.engineai.com/
- group: auth
  href: https://artifacts.apis.io/engineai/security/engineai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engineai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.engineai.com
- group: company
  title: ''
  type: Blog
  url: https://www.engineai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.engineai.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.engineai.com/privacy-policy
coverage:
  checked: '2026-12-01'
  detail: Main website returns a large HTML page rendered by JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://www.engineai.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Engine AI provides an intelligence engine for capital markets, turning fragmented data into actionable, explainable insights. Their platform combines domain‑specific knowledge graphs, advanced analytics, machine learning and large language models to deliver persona‑specific workflows for finance professionals. Clients can integrate via APIs to access real‑time market intelligence, research and trading insights, improving decision‑making speed and accuracy across the capital markets ecosystem.
image: https://framerusercontent.com/images/GsFJYG2YN1CVqbcYe4sM1apVMEA.jpg
layout: provider
modified: '2026-12-01'
name: Engine AI
nav: Providers
network: true
overview: 'Engine AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Artificial Intelligence, Data, and Capital Markets.


  Engine AI''s developer surface includes documentation, engineering blog, support, and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Engine AI Domain Security
  slug: engineai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: engineai
tags:
- Company
- Finance
- Artificial Intelligence
- Data
- Capital Markets
website: https://www.engineai.com
---
