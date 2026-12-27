---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/freshtohome/security/freshtohome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshtohome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.freshtohome.com/
- group: company
  title: ''
  type: Blog
  url: https://www.freshtohome.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.freshtohome.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.freshtohome.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freshtohome.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freshtohome.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/freshtohome/llms/freshtohome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freshtohome-llms.txt
- group: commercial
  href: https://artifacts.apis.io/freshtohome/plans/freshtohome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freshtohome-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freshtohome/rate-limits/freshtohome-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freshtohome-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freshtohome/terms/freshtohome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freshtohome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freshtohome/privacy/freshtohome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freshtohome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freshtohome/eligibility/freshtohome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freshtohome-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/freshtohome/ai-preferences/freshtohome-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/freshtohome-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/freshtohome/data-license/freshtohome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freshtohome-data-license.yml
coverage:
  checked: '2026-08-16'
  detail: 'FreshToHome is a direct-to-consumer food e-commerce business, not a software vendor, and it markets no API: there is no developer host (developers., docs., apis. all NXDOMAIN), no developer link anywhere in the site navigation or footer, no GitHub organization, and no client library on npm, PyPI, RubyGems, crates.io or Packagist. The one API host that does resolve, api.freshtohome.com, is the private backend for its own consumer web and mobile apps — it answers every path, including every /.well-known/ path and every OpenAPI/Swagger/GraphQL location, with HTTP 400 {"success":"error","message":"No token provided."}, and no public reference for it is published anywhere. The single machine-readable document the company does serve is a genuine hand-authored llms.txt at the web root, captured verbatim in llms/, and it describes seven product categories and the support and legal pages — it names no API.'
  evidence:
  - status: 200
    url: https://www.freshtohome.com/llms.txt
  - status: 400
    url: https://api.freshtohome.com/openapi.json
  - status: 404
    url: https://www.freshtohome.com/openapi.json
  - status: 404
    url: https://www.freshtohome.com/graphql
  - status: 404
    url: https://www.freshtohome.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/freshtohome
  reason: no-developer-program
  state: none
created: '2026-08-16'
description: FreshToHome (Freshtohome Foods Private Limited) is a Bangalore-headquartered direct-to-consumer e-commerce company selling fresh, antibiotic-residue-free fish, seafood, poultry, mutton, ready-to-cook and heat-and-eat food. Founded in 2015 by Shan Kadavil, Mathew Joseph and Jayesh Jose, it runs its own farm-and-boat-to-doorstep cold chain, sourcing from thousands of fishermen and farmers and delivering across cities in India and the United Arab Emirates. The company sells through its website and its consumer iOS and Android apps. It publishes an llms.txt at its web root but operates no public developer program, API reference, or machine-readable API contract.
image: https://static.freshtohome.com/images/logo/2021/logo-medium.png
layout: provider
modified: '2026-08-16'
name: FreshToHome
nav: Providers
network: true
overview: 'FreshToHome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Food and Beverage, Grocery, and Retail.


  FreshToHome''s developer surface includes engineering blog, support, FAQ, and 12 more developer resources.'
plans:
- name: FreshToHome Plans Pricing
  plan_count: 0
  slug: freshtohome-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: FreshToHome Rate Limits
  slug: freshtohome-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 16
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
    - mena
    - middle-east
  previous_composite: 12.5
  provenance: null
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
screenshot: https://apis.io/screenshots/freshtohome/freshtohome-2026-09-02T145540.png
security:
- kind: domain-security
  name: FreshToHome Domain Security
  slug: freshtohome-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freshtohome
tags:
- Company
- E-Commerce
- Food and Beverage
- Grocery
- Retail
- Direct to Consumer
- Supply Chain
- Delivery
- India
- United Arab Emirates
website: https://www.freshtohome.com/
---
