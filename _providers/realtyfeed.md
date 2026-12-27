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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.realtyfeed.com/reso/odata
  baseurl_source: declared
  description: 'RESO-certified Web API (OData) for MLS data distribution: OAuth2 client-credentials token, $metadata, Field/Lookup, Property, Member, Office, OpenHouse, PropertyRooms and Media, with RESO or RealtyFee'
  name: MLS Router API
  slug: mls-router-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/realtyfeed/llms/realtyfeed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realtyfeed-llms.txt
- group: auth
  href: https://artifacts.apis.io/realtyfeed/well-known/realtyfeed-realtyna-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/realtyfeed-realtyna-security.txt
- group: agent
  href: https://artifacts.apis.io/realtyfeed/well-known/realtyfeed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realtyfeed-well-known.yml
- group: other
  href: https://artifacts.apis.io/realtyfeed/hosts/realtyfeed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realtyfeed-hosts.yml
- group: other
  href: https://artifacts.apis.io/realtyfeed/vendors/realtyfeed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realtyfeed-vendors.yml
- group: auth
  href: https://artifacts.apis.io/realtyfeed/security/realtyfeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realtyfeed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realtyfeed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.realtyfeed.com/
- group: docs
  title: ''
  type: APIReference
  url: https://realtyna.atlassian.net/wiki/spaces/RA/pages/1157300225/MLS+Router+API
- group: auth
  title: ''
  type: Authentication
  url: https://realtyna.atlassian.net/wiki/spaces/RA/pages/1750892546/Authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://realtyna.atlassian.net/wiki/spaces/RA/pages/1952710661/Rate+Limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://realtyna.atlassian.net/wiki/spaces/RA/pages/1143046151/Error+Handling
- group: operate
  title: ''
  type: ChangeLog
  url: https://realtyna.atlassian.net/wiki/spaces/RA/pages/1934852101/Changelog
- group: build
  href: https://artifacts.apis.io/realtyfeed/postman/realtyfeed-mls-router-postman.json
  title: ''
  type: Postman
  url: postman/realtyfeed-mls-router-postman.json
- group: build
  title: ''
  type: PostmanCollection
  url: https://postman.realtyfeed.com/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.realtyfeed.com/
- group: company
  title: ''
  type: Blog
  url: https://realtyfeed.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://realtyfeed.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://realtyfeed.com/about/leadership/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realtyfeed.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realtyfeed.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://realtyfeed.com/contact/
- group: commercial
  href: https://artifacts.apis.io/realtyfeed/terms/realtyfeed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/realtyfeed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/realtyfeed/privacy/realtyfeed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/realtyfeed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/realtyfeed/eligibility/realtyfeed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/realtyfeed-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/realtyfeed/data-license/realtyfeed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/realtyfeed-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.realtyfeed.com/mcp
  - status: 200
    url: https://realtyfeed.com/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: RealtyFeed, a Realtyna company, is a real estate data platform that distributes MLS listing data to brokers, agents, IDX website builders and data vendors. Its MLS Router API is a RESO-certified Web API (OData) at api.realtyfeed.com, authenticated with OAuth2 client credentials issued through the RealtyFeed Dashboard (data vendors get access through a separate invitation-only dashboard). It serves Property, Member, Office, OpenHouse, PropertyRooms, Media, metadata and lookup resources in either RESO or RealtyFeed output, plus geo and history endpoints, and publishes documentation (authentication, searchable fields, error handling, rate limits, changelog) and a public Postman collection. RealtyFeed also offers MLS On The Fly IDX widgets.
layout: provider
modified: '2026-10-13'
name: RealtyFeed
nav: Providers
network: true
overview: 'RealtyFeed is listed with 1 API on the [APIs.io](https://apis.io/) network: MLS Router API. Tagged areas include Company, Real Estate, MLS, RESO Web API, and OData.


  RealtyFeed''s developer surface includes documentation, API reference, authentication, changelog, signup flow, engineering blog, support, and 19 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 25.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 26.0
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
screenshot: https://apis.io/screenshots/realtyfeed/realtyfeed-2026-11-03T142032.png
security:
- kind: domain-security
  name: RealtyFeed Domain Security
  slug: realtyfeed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: realtyfeed
tags:
- Company
- Real Estate
- MLS
- RESO Web API
- OData
- IDX
- Property Data
website: https://realtyfeed.com/
---
