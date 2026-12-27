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
- group: company
  title: ''
  type: Website
  url: https://thisisl.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://termsandconditions.pg.com/en-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacypolicy.pg.com/CHD-en
- group: operate
  title: ''
  type: Support
  url: https://www.thisisl.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/this-is-l/well-known/this-is-l-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/this-is-l-security.txt
- group: agent
  href: https://artifacts.apis.io/this-is-l/well-known/this-is-l-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/this-is-l-well-known.yml
- group: auth
  href: https://artifacts.apis.io/this-is-l/security/this-is-l-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/this-is-l-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/this-is-l/security/this-is-l-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/this-is-l-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.pg.com
- group: other
  href: https://artifacts.apis.io/this-is-l/privacy/this-is-l-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/this-is-l-privacy-policy.yml
created: '2026-07-17'
description: This Is L. (L. Inc.) is a personal-care company making certified-organic cotton menstrual products — tampons, pads, and liners — sold through major U.S. retailers including Target, Walmart, Walgreens, CVS, and Kroger as well as direct-to-consumer at thisisl.com. Founded as a social enterprise and public-benefit corporation with a one-for-one give-back model, L. was surfaced in the API Evangelist network as a portfolio company of 500 Global and is now a Procter & Gamble brand (its legal, privacy, and vulnerability-disclosure surfaces resolve to pg.com). This is a consumer packaged-goods e-commerce business with no public developer API, SDK, or technology platform; enrichment captured its identity, web link-properties, and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/this-is-l.png
layout: provider
modified: '2026-07-21'
name: This Is L.
nav: Providers
network: true
overview: 'This Is L. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, E-Commerce, Personal Care, and Menstrual Care.


  This Is L.''s developer surface includes support and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/this-is-l/this-is-l-2026-09-02T163544.png
security:
- kind: domain-security
  name: This Is L. Domain Security
  slug: this-is-l-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: This Is L. Vulnerability Disclosure
  slug: this-is-l-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: this-is-l
tags:
- Company
- Consumer Packaged Goods
- E-Commerce
- Personal Care
- Menstrual Care
- Organic
- Retail
- Direct to Consumer
website: https://thisisl.com
---
