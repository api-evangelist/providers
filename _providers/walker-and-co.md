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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/walker-and-co/security/walker-and-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walker-and-co-domain-security.yml
- group: other
  title: Procter & Gamble
  type: ParentCompany
  url: https://apis.io/providers/procter-and-gamble/
- group: company
  title: ''
  type: Website
  url: https://getbevel.com/
- group: operate
  title: Bevel Help Center
  type: Support
  url: https://help.getbevel.com/hc/en-us
- group: commercial
  title: P&G Privacy Policy
  type: PrivacyPolicy
  url: https://privacypolicy.pg.com/en-US/
- group: commercial
  title: P&G Terms and Conditions
  type: TermsOfService
  url: https://termsandconditions.pg.com/en-us/
- group: agent
  href: https://artifacts.apis.io/walker-and-co/well-known/walker-and-co-well-known.yml
  title: Well-Known Documents
  type: WellKnown
  url: well-known/walker-and-co-well-known.yml
- group: auth
  href: https://artifacts.apis.io/walker-and-co/well-known/walker-and-co-security.txt
  title: security.txt
  type: SecurityTxt
  url: well-known/walker-and-co-security.txt
- group: auth
  href: https://artifacts.apis.io/walker-and-co/security/walker-and-co-vulnerability-disclosure.yml
  title: Vulnerability Disclosure
  type: VulnerabilityDisclosure
  url: security/walker-and-co-vulnerability-disclosure.yml
- group: auth
  title: P&G Vulnerability Disclosure Program
  type: Security
  url: https://vdp.pg.com
- group: auth
  href: https://artifacts.apis.io/walker-and-co/security/walker-and-co-domain-security.yml
  title: Domain Security Posture
  type: DomainSecurity
  url: security/walker-and-co-domain-security.yml
created: '2026-07-17'
description: Walker & Company Brands is a health and beauty products company founded in 2013 by Tristan Walker, best known for Bevel, an end-to-end shaving and grooming system designed for people of color, and for the Form hair-care line. Backed by Andreessen Horowitz (a16z) and others, the company was acquired by Procter & Gamble in 2018 and now operates as a consumer brand whose direct-to-consumer storefront runs on Shopify at getbevel.com. It is a consumer packaged goods company with no first-party developer API program; it was added to the API Evangelist network as an a16z portfolio lead. This profile captures its real public web surface (storefront, security.txt, well-known documents, P&G legal and vulnerability-disclosure programs) rather than an API product.
image: https://getbevel.com/cdn/shop/files/bevel-logo.png
layout: provider
modified: '2026-07-21'
name: Walker & Co.
nav: Providers
network: true
overview: 'Walker & Co. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Health and Beauty, Personal Care, and Grooming.


  Walker & Co.''s developer surface includes support and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 12.1
      score: 22.1
      weight: 0.15
    base: 11.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/walker-and-co/walker-and-co-2026-09-02T170405.png
security:
- kind: domain-security
  name: Walker & Co. Domain Security
  slug: walker-and-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Walker & Co. Vulnerability Disclosure
  slug: walker-and-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: walker-and-co
tags:
- Company
- Consumer Packaged Goods
- Health and Beauty
- Personal Care
- Grooming
- E-Commerce
- Direct to Consumer
- Shopify
website: https://getbevel.com/
---
