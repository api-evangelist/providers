---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Itilite Agentic Access
  operation_count: 7
  slug: itilite-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- description: The Authentication API from Itilite — 1 operation(s) for authentication.
  name: Itilite Authentication API
  slug: itilite-authentication-api
- description: The Booking Data API from Itilite — 1 operation(s) for booking data.
  name: Itilite Booking Data API
  slug: itilite-booking-data-api
- description: The Itinerary Data API from Itilite — 1 operation(s) for itinerary data.
  name: Itilite Itinerary Data API
  slug: itilite-itinerary-data-api
- description: The User Management API from Itilite — 3 operation(s) for user management.
  name: Itilite User Management API
  slug: itilite-user-management-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/itilite/agentic-access/itilite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itilite-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/itilite/plans/itilite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itilite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/itilite/rules/itilite-rules.yml
  title: ''
  type: Spectral
  url: rules/itilite-rules.yml
- group: design
  href: https://artifacts.apis.io/itilite/json-ld/itilite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itilite-context.jsonld
- group: design
  href: https://artifacts.apis.io/itilite/vocabulary/itilite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itilite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/itilite/data-model/itilite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itilite-data-model.yml
- group: operate
  href: https://artifacts.apis.io/itilite/changelog/itilite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/itilite-changelog.yml
- group: design
  href: https://artifacts.apis.io/itilite/errors/itilite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/itilite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/itilite/conformance/itilite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itilite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/itilite/llms/itilite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itilite-llms.txt
- group: other
  href: https://artifacts.apis.io/itilite/hosts/itilite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itilite-hosts.yml
- group: other
  href: https://artifacts.apis.io/itilite/vendors/itilite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itilite-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.itilite.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.itilite.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.itilite.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.itilite.com/help-topics/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.itilite.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Itilite
- group: auth
  href: https://artifacts.apis.io/itilite/authentication/itilite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itilite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/itilite/security/itilite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itilite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.itilite.com/
- group: operate
  title: ''
  type: Support
  url: https://www.itilite.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.itilite.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.itilite.com/pricing
created: '2026-12-04'
description: Itilite provides a comprehensive corporate travel and expense management platform that helps businesses streamline travel booking, expense tracking, and corporate card administration. The solution offers AI‑powered analytics, automated approvals, and integrations with major ERP and accounting systems, enabling finance teams to gain visibility, enforce policies, and reduce costs across travel and spend management.
image: https://cdn.prod.website-files.com/69497ee9013d4fb4b72d6282/69528369c5230423b4e4a34c_OG%20Image.png
json_schemas:
- name: BookingData
  property_count: 4
  slug: itilite-booking-data
- name: ItineraryData
  property_count: 4
  slug: itilite-itinerary-data
- name: StandardResponse[Token]
  property_count: 3
  slug: itilite-standard-response-token
- name: UserCreate
  property_count: 63
  slug: itilite-user-create
- name: UserUpdate
  property_count: 61
  slug: itilite-user-update
- name: UserViewResponseModel
  property_count: 3
  slug: itilite-user-view-response-model
jsonld:
- class_count: 29
  name: Itilite Context
  property_count: 129
  slug: itilite-context
layout: provider
modified: '2026-12-04'
name: Itilite
nav: Providers
network: true
overview: 'Itilite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Booking Data API, Itinerary Data API, and 1 more. Tagged areas include Company, Travel, Expenses, Corporate, and Software-as-a-Service.


  The Itilite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Itilite''s developer surface includes changelog, getting-started guide, documentation, authentication, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Itilite Plans Pricing
  plan_count: 4
  slug: itilite-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Itilite API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: itilite-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.04
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 75.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/itilite/itilite-2026-12-08T221423.png
security:
- kind: authentication
  name: Itilite Authentication
  slug: itilite-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Itilite Domain Security
  slug: itilite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: itilite
tags:
- Company
- Travel
- Expenses
- Corporate
- Software-as-a-Service
website: https://www.itilite.com/
---
