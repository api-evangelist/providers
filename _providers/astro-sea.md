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
api_count: 1
apis:
- description: Astro Sea does not currently expose a public developer API or OpenAPI definition.
  name: Astro Sea API
  slug: astro-sea-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/astro-sea/hosts/astro-sea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astro-sea-hosts.yml
- group: other
  href: https://artifacts.apis.io/astro-sea/vendors/astro-sea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astro-sea-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.astronauts.id/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.astronauts.id/blog/feed/
- group: auth
  href: https://artifacts.apis.io/astro-sea/security/astro-sea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astro-sea-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/astro-sea/well-known/astro-sea-security.txt
  title: ''
  type: Security
  url: well-known/astro-sea-security.txt
- group: auth
  href: https://artifacts.apis.io/astro-sea/security/astro-sea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astro-sea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astronauts.id/
- group: company
  title: ''
  type: About
  url: https://www.astronauts.id/sites/tentang-astro
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astronauts.id/sites/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astronauts.id/sites/syarat-ketentuan
- group: operate
  title: ''
  type: Support
  url: https://www.astronauts.id/sites/faq
- group: company
  title: ''
  type: Blog
  url: https://www.astronauts.id/blog
- group: auth
  href: https://artifacts.apis.io/astro-sea/well-known/astro-sea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/astro-sea-security.txt
- group: agent
  href: https://artifacts.apis.io/astro-sea/well-known/astro-sea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astro-sea-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/astro-sea/terms/astro-sea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astro-sea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astro-sea/privacy/astro-sea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astro-sea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astro-sea/eligibility/astro-sea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astro-sea-eligibility.yml
coverage:
  checked: '2026-12-13'
  detail: Cloudflare blocks access to https://api.astronauts.id/openapi.json, indicating the API is behind authentication.
  evidence:
  - status: 503
    url: https://api.astronauts.id/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Astro (PT Astro Technologies Indonesia), operating at astronauts.id, is an Indonesian quick-commerce platform that delivers groceries and everyday essentials in as little as 15 minutes. Its consumer mobile apps (iOS and Android) offer more than 3,000 curated products spanning fresh produce, frozen goods, groceries, beauty, household items, and electronics, with 24/7 service across the Greater Jakarta (JADETABEK) region. Astro is backed by Lightspeed Venture Partners and was surfaced through that portfolio into the API Evangelist network. Astro is a business-to-consumer application company; it publishes a consumer app, a corporate site, and an RFC 9116 security contact, but does not currently expose a public developer API, OpenAPI definition, SDKs, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/astro-sea.png
layout: provider
modified: '2026-10-06'
name: Astro Sea
nav: Providers
network: true
overview: 'Astro Sea is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quick Commerce, E-Commerce, Grocery Delivery, and Retail.


  Astro Sea''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astro-sea/astro-sea-2026-07-25T201513.png
security:
- kind: domain-security
  name: Astro Sea Domain Security
  slug: astro-sea-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Astro Sea Vulnerability Disclosure
  slug: astro-sea-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: astro-sea
tags:
- Company
- Quick Commerce
- E-Commerce
- Grocery Delivery
- Retail
- Consumer
- Indonesia
- Mobile App
website: https://www.astronauts.id/
---
