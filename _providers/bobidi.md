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
- group: agent
  href: https://artifacts.apis.io/bobidi/llms/bobidi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bobidi-llms.txt
- group: other
  href: https://artifacts.apis.io/bobidi/hosts/bobidi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bobidi-hosts.yml
- group: other
  href: https://artifacts.apis.io/bobidi/vendors/bobidi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bobidi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upswell.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upswell.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/bobidi/security/bobidi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bobidi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bobidi.com
created: '2026-12-11'
description: Bobidi, Inc. is a Silicon Valley‑based AI company that powers Upswell, a restaurant growth partner helping restaurants engineer grand openings, re‑openings, and repeat‑customer growth through creator campaigns, tracked data, paid amplification, and personalized CRM. Backed by investors including Y Combinator, Meta, Lotte Ventures, and others, Bobidi builds AI‑driven tools for the food‑and‑beverage industry, offering products such as Upswell Preshift and Upswell Collab to connect restaurants with local influencers and streamline operations.
layout: provider
modified: '2026-12-11'
name: Bobidi
nav: Providers
network: true
overview: Bobidi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant Growth, Influencer Marketing, and F&B.
random_paper: 17
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bobidi Domain Security
  slug: bobidi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bobidi
tags:
- Restaurant Growth
- Influencer Marketing
- F&B
website: https://www.bobidi.com
---
