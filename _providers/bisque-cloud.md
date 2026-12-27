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
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Publish narrated presentations from an agent, and read any shared presentation as text.
  name: Bisque API
  slug: bisque-api
- baseURL: https://bisque.today
  baseurl_source: declared
  conformant_ops: 1
  description: Bisque turns an HTML file an agent wrote into a narrated presentation on a shareable watch link (`/p/{handle}/{slug}`), and lets an agent read any shared presentation back as a transcript.
  name: Bisque API API
  slug: bisque-api-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/bisque-cloud/rules/bisque-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/bisque-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/bisque-cloud/json-ld/bisque-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bisque-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/bisque-cloud/vocabulary/bisque-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bisque-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bisque-cloud/data-model/bisque-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bisque-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/bisque-cloud/conventions/bisque-cloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bisque-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/bisque-cloud/conventions/bisque-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bisque-cloud-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://bisque.cloud/trust
- group: auth
  href: https://artifacts.apis.io/bisque-cloud/authentication/bisque-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bisque-cloud-authentication.yml
- group: operate
  href: https://artifacts.apis.io/bisque-cloud/lifecycle/bisque-cloud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bisque-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bisque-cloud/lifecycle/bisque-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bisque-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bisque-cloud/errors/bisque-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bisque-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bisque-cloud/conformance/bisque-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bisque-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bisque-cloud/llms/bisque-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bisque-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/bisque-cloud/a2a/bisque-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bisque-cloud-a2a.yml
- group: build
  href: https://artifacts.apis.io/bisque-cloud/mcp/bisque-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bisque-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bisque-cloud/mcp/bisque-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bisque-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bisque-cloud/well-known/bisque-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bisque-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/bisque-cloud/hosts/bisque-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bisque-cloud-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://bisque.cloud/signup
- group: docs
  title: ''
  type: APIReference
  url: https://bisque.cloud/changelog
- group: auth
  href: https://artifacts.apis.io/bisque-cloud/security/bisque-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bisque-cloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bisque-cloud/security/bisque-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bisque-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bisque.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://bisque.today/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bisque.today
- group: operate
  title: ''
  type: Support
  url: https://bisque.today/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bisque.today/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bisque.today/privacy
- group: commercial
  href: https://artifacts.apis.io/bisque-cloud/terms/bisque-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bisque-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bisque-cloud/privacy/bisque-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bisque-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bisque-cloud/eligibility/bisque-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bisque-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bisque-cloud/ai-preferences/bisque-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bisque-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bisque-cloud/data-license/bisque-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bisque-cloud-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bisque.cloud/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://bisque.today/openapi.json
  - status: null
    url: https://bisque.today/mcp
  - status: null
    url: https://bisque.cloud/openapi.json
  - status: 401
    url: https://bisque.cloud/mcp
  - status: 200
    url: https://bisque.cloud/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Bisque provides a platform that lets coding agents present their work as shareable, narrated presentations. Users can watch an agent’s actions instead of reading logs, enabling clearer understanding and collaboration. The service is free for individuals and offers unlimited presentations, targeting developers and teams seeking better visibility into automated processes.
json_schemas:
- name: AskRequest
  property_count: 9
  slug: bisque-cloud-ask-request
- name: CreatePresentationRequest
  property_count: 16
  slug: bisque-cloud-create-presentation-request
- name: CreatePresentationResult
  property_count: 7
  slug: bisque-cloud-create-presentation-result
- name: PresentationContext
  property_count: 13
  slug: bisque-cloud-presentation-context
- name: PublishNarratedRequest
  property_count: 17
  slug: bisque-cloud-publish-narrated-request
- name: PublishNarratedResult
  property_count: 6
  slug: bisque-cloud-publish-narrated-result
jsonld:
- class_count: 17
  name: Bisque Cloud Context
  property_count: 57
  slug: bisque-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at bisque.today.
  name: Bisque MCP Server
  slug: bisque-cloud-mcp-yml
modified: '2026-11-02'
name: Bisque
nav: Providers
network: true
overview: 'Bisque publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include AI Agents and Code Presentation.


  The Bisque catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bisque''s developer surface includes authentication, signup flow, API reference, documentation, support, and 29 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Bisque API Rules
  rule_count: 68
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 11
  slug: bisque-cloud-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.17
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 48.1
    discoverability: 73.3
    operational_transparency: 7.1
  previous_composite: 47.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bisque Authentication
  slug: bisque-cloud-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bisque Domain Security
  slug: bisque-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Bisque Trust Center
  slug: bisque-cloud-trust-center
  summary_line: SOC 2
slug: bisque-cloud
tags:
- AI Agents
- Code Presentation
website: https://bisque.cloud/
---
