---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tokentransit.com
  baseurl_source: declared
  description: The Token Transit API is a RESTful service at api.tokentransit.com, documented in two components. The Ticketing API lets partner apps list agencies and fares, populate carts, purchase and activate tra
  name: Token Transit API
  slug: token-transit-api
artifact_total: 18
common:
- group: design
  href: https://artifacts.apis.io/token-transit/rules/token-transit-rules.yml
  title: ''
  type: Spectral
  url: rules/token-transit-rules.yml
- group: design
  href: https://artifacts.apis.io/token-transit/json-ld/token-transit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/token-transit-context.jsonld
- group: design
  href: https://artifacts.apis.io/token-transit/vocabulary/token-transit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/token-transit-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/token-transit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/token-transit/data-model/token-transit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/token-transit-data-model.yml
- group: operate
  href: https://artifacts.apis.io/token-transit/changelog/token-transit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/token-transit-changelog.yml
- group: design
  href: https://artifacts.apis.io/token-transit/conventions/token-transit-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/token-transit-conventions.yml
- group: design
  href: https://artifacts.apis.io/token-transit/conventions/token-transit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/token-transit-conventions.yml
- group: start
  href: https://artifacts.apis.io/token-transit/sandbox/token-transit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/token-transit-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/token-transit/authentication/token-transit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/token-transit-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tokentransit.com/
- group: design
  href: https://artifacts.apis.io/token-transit/lifecycle/token-transit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/token-transit-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/token-transit/errors/token-transit-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/token-transit-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/token-transit/errors/token-transit-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/token-transit-error-codes.yml
- group: design
  href: https://artifacts.apis.io/token-transit/errors/token-transit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/token-transit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/token-transit/conformance/token-transit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/token-transit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/token-transit/well-known/token-transit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/token-transit-well-known.yml
- group: other
  href: https://artifacts.apis.io/token-transit/hosts/token-transit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/token-transit-hosts.yml
- group: build
  href: https://artifacts.apis.io/token-transit/integrations/token-transit-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/token-transit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/token-transit/vendors/token-transit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/token-transit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/token-transit/security/token-transit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/token-transit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokentransit.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tokentransit.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://tokentransit.com/developer/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://tokentransit.com/developer/docs/api/ticketing.html
- group: docs
  title: ''
  type: Documentation
  url: https://tokentransit.com/developer/docs/deeplinking
- group: operate
  title: ''
  type: Support
  url: https://support.tokentransit.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://agency.tokentransit.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokentransit.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokentransit.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://tokentransit.com/company/press
- group: company
  title: ''
  type: About
  url: https://tokentransit.com/company/about
- group: operate
  title: ''
  type: Contact
  url: https://tokentransit.com/company/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tokentransit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tokentransit
- group: other
  title: ''
  type: X
  url: https://x.com/tokentransit
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tokentransit.com/legal/privacy
created: '2026-12-24'
description: Token Transit is a San Francisco mobile fare company that makes public transit passes available on riders' phones, handling fare distribution, collection and management for transit agencies, with tap-to-pay, smart cards and Send a Pass. It publishes a developer portal with a RESTful Token Transit API (Ticketing and Bulk Purchase components) at api.tokentransit.com, authenticated with publishable/secret API keys plus partner-signed JWT user credentials, and universal deeplinking documentation for app and web developers.
image: https://cdn.prod.website-files.com/66a9319f9a099055594d5fdc/66e38b27775ecfa7901b8167_homepage%20hero%20-%20test%207%20(1).png
json_schemas:
- name: GetAgencyAgencyidResponse
  property_count: 12
  slug: token-transit-get-agency-agencyid-response
- name: GetDeveloperResponse
  property_count: 7
  slug: token-transit-get-developer-response
- name: GetPassResponse
  property_count: 2
  slug: token-transit-get-pass-response
- name: PostPurchaseBulkResponse
  property_count: 3
  slug: token-transit-post-purchase-bulk-response
- name: PostPurchaseResponse
  property_count: 2
  slug: token-transit-post-purchase-response
- name: PostRefundResponse
  property_count: 3
  slug: token-transit-post-refund-response
jsonld:
- class_count: 18
  name: Token Transit Context
  property_count: 35
  slug: token-transit-context
layout: provider
modified: '2026-12-24'
name: Token Transit
nav: Providers
network: true
overview: 'Token Transit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transit, Transportation, Mobile Ticketing, and Fare Collection.


  The Token Transit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Token Transit''s developer surface includes changelog, sandbox, authentication, documentation, API reference, support, and 31 more developer resources.'
plans:
- name: Token Transit Plans Pricing
  plan_count: 0
  slug: token-transit-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Token Transit Rate Limits
  slug: token-transit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Token Transit API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: token-transit-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 19.5
      score: 22.5
      weight: 0.15
    base: 38.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 50.6
    discoverability: 67.9
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Token Transit Authentication
  slug: token-transit-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Token Transit Domain Security
  slug: token-transit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: token-transit-activate-pass
  slug: token-transit-activate-pass
  url: https://artifacts.apis.io/token-transit/skills/token-transit-activate-pass.md
- name: token-transit-purchase-agency-fare
  slug: token-transit-purchase-agency-fare
  url: https://artifacts.apis.io/token-transit/skills/token-transit-purchase-agency-fare.md
- name: token-transit-purchase
  slug: token-transit-purchase
  url: https://artifacts.apis.io/token-transit/skills/token-transit-purchase.md
- name: token-transit-redeem
  slug: token-transit-redeem
  url: https://artifacts.apis.io/token-transit/skills/token-transit-redeem.md
- name: token-transit-user-session
  slug: token-transit-user-session
  url: https://artifacts.apis.io/token-transit/skills/token-transit-user-session.md
slug: token-transit
tags:
- Company
- Transit
- Transportation
- Mobile Ticketing
- Fare Collection
- Payments
- Public Transportation
website: https://tokentransit.com
---
