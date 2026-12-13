---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Azure AI Speech Agentic Access
  operation_count: 122
  slug: azure-ai-speech-agentic-access
  summary_line: 122 operations · 56 acting
api_count: 6
apis:
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Basemodels API from Azure AI Speech — 1 operation(s) for basemodels.
  name: Azure AI Speech Basemodels API
  slug: azure-ai-speech-basemodels-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The BatchSynthesis API from Azure AI Speech — 2 operation(s) for batchsynthesis.
  name: Azure AI Speech Batch Synthesis API
  slug: azure-ai-speech-batchsynthesis-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Consents API from Azure AI Speech — 2 operation(s) for consents.
  name: Azure AI Speech Consents API
  slug: azure-ai-speech-consents-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: 'The Custom Speech datasets for model adaptation: API from Azure AI Speech — 7 operation(s) for custom speech datasets for model adaptation:.'
  name: 'Azure AI Speech Custom Speech datasets for model adaptation: API'
  slug: azure-ai-speech-custom-speech-datasets-for-model-adaptation-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: 'The Custom Speech endpoints: API from Azure AI Speech — 3 operation(s) for custom speech endpoints:.'
  name: 'Azure AI Speech Custom Speech endpoints: API'
  slug: azure-ai-speech-custom-speech-endpoints-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: 'The Custom Speech model evaluations: API from Azure AI Speech — 5 operation(s) for custom speech model evaluations:.'
  name: 'Azure AI Speech Custom Speech model evaluations: API'
  slug: azure-ai-speech-custom-speech-model-evaluations-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: 'The Custom Speech models: API from Azure AI Speech — 11 operation(s) for custom speech models:.'
  name: 'Azure AI Speech Custom Speech models: API'
  slug: azure-ai-speech-custom-speech-models-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: 'The Custom Speech operations: API from Azure AI Speech — 1 operation(s) for custom speech operations:.'
  name: 'Azure AI Speech Custom Speech operations: API'
  slug: azure-ai-speech-custom-speech-operations-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: 'The Custom Speech projects: API from Azure AI Speech — 8 operation(s) for custom speech projects:.'
  name: 'Azure AI Speech Custom Speech projects: API'
  slug: azure-ai-speech-custom-speech-projects-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: 'The Custom Speech transcriptions: API from Azure AI Speech — 6 operation(s) for custom speech transcriptions:.'
  name: 'Azure AI Speech Custom Speech transcriptions: API'
  slug: azure-ai-speech-custom-speech-transcriptions-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: 'The Custom Speech web hooks: API from Azure AI Speech — 4 operation(s) for custom speech web hooks:.'
  name: 'Azure AI Speech Custom Speech web hooks: API'
  slug: azure-ai-speech-custom-speech-web-hooks-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Endpoints API from Azure AI Speech — 4 operation(s) for endpoints.
  name: Azure AI Speech Endpoints API
  slug: azure-ai-speech-endpoints-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Modelrecipes API from Azure AI Speech — 1 operation(s) for modelrecipes.
  name: Azure AI Speech Modelrecipes API
  slug: azure-ai-speech-modelrecipes-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Models API from Azure AI Speech — 2 operation(s) for models.
  name: Azure AI Speech Models API
  slug: azure-ai-speech-models-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Personalvoices API from Azure AI Speech — 2 operation(s) for personalvoices.
  name: Azure AI Speech Personalvoices API
  slug: azure-ai-speech-personalvoices-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Projects API from Azure AI Speech — 2 operation(s) for projects.
  name: Azure AI Speech Projects API
  slug: azure-ai-speech-projects-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Trainingsets API from Azure AI Speech — 3 operation(s) for trainingsets.
  name: Azure AI Speech Trainingsets API
  slug: azure-ai-speech-trainingsets-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Transcribe API from Azure AI Speech — 1 operation(s) for transcribe.
  name: Azure AI Speech Transcribe API
  slug: azure-ai-speech-transcribe-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The VideoTranslation API from Azure AI Speech — 7 operation(s) for videotranslation.
  name: Azure AI Speech Video Translation API
  slug: azure-ai-speech-videotranslation-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Operations API from Azure AI Speech — 1 operation(s) for operations.
  name: Azure AI Speech Operations API
  slug: azure-ai-speech-operations-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Azure AI Speech API API from Azure AI Speech, for azure ai speech api.
  name: Azure AI Speech Azure AI Speech API
  slug: azure-ai-speech-azure-ai-speech-api-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Swagger API from Azure AI Speech, for swagger.
  name: Azure AI Speech Swagger API
  slug: azure-ai-speech-swagger-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The To Dos API from Azure AI Speech, for to dos.
  name: Azure AI Speech To Dos API
  slug: azure-ai-speech-to-dos-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Todoitems API from Azure AI Speech, for todoitems.
  name: Azure AI Speech Todoitems API
  slug: azure-ai-speech-todoitems-api
- baseURL: https://{region}.api.cognitive.microsoft.com/speechtotext
  baseurl_source: declared
  description: The Weatherforecast API from Azure AI Speech, for weatherforecast.
  name: Azure AI Speech Weatherforecast API
  slug: azure-ai-speech-weatherforecast-api
artifact_total: 41
common:
- group: agent
  href: https://artifacts.apis.io/azure-ai-speech/agentic-access/azure-ai-speech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-ai-speech-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/azure-ai-speech/rate-limits/azure-ai-speech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-ai-speech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-ai-speech/plans/azure-ai-speech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-ai-speech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-speech/rules/azure-ai-speech-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-ai-speech-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-speech/vocabulary/azure-ai-speech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-ai-speech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-speech/data-model/azure-ai-speech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-ai-speech-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-speech/cli/azure-ai-speech-cli.yml
  title: ''
  type: CLI
  url: cli/azure-ai-speech-cli.yml
