---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rogers Control Centre is Rogers' managed IoT and M2M connectivity management platform, a white-labelled deployment of Cisco IoT Control Center (formerly Jasper). Rogers' own product pages list "Access
  name: Rogers Control Centre IoT APIs
  slug: rogers-control-centre-iot-api
artifact_total: 8
asyncapis:
- description: ''
  name: Rogers Push Api Webhooks
  slug: rogers-push-api-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/rogers/plans/rogers-plans.yml
  title: ''
  type: Plans
  url: plans/rogers-plans.yml
- group: operate
  href: https://artifacts.apis.io/rogers/rate-limits/rogers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rogers-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/rogers/security/rogers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rogers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rogers.com/
- group: company
  title: ''
  type: Website
  url: https://about.rogers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rogers.com/business/iot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rogers-communications
- group: design
  href: https://artifacts.apis.io/rogers/lifecycle/rogers-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rogers-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.rogers.com/support/outage
- group: design
  href: https://artifacts.apis.io/rogers/conformance/rogers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rogers-conformance.yml
- group: build
  href: https://artifacts.apis.io/rogers/packages/rogers-packages.yml
  title: ''
  type: Packages
  url: packages/rogers-packages.yml
- group: agent
  href: https://artifacts.apis.io/rogers/llms/rogers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rogers-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.rogers.com/business/blog
- group: operate
  title: ''
  type: Support
  url: https://www.rogers.com/support
- group: operate
  title: ''
  type: Support
  url: https://www.rogers.com/business/support
- group: start
  title: ''
  type: Login
  url: https://www.rogers.com/consumer/profile/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rogers.com/business/wireless/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rogers.com/support/terms/rogers-terms-of-service-acceptable-use-policy-and-privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rogers.com/support/privacy/rogers-privacy-policy
- group: company
  title: ''
  type: News
  url: https://about.rogers.com/news-ideas/
- group: other
  href: https://artifacts.apis.io/rogers/privacy/rogers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rogers-privacy-policy.yml
created: '2026-07-25'
description: 'Rogers Communications is Canada''s largest wireless carrier and, following its 2023 acquisition of Shaw Communications, one of the country''s largest cable, internet, and media companies. It operates a national 5G mobile network, broadband and TV services under the Rogers, Fido, chatr, and Shaw/Ignite brands, and owns Rogers Sports & Media. In the telecom API value chain Rogers sits squarely on the network-operator side, not the developer-facing side: it has no first-party developer portal, publishes no OpenAPI or Swagger definitions, runs no sandbox, and ships no first-party SDKs. Its legacy developer programme, Rogers Catalyst, is dead — www.rogers.com/developer still 301s to a meta-refresh page pointing at rogerscatalyst.com, a domain that no longer belongs to Rogers (re-registered through NameCheap with registrant privacy in December 2023) and that now serves a one-byte blank page. Rogers'' network capabilities reach developers only through intermediaries: EnStream LP,
  the identity and fraud joint venture it co-owns with Bell Mobility and TELUS, which resells Canadian carrier Number Verification and SIM Swap data on a sales-led, contract-first basis with no public documentation; Aduna, the Ericsson-and-carrier joint venture that announced an EnStream partnership in February 2025 to bring Bell, Rogers, and TELUS network APIs onto a CAMARA-aligned platform; and, historically, a Canada-exclusive private preview of Microsoft''s Azure Programmable Connectivity announced at MWC 2023, whose public documentation has since been retired. On 2026-06-30 Vonage commercially launched SIM Swap Detection and Silent Authentication across Canada, connecting to Bell, Rogers and TELUS via Aduna''s integration with EnStream — the first documented, self-serve way to buy Rogers-derived network signals, though the contract, docs and sandbox all belong to Vonage. Rogers is partner-gated and reachable only through aggregators — the CAMARA posture is real but wholesale, and nothing
  is callable from a Rogers-owned domain.'
finops:
- has_sources: true
  method: derived
  name: Rogers Communications Finops
  primary_unit: line
  service_category: ''
  slug: rogers-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Rogers Communications
nav: Providers
network: true
overview: 'Rogers Communications is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Canada, Mobile Network Operator, Broadband, and 5G.


  The Rogers Communications catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Rogers Communications'' developer surface includes documentation, engineering blog, support, pricing, product news, and 16 more developer resources.'
plans:
- name: Rogers Communications Plans
  plan_count: 4
  slug: rogers-plans
- name: Rogers Communications Price Estimates
  plan_count: 0
  slug: rogers-price-estimates
random_paper: 18
rate_limits:
- limit_count: 4
  name: Rogers Communications Rate Limits
  slug: rogers-rate-limits
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 50.0
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rogers/rogers-2026-08-17T081636.png
security:
- kind: authentication
  name: Rogers Communications Authentication
  slug: rogers-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Rogers Communications Domain Security
  slug: rogers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rogers
tags:
- Telecommunications
- Canada
- Mobile Network Operator
- Broadband
- 5G
- Network APIs
- CAMARA
- Identity Verification
- SIM Swap
- IoT
- Media
website: https://www.rogers.com/
---
