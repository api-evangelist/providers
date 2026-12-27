---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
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
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Google Assistant Agentic Access
  operation_count: 6
  slug: google-assistant-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://embeddedassistant.googleapis.com
  baseurl_source: declared
  description: Interact with Google Assistant
  name: Google Assistant API
  phrasing_intents:
  - id: listDeviceModels
    intent: List device models registered to a project
    question: Which device models have been registered to my Google Assistant project?
  - id: createDeviceModel
    intent: Register a new device model
    question: How do I register a new device type for my Assistant project?
  - id: getDeviceModel
    intent: Get a device model by ID
    question: What traits and manifest does a registered device model have?
  - id: deleteDeviceModel
    intent: Delete a device model
    question: How do I remove a device model from my project?
  - id: listDeviceInstances
    intent: List device instances registered to a project
    question: Which physical devices have been registered to my project?
  - id: createDeviceInstance
    intent: Register a new device instance
    question: How do I register a physical device instance for my project?
  phrasing_ops: 6
  slug: google-assistant-assistant-api
- description: Bidirectional streaming gRPC API (google.assistant.embedded.v1alpha2.EmbeddedAssistant/Assist) for sending audio or text queries to the Google Assistant and receiving audio, text and visual responses.
  name: Google Assistant Service (gRPC)
  slug: google-assistant-embedded-assistant-grpc
artifact_total: 18
collections:
- collection_type: open
  name: Google Assistant API
  slug: open-google-assistant-assistant-api
- collection_type: open
  name: Google Assistant API
  slug: open-openapi
common:
- group: agent
  href: https://artifacts.apis.io/google-assistant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/google-assistant/overlays/google-assistant-assistant-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-assistant-assistant-api-phrasing-overlay.yaml
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: other
  href: https://artifacts.apis.io/google-assistant/capabilities/google-assistant-capability-edges.yml
  title: Google Assistant Business Capability Map
  type: X-CapabilityMap
  url: capabilities/google-assistant-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-assistant/rules/google-assistant-rules.yml
  title: ''
  type: Spectral
  url: rules/google-assistant-rules.yml
- group: design
  href: https://artifacts.apis.io/google-assistant/rules/google-assistant-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-assistant-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-assistant/json-ld/google-assistant-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-assistant-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-assistant/vocabulary/google-assistant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-assistant-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-assistant/data-model/google-assistant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-assistant-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-assistant/changelog/google-assistant-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-assistant-changelog.yml
- group: auth
  href: https://artifacts.apis.io/google-assistant/authentication/google-assistant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-assistant-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-assistant/scopes/google-assistant-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-assistant-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/assistant/ca-sunset
- group: design
  href: https://artifacts.apis.io/google-assistant/lifecycle/google-assistant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-assistant-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-assistant/conformance/google-assistant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-assistant-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-assistant/llms/google-assistant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-assistant-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-assistant/well-known/google-assistant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-assistant-security.txt
- group: agent
  href: https://artifacts.apis.io/google-assistant/well-known/google-assistant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-assistant-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-assistant/hosts/google-assistant-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-assistant-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-assistant/integrations/google-assistant-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/google-assistant-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S322151389:1794455786789993
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-assistant/finops/google-assistant-finops.yml
  title: ''
  type: FinOps
  url: finops/google-assistant-finops.yml
- group: company
  title: ''
  type: Website
  url: https://developers.google.com/assistant
- group: agent
  href: https://artifacts.apis.io/google-assistant/agentic-access/google-assistant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-assistant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-assistant/security/google-assistant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-assistant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-assistant/security/google-assistant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-assistant-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googlesamples
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/assistant/sdk/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/assistant/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/assistant/sdk/release-notes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/assistant/sdk/terms-of-service
coverage:
  checked: '2026-12-21'
  detail: Documentation exists but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://developers.google.com/assistant/sdk
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-13'
description: The Google Assistant API enables developers to embed Google Assistant into devices and applications, providing conversational interfaces via gRPC and REST for sending text or audio queries and receiving responses. It supports device model and instance registration, custom Actions with intents and scenes, and the Actions SDK for building conversational experiences that extend the Assistant's capabilities. The platform integrates with Google services, offers rich media responses, and is documented on the Google Developers site with guides, reference, and best‑practice resources.
finops:
- has_sources: false
  method: generated
  name: Google Assistant Finops
  primary_unit: request
  service_category: API
  slug: google-assistant-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-assistant.png
json_schemas:
- name: Google Assistant API Schema
  property_count: 0
  slug: google-assistant
jsonld:
- class_count: 4
  name: Google Assistant Context
  property_count: 11
  slug: google-assistant-context
- class_count: 0
  name: Google Assistant Context
  property_count: 9
  slug: google-assistant
layout: provider
modified: '2026-09-16'
name: Google Assistant
nav: Providers
network: true
overview: 'Google Assistant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Actions on Google, Conversational AI, Google Assistant, Natural-Language, and Smart Home.


  The Google Assistant catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Assistant''s developer surface includes support, changelog, authentication, sandbox, getting-started guide, documentation, and 29 more developer resources.'
plans:
- name: Google Assistant Plans Pricing
  plan_count: 0
  slug: google-assistant-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Google Assistant Rate Limits
  slug: google-assistant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Assistant — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-assistant-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Google Assistant API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: google-assistant-rules
scopes:
- name: Google Assistant Scopes
  scope_count: 1
  slug: google-assistant-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 17.9
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.43
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.9
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 50.3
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-assistant/google-assistant-2026-06-20T182023.png
security:
- kind: authentication
  name: Google Assistant Authentication
  slug: google-assistant-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Google Assistant Domain Security
  slug: google-assistant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Assistant Vulnerability Disclosure
  slug: google-assistant-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: google-assistant-create-device-model
  slug: google-assistant-create-device-model
  url: https://artifacts.apis.io/google-assistant/skills/google-assistant-create-device-model.md
slug: google-assistant
tags:
- Actions on Google
- Conversational AI
- Google Assistant
- Natural-Language
- Smart Home
- Voice Assistant
website: https://developers.google.com/assistant
---
