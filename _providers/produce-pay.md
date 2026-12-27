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
  href: https://artifacts.apis.io/produce-pay/security/produce-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/produce-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://producepay.com
- group: company
  title: ''
  type: Blog
  url: https://producepay.com/blog/
- group: start
  title: ''
  type: Login
  url: https://marketplace.producepay.com/
- group: operate
  title: ''
  type: Support
  url: https://producepay.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://producepay.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://producepay.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/producepay
- group: commercial
  href: https://artifacts.apis.io/produce-pay/terms/produce-pay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/produce-pay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/produce-pay/privacy/produce-pay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/produce-pay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/produce-pay/eligibility/produce-pay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/produce-pay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/produce-pay/data-license/produce-pay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/produce-pay-data-license.yml
created: '2026-07-17'
description: ProducePay is an agtech fintech platform for the global fresh-produce supply chain, giving growers, distributors, and buyers a combination of trade financing and operational tooling. Its offerings include Pre-Season Financing (working capital ahead of the growing season), Quick-Pay (converting produce shipments into immediate cash during peak season), Visibility (real-time shipment tracking, quality control, and data-driven insights), Sourcing (connecting buyers and sellers for long-term partnerships), and Predictable Commerce programs that bundle capital, visibility, and partnerships for year-round supply stability. The company operates a marketplace for its members but publishes no public developer API, developer portal, or API documentation as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/produce-pay.png
layout: provider
modified: '2026-07-20'
name: Produce Pay
nav: Providers
network: true
overview: 'Produce Pay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Fintech, Financing, and Supply Chain.


  Produce Pay''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/produce-pay/produce-pay-2026-09-02T152120.png
security:
- kind: domain-security
  name: Produce Pay Domain Security
  slug: produce-pay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: produce-pay
tags:
- Company
- Agriculture
- Fintech
- Financing
- Supply Chain
- Marketplace
- Trade Finance
- AgTech
website: https://producepay.com
---
