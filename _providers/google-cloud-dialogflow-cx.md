---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 1
  name: Google Cloud Dialogflow CX Agentic Access
  operation_count: 158
  slug: google-cloud-dialogflow-cx-agentic-access
  summary_line: 158 operations · 96 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dialogflow.googleapis.com
  baseurl_source: declared
  description: The Cloud Dialogflow Cx Projects API from Google Cloud Dialogflow CX — 97 operation(s) for cloud dialogflow cx projects.
  name: Google Cloud Dialogflow CX Cloud Dialogflow Cx Projects API
  slug: google-cloud-dialogflow-cx-projects-api
artifact_total: 33
collections:
- collection_type: postman
  name: Google Cloud Dialogflow CX Agents API
  slug: postman-google-cloud-dialogflow-cx-agents-api
- collection_type: postman
  name: Google Cloud Dialogflow CX Agents Flows API
  slug: postman-google-cloud-dialogflow-cx-flows-api
- collection_type: postman
  name: Google Cloud Dialogflow CX Agents Intents API
  slug: postman-google-cloud-dialogflow-cx-intents-api
- collection_type: postman
  name: Google Cloud Dialogflow CX Agents Sessions API
  slug: postman-google-cloud-dialogflow-cx-sessions-api
- collection_type: open
  name: Google Cloud Dialogflow CX Agents API
  slug: open-google-cloud-dialogflow-cx-agents-api
- collection_type: open
  name: Google Cloud Dialogflow CX Agents Flows API
  slug: open-google-cloud-dialogflow-cx-flows-api
- collection_type: open
  name: Google Cloud Dialogflow CX Agents Intents API
  slug: open-google-cloud-dialogflow-cx-intents-api
- collection_type: open
  name: Google Cloud Dialogflow CX Agents Sessions API
  slug: open-google-cloud-dialogflow-cx-sessions-api
- collection_type: open
  name: Google Cloud Dialogflow CX API
  slug: open-openapi
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S322151389:1794446622771176
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/rules/google-cloud-dialogflow-cx-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-dialogflow-cx-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/rules/google-cloud-dialogflow-cx-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-dialogflow-cx-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/json-ld/google-cloud-dialogflow-cx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-dialogflow-cx-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/vocabulary/google-cloud-dialogflow-cx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-dialogflow-cx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/data-model/google-cloud-dialogflow-cx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-dialogflow-cx-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/changelog/google-cloud-dialogflow-cx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-dialogflow-cx-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/conventions/google-cloud-dialogflow-cx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-dialogflow-cx-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/lifecycle/google-cloud-dialogflow-cx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-dialogflow-cx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/errors/google-cloud-dialogflow-cx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-dialogflow-cx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/conformance/google-cloud-dialogflow-cx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-dialogflow-cx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/llms/google-cloud-dialogflow-cx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-dialogflow-cx-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/well-known/google-cloud-dialogflow-cx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-dialogflow-cx-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/hosts/google-cloud-dialogflow-cx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-dialogflow-cx-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/packages/google-cloud-dialogflow-cx-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-dialogflow-cx-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/packages/google-cloud-dialogflow-cx-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-dialogflow-cx-packages.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/plans/google-cloud-dialogflow-cx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-dialogflow-cx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/rate-limits/google-cloud-dialogflow-cx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-dialogflow-cx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/finops/google-cloud-dialogflow-cx-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-dialogflow-cx-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/capabilities/google-cloud-dialogflow-cx-capability-edges.yml
  title: Google Cloud Dialogflow CX Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-dialogflow-cx-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/dialogflow
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-dialogflow-cx/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/agentic-access/google-cloud-dialogflow-cx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-dialogflow-cx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/security/google-cloud-dialogflow-cx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-dialogflow-cx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/security/google-cloud-dialogflow-cx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-dialogflow-cx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/authentication/google-cloud-dialogflow-cx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-dialogflow-cx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/scopes/google-cloud-dialogflow-cx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-dialogflow-cx-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/dialogflow/cx/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/dialogflow/cx/docs/quick/setup
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/dialogflow/cx/docs
- group: auth
  title: ''
  type: Authentication
  url: https://docs.cloud.google.com/dialogflow/cx/docs/concept/mtls
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/dialogflow/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/dialogflow/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/json-ld/context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/terms/google-cloud-dialogflow-cx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-dialogflow-cx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/eligibility/google-cloud-dialogflow-cx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-dialogflow-cx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/ai-preferences/google-cloud-dialogflow-cx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-dialogflow-cx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dialogflow-cx/data-license/google-cloud-dialogflow-cx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-dialogflow-cx-data-license.yml
created: '2026-03-13'
description: Google Cloud Dialogflow CX is an advanced conversational AI platform for building complex virtual agents and chatbots. It provides a visual flow builder, advanced NLU capabilities, multi-turn conversation management, and seamless integration across channels including web, mobile, and telephony.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Dialogflow CX Finops
  primary_unit: count (request)
  service_category: ''
  slug: google-cloud-dialogflow-cx-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-dialogflow-cx.png