- group: operate
  href: https://artifacts.apis.io/azure-ai-speech/changelog/azure-ai-speech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/azure-ai-speech-changelog.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-speech/conventions/azure-ai-speech-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/azure-ai-speech-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-speech/conventions/azure-ai-speech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-ai-speech-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/rest-speech-to-text
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/azure-ai-speech/lifecycle/azure-ai-speech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-ai-speech-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-speech/errors/azure-ai-speech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-ai-speech-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/azure-ai-speech/llms/azure-ai-speech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-ai-speech-llms.txt
- group: build
  href: https://artifacts.apis.io/azure-ai-speech/mcp/azure-ai-speech-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/azure-ai-speech-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/azure-ai-speech/mcp/azure-ai-speech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azure-ai-speech-mcp.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-speech/scopes/azure-ai-speech-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-ai-speech-scopes.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-speech/well-known/azure-ai-speech-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-ai-speech-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-ai-speech/well-known/azure-ai-speech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-ai-speech-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/en-us/msrc/bounty-safe-harbor
- group: auth
  href: https://artifacts.apis.io/azure-ai-speech/authentication/azure-ai-speech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-ai-speech-authentication.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-speech/conformance/azure-ai-speech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-ai-speech-conformance.yml
- group: other
  href: https://artifacts.apis.io/azure-ai-speech/hosts/azure-ai-speech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-ai-speech-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-ai-speech/vendors/azure-ai-speech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-ai-speech-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-speech/packages/azure-ai-speech-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-ai-speech-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-speech/packages/azure-ai-speech-packages.yml
  title: ''
  type: Packages
  url: packages/azure-ai-speech-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsoft.com/privacy?icid=DSM_Footer_Company_Privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure-Samples/cognitive-services-speech-sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://speech.microsoft.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/releasenotes
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: auth
  href: https://artifacts.apis.io/azure-ai-speech/security/azure-ai-speech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-ai-speech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-speech/security/azure-ai-speech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-ai-speech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/ai-foundry/tools/speech
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/speechtotext/operation-groups
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-speech-to-text
- group: start
  title: ''
  type: Login
  url: https://ai.azure.com/
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/azure-samples/Cognitive-Speech-TTS
created: '2026-10-13'
description: Azure AI Speech is a Microsoft cloud service that provides speech recognition, text‑to‑speech, speech translation, and custom voice models. It enables developers to integrate real‑time speech capabilities into applications, supporting dozens of languages and offering SDKs, REST APIs, and container deployments for scalable, secure, and compliant solutions.
image: https://azure.microsoft.com/svgs/logo.svg
json_schemas:
- name: GetResponse
  property_count: 3
  slug: azure-ai-speech-get-response
- name: GetSwaggerV1SwaggerJsonResponse
  property_count: 1
  slug: azure-ai-speech-get-swagger-v1-swagger-json-response
- name: GetTodoitemsResponse
  property_count: 1
  slug: azure-ai-speech-get-todoitems-response
- name: GetWeatherforecastResponse
  property_count: 1
  slug: azure-ai-speech-get-weatherforecast-response
- name: PatchTodoitemsIdRequest
  property_count: 1
  slug: azure-ai-speech-patch-todoitems-id-request
- name: PostTodoitemsRequest
  property_count: 1
  slug: azure-ai-speech-post-todoitems-request
jsonld:
- class_count: 14
  name: Azure Ai Speech Context
  property_count: 5
  slug: azure-ai-speech-context
layout: provider
mcp_servers:
- description: 'Microsoft''s Azure MCP Server includes Azure AI Services Speech operations (speech-to-text recognize, text-to-speech synthesize) as part of a multi-service local server. It is not a Speech-specific or '
  name: Azure MCP Server (Azure AI Speech tools)
  slug: azure-mcp-server-azure-ai-speech-tools
modified: '2026-11-12'
name: Azure AI Speech
nav: Providers
network: true
overview: 'Azure AI Speech publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Basemodels API, Batch Synthesis API, Consents API, and 22 more. Tagged areas include Cloud, Artificial Intelligence, Speech, Microsoft, and Services.


  The Azure AI Speech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure AI Speech''s developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, documentation, and 35 more developer resources.'
plans:
- name: Azure AI Speech Plans Pricing
  plan_count: 3
  slug: azure-ai-speech-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 8
  name: Azure AI Speech Rate Limits
  slug: azure-ai-speech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Azure AI Speech API Rules
  rule_count: 34
  severity_counts:
    error: 23
    hint: 0
    info: 4
    warn: 7
  slug: azure-ai-speech-rules
scopes:
- name: Azure AI Speech Scopes
  scope_count: 1
  slug: azure-ai-speech-scopes
  summary_line: 1 scope · implicit/authorizationCode
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.64
  coverage:
    artifact_dirs: 31
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.6
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 40.6
    developer_ergonomics: 69.1
    discoverability: 80.0
    operational_transparency: 78.6
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 23.1
      total: 26
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/azure-ai-speech/azure-ai-speech-2026-11-03T121502.png
security:
- kind: authentication
  name: Azure AI Speech Authentication
  slug: azure-ai-speech-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Azure AI Speech Domain Security
  slug: azure-ai-speech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure AI Speech Vulnerability Disclosure
  slug: azure-ai-speech-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: azure-ai-speech
tags:
- Cloud
- Artificial Intelligence
- Speech
- Microsoft
- Services
website: https://azure.microsoft.com/en-us/products/ai-foundry/tools/speech
---
