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
    agent_skills: documented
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
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Selfbook Agentic Access
  operation_count: 8
  slug: selfbook-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://travel.selfbook.com
  baseurl_source: declared
  description: The Rest API from Selfbook, for rest.
  name: Selfbook Rest API
  slug: selfbook-rest-api
artifact_total: 13
asyncapis:
- description: ''
  name: Selfbook Webhooks
  slug: selfbook-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/selfbook/agentic-access/selfbook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/selfbook-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/selfbook/rules/selfbook-rules.yml
  title: ''
  type: Spectral
  url: rules/selfbook-rules.yml
- group: design
  href: https://artifacts.apis.io/selfbook/json-ld/selfbook-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/selfbook-context.jsonld
- group: design
  href: https://artifacts.apis.io/selfbook/vocabulary/selfbook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selfbook-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/selfbook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/selfbook/asyncapi/selfbook-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/selfbook-webhooks.yml
- group: design
  href: https://artifacts.apis.io/selfbook/data-model/selfbook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/selfbook-data-model.yml
- group: operate
  href: https://artifacts.apis.io/selfbook/changelog/selfbook-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/selfbook-changelog.yml
- group: auth
  href: https://artifacts.apis.io/selfbook/authentication/selfbook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/selfbook-authentication.yml
- group: design
  href: https://artifacts.apis.io/selfbook/errors/selfbook-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/selfbook-problem-types.yml
- group: design
  href: https://artifacts.apis.io/selfbook/conformance/selfbook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selfbook-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selfbook/llms/selfbook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selfbook-llms.txt
- group: other
  href: https://artifacts.apis.io/selfbook/a2a/selfbook-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/selfbook-a2a.yml
- group: agent
  href: https://artifacts.apis.io/selfbook/well-known/selfbook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/selfbook-well-known.yml
- group: other
  href: https://artifacts.apis.io/selfbook/hosts/selfbook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/selfbook-hosts.yml
- group: other
  href: https://artifacts.apis.io/selfbook/vendors/selfbook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/selfbook-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.selfbook.com/
- group: company
  title: ''
  type: Newsroom
  url: https://selfbook.com/info-hub/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.selfbook.com/api-reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.selfbook.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.selfbook.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Selfbook
- group: auth
  href: https://artifacts.apis.io/selfbook/security/selfbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selfbook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selfbook.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://selfbook.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://selfbook.com/legal/privacy-policy
created: '2026-12-17'
description: Selfbook revolutionizes hotel bookings and payments from the inside out, offering a simple user experience for guests and hoteliers. It distributes private rates across high‑intent channels, leveraging AI‑driven search to expand direct distribution while maintaining brand control, security, and compliance.
image: https://cdn.sanity.io/images/7qfpa8vn/production/731360baef9eee0d9083d486041228b2b010636f-1200x630.jpg?w=1200&h=630&auto=format
json_schemas:
- name: CreateReservationRequest
  property_count: 9
  slug: selfbook-create-reservation-request
- name: Destination
  property_count: 9
  slug: selfbook-destination
- name: Hotel
  property_count: 27
  slug: selfbook-hotel
- name: HotelSearchResult
  property_count: 20
  slug: selfbook-hotel-search-result
- name: Reservation
  property_count: 11
  slug: selfbook-reservation
jsonld:
- class_count: 6
  name: Selfbook Context
  property_count: 57
  slug: selfbook-context
layout: provider
modified: '2026-12-17'
name: Selfbook
nav: Providers
network: true
overview: 'Selfbook publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Rest API. Tagged areas include Company, Hotels, Payments, Artificial Intelligence, and Distribution.


  The Selfbook catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Selfbook''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Selfbook API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: selfbook-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 19.5
      score: 17.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Selfbook Authentication
  slug: selfbook-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Selfbook Domain Security
  slug: selfbook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: selfbook-create-reservation
  slug: selfbook-create-reservation
  url: https://artifacts.apis.io/selfbook/skills/selfbook-create-reservation.md
slug: selfbook
tags:
- Company
- Hotels
- Payments
- Artificial Intelligence
- Distribution
website: https://selfbook.com
---