json_schemas:
- name: Agent
  property_count: 13
  slug: agent
- name: Flow
  property_count: 5
  slug: google-cloud-dialogflow-cx-flow
- name: GoogleCloudDialogflowCxV3Agent
  property_count: 24
  slug: google-cloud-dialogflow-cx-google-cloud-dialogflow-cx-v3-agent
- name: GoogleCloudDialogflowCxV3Example
  property_count: 11
  slug: google-cloud-dialogflow-cx-google-cloud-dialogflow-cx-v3-example
- name: GoogleCloudDialogflowCxV3Experiment
  property_count: 15
  slug: google-cloud-dialogflow-cx-google-cloud-dialogflow-cx-v3-experiment
- name: GoogleCloudDialogflowCxV3Flow
  property_count: 13
  slug: google-cloud-dialogflow-cx-google-cloud-dialogflow-cx-v3-flow
- name: GoogleCloudDialogflowCxV3Playbook
  property_count: 17
  slug: google-cloud-dialogflow-cx-google-cloud-dialogflow-cx-v3-playbook
- name: GoogleCloudDialogflowCxV3SecuritySettings
  property_count: 11
  slug: google-cloud-dialogflow-cx-google-cloud-dialogflow-cx-v3-security-settings
- name: Intent
  property_count: 7
  slug: google-cloud-dialogflow-cx-intent
jsonld:
- class_count: 4
  name: context Context
  property_count: 1
  slug: context
- class_count: 120
  name: Google Cloud Dialogflow Cx Context
  property_count: 314
  slug: google-cloud-dialogflow-cx-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Dialogflow CX
nav: Providers
network: true
overview: 'Google Cloud Dialogflow CX is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Dialogflow Cx Projects API. Tagged areas include Chatbots, Conversational AI, Dialogflow, Google Cloud, and Natural Language Understanding.


  The Google Cloud Dialogflow CX catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Dialogflow CX''s developer surface includes sandbox, changelog, authentication, developer portal, getting-started guide, documentation, pricing, and 40 more developer resources.'
plans:
- name: Google Cloud Dialogflow CX Plans Pricing
  plan_count: 7
  slug: google-cloud-dialogflow-cx-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 8
  name: Google Cloud Dialogflow CX Rate Limits
  slug: google-cloud-dialogflow-cx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Dialogflow CX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-dialogflow-cx-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Google Cloud Dialogflow CX API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-dialogflow-cx-rules
scopes:
- name: Google Cloud Dialogflow CX Scopes
  scope_count: 2
  slug: google-cloud-dialogflow-cx-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.2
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
    base: 68.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.15
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 68.7
    discoverability: 73.2
    operational_transparency: 71.4
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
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
screenshot: https://apis.io/screenshots/google-cloud-dialogflow-cx/google-cloud-dialogflow-cx-2026-06-20T182105.png
security:
- kind: authentication
  name: Google Cloud Dialogflow CX Authentication
  slug: google-cloud-dialogflow-cx-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Dialogflow CX Domain Security
  slug: google-cloud-dialogflow-cx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Dialogflow CX Vulnerability Disclosure
  slug: google-cloud-dialogflow-cx-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dialogflow-cx-build-flow
  slug: google-cloud-dialogflow-cx-build-flow
  url: https://artifacts.apis.io/google-cloud-dialogflow-cx/skills/google-cloud-dialogflow-cx-build-flow.md
- name: dialogflow-cx-detect-intent
  slug: google-cloud-dialogflow-cx-detect-intent
  url: https://artifacts.apis.io/google-cloud-dialogflow-cx/skills/google-cloud-dialogflow-cx-detect-intent.md
slug: google-cloud-dialogflow-cx
tags:
- Chatbots
- Conversational AI
- Dialogflow
- Google Cloud
- Natural Language Understanding
- Virtual Agents
website: https://cloud.google.com/dialogflow
---
