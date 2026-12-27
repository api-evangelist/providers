---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: company
  title: ''
  type: Blog
  url: https://www.dillards.com/blog
- group: auth
  href: https://artifacts.apis.io/dillards/security/dillards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dillards-domain-security.yml
- group: design
  href: https://artifacts.apis.io/dillards/conformance/dillards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dillards-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/dillards/plans/dillards-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dillards-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dillards/rate-limits/dillards-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dillards-rate-limits.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dillards
- group: company
  title: ''
  type: Website
  url: https://www.dillards.com
- group: agent
  title: ''
  type: LlmsText
  url: https://www.dillards.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.dillards.com/c/customerservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dillards.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dillards.com/c/faqs-notices-policies#q=int-policies-notices-question-legal-terms-of-use
coverage:
  checked: '2026-09-06'
  detail: Dillard's is a physical-goods department store with no developer program at all — every /.well-known/ and /openapi.json path on www.dillards.com returns the storefront SPA shell under HTTP 200, byte-for-byte the same class of response as a deliberate nonsense control path, and the only machine interface Dillard's actually operates is a supplier X12 EDI program whose implementation guide sits behind a vendor login on the ebiz.dillards.com extranet.
  evidence:
  - status: 200
    url: https://www.dillards.com/.well-known/api-catalog
  - status: 200
    url: https://www.dillards.com/openapi.json
  - status: 403
    url: https://ebiz.dillards.com/eBiz/
  - status: 200
    url: https://www.dillards.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-03-24'
description: Dillard's, Inc. is a Little Rock, Arkansas department store chain selling apparel, footwear, cosmetics, handbags, menswear and home goods through its stores across the United States and dillards.com. Dillard's publishes no developer program, no OpenAPI, GraphQL, AsyncAPI, gRPC or SOAP contract, and no MCP or A2A agent surface — contract discovery on 2026-09-06 found every /.well-known/ and /openapi.json path answering with the storefront single-page-app shell under HTTP 200, matching a nonsense control path. Its two real machine-facing surfaces are a first-party llms.txt at https://www.dillards.com/llms.txt that maps the retail catalog for language models, and an ANSI ASC X12 EDI trading-partner program (810/816/820/832/850/856/860/864/997 over the OpenText/GXS VAN) whose implementation guide and vendor portal are gated behind a login on the Dillard's eBiz extranet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dillards.png
layout: provider
modified: '2026-10-06'
name: Dillard's
nav: Providers
network: true
overview: 'Dillard''s is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Department Store, Apparel, E-Commerce, and Fortune 500.


  Dillard''s'' developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Dillard's Plans Pricing
  plan_count: 0
  slug: dillards-plans-pricing
press:
- date: ''
  title: Retail basics propel Dillard's in Q3
  url: https://www.retaildive.com/news/retail-basics-propel-dillards-q3-sales-up/805384/
- date: ''
  title: Dillard's, Inc. to Report Fourth Quarter and Fiscal Year Results
  url: https://www.barchart.com/story/news/374069/dillards-inc-to-report-fourth-quarter-and-fiscal-year-results
- date: ''
  title: Dillard's, Inc. Reports First Quarter Results | Markets Insider
  url: https://markets.businessinsider.com/news/stocks/dillard-s-inc-reports-first-quarter-results-1036155467
- date: ''
  title: Dillard's, Inc. Reports First Quarter Results - DDS
  url: https://www.stocktitan.net/news/DDS/dillard-s-inc-reports-first-quarter-v63n3of1e4jm.html
- date: ''
  title: Dillard's, Inc. Reports First Quarter Results | Thu, 05/14/2026
  url: https://investor.dillards.com/news-releases/news-release-details/dillards-inc-reports-first-quarter-results-6
random_paper: 7
rate_limits:
- limit_count: 0
  name: Dillard's Rate Limits
  slug: dillards-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dillards/dillards-2026-06-20T180028.png
security:
- kind: domain-security
  name: Dillard's Domain Security
  slug: dillards-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dillards
tags:
- Retail
- Department Store
- Apparel
- E-Commerce
- Fortune 500
website: https://www.dillards.com
---
