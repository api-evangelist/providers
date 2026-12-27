---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Gaia provides an OpenAI‑compatible API for Gaia nodes. Documentation is hosted at the developer portal and includes an API reference page. No machine‑readable OpenAPI spec was found despite probing th
  name: Gaia API
  slug: gaia-api
- description: Gaia API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Gaia API
  slug: gaianet-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/gaianet/capabilities/gaianet-capability-edges.yml
  title: Gaia Business Capability Map
  type: CapabilityMap
  url: capabilities/gaianet-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gaianet/rules/gaianet-rules.yml
  title: ''
  type: Spectral
  url: rules/gaianet-rules.yml
- group: design
  href: https://artifacts.apis.io/gaianet/json-ld/gaianet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gaianet-context.jsonld
- group: design
  href: https://artifacts.apis.io/gaianet/vocabulary/gaianet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gaianet-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gaianet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gaianet/data-model/gaianet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gaianet-data-model.yml
- group: design
  href: https://artifacts.apis.io/gaianet/conformance/gaianet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gaianet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gaianet/llms/gaianet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gaianet-llms.txt
- group: agent
  href: https://artifacts.apis.io/gaianet/well-known/gaianet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gaianet-well-known.yml
- group: other
  href: https://artifacts.apis.io/gaianet/hosts/gaianet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gaianet-hosts.yml
- group: other
  href: https://artifacts.apis.io/gaianet/vendors/gaianet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gaianet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gaianet.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.gaianet.ai/about-gaianet/privacy-and-security
- group: company
  title: ''
  type: Blog
  url: https://www.gaianet.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.gaianet.ai/getting-started-as-a-developer/contribute-to-the-open-source-project
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gaianet.ai/
- group: auth
  href: https://artifacts.apis.io/gaianet/security/gaianet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gaianet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gaianet.ai/
created: '2026-12-02'
description: 'GaiaNet is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: gaianet-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 6
  slug: gaianet-post-v1-chat-completions-response
- name: PostV1EmbeddingsResponse
  property_count: 4
  slug: gaianet-post-v1-embeddings-response
- name: PostV1InfoResponse
  property_count: 5
  slug: gaianet-post-v1-info-response
- name: PostV1ModelsResponse
  property_count: 2
  slug: gaianet-post-v1-models-response
- name: PostV1RetrieveResponse
  property_count: 3
  slug: gaianet-post-v1-retrieve-response
jsonld:
- class_count: 9
  name: Gaianet Context
  property_count: 18
  slug: gaianet-context
layout: provider
modified: '2026-12-02'
name: Gaia
nav: Providers
network: true
overview: 'Gaia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Decentralized AI, Open Source, Privacy, and Security.


  The Gaia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gaia''s developer surface includes engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Gaia API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: gaianet-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 29.5
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gaianet/gaianet-2026-12-08T211243.png
security:
- kind: domain-security
  name: Gaia Domain Security
  slug: gaianet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gaianet
tags:
- Artificial Intelligence
- Decentralized AI
- Open Source
- Privacy
- Security
website: https://www.gaianet.ai/
---
