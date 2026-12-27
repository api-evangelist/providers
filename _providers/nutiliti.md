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
    pagination_ratio: false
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Nutiliti Agentic Access
  operation_count: 32
  slug: nutiliti-agentic-access
  summary_line: 32 operations · 10 acting
api_count: 1
apis:
- baseURL: https://sandbox.nutiliti.com
  baseurl_source: declared
  description: Retrieve a tenant's bills and the details of an individual bill.
  name: Nutiliti Bills API
  slug: nutiliti-bills-api
- baseURL: https://sandbox.nutiliti.com
  baseurl_source: declared
  description: List the houses in your organization and the utility accounts on each.
  name: Nutiliti Houses API
  slug: nutiliti-houses-api
- baseURL: https://sandbox.nutiliti.com
  baseurl_source: declared
  description: Pull reconciliation reports across your organization's bills and payments.
  name: Nutiliti Reports API
  slug: nutiliti-reports-api
- baseURL: https://sandbox.nutiliti.com
  baseurl_source: declared
  description: Provision isolated sandbox environments seeded with sample data for testing.
  name: Nutiliti Sandbox API
  slug: nutiliti-sandbox-api
- baseURL: https://sandbox.nutiliti.com
  baseurl_source: declared
  description: Look up utility accounts and schedule them for immediate activation.
  name: Nutiliti Utility Accounts API
  slug: nutiliti-utility-accounts-api
- baseURL: https://sandbox.nutiliti.com
  baseurl_source: declared
  description: Manage the endpoints that receive your organization's webhook events.
  name: Nutiliti Webhook Endpoints API
  slug: nutiliti-webhook-endpoints-api
- baseURL: https://sandbox.nutiliti.com
  baseurl_source: declared
  description: Fire mock webhook events against your endpoints (sandbox only).
  name: Nutiliti Webhook Events API
  slug: nutiliti-webhook-events-api
artifact_total: 21
asyncapis:
- description: ''
  name: Nutiliti Webhooks
  slug: nutiliti-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nutiliti/agentic-access/nutiliti-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nutiliti-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nutiliti/rules/nutiliti-rules.yml
  title: ''
  type: Spectral
  url: rules/nutiliti-rules.yml
- group: design
  href: https://artifacts.apis.io/nutiliti/json-ld/nutiliti-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nutiliti-context.jsonld
- group: design
  href: https://artifacts.apis.io/nutiliti/vocabulary/nutiliti-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nutiliti-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nutiliti/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nutiliti/asyncapi/nutiliti-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nutiliti-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nutiliti/data-model/nutiliti-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nutiliti-data-model.yml
- group: design
  href: https://artifacts.apis.io/nutiliti/errors/nutiliti-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nutiliti-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nutiliti/conformance/nutiliti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nutiliti-conformance.yml
- group: other
  href: https://artifacts.apis.io/nutiliti/hosts/nutiliti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nutiliti-hosts.yml
- group: other
  href: https://artifacts.apis.io/nutiliti/vendors/nutiliti-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nutiliti-vendors.yml
- group: build
  href: https://artifacts.apis.io/nutiliti/packages/nutiliti-packages.yml
  title: ''
  type: SDKs
  url: packages/nutiliti-packages.yml
- group: build
  href: https://artifacts.apis.io/nutiliti/packages/nutiliti-packages.yml
  title: ''
  type: Packages
  url: packages/nutiliti-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutiliti.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutiliti.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nutiliti
- group: auth
  href: https://artifacts.apis.io/nutiliti/authentication/nutiliti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nutiliti-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nutiliti/security/nutiliti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutiliti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nutiliti.com/
created: '2026-12-17'
description: Nutiliti provides a utility management platform for property managers, offering seamless activation and deactivation of services, full‑service bill management, accounting reconciliation, and real‑time data transparency via a comprehensive REST API. The solution helps reduce vacancy days, boost NOI, and streamline tenant billing and collections with dedicated support and customizable endpoints.
image: https://cdn.prod.website-files.com/685d9a75c5685d67a5d3120b/6860270c7cba21c40df8c7d8_social-graph.jpg
json_schemas:
- name: ActivateNowBody
  property_count: 3
  slug: nutiliti-activate-now-body
- name: AddEndpointBody
  property_count: 3
  slug: nutiliti-add-endpoint-body
- name: ApiSuccessResponse_ReconciliationReportResponse-Array_
  property_count: 4
  slug: nutiliti-api-success-response-reconciliation-report-response-array
- name: ApiSuccessResponse_UtilityAccountUpdatedDataPayload-Array_
  property_count: 4
  slug: nutiliti-api-success-response-utility-account-updated-data-payload-array
- name: Partial_BillAvailablePayload_
  property_count: 12
  slug: nutiliti-partial-bill-available-payload
- name: Partial_UtilityAccountUpdatedDataPayload_
  property_count: 17
  slug: nutiliti-partial-utility-account-updated-data-payload
jsonld:
- class_count: 46
  name: Nutiliti Context
  property_count: 124
  slug: nutiliti-context
layout: provider
modified: '2026-12-17'
name: Nutiliti
nav: Providers
network: true
overview: 'Nutiliti publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bills API, Houses API, Reports API, and 4 more. Tagged areas include Company, Utility Management, Property Management, Billing, and Real-Time Data.


  The Nutiliti catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nutiliti''s developer surface includes authentication and 18 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Nutiliti API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 2
  slug: nutiliti-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 13.2
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 20.3
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nutiliti Authentication
  slug: nutiliti-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nutiliti Domain Security
  slug: nutiliti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: nutiliti-fire-webhook-events
  slug: nutiliti-fire-webhook-events
  url: https://artifacts.apis.io/nutiliti/skills/nutiliti-fire-webhook-events.md
- name: nutiliti-webhook-endpoints-manage
  slug: nutiliti-webhook-endpoints-manage
  url: https://artifacts.apis.io/nutiliti/skills/nutiliti-webhook-endpoints-manage.md
slug: nutiliti
tags:
- Company
- Utility Management
- Property Management
- Billing
- Real-Time Data
website: https://www.nutiliti.com/
---
