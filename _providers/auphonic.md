---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 1
  name: Auphonic Agentic Access
  operation_count: 60
  slug: auphonic-agentic-access
  summary_line: 60 operations · 45 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://auphonic.com
  baseurl_source: spec
  conformant_ops: 0
  description: Query available formats, algorithms and service types. See the [Info API documentation](https://auphonic.com/help/api/query.html) for details.
  name: Auphonic Info API
  phrasing_intents:
  - id: getAllInfo
    intent: Get all API information
    question: What output file formats, service types and algorithms does the API support?
  - id: getInfo
    intent: Get info about a specific API subject
    question: What algorithms does the API offer?
  phrasing_ops: 2
  slug: auphonic-info-api
- baseURL: https://auphonic.com
  baseurl_source: spec
  description: 'Create and manage production presets (templates). Presets can be **Singletrack** or **Multitrack** — each mode has different algorithm parameters. **Use the dropdown selector in the schemas to switch '
  name: Auphonic Presets API
  phrasing_intents:
  - id: listPresets
    intent: List my production presets
    question: Which audio production presets do I have saved?
  - id: createPreset
    intent: Create a production preset
    question: How do I save a production template for my audio files?
  - id: getPreset
    intent: Get a preset's details
    question: What settings does one of my presets use?
  - id: updatePreset
    intent: Update a preset
    question: Can I change the settings of a preset I already made?
  - id: deletePreset
    intent: Delete a preset
    question: How do I remove a preset I no longer use?
  - id: uploadPresetImage
    intent: Upload a preset cover image
    question: Can I add a cover image to a preset?
  - id: setPresetOutputFiles
    intent: Set a preset's output files
    question: Which files should a preset produce when it runs?
  - id: deletePresetOutputFiles
    intent: Clear a preset's output files
    question: Can I reset a preset's output files to none?
  phrasing_ops: 20
  slug: auphonic-presets-api
- baseURL: https://auphonic.com
  baseurl_source: spec
  description: 'Create, manage and process audio productions. Productions can be **Singletrack** or **Multitrack** — each mode has different algorithm parameters. When viewing the request/response schemas, **use the '
  name: Auphonic Productions API
  phrasing_intents:
  - id: listProductions
    intent: List my audio productions
    question: Which audio productions have I created?
  - id: createProduction
    intent: Create an audio production
    question: How do I create a new audio production?
  - id: getProduction
    intent: Get an audio production's details
    question: What are the full details of one production?
  - id: updateProduction
    intent: Update an audio production
    question: Can I change the algorithms or output files of an existing production?
  - id: deleteProduction
    intent: Delete an audio production
    question: Can I delete an audio production I no longer need?
  - id: uploadProductionFile
    intent: Upload audio or cover image to a production
    question: How do I upload my audio file to a production?
  - id: startProduction
    intent: Start processing an audio production
    question: How do I kick off audio post production on a production?
  - id: stopProduction
    intent: Stop processing an audio production
    question: Can I stop a production that is still processing?
  phrasing_ops: 33
  slug: auphonic-productions-api
- baseURL: https://auphonic.com
  baseurl_source: spec
  description: Manage external service integrations. See the [External Services documentation](https://auphonic.com/help/api/query.html#external-services) for details.
  name: Auphonic Services API
  phrasing_intents:
  - id: listServices
    intent: List external services
    question: Which external services like Dropbox or FTP are connected to my account?
  - id: listServiceFiles
    intent: List files on an external service
    question: What audio and video files are on an external service?
  - id: connectService
    intent: Connect an external webhook service
    question: How do I register an external webhook service to publish production data?
  phrasing_ops: 3
  slug: auphonic-services-api
- baseURL: https://auphonic.com
  baseurl_source: spec
  description: Simplified **singletrack** production creation in a single multipart/form-data request. Only singletrack productions can be created with the Simple API. See the [Simple API documentation](https://auph
  name: Auphonic Simple API
  phrasing_intents:
  - id: createSimpleProduction
    intent: Create a singletrack production in one request
    question: How do I upload an audio file and start processing it in one Simple API request?
  phrasing_ops: 1
  slug: auphonic-simple-api-api
- baseURL: https://auphonic.com
  baseurl_source: spec
  description: User account information. See the [User API documentation](https://auphonic.com/help/api/query.html#user-account-info) for details.
  name: Auphonic User API
  phrasing_intents:
  - id: getUser
    intent: Get my user account info
    question: What account details are stored for my Auphonic user?
  phrasing_ops: 1
  slug: auphonic-user-api
artifact_total: 28
asyncapis:
- description: ''
  name: Auphonic Webhooks
  slug: auphonic-webhooks
common:
- group: other
  href: https://artifacts.apis.io/auphonic/capabilities/auphonic-capability-edges.yml
  title: Auphonic Business Capability Map
  type: CapabilityMap
  url: capabilities/auphonic-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/auphonic/plans/auphonic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auphonic-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/auphonic/agentic-access/auphonic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/auphonic-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/auphonic/rules/auphonic-rules.yml
  title: ''
  type: Spectral
  url: rules/auphonic-rules.yml
- group: design
  href: https://artifacts.apis.io/auphonic/json-ld/auphonic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/auphonic-context.jsonld
- group: design
  href: https://artifacts.apis.io/auphonic/vocabulary/auphonic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/auphonic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/auphonic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/auphonic/asyncapi/auphonic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/auphonic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/auphonic/data-model/auphonic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/auphonic-data-model.yml
- group: build
  href: https://artifacts.apis.io/auphonic/cli/auphonic-cli.yml
  title: ''
  type: CLI
  url: cli/auphonic-cli.yml
- group: operate
  href: https://artifacts.apis.io/auphonic/changelog/auphonic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/auphonic-changelog.yml
- group: auth
  href: https://artifacts.apis.io/auphonic/authentication/auphonic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auphonic-authentication.yml
- group: design
  href: https://artifacts.apis.io/auphonic/errors/auphonic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/auphonic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/auphonic/conformance/auphonic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auphonic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/auphonic/llms/auphonic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auphonic-llms.txt
- group: other
  href: https://artifacts.apis.io/auphonic/hosts/auphonic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auphonic-hosts.yml
- group: build
  href: https://artifacts.apis.io/auphonic/packages/auphonic-packages.yml
  title: ''
  type: SDKs
  url: packages/auphonic-packages.yml
- group: build
  href: https://artifacts.apis.io/auphonic/packages/auphonic-packages.yml
  title: ''
  type: Packages
  url: packages/auphonic-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://auphonic.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://auphonic.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auphonic
- group: auth
  href: https://artifacts.apis.io/auphonic/scopes/auphonic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/auphonic-scopes.yml
- group: auth
  href: https://artifacts.apis.io/auphonic/security/auphonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auphonic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auphonic.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://auphonic.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://auphonic.com/help/
- group: docs
  title: ''
  type: APIReference
  url: https://auphonic.com/help/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://auphonic.com/landing
- group: company
  title: ''
  type: Blog
  url: https://auphonic.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://auphonic.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://auphonic.com/accounts/register/
- group: start
  title: ''
  type: Login
  url: https://auphonic.com/accounts/login/
- group: operate
  title: ''
  type: Support
  url: https://auphonic.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auphonic.com/impressum
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auphonic.com/impressum
created: '2026-10-13'
description: Auphonic provides an AI‑powered audio post‑production platform that automates tasks such as noise reduction, loudness normalization, speech‑to‑text, and multi‑track mixing. It serves podcasters, educators, video creators, and audiobook producers, offering both a web UI and a robust API for automated workflows, integrations with cloud storage, publishing platforms, and custom processing pipelines.
finops:
- has_sources: true
  method: derived
  name: Auphonic Finops
  primary_unit: ''
  service_category: ''
  slug: auphonic-finops
  template: true
json_schemas:
- name: AlgorithmInfo
  property_count: 6
  slug: auphonic-algorithm-info
- name: ApiResponseEnvelope
  property_count: 5
  slug: auphonic-api-response-envelope
- name: MultiInputFileRequest
  property_count: 9
  slug: auphonic-multi-input-file-request
- name: OutgoingService
  property_count: 28
  slug: auphonic-outgoing-service
- name: OutputFileRequest
  property_count: 9
  slug: auphonic-output-file-request
- name: OutputFormatInfo
  property_count: 6
  slug: auphonic-output-format-info
- name: ServiceAccount
  property_count: 20
  slug: auphonic-service-account
- name: ServiceTypeInfo
  property_count: 2
  slug: auphonic-service-type-info
- name: SpeechRecognitionRequest
  property_count: 7
  slug: auphonic-speech-recognition-request
- name: User
  property_count: 15
  slug: auphonic-user
jsonld:
- class_count: 33
  name: Auphonic Context
  property_count: 210
  slug: auphonic-context
layout: provider
modified: '2026-10-13'
name: Auphonic
nav: Providers
network: true
overview: 'Auphonic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Info API, Presets API, Productions API, and 3 more. Tagged areas include Audio, Podcasts, Artificial Intelligence, Automation, and Media.


  The Auphonic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Auphonic''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 28 more developer resources.'
plans:
- name: Auphonic Plans Pricing
  plan_count: 7
  slug: auphonic-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Auphonic Rate Limits
  slug: auphonic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Auphonic API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 4
  slug: auphonic-rules
scopes:
- name: Auphonic Scopes
  scope_count: 0
  slug: auphonic-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.37
  coverage:
    artifact_dirs: 37
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 73.8
    discoverability: 62.5
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/auphonic/auphonic-2026-11-03T121322.png
security:
- kind: authentication
  name: Auphonic Authentication
  slug: auphonic-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Auphonic Domain Security
  slug: auphonic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: auphonic-create-preset-with-config
  slug: auphonic-create-preset-with-config
  url: https://artifacts.apis.io/auphonic/skills/auphonic-create-preset-with-config.md
- name: auphonic-production-workflow
  slug: auphonic-production-workflow
  url: https://artifacts.apis.io/auphonic/skills/auphonic-production-workflow.md
slug: auphonic
tags:
- Audio
- Podcasts
- Artificial Intelligence
- Automation
- Media
website: https://auphonic.com
---
