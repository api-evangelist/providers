---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: SimpleDock Agentic Access
  operation_count: 39
  slug: simpledock-ai-agentic-access
  summary_line: 39 operations · 23 acting
api_count: 1
apis:
- baseURL: https://simpledock.ai/api/v1
  baseurl_source: declared
  description: 'For AI agents whose person has no account: create one, set it up, and have the person confirm their email. The full procedure is at /auth.md.'
  name: SimpleDock Agent signup API
  slug: simpledock-ai-agent-signup-api
- baseURL: https://simpledock.ai/api/v1
  baseurl_source: declared
  description: Per-location summaries
  name: SimpleDock Analytics API
  slug: simpledock-ai-analytics-api
- baseURL: https://simpledock.ai/api/v1
  baseurl_source: declared
  description: Create and manage appointments
  name: SimpleDock Appointments API
  slug: simpledock-ai-appointments-api
- baseURL: https://simpledock.ai/api/v1
  baseurl_source: declared
  description: Bookable time slots
  name: SimpleDock Availability API
  slug: simpledock-ai-availability-api
- baseURL: https://simpledock.ai/api/v1
  baseurl_source: declared
  description: Locations, doors, types, and hours
  name: SimpleDock Locations API
  slug: simpledock-ai-locations-api
- baseURL: https://simpledock.ai/api/v1
  baseurl_source: declared
  description: For a platform that manages organizations for its customers. SimpleDock issues platform credentials (`sd_plat_…`). They are not self-serve. A platform creates organizations, or an organization owner l
  name: SimpleDock Platform API
  slug: simpledock-ai-platform-api
- baseURL: https://simpledock.ai/api/v1
  baseurl_source: declared
  description: 'Unauthenticated endpoints. Safe for agents with no API key: service status, a facility''s public booking details, and its open slots by date. Rate limited to 60 requests per minute per IP (best-effort,'
  name: SimpleDock Public API
  slug: simpledock-ai-public-api
- baseURL: https://simpledock.ai/api/v1
  baseurl_source: declared
  description: Appointment events sent to your URL
  name: SimpleDock Webhooks API
  slug: simpledock-ai-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Simpledock Ai Webhooks
  slug: simpledock-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/simpledock-ai/capabilities/simpledock-ai-capability-edges.yml
  title: SimpleDock Business Capability Map
  type: CapabilityMap
  url: capabilities/simpledock-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simpledock-ai/agentic-access/simpledock-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simpledock-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/simpledock-ai/plans/simpledock-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simpledock-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/rules/simpledock-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/simpledock-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/json-ld/simpledock-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simpledock-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/simpledock-ai/vocabulary/simpledock-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simpledock-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simpledock-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/asyncapi/simpledock-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simpledock-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/data-model/simpledock-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simpledock-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/simpledock-ai/changelog/simpledock-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simpledock-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/conventions/simpledock-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/simpledock-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/conventions/simpledock-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simpledock-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/simpledock-ai/authentication/simpledock-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simpledock-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/simpledock-ai/lifecycle/simpledock-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/simpledock-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/lifecycle/simpledock-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simpledock-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/errors/simpledock-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simpledock-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simpledock-ai/conformance/simpledock-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simpledock-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simpledock-ai/llms/simpledock-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpledock-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/simpledock-ai/well-known/simpledock-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simpledock-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/simpledock-ai/hosts/simpledock-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simpledock-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/simpledock-ai/vendors/simpledock-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simpledock-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simpledock.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simpledock.ai/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://simpledock.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://simpledock.ai/changelog
- group: auth
  href: https://artifacts.apis.io/simpledock-ai/security/simpledock-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpledock-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simpledock.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://simpledock.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://simpledock.ai/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://simpledock.ai/developers
- group: operate
  title: ''
  type: Support
  url: https://simpledock.ai/help
- group: commercial
  title: ''
  type: Pricing
  url: https://simpledock.ai/pricing
created: '2026-11-24'
description: SimpleDock provides dock appointment scheduling software that enables warehouses and logistics facilities to create shareable booking links for carriers. The platform eliminates the need for carrier logins, phone calls, and spreadsheets by allowing carriers to book available dock times directly via a simple link. Features include AI assistants, integrations with Google Calendar, Slack, Zapier, and custom webhooks, as well as a REST API and Model Context Protocol (MCP) server for programmatic access. SimpleDock targets receiving managers, warehouse supervisors, and 3PL operators, offering a free tier for a single location and paid plans for multiple sites and advanced analytics.
image: https://simpledock.ai/opengraph-image
json_schemas:
- name: AgentSignupResult
  property_count: 11
  slug: simpledock-ai-agent-signup-result
- name: Appointment
  property_count: 33
  slug: simpledock-ai-appointment
- name: CreateAppointment
  property_count: 20
  slug: simpledock-ai-create-appointment
- name: Location
  property_count: 19
  slug: simpledock-ai-location
- name: PatchAppointment
  property_count: 14
  slug: simpledock-ai-patch-appointment
- name: PatchLocation
  property_count: 17
  slug: simpledock-ai-patch-location
jsonld:
- class_count: 31
  name: Simpledock Ai Context
  property_count: 116
  slug: simpledock-ai-context
layout: provider
modified: '2026-11-24'
name: SimpleDock
nav: Providers
network: true
overview: 'SimpleDock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent signup API, Analytics API, Appointments API, and 5 more. Tagged areas include Dock Scheduling, Logistics, Warehouse, and AI Assistant.


  The SimpleDock catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SimpleDock''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 25 more developer resources.'
plans:
- name: SimpleDock Plans Pricing
  plan_count: 2
  slug: simpledock-ai-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: SimpleDock API Rules
  rule_count: 75
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 9
  slug: simpledock-ai-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 45.9
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SimpleDock Authentication
  slug: simpledock-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SimpleDock Domain Security
  slug: simpledock-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: simpledock-ai-create-location
  slug: simpledock-ai-create-location
  url: https://artifacts.apis.io/simpledock-ai/skills/simpledock-ai-create-location.md
slug: simpledock-ai
tags:
- Dock Scheduling
- Logistics
- Warehouse
- AI Assistant
website: https://simpledock.ai/
---
