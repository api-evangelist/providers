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
  band: agent-native
  dimensions:
    agent_card: flavored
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Agentbookable Agentic Access
  operation_count: 11
  slug: agentbookable-com-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://agentbookable.com
  baseurl_source: declared
  description: Live slot lookup
  name: Agentbookable Availability API
  slug: agentbookable-com-availability-api
- baseURL: https://agentbookable.com
  baseurl_source: declared
  description: Create and inspect bookings
  name: Agentbookable Bookings API
  slug: agentbookable-com-bookings-api
- baseURL: https://agentbookable.com
  baseurl_source: declared
  conformant_ops: 2
  description: Find businesses and read their capabilities
  name: Agentbookable Discovery API
  slug: agentbookable-com-discovery-api
- baseURL: https://agentbookable.com
  baseurl_source: declared
  description: User-authorization records for consequential actions
  name: Agentbookable Mandates API
  slug: agentbookable-com-mandates-api
- baseURL: https://agentbookable.com
  baseurl_source: declared
  conformant_ops: 1
  description: List bookable services and their requirements
  name: Agentbookable Services API
  slug: agentbookable-com-services-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/agentbookable-com/capabilities/agentbookable-com-capability-edges.yml
  title: Agentbookable Business Capability Map
  type: CapabilityMap
  url: capabilities/agentbookable-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentbookable-com/agentic-access/agentbookable-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentbookable-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentbookable-com/rules/agentbookable-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentbookable-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentbookable-com/json-ld/agentbookable-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentbookable-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentbookable-com/vocabulary/agentbookable-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentbookable-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentbookable-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentbookable-com/data-model/agentbookable-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentbookable-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentbookable-com/conventions/agentbookable-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentbookable-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentbookable-com/conventions/agentbookable-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentbookable-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentbookable-com/authentication/agentbookable-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentbookable-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentbookable-com/errors/agentbookable-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentbookable-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentbookable-com/conformance/agentbookable-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentbookable-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentbookable-com/llms/agentbookable-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentbookable-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agentbookable-com/a2a/agentbookable-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentbookable-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentbookable-com/mcp/agentbookable-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentbookable-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentbookable-com/mcp/agentbookable-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentbookable-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/agentbookable-com/hosts/agentbookable-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentbookable-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentbookable.com/terms
- group: operate
  title: ''
  type: Support
  url: https://agentbookable.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentbookable.com/privacy
- group: auth
  href: https://artifacts.apis.io/agentbookable-com/security/agentbookable-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentbookable-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentbookable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agentbookable.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agentbookable.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://agentbookable.com/onboard
- group: commercial
  href: https://artifacts.apis.io/agentbookable-com/terms/agentbookable-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentbookable-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentbookable-com/privacy/agentbookable-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentbookable-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentbookable-com/eligibility/agentbookable-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentbookable-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentbookable-com/ai-preferences/agentbookable-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentbookable-com-ai-preferences.yml
created: '2026-10-31'
description: Agentbookable provides a booking layer that connects AI assistants with existing business scheduling systems. It enables AI-driven customers to discover businesses, check live availability, and book appointments directly through calendars like Cal.com, Calendly, Google Calendar, and others. The platform acts as a secure intermediary, requiring user consent before finalizing bookings, and supports a range of services without replacing existing software. By integrating with popular booking tools, Agentbookable helps businesses become bookable by AI without complex setup.
image: https://agentbookable.com/logo.png
json_schemas:
- name: AvailabilityResult
  property_count: 3
  slug: agentbookable-com-availability-result
- name: BookingCreate
  property_count: 8
  slug: agentbookable-com-booking-create
- name: BookingDraft
  property_count: 12
  slug: agentbookable-com-booking-draft
- name: Booking
  property_count: 12
  slug: agentbookable-com-booking
- name: Business
  property_count: 9
  slug: agentbookable-com-business
- name: ConsentCreate
  property_count: 3
  slug: agentbookable-com-consent-create
- name: MandateCreate
  property_count: 5
  slug: agentbookable-com-mandate-create
- name: Service
  property_count: 8
  slug: agentbookable-com-service
jsonld:
- class_count: 16
  name: Agentbookable Com Context
  property_count: 54
  slug: agentbookable-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentbookable.com.
  name: Agentbookable MCP Server
  slug: agentbookable-com-mcp-yml
modified: '2026-10-31'
name: Agentbookable
nav: Providers
network: true
overview: 'Agentbookable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Availability API, Bookings API, Discovery API, and 2 more. Tagged areas include Booking, Artificial Intelligence, Scheduling, Integration, and Automation.


  The Agentbookable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agentbookable''s developer surface includes authentication, support, documentation, API reference, getting-started guide, and 24 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Agentbookable API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: agentbookable-com-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentbookable-com/agentbookable-com-2026-12-08T091603.png
security:
- kind: authentication
  name: Agentbookable Authentication
  slug: agentbookable-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agentbookable Domain Security
  slug: agentbookable-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: booking-flow
  slug: booking-flow
  url: https://artifacts.apis.io/agentbookable-com/skills/booking-flow.md
slug: agentbookable-com
tags:
- Booking
- Artificial Intelligence
- Scheduling
- Integration
- Automation
- Company
website: https://agentbookable.com/
---
