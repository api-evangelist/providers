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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sprypoint/security/sprypoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprypoint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprypoint.com
- group: company
  title: ''
  type: Blog
  url: https://www.sprypoint.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprypoint.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sprypoint.com
- group: auth
  title: ''
  type: Compliance
  url: https://sprypoint.com/trust-and-compliance/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/sprypoint
- group: other
  href: https://artifacts.apis.io/sprypoint/privacy/sprypoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sprypoint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sprypoint/compliance/sprypoint-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sprypoint-compliance.yml
created: '2026-07-17'
description: 'SpryPoint is a cloud-based customer service and operations software provider for utilities, founded in 2012 and headquartered in Charlottetown, Prince Edward Island, Canada. Its platform modernizes the meter-to-cash lifecycle for water & sewer, electric, and gas utilities across North America through an integrated suite of modules: SpryCIS (customer information system), SpryEngage (omnichannel customer portal), SpryWallet (payment processing), SpryMobile MFS (field service orders), SpryMobile WOAM (work order and asset management), SpryBackflow (backflow compliance), and SpryIDM (interval data management). The company serves 100+ utility clients, employs 285+ people, is SOC 2 audited, and is backed by Norwest Venture Partners and Insight Partners. SpryPoint publishes no public developer portal or API documentation; integrations are delivered through partnership engagements rather than a self-service API.'
image: https://www.sprypoint.com/wp-content/uploads/2025/04/logo.svg
layout: provider
modified: '2026-07-21'
name: SpryPoint
nav: Providers
network: true
overview: 'SpryPoint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Utilities, Customer Information System, and Billing.


  SpryPoint''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sprypoint/sprypoint-2026-09-02T160627.png
security:
- kind: domain-security
  name: SpryPoint Domain Security
  slug: sprypoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SpryPoint Trust Center
  slug: sprypoint-trust-center
  summary_line: SOC 2
slug: sprypoint
tags:
- Company
- Government
- Utilities
- Customer Information System
- Billing
- Payments
- Field Service Management
- Software-as-a-Service
website: https://sprypoint.com
---
