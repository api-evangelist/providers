---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
- description: Budbee's public REST API for e-commerce merchants and integration partners to create delivery orders, book home and locker delivery intervals, validate serviceable postal codes, discover parcel locker
  name: Budbee Delivery API
  slug: budbee-delivery-api
artifact_total: 5
asyncapis:
- description: ''
  name: Instabee Webhooks
  slug: instabee-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://instabee.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.budbee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.budbee.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.budbee.com/
- group: company
  title: ''
  type: Blog
  url: https://press.instabee.com/
- group: company
  title: ''
  type: Careers
  url: https://career.instabee.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instabee.com/legal/general-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instabee.com/legal/external-privacy-notice
- group: start
  title: ''
  type: Login
  url: https://partner.instabee.com/
- group: auth
  href: https://artifacts.apis.io/instabee/authentication/instabee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instabee-authentication.yml
- group: operate
  href: https://artifacts.apis.io/instabee/rate-limits/instabee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instabee-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/instabee/asyncapi/instabee-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/instabee-webhooks.yml
- group: design
  href: https://artifacts.apis.io/instabee/errors/instabee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instabee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instabee/conventions/instabee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instabee-conventions.yml
- group: design
  href: https://artifacts.apis.io/instabee/lifecycle/instabee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instabee-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/instabee/lifecycle/instabee-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/instabee-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/instabee/sandbox/instabee-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/instabee-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/instabee/mcp/instabee-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/instabee-mcp.yml
- group: auth
  href: https://artifacts.apis.io/instabee/security/instabee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instabee-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/instabee/llms/instabee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instabee-llms.txt
- group: commercial
  href: https://artifacts.apis.io/instabee/terms/instabee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instabee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instabee/privacy/instabee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instabee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instabee/eligibility/instabee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instabee-eligibility.yml
created: '2026-07-17'
description: Instabee is a European last-mile logistics technology company formed by the 2022 merger of Instabox and Budbee, operating consumer delivery brands Instabox (Sweden, Denmark, Norway), Budbee (Sweden, Denmark, Finland, the Netherlands, Belgium) and Porterbuddy (Norway). It moves tens of millions of parcels a year across parcel lockers, home delivery and returns for 1,150+ merchant clients through 45+ parcel terminals, serving 10M+ active users. Instabee exposes a public REST developer API under the Budbee brand for creating and managing delivery orders, booking delivery intervals, discovering lockers/boxes and serviceable postal codes, generating shipping labels, booking returns, and subscribing to parcel-status webhooks across its Nordic and Benelux network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instabee.png
layout: provider
modified: '2026-07-19'
name: Instabee
nav: Providers
network: true
overview: 'Instabee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Logistics, Last Mile Delivery, and Shipping.


  The Instabee catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Instabee''s developer surface includes documentation, API reference, engineering blog, authentication, sandbox, and 18 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 3
  name: Instabee Rate Limits
  slug: instabee-rate-limits
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 39.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 39.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instabee/instabee-2026-07-25T222557.png
security:
- kind: authentication
  name: Instabee Authentication
  slug: instabee-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Instabee Domain Security
  slug: instabee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instabee
tags:
- Company
- Retail
- Logistics
- Last Mile Delivery
- Shipping
- E-Commerce
- Parcel Lockers
- Returns
- Nordic
website: https://instabee.com/
---
