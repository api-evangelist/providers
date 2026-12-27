---
access_model:
  confidence: medium
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Burlington''s consumer storefront: shopping, store locator, gift cards, loyalty and credit card servicing. No public API is published behind it. Every /.well-known/ path, /openapi.json and /llms.txt on'
  name: Burlington Stores
  provenance: unpublished
  slug: burlington-stores-website
- description: Burlington's ASC X12 version 4010 EDI trading-partner interface — the company's only documented machine-to-machine surface. Seventeen implementation guides are published as public PDFs with sample int
  name: Burlington Stores EDI
  slug: burlington-stores-edi
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/burlington-stores/finops/burlington-stores-finops.yml
  title: ''
  type: FinOps
  url: finops/burlington-stores-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.burlington.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/burlington-stores
- group: operate
  title: ''
  type: Support
  url: https://www.burlington.com/helpcenter/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.burlington.com/helpcenter
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.burlington.com/helpcenter/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.burlington.com/helpcenter/privacy-policy
- group: design
  href: https://artifacts.apis.io/burlington-stores/conformance/burlington-stores-conformance.yml
  title: ''
  type: Conformance
  url: conformance/burlington-stores-conformance.yml
- group: agent
  href: https://artifacts.apis.io/burlington-stores/llms/burlington-stores-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/burlington-stores-llms.txt
- group: auth
  href: https://artifacts.apis.io/burlington-stores/security/burlington-stores-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burlington-stores-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/burlington-stores/plans/burlington-stores-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/burlington-stores-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/burlington-stores/rate-limits/burlington-stores-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/burlington-stores-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/burlington-stores/terms/burlington-stores-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/burlington-stores-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/burlington-stores/privacy/burlington-stores-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/burlington-stores-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/burlington-stores/eligibility/burlington-stores-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/burlington-stores-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/burlington-stores/ai-preferences/burlington-stores-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/burlington-stores-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/burlington-stores/data-license/burlington-stores-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/burlington-stores-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: Burlington runs no developer program at all — every /.well-known/ path, /openapi.json and /llms.txt on www.burlington.com returns HTTP 200 carrying the site's Next.js shell titled '404 Not Found | Burlington' (a control path that cannot exist returns the same body), and vendors.burlington.com and edi.coat.com return honest 404s for all of them; the only documented machine-to-machine surface is ASC X12 4010 EDI, whose seventeen implementation guides ARE public at burlington.com/vendors/edi but which is batch interchange behind an invite-only Gateway login, not an API.
  evidence:
  - status: 200
    url: https://www.burlington.com/openapi.json
  - status: 200
    url: https://www.burlington.com/zzz-definitely-not-a-page-12345
  - status: 404
    url: https://vendors.burlington.com/.well-known/agent-card.json
  - status: 404
    url: https://edi.coat.com/openapi.json
  - status: 200
    url: https://www.burlington.com/vendors/edi
  - status: 200
    url: https://cdn.sanity.io/files/k5c6l842/production/7e549f9134cb3625b47e650ef36dfadca0ca8ce3.pdf
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: 'Burlington Stores, Inc. (NYSE: BURL) is a US national off-price department store retailer offering brand-name clothing, footwear, accessories, baby products and home decor at everyday low prices across more than 1,200 stores. Burlington operates no public developer program: no OpenAPI, GraphQL, gRPC, SOAP or event contract is served on any host it controls. Its one documented machine-to-machine surface is ASC X12 version 4010 EDI for merchandise vendors and freight carriers, and unusually for a retailer of this size the implementation guides are fully public — seventeen transaction-set PDFs plus a GS1-128 shipping label companion report, readable without a login at burlington.com/vendors/edi. The runtime behind them, the Gateway Vendor Management Suite, is invite-only.'
finops:
- has_sources: true
  method: generated
  name: Burlington Stores Finops
  primary_unit: ''
  service_category: Retail / Off-Price Department Store
  slug: burlington-stores-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/burlington-stores.png
layout: provider
modified: '2026-09-05'
name: Burlington Stores
nav: Providers
network: true
overview: 'Burlington Stores is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Company, E-Commerce, Apparel, and Home Decor.


  Burlington Stores'' developer surface includes support and 16 more developer resources.'
plans:
- name: Burlington Stores Plans Pricing
  plan_count: 0
  slug: burlington-stores-plans-pricing
press:
- date: ''
  title: Nvidia Lower; Snowflake and Burlington Gain | Stock Movers
  url: https://www.youtube.com/watch?v=6oeXQD0lHKc
- date: ''
  title: Burlington's 'reimagined' store layout aims to make ...
  url: https://www.retaildive.com/news/burlington-store-refresh-initiative/757878/
- date: ''
  title: 'Earnings call transcript: Burlington Stores beats Q4 2025 ...'
  url: https://www.investing.com/news/transcripts/-93CH-4544612
- date: ''
  title: Burlington Unveils Reimagined Store Experience with ...
  url: https://www.prnewswire.com/news-releases/burlington-unveils-reimagined-store-experience-with-special-celebrations-across-21-markets-302526701.html
- date: ''
  title: AI Data Scientist
  url: https://burlingtonstores.jobs/edgewater-park-nj/ai-data-scientist/082546BFFE0B470D9805F15D5CE0AE3C/job/
random_paper: 9
rate_limits:
- limit_count: 0
  name: Burlington Stores Rate Limits
  slug: burlington-stores-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 17.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.84
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 17.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/burlington-stores/burlington-stores-2026-06-20T173818.png
security:
- kind: domain-security
  name: Burlington Stores Domain Security
  slug: burlington-stores-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: burlington-stores
tags:
- Retail
- Company
- E-Commerce
- Apparel
- Home Decor
- Fortune 1000
website: https://www.burlington.com
---
