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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/heathy-org/llms/heathy-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heathy-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/heathy-org/well-known/heathy-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heathy-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/heathy-org/hosts/heathy-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heathy-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/heathy-org/vendors/heathy-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heathy-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/heathy-org/security/heathy-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heathy-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heathy.org/
- group: docs
  title: ''
  type: Documentation
  url: https://heathy.org/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heathy.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heathy.org/privacy/
created: '2026-11-11'
description: Heathy provides a clear, no‑clutter knowledge base for the nutrition of raw, unprocessed plant foods. It aggregates official national food‑composition data to let users browse nutrient, vitamin, mineral and amino‑acid content of raw fruits and vegetables, helping them discover which foods are richest in the nutrients they care about. The site offers searchable food lists, recipes, seasonal guides, health goal recommendations, and detailed nutrient breakdowns, all presented in an accessible, ad‑free format.
image: https://heathy.org/og.jpg?v=2b595f659b
layout: provider
modified: '2026-11-11'
name: Heathy
nav: Providers
network: true
overview: 'Heathy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition, Food Data, Health, and Open Data.


  Heathy''s developer surface includes documentation and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heathy-org/heathy-org-2026-12-08T214120.png
security:
- kind: domain-security
  name: Heathy Domain Security
  slug: heathy-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: heathy-org
tags:
- Nutrition
- Food Data
- Health
- Open Data
website: https://heathy.org/
---
