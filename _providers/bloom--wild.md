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
  href: https://artifacts.apis.io/bloom--wild/security/bloom--wild-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloom--wild-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloom--wild/security/bloom--wild-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bloom--wild-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloom--wild/security/bloom--wild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloom--wild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bloomandwild.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/bloom--wild-stock
- group: operate
  title: ''
  type: Support
  url: https://www.bloomandwild.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.bloomandwild.com/the-blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BloomAndWild
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomandwild.com/terms-and-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomandwild.com/privacy-statement
- group: agent
  href: https://artifacts.apis.io/bloom--wild/llms/bloom--wild-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloom--wild-llms.txt
- group: auth
  href: https://artifacts.apis.io/bloom--wild/well-known/bloom--wild-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloom--wild-security.txt
- group: agent
  href: https://artifacts.apis.io/bloom--wild/well-known/bloom--wild-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloom--wild-well-known.yml
- group: design
  href: https://artifacts.apis.io/bloom--wild/conformance/bloom--wild-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloom--wild-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/bloom--wild/terms/bloom--wild-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloom--wild-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloom--wild/privacy/bloom--wild-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloom--wild-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloom--wild/eligibility/bloom--wild-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloom--wild-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloom--wild/ai-preferences/bloom--wild-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloom--wild-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloom--wild/data-license/bloom--wild-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloom--wild-data-license.yml
coverage:
  checked: '2026-08-07'
  detail: Bloom & Wild runs its own commerce platform but ships no developer product at all — no portal, no docs, no spec, and corporate/bulk gifting is quoted through a contact form and an account manager rather than an API; the live application backend at api.bloomandwild.com answers a JSON error envelope on every discovery path, including /openapi.json.
  evidence:
  - status: 404
    url: https://api.bloomandwild.com/openapi.json
  - status: 404
    url: https://api.bloomandwild.com/graphql
  - status: 404
    url: https://www.bloomandwild.com/.well-known/agent-card.json
  - status: 404
    url: https://www.bloomandwild.com/.well-known/api-catalog
  - status: 200
    url: https://www.bloomandwild.com/llms.txt
  - status: 200
    url: https://www.bloomandwild.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-07'
description: 'Bloom & Wild is a British direct-to-consumer online florist and gifting brand founded in 2013 by Aron Gelbard and Ben Stanway, best known for pioneering letterbox flowers — bouquets packed flat so they fit through a UK letterbox — alongside hand-tied bouquets, plants, gift sets, gift cards and recurring flower subscriptions. Bloom & Wild Group trades as Bloom & Wild in the United Kingdom, Ireland, Germany and Austria, and operates the sister brands bloomon (Netherlands, Belgium, Denmark) and Bergamotte (France) on separate storefronts. The group is a certified B Corp and runs its own commerce platform — a Ruby on Rails backend fronted by Kong, an Angular multi-brand web app and native iOS and Android clients, on AWS and GCP. Bloom & Wild publishes NO public developer portal, no API documentation, no OpenAPI or other machine-readable API description, and no partner or corporate-gifting API: business and bulk gifting is transacted through a contact form, an account manager and
  invoicing, not through a programmatic surface. The application backends at api.bloomandwild.com and capi.bloomandwild.com are live but private to the brand''s own clients and undocumented. What the group does publish for machines is narrow but real: an llms.txt on the UK and German storefronts that routes assistants to the correct market by delivery destination and even ships an optional agent widget specification, and an RFC 9116 security.txt served across every group storefront.'
image: https://www.bloomandwild.com/assets/branded-icons/favicons/favicon-192x192.png
layout: provider
modified: '2026-08-07'
name: Bloom & Wild
nav: Providers
network: true
overview: 'Bloom & Wild is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Flowers, and Gifting.


  Bloom & Wild''s developer surface includes support, engineering blog, and 17 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloom--wild/bloom--wild-2026-08-07T162636.png
security:
- kind: domain-security
  name: Bloom & Wild Domain Security
  slug: bloom--wild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloom & Wild Vulnerability Disclosure
  slug: bloom--wild-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: bloom--wild
tags:
- Company
- E-Commerce
- Retail
- Flowers
- Gifting
- Direct to Consumer
- Subscription
- Consumer Goods
- Logistics
- United Kingdom
- B Corp
website: https://www.bloomandwild.com/
---
