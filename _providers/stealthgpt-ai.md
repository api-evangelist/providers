---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: StealthGPT Agentic Access
  operation_count: 9
  slug: stealthgpt-ai-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- baseURL: https://www.stealthgpt.ai
  baseurl_source: declared
  description: The Stealthify API from StealthGPT — 9 operation(s) for stealthify.
  name: StealthGPT Stealthify API
  slug: stealthgpt-ai-stealthify-api
artifact_total: 15
asyncapis:
- description: ''
  name: Stealthgpt Ai Webhooks
  slug: stealthgpt-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/stealthgpt-ai/capabilities/stealthgpt-ai-capability-edges.yml
  title: StealthGPT Business Capability Map
  type: CapabilityMap
  url: capabilities/stealthgpt-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stealthgpt-ai/agentic-access/stealthgpt-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stealthgpt-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stealthgpt-ai/plans/stealthgpt-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stealthgpt-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/rules/stealthgpt-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/stealthgpt-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/json-ld/stealthgpt-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stealthgpt-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/vocabulary/stealthgpt-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stealthgpt-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/asyncapi/stealthgpt-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stealthgpt-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/data-model/stealthgpt-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stealthgpt-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/stealthgpt-ai/changelog/stealthgpt-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stealthgpt-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/conventions/stealthgpt-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stealthgpt-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/conventions/stealthgpt-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stealthgpt-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stealthgpt-ai/security/stealthgpt-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stealthgpt-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stealthgpt-ai/authentication/stealthgpt-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stealthgpt-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/errors/stealthgpt-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stealthgpt-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stealthgpt-ai/conformance/stealthgpt-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stealthgpt-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stealthgpt-ai/llms/stealthgpt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stealthgpt-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/stealthgpt-ai/a2a/stealthgpt-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stealthgpt-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/stealthgpt-ai/well-known/stealthgpt-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stealthgpt-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/stealthgpt-ai/well-known/stealthgpt-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stealthgpt-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/stealthgpt-ai/hosts/stealthgpt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stealthgpt-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/stealthgpt-ai/vendors/stealthgpt-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stealthgpt-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/stealthgpt-ai/packages/stealthgpt-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/stealthgpt-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/stealthgpt-ai/packages/stealthgpt-ai-packages.yml
  title: ''
  type: Packages
  url: packages/stealthgpt-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stealthgpt.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stealthgpt.ai/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stealthgpt.ai/api-reference/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stealthgpt.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/stealthgpt-ai/security/stealthgpt-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stealthgpt-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stealthgpt-ai/security/stealthgpt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stealthgpt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stealthgpt.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stealthgpt.ai/
created: '2026-11-14'
description: StealthGPT provides AI-powered text humanization and detection services. Its platform rewrites AI‑generated content into natural, human‑like prose, offers AI detection scoring, and includes tools such as Stealth Writer, Stealth Agent, and PDF chat. The company also supplies watermark detection and removal for Claude, ChatGPT, Gemini, and other models, and offers white‑label and enterprise solutions. Documentation, pricing, and support are publicly available, and the service is accessible via a REST API.
image: https://www.stealthgpt.ai/stealthgpt-og.jpg
json_schemas:
- name: DetectResponse
  property_count: 5
  slug: stealthgpt-ai-detect-response
- name: StealthAgentApiGenerateResponse
  property_count: 9
  slug: stealthgpt-ai-stealth-agent-api-generate-response
- name: StealthifyApiCreateRunFileRequest
  property_count: 14
  slug: stealthgpt-ai-stealthify-api-create-run-file-request
- name: StealthifyApiCreateRunRequest
  property_count: 15
  slug: stealthgpt-ai-stealthify-api-create-run-request
- name: StealthifyRequest
  property_count: 12
  slug: stealthgpt-ai-stealthify-request
- name: StealthifyResponse
  property_count: 7
  slug: stealthgpt-ai-stealthify-response
jsonld:
- class_count: 28
  name: Stealthgpt Ai Context
  property_count: 50
  slug: stealthgpt-ai-context
layout: provider
modified: '2026-11-14'
name: StealthGPT
nav: Providers
network: true
overview: 'StealthGPT publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Stealthify API. Tagged areas include Company, Artificial Intelligence, Text-Humanization, and Detection.


  The StealthGPT catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  StealthGPT''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, and 26 more developer resources.'
plans:
- name: StealthGPT Plans Pricing
  plan_count: 3
  slug: stealthgpt-ai-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: StealthGPT API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: stealthgpt-ai-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StealthGPT Authentication
  slug: stealthgpt-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StealthGPT Domain Security
  slug: stealthgpt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StealthGPT Vulnerability Disclosure
  slug: stealthgpt-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stealthgpt-ai
tags:
- Company
- Artificial Intelligence
- Text-Humanization
- Detection
website: https://www.stealthgpt.ai
---
