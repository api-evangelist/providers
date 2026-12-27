---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 1
  name: Nuance Agentic Access
  operation_count: 97
  slug: nuance-agentic-access
  summary_line: 97 operations · 48 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Automatic Speech Recognition as a Service — convert speech to text in real time over a gRPC streaming API (Recognizer service), with wordsets, training and ForgetMe operations. Secured with OAuth 2.0 '
  name: Nuance Mix ASRaaS gRPC API
  slug: nuance-mix-asraas-grpc-api
- description: Natural Language Understanding as a Service — interpret user input against NLU models built in Mix.nlu, over a gRPC Runtime service.
  name: Nuance Mix NLUaaS gRPC API
  slug: nuance-mix-nluaas-grpc-api
- description: Dialog as a Service — execute conversational dialog flows authored in Mix.dialog over a gRPC Dialog service.
  name: Nuance Mix DLGaaS gRPC API
  slug: nuance-mix-dlgaas-grpc-api
- description: Text-to-Speech as a Service — turn text into synthesized speech (including neural voices) over a gRPC Synthesizer service.
  name: Nuance Mix TTSaaS gRPC API
  slug: nuance-mix-ttsaas-grpc-api
- description: Grammar-based recognition as a Service — grammar-driven speech recognition over a gRPC runtime service.
  name: Nuance Mix NRaaS gRPC API
  slug: nuance-mix-nraas-grpc-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Application Configurations API from Nuance — 6 operation(s) for application configurations.
  name: Nuance Application Configurations API
  slug: nuance-application-configurations-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Applications API from Nuance — 3 operation(s) for applications.
  name: Nuance Applications API
  slug: nuance-applications-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Bots API from Nuance — 4 operation(s) for bots.
  name: Nuance Bots API
  slug: nuance-bots-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Builds API from Nuance — 5 operation(s) for builds.
  name: Nuance Builds API
  slug: nuance-builds-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Data Hosts API from Nuance — 2 operation(s) for data hosts.
  name: Nuance Data Hosts API
  slug: nuance-data-hosts-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Data Types API from Nuance — 1 operation(s) for data types.
  name: Nuance Data Types API
  slug: nuance-data-types-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Deployment Flows API from Nuance — 1 operation(s) for deployment flows.
  name: Nuance Deployment Flows API
  slug: nuance-deployment-flows-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Engine Packs API from Nuance — 1 operation(s) for engine packs.
  name: Nuance Engine Packs API
  slug: nuance-engine-packs-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Entities API from Nuance — 9 operation(s) for entities.
  name: Nuance Entities API
  slug: nuance-entities-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Environment Configurations API from Nuance — 3 operation(s) for environment configurations.
  name: Nuance Environment Configurations API
  slug: nuance-environment-configurations-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Environments API from Nuance — 1 operation(s) for environments.
  name: Nuance Environments API
  slug: nuance-environments-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Geographies API from Nuance — 1 operation(s) for geographies.
  name: Nuance Geographies API
  slug: nuance-geographies-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Intents API from Nuance — 3 operation(s) for intents.
  name: Nuance Intents API
  slug: nuance-intents-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Jobs API from Nuance — 2 operation(s) for jobs.
  name: Nuance Jobs API
  slug: nuance-jobs-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Language Topics API from Nuance — 1 operation(s) for language topics.
  name: Nuance Language Topics API
  slug: nuance-language-topics-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Ontology API from Nuance — 3 operation(s) for ontology.
  name: Nuance Ontology API
  slug: nuance-ontology-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Organizations API from Nuance — 1 operation(s) for organizations.
  name: Nuance Organizations API
  slug: nuance-organizations-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Projects API from Nuance — 18 operation(s) for projects.
  name: Nuance Projects API
  slug: nuance-projects-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Samples API from Nuance — 3 operation(s) for samples.
  name: Nuance Samples API
  slug: nuance-samples-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Snapshots API from Nuance — 4 operation(s) for snapshots.
  name: Nuance Snapshots API
  slug: nuance-snapshots-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Version API from Nuance — 1 operation(s) for version.
  name: Nuance Version API
  slug: nuance-version-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Versions API from Nuance — 4 operation(s) for versions.
  name: Nuance Versions API
  slug: nuance-versions-api
