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
  href: https://artifacts.apis.io/evloop-io/hosts/evloop-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evloop-io-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://loopglobal.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loopglobal.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loopglobal.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://loopglobal.com/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://loopglobal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://loopglobal.com/
- group: auth
  href: https://artifacts.apis.io/evloop-io/security/evloop-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evloop-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evloop.io/
- group: commercial
  href: https://artifacts.apis.io/evloop-io/terms/evloop-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evloop-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evloop-io/privacy/evloop-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evloop-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evloop-io/eligibility/evloop-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evloop-io-eligibility.yml
created: '2026-10-25'
description: Loop (operating as Loop Global) provides an electric vehicle charging network offering scalable, ultra‑fast EV charging solutions for homes, businesses, and municipalities. Their platform includes Infinity‑Flash, EV‑Flex, and EV‑Flex+ hardware, software driver support, and a mobile app for users to locate, start, and pay for charging sessions. Loop aims to transform parking lots into profit centers while supporting a sustainable future through reliable, high‑speed charging infrastructure.
layout: provider
modified: '2026-10-25'
name: Loop
nav: Providers
network: true
overview: 'Loop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Infrastructure, Sustainable, and Software.


  Loop''s developer surface includes support, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evloop-io/evloop-io-2026-11-03T131714.png
security:
- kind: domain-security
  name: Loop Domain Security
  slug: evloop-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: evloop-io
tags:
- Company
- EV Charging
- Infrastructure
- Sustainable
- Software
website: https://loopglobal.com/
---
