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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint for High Beauty storefront data
  name: GraphQL API
  slug: graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/high-beauty/llms/high-beauty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/high-beauty-llms.txt
- group: agent
  href: https://artifacts.apis.io/high-beauty/well-known/high-beauty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/high-beauty-well-known.yml
- group: other
  href: https://artifacts.apis.io/high-beauty/hosts/high-beauty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/high-beauty-hosts.yml
- group: other
  href: https://artifacts.apis.io/high-beauty/vendors/high-beauty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/high-beauty-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://highbeauty.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://highbeauty.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://highbeauty.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://highbeauty.com/account/login
- group: auth
  href: https://artifacts.apis.io/high-beauty/security/high-beauty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/high-beauty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://highbeauty.com/
created: '2026-12-03'
description: High Beauty is a clean beauty skincare brand that formulates its entire collection with nutrient‑dense hempseed oil as the hero ingredient. The line is vegan, cruelty‑free, and uses certified organic components, powered by solar energy. Products are free of parabens, sulfates, gluten, pesticides, and other harmful chemicals, offering a legal, sustainable alternative for consumers seeking high‑quality, environmentally conscious skincare solutions.
image: https://cdn.shopify.com/s/files/1/0417/4554/7424/files/High_Logo_Tagline_27be2790-6b0b-4a66-b92c-1f7390aa73e1.jpg?v=1627602768
layout: provider
modified: '2026-12-03'
name: High Beauty
nav: Providers
network: true
overview: High Beauty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Beauty, Skincare, Hemp, Vegan, and Clean Beauty.
random_paper: 31
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/high-beauty/high-beauty-2026-12-08T214611.png
security:
- kind: domain-security
  name: High Beauty Domain Security
  slug: high-beauty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: high-beauty
tags:
- Beauty
- Skincare
- Hemp
- Vegan
- Clean Beauty
website: https://highbeauty.com/
---