- baseURL: https://mix.api.nuance.com
  baseurl_source: declared
  description: The Voices API from Nuance — 1 operation(s) for voices.
  name: Nuance Voices API
  slug: nuance-voices-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/nuance/capabilities/nuance-capability-edges.yml
  title: Nuance Business Capability Map
  type: CapabilityMap
  url: capabilities/nuance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nuance/agentic-access/nuance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuance-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nuance/rate-limits/nuance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nuance/rules/nuance-rules.yml
  title: ''
  type: Spectral
  url: rules/nuance-rules.yml
- group: design
  href: https://artifacts.apis.io/nuance/vocabulary/nuance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nuance/data-model/nuance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuance-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nuance/changelog/nuance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nuance-changelog.yml
- group: design
  href: https://artifacts.apis.io/nuance/errors/nuance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nuance-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/nuance/scopes/nuance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nuance-scopes.yml
- group: other
  href: https://artifacts.apis.io/nuance/hosts/nuance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuance-hosts.yml
- group: build
  href: https://artifacts.apis.io/nuance/integrations/nuance-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nuance-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nuance/vendors/nuance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuance-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dragon.nuance.com/en-us/privacy-policies.html
- group: other
  title: Microsoft
  type: ParentCompany
  url: https://apis.io/providers/microsoft/
- group: auth
  href: https://artifacts.apis.io/nuance/security/nuance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuance.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mix.nuance.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nuance.com/mix/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nuance.com/mix/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/nuance-communications/mix-quickstart-projects
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nuance-communications
- group: start
  title: ''
  type: SignUp
  url: https://mix.nuance.com
- group: auth
  href: https://artifacts.apis.io/nuance/authentication/nuance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuance-authentication.yml
- group: build
  href: https://artifacts.apis.io/nuance/packages/nuance-packages.yml
  title: ''
  type: Packages
  url: packages/nuance-packages.yml
- group: build
  href: https://artifacts.apis.io/nuance/packages/nuance-packages.yml
  title: ''
  type: SDKs
  url: packages/nuance-packages.yml
- group: build
  href: https://artifacts.apis.io/nuance/cli/nuance-cli.yml
  title: ''
  type: CLI
  url: cli/nuance-cli.yml
- group: design
  href: https://artifacts.apis.io/nuance/conventions/nuance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nuance-conventions.yml
- group: design
  href: https://artifacts.apis.io/nuance/conformance/nuance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nuance/mcp/nuance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nuance-mcp.yml
- group: other
  href: https://artifacts.apis.io/nuance/privacy/nuance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nuance-privacy-policy.yml
created: '2026-07-17'
description: 'Nuance Communications (NASDAQ: NUAN) is a conversational-AI and speech-recognition pioneer, acquired by Microsoft in 2022. Its self-service developer platform, Nuance Mix, provides tooling and runtime services for building conversational applications: Automatic Speech Recognition (ASRaaS), Natural Language Understanding (NLUaaS), Dialog management (DLGaaS), Text-to-Speech (TTSaaS) and grammar-based recognition (NRaaS) — all exposed as gRPC/protobuf runtime services secured with OAuth 2.0 client-credentials. Design-time tooling (Mix.nlu, Mix.dialog) and a first-party CLI (@nuance-mix/mix-cli) round out the platform. Nuance also ships Dragon speech solutions, including Dragon Medical SpeechKit for healthcare voice capture.'
image: https://github.com/nuance-communications.png
json_schemas:
- name: mix.api.RevertProjectSnapshotResponse
  property_count: 0
  slug: nuance-mix-api-revert-project-snapshot-response
layout: provider
modified: '2026-11-12'
name: Nuance
nav: Providers
network: true
overview: 'Nuance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Application Configurations API, Applications API, Bots API, and 25 more. Tagged areas include Company, Speech Recognition, Conversational AI, Natural Language Understanding, and Text-to-Speech.


  The Nuance catalog on APIs.io includes 1 Spectral governance ruleset.


  Nuance''s developer surface includes changelog, documentation, API reference, getting-started guide, signup flow, authentication, CLI, and 23 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 16
  name: Nuance Rate Limits
  slug: nuance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Nuance API Rules
  rule_count: 35
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 7
  slug: nuance-rules
scopes:
- name: Nuance Scopes
  scope_count: 1
  slug: nuance-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.7
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 52.7
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nuance/nuance-2026-08-07T185712.png
security:
- kind: authentication
  name: Nuance Authentication
  slug: nuance-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nuance Domain Security
  slug: nuance-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: nuance
tags:
- Company
- Speech Recognition
- Conversational AI
- Natural Language Understanding
- Text-to-Speech
- Speech Synthesis
- Voice
- Dialog
- gRPC
- Healthcare AI
website: https://www.nuance.com
---
