---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JWT-authenticated REST and webhook API for employee-transport integration. Partners authenticate at api.moveinsync.com/auth/token (OAuth2 client-credentials over HTTP Basic) to obtain a 24-hour JWT, t
  name: MoveInSync Integration API
  slug: moveinsync-integration-api
artifact_total: 4
asyncapis:
- description: ''
  name: Moveinsync Webhooks
  slug: moveinsync-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/moveinsync/authentication/moveinsync-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moveinsync-authentication.yml
- group: design
  href: https://artifacts.apis.io/moveinsync/conventions/moveinsync-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moveinsync-conventions.yml
- group: design
  href: https://artifacts.apis.io/moveinsync/asyncapi/moveinsync-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moveinsync-webhooks.yml
- group: design
  href: https://artifacts.apis.io/moveinsync/conformance/moveinsync-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moveinsync-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://moveinsync.com/us
- group: agent
  href: https://artifacts.apis.io/moveinsync/llms/moveinsync-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moveinsync-llms.txt
- group: agent
  href: https://artifacts.apis.io/moveinsync/well-known/moveinsync-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moveinsync-well-known.yml
- group: auth
  href: https://artifacts.apis.io/moveinsync/security/moveinsync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moveinsync-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://helpcenter.moveinsync.com/support/home
- group: docs
  title: ''
  type: Documentation
  url: https://helpcenter.moveinsync.com/support/solutions
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.moveinsync.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://moveinsync.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moveinsync.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moveinsync.com/terms-of-use
- group: company
  title: ''
  type: Website
  url: https://moveinsync.com/
- group: commercial
  href: https://artifacts.apis.io/moveinsync/terms/moveinsync-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moveinsync-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moveinsync/privacy/moveinsync-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moveinsync-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moveinsync/compliance/moveinsync-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moveinsync-compliance.yml
- group: other
  href: https://artifacts.apis.io/moveinsync/eligibility/moveinsync-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moveinsync-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/moveinsync/data-license/moveinsync-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moveinsync-data-license.yml
created: '2026-07-17'
description: MoveInSync is an enterprise employee-commute and workplace-management SaaS platform. It automates end-to-end corporate transportation — fixed-route shuttles, flexi rideshare, on-demand campus rides, corporate carpool, parking management, and the WorkInSync hybrid-workplace suite — with smart routing, live tracking, safety workflows, and billing. The platform serves more than 1M commuters across 100,000+ vehicles in 39 countries for 400+ enterprises, including 112+ Fortune 500 companies. MoveInSync exposes a JWT-authenticated REST and webhook integration API at api.moveinsync.com, including the Rentlz booking-management APIs used by external transport vendors. Backed by Bessemer Venture Partners.
image: https://moveinsync.com/wp-content/uploads/2023/01/cropped-header-logo-270x270.png
layout: provider
modified: '2026-07-20'
name: MoveInSync
nav: Providers
network: true
overview: 'MoveInSync is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Transportation, Employee Commute, and Mobility.


  The MoveInSync catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MoveInSync''s developer surface includes authentication, documentation, support, engineering blog, and 16 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 35.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.27
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 37.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moveinsync/moveinsync-2026-08-07T184350.png
security:
- kind: authentication
  name: MoveInSync Authentication
  slug: moveinsync-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: MoveInSync Domain Security
  slug: moveinsync-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moveinsync
tags:
- Company
- Vertical Software
- Transportation
- Employee Commute
- Mobility
- Fleet Management
- Parking
- Workplace Management
- Logistics
website: https://moveinsync.com/
---
