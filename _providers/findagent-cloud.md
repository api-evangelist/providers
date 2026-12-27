---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: three_quarters
    consent_identity: signal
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
    operation_distinctiveness: false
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
  score: 36.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FindAgent API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FindAgent API
  slug: findagent-cloud-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/findagent-cloud/capabilities/findagent-cloud-capability-edges.yml
  title: FindAgent Business Capability Map
  type: CapabilityMap
  url: capabilities/findagent-cloud-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/findagent-cloud/plans/findagent-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findagent-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/findagent-cloud/rules/findagent-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/findagent-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/findagent-cloud/json-ld/findagent-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/findagent-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/findagent-cloud/vocabulary/findagent-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/findagent-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/findagent-cloud/data-model/findagent-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/findagent-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/findagent-cloud/cli/findagent-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/findagent-cloud-cli.yml
- group: design
  href: https://artifacts.apis.io/findagent-cloud/conformance/findagent-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findagent-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findagent-cloud/llms/findagent-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findagent-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/findagent-cloud/well-known/findagent-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/findagent-cloud-security.txt
- group: auth
  href: https://artifacts.apis.io/findagent-cloud/well-known/findagent-cloud-beta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/findagent-cloud-beta-security.txt
- group: agent
  href: https://artifacts.apis.io/findagent-cloud/well-known/findagent-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findagent-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/findagent-cloud/hosts/findagent-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findagent-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/findagent-cloud/vendors/findagent-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findagent-cloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findagent.cloud/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.findagent.cloud/
- group: auth
  title: ''
  type: Security
  url: https://findagent.cloud/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findagent.cloud/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://findagent.cloud/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://findagent.cloud/docs
- group: company
  title: ''
  type: Blog
  url: https://findagent.cloud/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://findagent.cloud/docs/md
- group: auth
  href: https://artifacts.apis.io/findagent-cloud/security/findagent-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/findagent-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/findagent-cloud/security/findagent-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findagent-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findagent.cloud/
coverage:
  checked: '2026-11-08'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://findagent.cloud/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FindAgent is a cross‑LLM AI agent marketplace and MCP platform that lists human‑reviewed agents, provides a marketplace for AI tools, and scans each agent for safety. It supports major models like Claude, ChatGPT, and Gemini, offering developers a unified interface to discover, integrate, and manage AI agents across multiple large language models. The platform emphasizes security, compliance, and easy integration for enterprises and developers alike.
image: https://findagent.cloud/opengraph-image?9e97bd84a8b4021b
json_schemas:
- name: PostApiAuthDeviceCodeRequest
  property_count: 2
  slug: findagent-cloud-post-api-auth-device-code-request
- name: PostApiAuthDeviceCodeResponse
  property_count: 6
  slug: findagent-cloud-post-api-auth-device-code-response
- name: PostApiAuthDeviceTokenRequest
  property_count: 3
  slug: findagent-cloud-post-api-auth-device-token-request
- name: PostApiAuthDeviceTokenResponse
  property_count: 3
  slug: findagent-cloud-post-api-auth-device-token-response
jsonld:
- class_count: 4
  name: Findagent Cloud Context
  property_count: 11
  slug: findagent-cloud-context
layout: provider
modified: '2026-11-08'
name: FindAgent
nav: Providers
network: true
overview: 'FindAgent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, MCP, Agents, and LLM.


  The FindAgent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FindAgent''s developer surface includes CLI, pricing, documentation, engineering blog, getting-started guide, and 20 more developer resources.'
plans:
- name: FindAgent Plans Pricing
  plan_count: 5
  slug: findagent-cloud-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: FindAgent API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: findagent-cloud-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 36.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.28
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 24.4
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 38.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FindAgent Domain Security
  slug: findagent-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FindAgent Vulnerability Disclosure
  slug: findagent-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: findagent-cloud
tags:
- Artificial Intelligence
- Marketplace
- MCP
- Agents
- LLM
website: https://findagent.cloud/
---
