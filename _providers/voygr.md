---
access_model:
  confidence: high
  label: Self-Service
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://api.voygr.tech/account
  - https://api.voygr.tech/checkout/packs
  - https://api.voygr.tech/v1/pricing
  - https://api.voygr.tech/docs/authentication/
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 75.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: VOYGR Agentic Access
  operation_count: 29
  slug: voygr-agentic-access
  summary_line: 29 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.voygr.tech
  baseurl_source: declared
  description: Checks and enriches business records. Validation takes a business name and address and reports whether the place exists there and whether it is open or closed. Enrichment returns the attributes you as
  name: VOYGR Places API
  phrasing_intents:
  - id: get_usage_v1_usage_get
    intent: Check API usage and quota
    question: How much of my API quota have I used?
  phrasing_ops: 1
  slug: voygr-core-api
- baseURL: https://api.voygr.tech
  baseurl_source: declared
  description: Outbound phone calls to businesses made by an AI voice agent. Send a phone number and a plain-language brief; the agent places the call, works through menus and hold, and returns a structured outcome,
  name: VOYGR PlaceCall API
  phrasing_intents:
  - id: list_calls
    intent: List my outbound calls
    question: What outbound calls have I placed recently?
  - id: get_call
    intent: Get a call's full details
    question: What happened during a specific call, including the full transcript?
  - id: get_call_events
    intent: Poll a call's event log
    question: Can I read the event log of a call as server-sent events?
  - id: get_me
    intent: Check my identity and quota
    question: Who am I authenticated as, and what quota do I have?
  - id: answer_call
    intent: Answer a mid-call question
    question: How do I answer a question the agent asked during a call?
  - id: cancel_call
    intent: Cancel a queued or active call
    question: Can I cancel a call that is still queued or in progress?
  phrasing_ops: 6
  slug: voygr-calls-api
- baseURL: https://api.voygr.tech
  baseurl_source: declared
  description: Lets one VOYGR API key serve many of your own users. Create a sub-account per user, name it on that user's requests with the X-Sub-Account header, cap it separately and read its usage. Requests draw o
  name: VOYGR Sub-Accounts API
  slug: voygr-sub-accounts-api
artifact_total: 39
asyncapis:
- description: ''
  name: Voygr Webhooks
  slug: voygr-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/voygr/agentic-access/voygr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voygr-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/voygr/finops/voygr-finops.yml
  title: ''
  type: FinOps
  url: finops/voygr-finops.yml
- group: design
  href: https://artifacts.apis.io/voygr/rules/voygr-rules.yml
  title: ''
  type: Spectral
  url: rules/voygr-rules.yml
- group: design
  href: https://artifacts.apis.io/voygr/json-ld/voygr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voygr-context.jsonld
- group: design
  href: https://artifacts.apis.io/voygr/vocabulary/voygr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voygr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/voygr/data-model/voygr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voygr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/voygr/changelog/voygr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voygr-changelog.yml
- group: design
  href: https://artifacts.apis.io/voygr/conventions/voygr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/voygr-conventions.yml
- group: design
  href: https://artifacts.apis.io/voygr/conventions/voygr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voygr-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oneleet.com/voygr
- group: auth
  href: https://artifacts.apis.io/voygr/security/voygr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voygr-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/voygr-tech/placecall/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/voygr/security/voygr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voygr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voygr/authentication/voygr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voygr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voygr/scopes/voygr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/voygr-scopes.yml
- group: design
  href: https://artifacts.apis.io/voygr/errors/voygr-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/voygr-error-codes.yml
- group: design
  href: https://artifacts.apis.io/voygr/errors/voygr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voygr-problem-types.yml
- group: build
  href: https://artifacts.apis.io/voygr/mcp/voygr-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/voygr-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/voygr/hosts/voygr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voygr-hosts.yml
- group: build
  href: https://artifacts.apis.io/voygr/integrations/voygr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voygr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voygr/vendors/voygr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voygr-vendors.yml
- group: agent
  href: https://artifacts.apis.io/voygr/mcp/voygr-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/voygr-hosted-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://voygr.tech/blog/
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/voygr-tech/dev-tools/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://voygr.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.voygr.tech/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://api.voygr.tech/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.voygr.tech/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.voygr.tech/docs/
- group: start
  title: ''
  type: SignUp
  url: https://api.voygr.tech/account
- group: commercial
  title: ''
  type: Pricing
  url: https://api.voygr.tech/account
- group: commercial
  href: https://artifacts.apis.io/voygr/plans/voygr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voygr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/voygr/rate-limits/voygr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voygr-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@voygr.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voygr-tech
- group: build
  href: https://artifacts.apis.io/voygr/packages/voygr-packages.yml
  title: ''
  type: SDKs
  url: packages/voygr-packages.yml
- group: build
  href: https://artifacts.apis.io/voygr/packages/voygr-packages.yml
  title: ''
  type: Packages
  url: packages/voygr-packages.yml
- group: build
  href: https://artifacts.apis.io/voygr/cli/voygr-cli.yml
  title: ''
  type: CLI
  url: cli/voygr-cli.yml
- group: agent
  href: https://artifacts.apis.io/voygr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/voygr/llms/voygr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voygr-llms.txt
- group: design
  href: https://artifacts.apis.io/voygr/lifecycle/voygr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voygr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voygr/conformance/voygr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voygr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/voygr/security/voygr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voygr-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voygr.tech/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voygr.tech/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voygr.tech/terms-api
- group: commercial
  href: https://artifacts.apis.io/voygr/terms/voygr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voygr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voygr/privacy/voygr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voygr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voygr/eligibility/voygr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voygr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voygr/ai-preferences/voygr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voygr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/voygr/data-license/voygr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voygr-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/voygr-tech/placecall
