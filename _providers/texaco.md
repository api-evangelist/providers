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
  href: https://artifacts.apis.io/texaco/hosts/texaco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/texaco-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.texaco.com/en_us/home/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.texaco.com/en_us/home/privacy-statement.html
- group: auth
  href: https://artifacts.apis.io/texaco/security/texaco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texaco-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/texaco
- group: company
  title: ''
  type: Website
  url: https://www.texaco.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.chevron.com/
- group: other
  title: ''
  type: Lubricants
  url: https://www.texacolubricants.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.texaco.com/
  reason: no-developer-program
  state: none
created: '2026-05-05'
description: Texaco, a historic American petroleum brand owned by Chevron, markets fuels, lubricants, and petrochemical products. It operates a nationwide network of service stations across the United States and internationally, offering fuel, rewards programs, and a mobile app. The brand emphasizes Techron technology for improved mileage and provides credit card options, station finder tools, and promotional offers to consumers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/texaco.png
layout: provider
modified: '2026-05-16'
name: Texaco
nav: Providers
network: true
overview: Texaco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oil and Gas, Retail, Fuel, and Convenience Stores.
random_paper: 4
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/texaco/texaco-2026-06-20T195202.png
security:
- kind: domain-security
  name: Texaco Domain Security
  slug: texaco-domain-security
  summary_line: TLSv1.2 · HSTS
slug: texaco
tags:
- Energy
- Oil and Gas
- Retail
- Fuel
- Convenience Stores
- Branding
website: https://www.texaco.com/
---
