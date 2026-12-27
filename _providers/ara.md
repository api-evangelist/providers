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
  href: https://artifacts.apis.io/ara/security/ara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arascreens.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arascreens.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arascreens.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:support@arascreens.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.arascreens.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arascreens.com/cartopadsorder
- group: start
  title: ''
  type: SignUp
  url: https://app.arascreens.com/sign_up
- group: commercial
  href: https://artifacts.apis.io/ara/plans/ara-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ara-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ara/rate-limits/ara-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ara-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ara/llms/ara-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ara-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ara/terms/ara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ara/privacy/ara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ara-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ara/eligibility/ara-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ara-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ara/data-license/ara-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ara-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Ara's only API host, api.arascreens.com, is a private Rails backend that answers every route — including /health — with an HTTP Basic challenge and serves no spec at any conventional path; the 11-page Squarespace marketing sitemap contains no developer, docs or API page at all; and the four further production hosts found by enumerating the domain serve either an SPA shell, an Express scaffold string, an empty 404 or an S3 AccessDenied.
  evidence:
  - status: 401
    url: https://api.arascreens.com/health
  - status: 404
    url: https://api.arascreens.com/openapi.json
  - status: 200
    url: https://www.arascreens.com/sitemap.xml
  - status: 404
    url: https://www.arascreens.com/llms.txt
  - status: 404
    url: https://www.arascreens.com/.well-known/agent-card.json
  - status: 404
    url: https://outdoor.arascreens.com/openapi.json
  - status: 404
    url: https://outdoor.arascreens.com/llms.txt
  - status: 404
    url: https://rts.arascreens.com/openapi.json
  - status: 404
    url: https://rts.arascreens.com/.well-known/agent-card.json
  - status: 404
    url: https://api.arascreens.com/mcp
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Ara (Ara Labs, Inc.) is a digital out-of-home (DOOH) advertising network that finances, installs, and operates rich-media displays across mobility, municipal, parking, and retail settings. It describes itself as the largest U.S. owner-operator of rideshare and taxi car-top digital billboards, running a long-term partnership with Uber alongside in-car, storefront, and parking/municipal kiosk screens. Ara owns the hardware and content-management operations under a monthly subscription model so fleet owners, retailers, parking operators and municipalities avoid cap-ex and operational overhead, and it also sells self-serve NYC taxi-top ad time by the hour or day. Its own site names Founders Fund, Coatue, Rosecliff Ventures, iHeart Media and Kellogg''s as investors. Ara publishes NO public API, SDK, developer portal, documentation site or machine-readable specification. Contract discovery in August 2026 found a live private backend at api.arascreens.com (Ruby on Rails on Heroku)
  that answers every route with an HTTP Basic challenge, a React driver/operations application at app.arascreens.com, and a third-party signage CMS front end at cms.arascreens.com — all credentialed product infrastructure, none of it a developer offering. A second pass enumerated the full host inventory and added four more production hosts to the same finding: outdoor.arascreens.com (an SPA product page for the Ara O49 display), rts.arascreens.com (an unauthenticated Express service serving only its scaffold string), stationary.arascreens.com and assets.arascreens.com. Ara''s marketing describes its CMS as "API-driven", meaning its own platform is programmatically operated and can integrate with a partner''s existing signage stack — it is not an offer of a public API, and no key issuance, reference or access request mechanism exists anywhere on its surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ara.png
layout: provider
modified: '2026-08-12'
name: Ara
nav: Providers
network: true
overview: 'Ara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Digital Out Of Home, Mobility, and Rideshare.


  Ara''s developer surface includes support, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Ara Plans Pricing
  plan_count: 0
  slug: ara-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Ara Rate Limits
  slug: ara-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ara/ara-2026-07-25T200956.png
security:
- kind: domain-security
  name: Ara Domain Security
  slug: ara-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ara
tags:
- Company
- Advertising
- Digital Out Of Home
- Mobility
- Rideshare
- Displays
- Hardware
- Retail Media
website: https://www.arascreens.com/
---
