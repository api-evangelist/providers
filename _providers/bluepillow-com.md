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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bluepillow-com/llms/bluepillow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluepillow-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bluepillow-com/well-known/bluepillow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluepillow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluepillow-com/hosts/bluepillow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluepillow-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluepillow.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluepillow.com/privacy
- group: auth
  href: https://artifacts.apis.io/bluepillow-com/security/bluepillow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluepillow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluepillow.com/
- group: commercial
  href: https://artifacts.apis.io/bluepillow-com/terms/bluepillow-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluepillow-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluepillow-com/privacy/bluepillow-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluepillow-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluepillow-com/eligibility/bluepillow-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluepillow-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bluepillow-com/ai-preferences/bluepillow-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bluepillow-com-ai-preferences.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://bluepillow.com/
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: Bluepillow is a holiday rental platform offering apartments, villas, and cottages worldwide. It provides a searchable marketplace for travelers to find and book accommodations at competitive prices, featuring extensive listings, user reviews, and multi‑language support across many countries.
layout: provider
modified: '2026-11-02'
name: Bluepillow
nav: Providers
network: true
overview: Bluepillow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Holiday Rentals, Travel, Marketplace, Accommodation, and International.
random_paper: 11
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bluepillow Domain Security
  slug: bluepillow-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bluepillow-com
tags:
- Holiday Rentals
- Travel
- Marketplace
- Accommodation
- International
website: https://bluepillow.com/
---
