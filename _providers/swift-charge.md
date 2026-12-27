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
- group: auth
  href: https://artifacts.apis.io/swift-charge/security/swift-charge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swift-charge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swiftcharge.io
- group: company
  title: ''
  type: Blog
  url: https://swiftcharge.io/news
- group: operate
  title: ''
  type: Support
  url: https://swiftcharge.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swiftcharge.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swiftcharge.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/swift-charge/terms/swift-charge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swift-charge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swift-charge/privacy/swift-charge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swift-charge-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/swift-charge/data-license/swift-charge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swift-charge-data-license.yml
created: '2026-07-17'
description: Swift Charge is an electric vehicle charging company that provides turn-key, fully managed EV charging infrastructure to property owners across the hospitality, education, and multi-family residential sectors, pairing installed charging hardware with a payment application that lets EV drivers locate and pay for charging sessions. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. As of this enrichment pass Swift Charge publishes a public marketing and charger-map website but exposes no public developer API, documentation, SDKs, or developer portal, so this profile is limited to company identity plus a domain-security probe of its website host.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swift-charge.png
layout: provider
modified: '2026-07-21'
name: Swift Charge
nav: Providers
network: true
overview: 'Swift Charge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, EV Charging, Payments, and Energy.


  Swift Charge''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swift-charge/swift-charge-2026-09-02T161350.png
security:
- kind: domain-security
  name: Swift Charge Domain Security
  slug: swift-charge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swift-charge
tags:
- Company
- Electric Vehicles
- EV Charging
- Payments
- Energy
- Sustainability
- PropTech
website: https://swiftcharge.io
---
