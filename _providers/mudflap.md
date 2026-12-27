---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
- description: OAuth 2.0 / OpenID Connect protected API surface serving Mudflap's partner, fleet, and merchant dashboards. Discovered via the published RFC 8414 authorization-server metadata; no public OpenAPI refer
  name: Mudflap Partner API
  slug: mudflap-partner-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.mudflapinc.com/press
- group: company
  title: ''
  type: Website
  url: https://mudflapinc.com
- group: start
  title: ''
  type: Portal
  url: https://partner.mudflapinc.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mudflapinc.com/app/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://www.mudflapinc.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mudflapinc.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mudflapinc.com/privacy
- group: agent
  href: https://artifacts.apis.io/mudflap/llms/mudflap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mudflap-llms.txt
- group: agent
  href: https://artifacts.apis.io/mudflap/well-known/mudflap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mudflap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mudflap/authentication/mudflap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mudflap-authentication.yml
- group: other
  href: https://artifacts.apis.io/mudflap/authentication/mudflap-authentication.yml
  title: ''
  type: OpenIDConnect
  url: authentication/mudflap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mudflap/scopes/mudflap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mudflap-scopes.yml
- group: design
  href: https://artifacts.apis.io/mudflap/conventions/mudflap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mudflap-conventions.yml
- group: design
  href: https://artifacts.apis.io/mudflap/conformance/mudflap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mudflap-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mudflap/security/mudflap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mudflap-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mudflap/terms/mudflap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mudflap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mudflap/privacy/mudflap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mudflap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mudflap/eligibility/mudflap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mudflap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mudflap/ai-preferences/mudflap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mudflap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mudflap/data-license/mudflap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mudflap-data-license.yml
created: '2026-07-17'
description: Mudflap is a fintech company operating a diesel fuel-discount network for truckers, owner-operators, and fleets. Its mobile app delivers instant cost-plus diesel discounts (up to $1.00/gallon) at 3,600+ truck stops using a driver's existing debit or credit card, and its Mudflap Fuel Card extends fleet credit terms, driver spend controls, and fraud protection across 70,000+ fuel stops nationwide, managed through a fleet dashboard. Mudflap reports $1B+ saved by 515,000+ active drivers and is recommended by 94% of owner-operators and fleets. It also runs a truck-stop merchant program and a Geotab telematics integration. Mudflap is backed by Matrix Partners. The company exposes an OAuth 2.0 / OpenID Connect authorization server at api.mudflapinc.com for its partner, fleet, and merchant surfaces; no public developer OpenAPI is published.
image: https://cdn.prod.website-files.com/663e75126ab14bc3a56a0e08/66bfbffec2941b37b6c31a3c_og-brand.png
layout: provider
modified: '2026-10-06'
name: Mudflap
nav: Providers
network: true
overview: 'Mudflap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Fuel, Trucking, and Payments.


  Mudflap''s developer surface includes engineering blog, developer portal, getting-started guide, support, authentication, and 15 more developer resources.'
random_paper: 25
scopes:
- name: Mudflap Scopes
  scope_count: 3
  slug: mudflap-scopes
  summary_line: 3 scopes · authorizationCode/password
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 23.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 24.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mudflap/mudflap-2026-08-07T184427.png
security:
- kind: authentication
  name: Mudflap Authentication
  slug: mudflap-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Mudflap Domain Security
  slug: mudflap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mudflap
tags:
- Company
- Fintech
- Fuel
- Trucking
- Payments
- Fleet Management
- Logistics
- Fuel Card
website: https://mudflapinc.com
---
