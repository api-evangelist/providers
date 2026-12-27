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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Freya provides a text‑to‑speech API as documented in their developer reference.
  name: Freya API
  slug: freya-api-2
- baseURL: https://stt.freyavoice.ai
  baseurl_source: declared
  description: Freya API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Freya API
  slug: freya-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/freya/rules/freya-rules.yml
  title: ''
  type: Spectral
  url: rules/freya-rules.yml
- group: design
  href: https://artifacts.apis.io/freya/json-ld/freya-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freya-context.jsonld
- group: design
  href: https://artifacts.apis.io/freya/vocabulary/freya-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freya-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freya/data-model/freya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freya-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.freyavoice.ai/security
- group: auth
  href: https://artifacts.apis.io/freya/authentication/freya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freya-authentication.yml
- group: design
  href: https://artifacts.apis.io/freya/conformance/freya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freya-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freya/llms/freya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freya-llms.txt
- group: other
  href: https://artifacts.apis.io/freya/a2a/freya-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/freya-a2a.yml
- group: agent
  href: https://artifacts.apis.io/freya/well-known/freya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freya-well-known.yml
- group: other
  href: https://artifacts.apis.io/freya/hosts/freya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freya-hosts.yml
- group: other
  href: https://artifacts.apis.io/freya/vendors/freya-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freya-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freyavoice.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freyavoice.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freyavoice.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.freyavoice.ai/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freyavoiceai
- group: company
  title: ''
  type: Blog
  url: https://www.freyavoice.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.freyavoice.ai/getting-started/creating-workspace
- group: docs
  title: ''
  type: Documentation
  url: https://docs.freyavoice.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.freyavoice.ai/api-reference/authentication
- group: auth
  href: https://artifacts.apis.io/freya/security/freya-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/freya-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/freya/security/freya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freyavoice.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.freyavoice.ai/api/mcp
  - status: 200
    url: https://freyavoice.ai/
  reason: partner-login
  state: gated
created: '2026-12-16'
description: Freya is an AI voice technology company offering high-fidelity text‑to‑speech models. Their flagship product, Freya TTS Adam V1, provides an English voice model with human‑like quality, showcased on their website with demo audio and detailed research. Backed by Y‑Combinator, Freya focuses on cutting‑edge speech synthesis for developers and enterprises, emphasizing realistic voice generation and easy API integration.
image: https://freyavoice.ai/og/genesis-en.jpg
json_schemas:
- name: DeleteApiV2CampaignResponse
  property_count: 2
  slug: freya-delete-api-v2-campaign-response
- name: GetApiV2CampaignResponse
  property_count: 2
  slug: freya-get-api-v2-campaign-response
- name: GetCampaignResponse
  property_count: 6
  slug: freya-get-campaign-response
- name: PostApiV2CampaignResponse
  property_count: 2
  slug: freya-post-api-v2-campaign-response
- name: PostV1AudioSpeechRequest
  property_count: 4
  slug: freya-post-v1-audio-speech-request
- name: PostV1AudioSpeechResponse
  property_count: 2
  slug: freya-post-v1-audio-speech-response
jsonld:
- class_count: 8
  name: Freya Context
  property_count: 14
  slug: freya-context
layout: provider
modified: '2026-12-16'
name: Freya
nav: Providers
network: true
overview: 'Freya is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice, Text-to-Speech, and Startups.


  The Freya catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Freya''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Freya API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: freya-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 17.9
      score: 25.9
      weight: 0.15
    base: 33.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 34.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Freya Authentication
  slug: freya-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Freya Domain Security
  slug: freya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Freya Trust Center
  slug: freya-trust-center
  summary_line: SOC 2, GDPR
slug: freya
tags:
- Company
- Artificial Intelligence
- Voice
- Text-to-Speech
- Startups
website: https://freyavoice.ai/
---
