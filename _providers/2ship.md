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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API Sign-Up page provides access to 2Ship shipping software integration for developers.
  name: 2Ship API
  slug: 2ship-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.2ship.com/terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/2ship/llms/2ship-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/2ship-llms.txt
- group: agent
  href: https://artifacts.apis.io/2ship/well-known/2ship-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/2ship-well-known.yml
- group: other
  href: https://artifacts.apis.io/2ship/hosts/2ship-hosts.yml
  title: ''
  type: Hosts
  url: hosts/2ship-hosts.yml
- group: other
  href: https://artifacts.apis.io/2ship/vendors/2ship-vendors.yml
  title: ''
  type: Vendors
  url: vendors/2ship-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.2ship.com/Authentication/Login
- group: auth
  href: https://artifacts.apis.io/2ship/security/2ship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2ship-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://2ship.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.2ship.com/integration/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.2ship.com/integration/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.2ship.com/integration/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.2ship.com/small-business/create-free-account/
- group: operate
  title: ''
  type: Support
  url: https://www.2ship.com/resources/support/
- group: company
  title: ''
  type: Blog
  url: https://www.2ship.com/resources/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.2ship.com/privacy-policy-2/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.2ship.com/small-business/singup-and-pay-as-you-go/
- group: commercial
  href: https://artifacts.apis.io/2ship/terms/2ship-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/2ship-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/2ship/privacy/2ship-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/2ship-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/2ship/eligibility/2ship-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/2ship-eligibility.yml
coverage:
  checked: '2026-10-27'
  detail: The developer portal does not expose any OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.2ship.com/integration/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: 2Ship provides shipping software solutions for businesses of all sizes, offering a platform that integrates carrier services, logistics management, and advanced shipping features. Their offerings include packages and pricing plans for small businesses, corporate mailrooms, 3PL providers, and freight forwarders, as well as APIs, ODBC, and embed options for developers to integrate shipping capabilities directly into their applications.
image: https://www.2ship.com/wp-content/uploads/2025/02/New_Website_Images_Fleet_Management_App_Asset-1.png
layout: provider
modified: '2026-10-27'
name: 2Ship
nav: Providers
network: true
overview: '2Ship is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Logistics, and Software.


  2Ship''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 23.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.92
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/2ship/2ship-2026-11-03T120110.png
security:
- kind: domain-security
  name: 2Ship Domain Security
  slug: 2ship-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 2ship
tags:
- Company
- Shipping
- Logistics
- Software
website: https://2ship.com/
---
