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
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: EliseAI Agentic Access
  operation_count: 31
  slug: eliseai-agentic-access
  summary_line: 31 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The Maintenance API from EliseAI, for maintenance.
  name: EliseAI Maintenance API
  slug: eliseai-maintenance-api
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The Properties v2 API from EliseAI, for properties v2.
  name: EliseAI Properties v2 API
  slug: eliseai-properties-v2-api
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The Property API from EliseAI, for property.
  name: EliseAI Property API
  slug: eliseai-property-api
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The Prospect API from EliseAI, for prospect.
  name: EliseAI Prospect API
  slug: eliseai-prospect-api
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The support API from EliseAI, for support.
  name: EliseAI Support API
  slug: eliseai-support-api
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The Units v2 API from EliseAI, for units v2.
  name: EliseAI Units v2 API
  slug: eliseai-units-v2-api
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The Workflows API from EliseAI, for workflows.
  name: EliseAI Workflows API
  slug: eliseai-workflows-api
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The Calendar API from EliseAI, for calendar.
  name: EliseAI Calendar API
  slug: eliseai-calendar-api
- baseURL: https://api.eliseai.com
  baseurl_source: declared
  description: The Identity Verification API from EliseAI, for identity verification.
  name: EliseAI Identity Verification API
  slug: eliseai-identity-verification-api
artifact_total: 24
asyncapis:
- description: ''
  name: Eliseai Webhooks
  slug: eliseai-webhooks
common:
- group: build
  href: https://artifacts.apis.io/eliseai/packages/eliseai-packages.yml
  title: ''
  type: SDKs
  url: packages/eliseai-packages.yml
- group: build
  href: https://artifacts.apis.io/eliseai/packages/eliseai-packages.yml
  title: ''
  type: Packages
  url: packages/eliseai-packages.yml
- group: agent
  href: https://artifacts.apis.io/eliseai/agentic-access/eliseai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eliseai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eliseai/rules/eliseai-rules.yml
  title: ''
  type: Spectral
  url: rules/eliseai-rules.yml
- group: design
  href: https://artifacts.apis.io/eliseai/json-ld/eliseai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eliseai-context.jsonld
- group: design
  href: https://artifacts.apis.io/eliseai/vocabulary/eliseai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eliseai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eliseai/asyncapi/eliseai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eliseai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/eliseai/data-model/eliseai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eliseai-data-model.yml
- group: design
  href: https://artifacts.apis.io/eliseai/errors/eliseai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eliseai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eliseai/conformance/eliseai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eliseai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eliseai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/eliseai/llms/eliseai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eliseai-llms.txt
- group: other
  href: https://artifacts.apis.io/eliseai/hosts/eliseai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eliseai-hosts.yml
- group: build
  href: https://artifacts.apis.io/eliseai/integrations/eliseai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eliseai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eliseai/vendors/eliseai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eliseai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://eliseai.com/sandbox/vimeo-live
- group: company
  title: ''
  type: Newsroom
  url: https://eliseai.com/newsroom
- group: auth
  href: https://artifacts.apis.io/eliseai/security/eliseai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eliseai-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://eliseai.com/
- group: operate
  title: ''
  type: Support
  url: https://support.meetelise.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://eliseai.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.meetelise.com/
- group: start
  title: ''
  type: SignUp
  url: https://eliseai.com/oneai/book-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eliseai.com/policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eliseai.com/
- group: auth
  title: SOC 2 Type II, HIPAA, GDPR
  type: Compliance
  url: https://trust.eliseai.com/
- group: auth
  href: https://artifacts.apis.io/eliseai/authentication/eliseai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eliseai-authentication.yml
- group: other
  href: https://artifacts.apis.io/eliseai/authentication/eliseai-authentication.yml
  title: ''
  type: OpenIDConnect
  url: authentication/eliseai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eliseai/scopes/eliseai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eliseai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/eliseai/well-known/eliseai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eliseai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/eliseai/security/eliseai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eliseai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/eliseai/privacy/eliseai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eliseai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eliseai/compliance/eliseai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eliseai-compliance.yml
created: '2026-07-17'
description: EliseAI is an agentic AI platform that automates communications and operations for the housing and healthcare industries. For property management it offers LeasingAI, ResidentAI, EliseCRM, VoiceAI, AI-guided tours, and automation for maintenance, renewals, move-in, delinquency, lease audits and fee transparency across SMS, email, chat and voice channels. For healthcare, its HealthAI automates patient scheduling, intake and communication with HIPAA and SOC 2 Type II compliance. Elise integrates with leading PMS, CRM, EHR and RCM systems. API and integration access is provisioned through the EliseAI developer portal; the company does not publish a self-serve public OpenAPI. This profile was surfaced as a venture portfolio company and enriched by the API Evangelist pipeline.
image: https://cdn.prod.website-files.com/63cc1eef179b054a9306598d/63cc1eef179b051c8e0659d0_EliseAI.svg
json_schemas:
- name: CreateProspectRequest
  property_count: 25
  slug: eliseai-create-prospect-request
- name: CreateWorkOrderRequest
  property_count: 14
  slug: eliseai-create-work-order-request
- name: MaintenanceWorkOrder
  property_count: 31
  slug: eliseai-maintenance-work-order
- name: Property
  property_count: 10
  slug: eliseai-property
- name: Resident
  property_count: 11
  slug: eliseai-resident
- name: UnitV2
  property_count: 19
  slug: eliseai-unit-v2
jsonld:
- class_count: 120
  name: Eliseai Context
  property_count: 275
  slug: eliseai-context
layout: provider
modified: '2026-07-19'
name: EliseAI
nav: Providers
network: true
overview: 'EliseAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Maintenance API, Properties v2 API, Property API, and 6 more. Tagged areas include Company, Artificial Intelligence, Conversational AI, Property Management, and Real Estate.


  The EliseAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  EliseAI''s developer surface includes sandbox, support, engineering blog, signup flow, authentication, and 28 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: EliseAI API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: eliseai-rules
scopes:
- name: EliseAI Scopes
  scope_count: 14
  slug: eliseai-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 12.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.24
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eliseai/eliseai-2026-10-11T185647.png
security:
- kind: authentication
  name: EliseAI Authentication
  slug: eliseai-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: EliseAI Domain Security
  slug: eliseai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: EliseAI Trust Center
  slug: eliseai-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: get-prospect
  slug: eliseai-get-prospect
  url: https://artifacts.apis.io/eliseai/skills/eliseai-get-prospect.md
slug: eliseai
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Property Management
- Real Estate
- Healthcare
- Leasing
- Voice AI
- Automation
- CRM
website: https://eliseai.com/
---
