---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/fateandstars-com/plans/fateandstars-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fateandstars-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/fateandstars-com/hosts/fateandstars-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fateandstars-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fateandstars-com/vendors/fateandstars-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fateandstars-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fateandstars.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fateandstars.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/fateandstars-com/security/fateandstars-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fateandstars-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fateandstars.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://fateandstars.com/pricing
coverage:
  checked: '2026-11-08'
  detail: No machine‑readable API contract (OpenAPI/GraphQL/AsyncAPI) was found despite probing known hosts.
  evidence:
  - status: 405
    url: https://fateandstars.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fate & Stars provides an online tarot reading platform, offering users the ability to draw tarot cards, receive interpretations, and reflect on personal questions. The service includes a library of card meanings, a quiet space for contemplation, and the option to revisit readings after three days. It aims to blend mystical guidance with a user-friendly web experience, supporting multiple languages and accessible design.
image: https://fateandstars.com/social-card.png
layout: provider
modified: '2026-11-08'
name: Fate & Stars
nav: Providers
network: true
overview: 'Fate & Stars is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tarot, Astrology, Spirituality, and Online Service.


  Fate & Stars'' developer surface includes pricing and 7 more developer resources.'
plans:
- name: Fate & Stars Plans Pricing
  plan_count: 1
  slug: fateandstars-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance:
    mcp: derived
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
  name: Fate & Stars Domain Security
  slug: fateandstars-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fateandstars-com
tags:
- Company
- Tarot
- Astrology
- Spirituality
- Online Service
- Wellness
website: https://fateandstars.com/
---
