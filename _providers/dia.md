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
  href: https://artifacts.apis.io/dia/security/dia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dia.com
- group: company
  title: ''
  type: Blog
  url: https://www.dia.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.dia.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dia.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dia.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/dia/terms/dia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dia/privacy/dia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dia/eligibility/dia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dia/data-license/dia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dia-data-license.yml
created: '2026-07-17'
description: Dia & Co is a plus-size fashion and personal styling subscription service for women, operated by FullBeauty Brands. Customers complete an online style quiz, and stylists curate a monthly box of up to seven clothing items in sizes 10 to 32 from hundreds of brands to try on at home, with free shipping and free returns both ways. Dia & Co also runs an online shop and has been featured in Vogue, Forbes, and Glamour, and was an early portfolio company of Union Square Ventures. It operates as a consumer e-commerce brand and publishes no public developer API; this profile tracks its web and security surface within the API Evangelist network.
image: http://d2mufk0wtzg9ln.cloudfront.net/shared/fbshare.jpg
layout: provider
modified: '2026-07-18'
name: Dia
nav: Providers
network: true
overview: 'Dia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Retail, E-Commerce, and Personal Styling.


  Dia''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 9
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
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dia Domain Security
  slug: dia-domain-security
  summary_line: TLSv1.2 · DMARC
slug: dia
tags:
- Company
- Fashion
- Retail
- E-Commerce
- Personal Styling
- Subscription
- Apparel
website: https://www.dia.com
---