- group: auth
  title: ''
  type: Authentication
  url: https://api.voygr.tech/docs/authentication/
- group: operate
  title: ''
  type: ChangeLog
  url: https://voygr.tech/placecall/changelog/
- group: operate
  title: ''
  type: Deprecation
  url: https://api.voygr.tech/docs/placecall/deprecations/
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/voygr-tech/prospecting
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://voygr.tech/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://voygr.tech/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.voygr.tech/
created: '2026-07-17'
description: VOYGR sells place data and phone calls to businesses as APIs for applications and AI agents. The Places API checks whether a business exists at an address and whether it is open or closed, and fills in details such as phone, website, opening hours, owners and custom research fields, one place at a time or as bulk jobs. VOYGR Prospecting, available as a web app and a remote MCP server, searches and counts US local businesses by city and category, saves them as lists and exports them to CSV. PlaceCall places phone calls to businesses with an AI voice agent and returns a structured outcome with a transcript. The REST APIs share one self-serve API key and one prepaid credit balance. VOYGR Tech, Inc. is a Y Combinator (Winter 2026) company based in San Francisco.
finops:
- has_sources: true
  method: derived
  name: VOYGR Finops
  primary_unit: call that gets an answer, a refusal or a booking
  service_category: ''
  slug: voygr-finops
  template: false
image: https://framerusercontent.com/images/AwhsRnVKsS6stDyzf60Vzj7jew.png
json_schemas:
- name: CallCreateRequest
  property_count: 10
  slug: voygr-call-create-request
- name: CallDetailDTO
  property_count: 41
  slug: voygr-call-detail-dto
- name: CallDTO
  property_count: 35
  slug: voygr-call-dto
- name: CreateSubAccountRequest
  property_count: 2
  slug: voygr-create-sub-account-request
- name: MeDTO
  property_count: 20
  slug: voygr-me-dto
- name: PartnerUsage
  property_count: 4
  slug: voygr-partner-usage
- name: POIEnrichResponse
  property_count: 12
  slug: voygr-poienrich-response
- name: POIValidateResponse
  property_count: 10
  slug: voygr-poivalidate-response
- name: PricingCard
  property_count: 7
  slug: voygr-pricing-card
- name: QueuedCallResponse
  property_count: 8
  slug: voygr-queued-call-response
- name: SetWebhookRequest
  property_count: 3
  slug: voygr-set-webhook-request
- name: SignupRequest
  property_count: 18
  slug: voygr-signup-request
- name: SubAccountList
  property_count: 2
  slug: voygr-sub-account-list
- name: SubAccount
  property_count: 5
  slug: voygr-sub-account
- name: SubAccountUsage
  property_count: 7
  slug: voygr-sub-account-usage
- name: UnifiedEnrichRequest
  property_count: 25
  slug: voygr-unified-enrich-request
- name: UpdateSubAccountRequest
  property_count: 2
  slug: voygr-update-sub-account-request
- name: UsageResponse
  property_count: 31
  slug: voygr-usage-response
jsonld:
- class_count: 92
  name: Voygr Context
  property_count: 335
  slug: voygr-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.voygr.tech over streamable HTTP requiring OAuth; 13 tools listed.
  name: VOYGR MCP Server
  slug: io-github-voygr-tech-prospecting
- description: Remote MCP server at api.voygr.tech over streamable HTTP requiring OAuth; 6 tools listed.
  name: VOYGR MCP Server
  slug: io-github-voygr-tech-placecall
modified: '2026-12-25'
name: VOYGR
nav: Providers
network: true
overview: 'VOYGR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Places API, PlaceCall API, and Sub-Accounts API. Tagged areas include Company, Location Intelligence, POI, Data Enrichment, and Data Validation.


  The VOYGR catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  VOYGR''s developer surface includes changelog, authentication, engineering blog, documentation, API reference, getting-started guide, signup flow, and 52 more developer resources.'
plans:
- name: VOYGR Plans Pricing
  plan_count: 6
  slug: voygr-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 9
  name: VOYGR Rate Limits
  slug: voygr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: VOYGR API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 10
  slug: voygr-rules
scopes:
- name: VOYGR Scopes
  scope_count: 3
  slug: voygr-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 81.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.31
      facet: regulatory
      mean: 17.9
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 73.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.83
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 24.8
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/voygr/voygr-2026-08-17T082827.png
security:
- kind: authentication
  name: VOYGR Authentication
  slug: voygr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: VOYGR Domain Security
  slug: voygr-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VOYGR Vulnerability Disclosure
  slug: voygr-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: VOYGR Trust Center
  slug: voygr-trust-center
  summary_line: SOC 2 Type 1
skill_count: 4
skills:
- name: callwright
  slug: voygr-callwright
  url: https://artifacts.apis.io/voygr/skills/voygr-callwright.md
- name: voygr-placecall-agents
  slug: voygr-placecall-AGENTS
  url: https://artifacts.apis.io/voygr/skills/voygr-placecall-AGENTS.md
- name: placecall
  slug: voygr-placecall
  url: https://artifacts.apis.io/voygr/skills/voygr-placecall.md
- name: prospecting
  slug: voygr-prospecting
  url: https://artifacts.apis.io/voygr/skills/voygr-prospecting.md
slug: voygr
tags:
- Company
- Location Intelligence
- POI
- Data Enrichment
- Data Validation
- Geospatial
- Places
- AI Agents
- Agent Skills
- Voice AI
- Telephony
- Outbound Calls
- Business Validation
- Y Combinator
- Lead Generation
- MCP
website: https://voygr.tech/
---
