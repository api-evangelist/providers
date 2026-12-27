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
- group: auth
  href: https://artifacts.apis.io/dynamics/security/dynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dynamics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dynamicsinc.com/main
- group: operate
  title: ''
  type: Support
  url: https://www.dynamicsinc.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dynamicsinc.com/Files/InternetDataPolicy.pdf
- group: other
  href: https://artifacts.apis.io/dynamics/privacy/dynamics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dynamics-privacy-policy.yml
created: '2026-07-17'
description: Dynamics Inc designs and manufactures battery-powered interactive payment cards that work with existing point-of-sale and card infrastructure. Its "Computer-in-a-Card" technology embeds a microprocessor, buttons, and a rewritable magnetic stripe into a standard-size card, enabling programmable multi-account cards, hidden card numbers, and on-card loyalty for banks, merchants, and consumers. The company is a fintech hardware manufacturer backed by Bain Capital Ventures. As of this profile it publishes no public developer API, SDK, or documentation surface; this repository tracks its identity and public security posture in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dynamics.png
layout: provider
modified: '2026-07-18'
name: Dynamics
nav: Providers
network: true
overview: 'Dynamics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cards, and Hardware.


  Dynamics'' developer surface includes support and 4 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 19.5
      score: 4.7
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.1
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dynamics/dynamics-2026-07-25T212601.png
security:
- kind: domain-security
  name: Dynamics Domain Security
  slug: dynamics-domain-security
  summary_line: DMARC
slug: dynamics
tags:
- Company
- Fintech
- Payments
- Cards
- Hardware
- Payment Cards
- Loyalty
website: https://www.dynamicsinc.com/main
---
