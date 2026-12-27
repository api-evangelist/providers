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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://backend.trykura.com
  baseurl_source: declared
  description: Kura AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Kura AI API
  slug: kura-ai-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/kura-ai/rules/kura-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kura-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kura-ai/json-ld/kura-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kura-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kura-ai/vocabulary/kura-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kura-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kura-ai/data-model/kura-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kura-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kura-ai/authentication/kura-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kura-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/kura-ai/conformance/kura-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kura-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kura-ai/llms/kura-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kura-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/kura-ai/a2a/kura-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kura-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kura-ai/well-known/kura-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kura-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kura-ai/hosts/kura-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kura-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kura-ai/vendors/kura-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kura-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trykura.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trykura.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trykura.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/kura-ai/security/kura-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kura-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trykura.com
coverage:
  checked: '2026-12-20'
  detail: The homepage returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://kura.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: 'Kura AI is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetApiGetSessionResultSessionidResponse
  property_count: 2
  slug: kura-ai-get-api-get-session-result-sessionid-response
- name: GetApiGetSessionSessionidResponse
  property_count: 2
  slug: kura-ai-get-api-get-session-sessionid-response
- name: PostApiUpsertAgentAuthProfileRequest
  property_count: 6
  slug: kura-ai-post-api-upsert-agent-auth-profile-request
- name: PostApiUpsertAgentAuthProfileResponse
  property_count: 3
  slug: kura-ai-post-api-upsert-agent-auth-profile-response
- name: PostRunAgentRequest
  property_count: 5
  slug: kura-ai-post-run-agent-request
- name: PostRunAgentResponse
  property_count: 4
  slug: kura-ai-post-run-agent-response
jsonld:
- class_count: 6
  name: Kura Ai Context
  property_count: 13
  slug: kura-ai-context
layout: provider
modified: '2026-12-20'
name: Kura AI
nav: Providers
network: true
overview: 'Kura AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Browser, Agents, and Automation.


  The Kura AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kura AI''s developer surface includes authentication, getting-started guide, documentation, API reference, and 12 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Kura AI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: kura-ai-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 60.7
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kura AI Authentication
  slug: kura-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kura AI Domain Security
  slug: kura-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kura-ai
tags:
- Company
- Artificial Intelligence
- Browser
- Agents
- Automation
- Platform
website: https://trykura.com
---
