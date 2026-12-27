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
api_count: 1
apis:
- description: API surface not publicly documented; no machine‑readable spec discovered.
  name: Insite AI API
  slug: insite-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/insiteai/hosts/insiteai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insiteai-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.insite.ai/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/insiteai/security/insiteai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insiteai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.insite.ai
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: failed
    url: https://api.insite.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Insite AI provides award‑winning artificial‑intelligence software for consumer and retail brands. Their platform offers modular, fast‑to‑deploy solutions for pricing optimization, trade‑promotion, assortment planning, forecasting, marketing ROI, data harmonization and talent‑as‑a‑service. Trusted by global brands, Insite AI helps accelerate decision‑making, growth and ROI across the retail value chain.
layout: provider
modified: '2026-12-04'
name: Insiteai
nav: Providers
network: true
overview: Insiteai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Retail, Optimization, and Analytics.
random_paper: 14
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 7.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insiteai/insiteai-2026-12-08T220744.png
security:
- kind: domain-security
  name: Insiteai Domain Security
  slug: insiteai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insiteai
tags:
- Company
- Artificial Intelligence
- Retail
- Optimization
- Analytics
website: https://www.insite.ai
---
