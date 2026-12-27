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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/eyewa/security/eyewa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eyewa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eyewa.com
- group: company
  title: ''
  type: Blog
  url: https://eyewa.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://eyewa.com/ae-en/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eyewa.com/ae-en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eyewa.com/ae-en/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/eyewa/terms/eyewa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eyewa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eyewa/privacy/eyewa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eyewa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eyewa/eligibility/eyewa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eyewa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eyewa/ai-preferences/eyewa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eyewa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eyewa/data-license/eyewa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eyewa-data-license.yml
created: '2026-07-17'
description: Eyewa is an online-first eyewear retailer serving the Middle East, selling prescription eyeglasses, sunglasses, clear and colored contact lenses, eyewear accessories, and eye-health vitamins through its e-commerce storefront and a network of 260+ physical stores with click-and-collect. Headquartered in Dubai, UAE, Eyewa operates across the GCC and offers regional payment options such as Tabby, Tamara, and Apple Pay. It was added to the API Evangelist network as a portfolio company of 500 Global. Eyewa publishes a consumer storefront, an educational vision-and-eyewear blog, and standard commercial policy pages, but does not currently expose a public developer API, SDKs, or documented API surface.
image: https://eyewa.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.eyewa.com over HTTP.
  name: Eyewa MCP Server
  slug: eyewa
modified: '2026-07-19'
name: Eyewa
nav: Providers
network: true
overview: 'Eyewa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Eyewear, E-Commerce, Retail, and Optical.


  Eyewa''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eyewa/eyewa-2026-07-25T214037.png
security:
- kind: domain-security
  name: Eyewa Domain Security
  slug: eyewa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eyewa
tags:
- Company
- Eyewear
- E-Commerce
- Retail
- Optical
- Contact Lenses
- Sunglasses
- Middle East
website: https://eyewa.com
---
