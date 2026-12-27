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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Runcrate provides OpenAI‑compatible inference and GPU infrastructure APIs.
  name: Runcrate API
  slug: runcrate-api
- baseURL: https://api.runcrate.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: 'Runcrate exposes two API surfaces. The inference API at `https://api.runcrate.ai/v1` is OpenAI-compatible: it accepts the standard OpenAI SDK with the base URL changed. The infrastructure API at `http'
  name: Runcrate API API
  slug: runcrate-api-api
artifact_total: 14
asyncapis:
- description: ''
  name: Runcrate Webhooks
  slug: runcrate-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/runcrate/mcp/runcrate-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/runcrate-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/runcrate/rules/runcrate-rules.yml
  title: ''
  type: Spectral
  url: rules/runcrate-rules.yml
- group: design
  href: https://artifacts.apis.io/runcrate/json-ld/runcrate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runcrate-context.jsonld
- group: design
  href: https://artifacts.apis.io/runcrate/vocabulary/runcrate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runcrate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runcrate/asyncapi/runcrate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/runcrate-webhooks.yml
- group: design
  href: https://artifacts.apis.io/runcrate/data-model/runcrate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runcrate-data-model.yml
- group: auth
  href: https://artifacts.apis.io/runcrate/security/runcrate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/runcrate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runcrate/authentication/runcrate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runcrate-authentication.yml
- group: design
  href: https://artifacts.apis.io/runcrate/errors/runcrate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runcrate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runcrate/conformance/runcrate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runcrate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runcrate/llms/runcrate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runcrate-llms.txt
- group: auth
  href: https://artifacts.apis.io/runcrate/well-known/runcrate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runcrate-security.txt
- group: auth
  href: https://artifacts.apis.io/runcrate/well-known/runcrate-runcrate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runcrate-runcrate-security.txt
- group: agent
  href: https://artifacts.apis.io/runcrate/well-known/runcrate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runcrate-well-known.yml
- group: other
  href: https://artifacts.apis.io/runcrate/hosts/runcrate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runcrate-hosts.yml
- group: other
  href: https://artifacts.apis.io/runcrate/vendors/runcrate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runcrate-vendors.yml
- group: auth
  href: https://artifacts.apis.io/runcrate/security/runcrate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runcrate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runcrate/security/runcrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runcrate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runcrate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.runcrate.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.runcrate.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.runcrate.ai/docs/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.runcrate.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runcrate.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.runcrate.ai/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runcrate.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runcrate.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/runcrate/terms/runcrate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runcrate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runcrate/privacy/runcrate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runcrate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runcrate/eligibility/runcrate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runcrate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/runcrate/data-license/runcrate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runcrate-data-license.yml
created: '2026-10-21'
description: Runcrate provides GPU-powered inference and compute platforms for AI agents. It offers OpenAI‑compatible APIs for large language models, dedicated GPU instances, storage volumes, and tools for training, fine‑tuning, and retrieval‑augmented generation. Customers can provision compute on demand, monitor usage, and integrate with popular frameworks via a unified API, enabling scalable, high‑performance AI workloads.
image: https://www.runcrate.ai/runcrate_branding/runcrate_banner.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 12
  slug: runcrate-chat-completion-request
- name: InstanceCreateRequest
  property_count: 15
  slug: runcrate-instance-create-request
- name: Instance
  property_count: 14
  slug: runcrate-instance
- name: InstanceType
  property_count: 9
  slug: runcrate-instance-type
- name: StorageVolume
  property_count: 11
  slug: runcrate-storage-volume
- name: TranscriptionResponse
  property_count: 4
  slug: runcrate-transcription-response
jsonld:
- class_count: 34
  name: Runcrate Context
  property_count: 95
  slug: runcrate-context
layout: provider
modified: '2026-10-21'
name: Runcrate
nav: Providers
network: true
overview: 'Runcrate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, GPU, Inference, Compute, and Platform.


  The Runcrate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Runcrate''s developer surface includes authentication, documentation, getting-started guide, support, pricing, signup flow, and 25 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Runcrate API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: runcrate-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.45
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 16.7
  previous_composite: 51.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runcrate/runcrate-2026-11-03T142619.png
security:
- kind: authentication
  name: Runcrate Authentication
  slug: runcrate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Runcrate Domain Security
  slug: runcrate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Runcrate Vulnerability Disclosure
  slug: runcrate-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: runcrate
tags:
- Artificial Intelligence
- GPU
- Inference
- Compute
- Platform
website: https://www.runcrate.ai/
---
