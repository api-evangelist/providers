---
access_model:
  confidence: medium
  label: Registration required — developer.sempra.com portal, nothing published anonymously
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developer.sempra.com/portals/api/sites/sempra-prod/liveportal/apis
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
    consent_identity: signal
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
  score: 8.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sempra runs a Google Apigee API program. api.sempra.com is the Apigee runtime gateway and developer.sempra.com is an Apigee integrated developer portal (Apigee organization "sempra", site id "sempra-p
  name: Sempra Developer Portal APIs
  slug: sempra-developer-portal-apis
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.sempra.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sempra
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sempra.com
- group: start
  title: ''
  type: Login
  url: https://developer.sempra.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.sempra.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.sempra.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sempra.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sempra.com/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/sempra/security/sempra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sempra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sempra/authentication/sempra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sempra-authentication.yml
- group: design
  href: https://artifacts.apis.io/sempra/errors/sempra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sempra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sempra/conventions/sempra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sempra-conventions.yml
- group: design
  href: https://artifacts.apis.io/sempra/lifecycle/sempra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sempra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sempra/conformance/sempra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sempra-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sempra/plans/sempra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sempra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sempra/rate-limits/sempra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sempra-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/sempra/packages/sempra-packages.yml
  title: ''
  type: Packages
  url: packages/sempra-packages.yml
- group: agent
  href: https://artifacts.apis.io/sempra/llms/sempra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sempra-llms.txt
coverage:
  checked: '2026-09-04'
  detail: 'Sempra''s Google Apigee developer portal at developer.sempra.com is publicly reachable, but its own anonymous catalog endpoint /portals/api/sites/sempra-prod/liveportal/apis answers HTTP 200 with "apiDocs": [] and "apiProducts": [] and its header menu is exactly two items, "APIs" and "Log In" — not one API product, contract or reference is published to an unauthenticated visitor, while a live OAuth-protected proxy at https://api.sempra.com/v1 answers every anonymous request with an Apigee oauth.v2.InvalidAccessToken 401, so the API is real and callable but only by someone already issued a token through that portal.'
  evidence:
  - status: 200
    url: https://developer.sempra.com/portals/api/sites/sempra-prod/liveportal/apis
  - status: 200
    url: https://developer.sempra.com/portals/api/sites/sempra-prod/liveportal/menus
  - status: 401
    url: https://api.sempra.com/v1/graphql
  - status: 404
    url: https://api.sempra.com/openapi.json
  - status: 404
    url: https://api.sempra.com/.well-known/agent-card.json
  - status: 200
    url: https://www.sempra.com/robots.txt
  reason: partner-login
  state: gated
created: '2026-03-21'
description: Sempra is a San Diego-headquartered North American energy infrastructure holding company and a Fortune 500 constituent, operating regulated utilities and energy infrastructure across California, Texas and Mexico. Its businesses include San Diego Gas & Electric and Southern California Gas Company in California, an ownership interest in Oncor Electric Delivery in Texas, and Sempra Infrastructure, which develops LNG export terminals, natural gas pipelines and renewable generation in North America. Sempra operates a Google Apigee API program — an OAuth-protected gateway at api.sempra.com and an integrated developer portal at developer.sempra.com — and runs sibling Apigee organizations for its California utilities at developer.sdge.com (site sdge-prod) and developer.socalgas.com (site socalgas-prod). None of the three portals publishes an API product, contract, reference or price to an unauthenticated visitor, so the entire integration surface sits behind portal registration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sempra.png
layout: provider
modified: '2026-09-04'
name: Sempra
nav: Providers
network: true
overview: 'Sempra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utilities, Natural Gas, Electricity, and Energy Infrastructure.


  Sempra''s developer surface includes engineering blog, support, authentication, and 15 more developer resources.'
plans:
- name: Sempra Plans Pricing
  plan_count: 0
  slug: sempra-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Sempra Rate Limits
  slug: sempra-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 18.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sempra/sempra-2026-06-20T193648.png
security:
- kind: authentication
  name: Sempra Authentication
  slug: sempra-authentication
  summary_line: http · 0 schemes
- kind: domain-security
  name: Sempra Domain Security
  slug: sempra-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sempra
tags:
- Energy
- Utilities
- Natural Gas
- Electricity
- Energy Infrastructure
- LNG
- Apigee
- Fortune 500
website: https://www.sempra.com
---
