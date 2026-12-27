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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://trubrain.com
- group: operate
  title: ''
  type: Support
  url: https://trubrain.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trubrain.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trubrain.com/pages/privacy
- group: agent
  href: https://artifacts.apis.io/trubrain/well-known/trubrain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trubrain-well-known.yml
- group: auth
  href: https://artifacts.apis.io/trubrain/security/trubrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trubrain-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trubrain/terms/trubrain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trubrain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trubrain/privacy/trubrain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trubrain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trubrain/eligibility/trubrain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trubrain-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/trubrain/data-license/trubrain-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trubrain-data-license.yml
created: '2026-07-17'
description: 'truBrain is a Santa Monica, California nootropics and functional-beverage brand that makes "natural superfuels for performance" — drinkable nootropic shots (2,000mg of natural nootropics per 1oz bottle for focus and motivation), drinkable ketones (Ketone XL, 11g of pure ketones per shot for athletic energy and recovery), plus gummies, functional-mushroom blends, capsules, NAD+, hydration, and sleep supplements, packaged in recycled paper bottles. Founded by a team of neuroscientists and backed by 500 Global, the company sells direct-to-consumer through a Shopify storefront and has run a Regulation A+ public equity offering. This profile was surfaced from the 500 Global portfolio and added to the API Evangelist network. truBrain is a consumer packaged-goods company: it publishes no first-party developer API, documentation, or SDKs. The only machine-readable surface at its domain is Shopify''s Customer Accounts OpenID Connect / OAuth 2.0 discovery metadata.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trubrain.png
layout: provider
modified: '2026-07-21'
name: truBrain
nav: Providers
network: true
overview: 'truBrain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nootropics, Supplements, Cognitive Performance, and Ketones.


  truBrain''s developer surface includes support and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trubrain/trubrain-2026-09-02T164328.png
security:
- kind: domain-security
  name: truBrain Domain Security
  slug: trubrain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trubrain
tags:
- Company
- Nootropics
- Supplements
- Cognitive Performance
- Ketones
- Functional Beverages
- Consumer Packaged Goods
- E-Commerce
- Health
website: https://trubrain.com
---
