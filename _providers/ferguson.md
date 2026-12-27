---
access_model:
  confidence: medium
  label: Partner approval required
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developer.ferguson.com/faq
  - https://developer.ferguson.com/get-started
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A curated set of REST/JSON Enterprise APIs that let approved partners and software providers transact with Ferguson — product availability and vendor cost data, and electronic purchase-order submissio
  name: Ferguson Enterprise APIs
  slug: enterprise-apis
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/ferguson/security/ferguson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ferguson-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ferguson-official
- group: company
  title: ''
  type: Website
  url: https://www.ferguson.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ferguson.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ferguson.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ferguson.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://developer.ferguson.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ferguson.com/content/customer-support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ferguson.com/content/customer-support/website-information/terms-of-site-use/
- group: start
  title: ''
  type: SignUp
  url: https://www.ferguson.com/s/sign-up
- group: auth
  href: https://artifacts.apis.io/ferguson/authentication/ferguson-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ferguson-authentication.yml
- group: design
  href: https://artifacts.apis.io/ferguson/conformance/ferguson-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ferguson-conformance.yml
- group: build
  href: https://artifacts.apis.io/ferguson/packages/ferguson-packages.yml
  title: ''
  type: Packages
  url: packages/ferguson-packages.yml
- group: commercial
  href: https://artifacts.apis.io/ferguson/plans/ferguson-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ferguson-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ferguson/rate-limits/ferguson-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ferguson-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ferguson/llms/ferguson-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ferguson-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ferguson/terms/ferguson-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ferguson-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ferguson/eligibility/ferguson-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ferguson-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ferguson/ai-preferences/ferguson-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ferguson-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ferguson/data-license/ferguson-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ferguson-data-license.yml
coverage:
  checked: '2026-09-09'
  detail: Ferguson's API catalog and its Swagger documentation live inside a Backstage developer portal whose backend answers HTTP 401 "Missing credentials" to every anonymous request (/api/catalog/entities, /api/search/query), and Ferguson grants portal access only to organizations that complete its partner review and approval process via api.team@ferguson.com.
  evidence:
  - status: 401
    url: https://developer.ferguson.com/api/catalog/entities?filter=kind=api
  - status: 401
    url: https://developer.ferguson.com/api/search/query?term=api
  - status: 404
    url: https://www.ferguson.com/.well-known/api-catalog
  reason: partner-login
  state: gated
created: '2026-03-21'
description: Ferguson is a Fortune 500 distributor of plumbing supplies, HVAC products, pipe, valves and fittings, waterworks, and building supplies serving professional contractors, residential homeowners, and commercial customers across the United States. Ferguson runs an Enterprise API program on Google Apigee, published through the Ferguson Developer Portal, that lets approved partners and software providers pull product availability and cost data and submit purchase orders electronically. Access is granted only to organizations that complete Ferguson's partner review and approval process, and the API catalog and its Swagger documentation are not readable without credentials.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ferguson.png
layout: provider
modified: '2026-09-09'
name: Ferguson
nav: Providers
network: true
overview: 'Ferguson is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Distribution, Plumbing, HVAC, Building Supplies, and Waterworks.


  Ferguson''s developer surface includes API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 14 more developer resources.'
plans:
- name: Ferguson Plans Pricing
  plan_count: 0
  slug: ferguson-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Ferguson Rate Limits
  slug: ferguson-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ferguson/ferguson-2026-10-11T104446.png
security:
- kind: authentication
  name: Ferguson Authentication
  slug: ferguson-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Ferguson Domain Security
  slug: ferguson-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ferguson
tags:
- Distribution
- Plumbing
- HVAC
- Building Supplies
- Waterworks
- Pipe Valves Fittings
- Wholesale Distribution
- B2B
- Fortune 500
website: https://www.ferguson.com
---
