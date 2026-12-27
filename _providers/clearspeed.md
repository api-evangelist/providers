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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Clearspeed Agentic Access
  operation_count: 4
  slug: clearspeed-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.us.clearspeed.com/questionnaire
  baseurl_source: declared
  description: The Clearspeed Integration API API from Clearspeed — 0 operation(s) for clearspeed integration api.
  name: Clearspeed Clearspeed Integration API
  slug: clearspeed-clearspeed-integration-api-api
- baseURL: https://api.us.clearspeed.com/questionnaire
  baseurl_source: declared
  description: The Participant API from Clearspeed — 2 operation(s) for participant.
  name: Clearspeed Participant API
  phrasing_intents:
  - id: postV1Participant
    intent: Add a participant to a questionnaire
    question: How do I add a new participant to a questionnaire?
  - id: putV1ParticipantByParticipantId
    intent: Record a participant's outcome
    question: How do I mark a participant as interviewed or dropped out?
  phrasing_ops: 2
  slug: clearspeed-participant-api
- baseURL: https://api.us.clearspeed.com/questionnaire
  baseurl_source: declared
  description: The Tenants API from Clearspeed — 2 operation(s) for tenants.
  name: Clearspeed Tenants API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key for a questionnaire
    question: How do I generate a new API key for an integration to create participants?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key so integrations stop working?
  phrasing_ops: 2
  slug: clearspeed-tenants-api
artifact_total: 14
asyncapis:
- description: ''
  name: Clearspeed Webhooks
  slug: clearspeed-webhooks
collections:
- collection_type: open
  name: Clearspeed Integration  API
  slug: open-clearspeed-default-api
common:
- group: other
  href: https://artifacts.apis.io/clearspeed/capabilities/clearspeed-capability-edges.yml
  title: Clearspeed Business Capability Map
  type: CapabilityMap
  url: capabilities/clearspeed-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearspeed.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clearspeed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clearspeed.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.clearspeed.com/apis/public/integration-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.clearspeed.com/
- group: operate
  title: ''
  type: Support
  url: https://www.clearspeed.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.clearspeed.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.clearspeed.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearspeed.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearspeed.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.clearspeed.com/security-commitment
- group: auth
  href: https://artifacts.apis.io/clearspeed/security/clearspeed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clearspeed-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://compliance.clearspeed.com/
- group: auth
  href: https://artifacts.apis.io/clearspeed/security/clearspeed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clearspeed-vulnerability-disclosure.yml
- group: docs
  href: https://artifacts.apis.io/clearspeed/openapi/_original/clearspeed-integration-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/clearspeed-integration-api-openapi.yml
- group: agent
  href: https://artifacts.apis.io/clearspeed/mcp/clearspeed-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clearspeed-mcp.yml
- group: build
  href: https://artifacts.apis.io/clearspeed/mcp/clearspeed-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clearspeed-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clearspeed/llms/clearspeed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearspeed-llms.txt
- group: agent
  href: https://artifacts.apis.io/clearspeed/well-known/clearspeed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearspeed-well-known.yml
- group: auth
  href: https://artifacts.apis.io/clearspeed/authentication/clearspeed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearspeed-authentication.yml
- group: design
  href: https://artifacts.apis.io/clearspeed/conventions/clearspeed-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clearspeed-conventions.yml
- group: design
  href: https://artifacts.apis.io/clearspeed/errors/clearspeed-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearspeed-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clearspeed/data-model/clearspeed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearspeed-data-model.yml
- group: build
  href: https://artifacts.apis.io/clearspeed/examples/clearspeed-integration-api-examples.yml
  title: ''
  type: Examples
  url: examples/clearspeed-integration-api-examples.yml
- group: other
  href: https://artifacts.apis.io/clearspeed/overlays/clearspeed-integration-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearspeed-integration-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/clearspeed/asyncapi/clearspeed-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clearspeed-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clearspeed/lifecycle/clearspeed-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clearspeed-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clearspeed/conformance/clearspeed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearspeed-conformance.yml
- group: build
  href: https://artifacts.apis.io/clearspeed/packages/clearspeed-packages.yml
  title: ''
  type: Packages
  url: packages/clearspeed-packages.yml
- group: agent
  href: https://artifacts.apis.io/clearspeed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/clearspeed/security/clearspeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearspeed-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clearspeed/agentic-access/clearspeed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clearspeed-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clearspeed/terms/clearspeed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearspeed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearspeed/privacy/clearspeed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearspeed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearspeed/compliance/clearspeed-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clearspeed-compliance.yml
- group: other
  href: https://artifacts.apis.io/clearspeed/eligibility/clearspeed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearspeed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clearspeed/ai-preferences/clearspeed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clearspeed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clearspeed/data-license/clearspeed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearspeed-data-license.yml
created: '2026-08-02'
description: Clearspeed is a voice-based risk assessment company whose AI analyzes involuntary vocal characteristics — tone, cadence, hesitation and stress — in a subject's spoken yes/no answers to produce an objective, language-independent risk indicator without requiring PII. Founded in 2016, it serves insurance claims and underwriting, government and defense vetting, financial services fraud and AML/KYC, plus hiring and vendor screening. Clearspeed exposes the Clearspeed Integration API, a REST contract on regional US and UK hosts that lets customers create participants against a questionnaire, track outcomes, and manage scoped API keys, with assessment results delivered back by webhook rather than polling.
image: https://www.clearspeed.com/opengraph.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.clearspeed.com over HTTP.
  name: Clearspeed Developer Portal MCP server
  slug: clearspeed-developer-portal-mcp-server
modified: '2026-08-04'
name: Clearspeed
nav: Providers
network: true
overview: 'Clearspeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Clearspeed Integration API, Participant API, and Tenants API. Tagged areas include Company, Risk Assessment, Fraud Prevention, Voice Analytics, and Artificial Intelligence.


  The Clearspeed catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Clearspeed''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 32 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Clearspeed API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 2
  slug: clearspeed-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 16.6
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.34
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 63.5
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clearspeed/clearspeed-2026-08-07T163447.png
security:
- kind: authentication
  name: Clearspeed Authentication
  slug: clearspeed-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Clearspeed Domain Security
  slug: clearspeed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clearspeed Vulnerability Disclosure
  slug: clearspeed-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Clearspeed Trust Center
  slug: clearspeed-trust-center
  summary_line: SOC 2 Type 2, ISO 27001:2022, UK Cyber Essentials
skill_count: 2
skills:
- name: Create and rotate Clearspeed API keys
  slug: clearspeed-manage-api-keys
  url: https://artifacts.apis.io/clearspeed/skills/clearspeed-manage-api-keys.md
- name: Screen a participant with Clearspeed and receive the result
  slug: clearspeed-screen-participant-and-receive-result
  url: https://artifacts.apis.io/clearspeed/skills/clearspeed-screen-participant-and-receive-result.md
slug: clearspeed
tags:
- Company
- Risk Assessment
- Fraud Prevention
- Voice Analytics
- Artificial Intelligence
- Insurance
- Identity Verification
- Screening
- Security
website: https://www.clearspeed.com/
---
