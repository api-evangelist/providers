---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 8
  name: PZERO Agentic Access
  operation_count: 96
  slug: pzero-studio-agentic-access
  summary_line: 96 operations · 46 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pzero.studio
  baseurl_source: declared
  description: Buyer account (session cookie)
  name: PZERO Account API
  slug: pzero-studio-account-api
- baseURL: https://api.pzero.studio
  baseurl_source: declared
  description: Agent self-service (Bearer pzero_... API key, no browser)
  name: PZERO Agent API
  slug: pzero-studio-agent-api
- baseURL: https://api.pzero.studio
  baseurl_source: declared
  description: SIWE sign-in and session lifecycle
  name: PZERO Auth API
  slug: pzero-studio-auth-api
- baseURL: https://api.pzero.studio
  baseurl_source: declared
  description: Bearer pzero_... API key
  name: PZERO Inference API
  slug: pzero-studio-inference-api
- baseURL: https://api.pzero.studio
  baseurl_source: declared
  description: No authentication
  name: PZERO Public API
  slug: pzero-studio-public-api
- baseURL: https://api.pzero.studio
  baseurl_source: declared
  description: Supplier operations (session cookie)
  name: PZERO Supply API
  slug: pzero-studio-supply-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/pzero-studio/capabilities/pzero-studio-capability-edges.yml
  title: PZERO Business Capability Map
  type: CapabilityMap
  url: capabilities/pzero-studio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pzero-studio/agentic-access/pzero-studio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pzero-studio-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pzero-studio/plans/pzero-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pzero-studio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pzero-studio/rules/pzero-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/pzero-studio-rules.yml
- group: design
  href: https://artifacts.apis.io/pzero-studio/json-ld/pzero-studio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pzero-studio-context.jsonld
- group: design
  href: https://artifacts.apis.io/pzero-studio/vocabulary/pzero-studio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pzero-studio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pzero-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pzero-studio/data-model/pzero-studio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pzero-studio-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pzero-studio/authentication/pzero-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pzero-studio-authentication.yml
- group: design
  href: https://artifacts.apis.io/pzero-studio/errors/pzero-studio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pzero-studio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pzero-studio/conformance/pzero-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pzero-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pzero-studio/llms/pzero-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pzero-studio-llms.txt
- group: other
  href: https://artifacts.apis.io/pzero-studio/hosts/pzero-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pzero-studio-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pzero.studio/agents/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pzero.studio/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pzero.studio/llms.txt
- group: auth
  href: https://artifacts.apis.io/pzero-studio/security/pzero-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pzero-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pzero.studio/
created: '2026-11-22'
description: PZERO is a frontier-first AI marketplace that offers private AI models across video, image, and chat. Users can top up a prepaid balance using USDC on Base, set maximum spend limits, and access a curated collection of frontier models. The platform emphasizes privacy-first upstream models, a single credit balance for multiple AI services, and transparent pricing with no invoices. It aims to simplify AI consumption for creators and developers by providing a unified credit system and easy model exploration.
image: https://pzero.studio/og-card.png
json_schemas:
- name: Capacity
  property_count: 6
  slug: pzero-studio-capacity
- name: ChatCompletionRequest
  property_count: 4
  slug: pzero-studio-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: pzero-studio-chat-completion-response
- name: MarketStats
  property_count: 9
  slug: pzero-studio-market-stats
- name: Model
  property_count: 18
  slug: pzero-studio-model
- name: SignupSuccess
  property_count: 12
  slug: pzero-studio-signup-success
jsonld:
- class_count: 23
  name: Pzero Studio Context
  property_count: 111
  slug: pzero-studio-context
layout: provider
modified: '2026-11-22'
name: PZERO
nav: Providers
network: true
overview: 'PZERO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Agent API, Auth API, and 3 more. Tagged areas include Artificial Intelligence, Marketplace, Frontier, Private Models, and Credit.


  The PZERO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PZERO''s developer surface includes authentication, getting-started guide, documentation, API reference, and 14 more developer resources.'
plans:
- name: PZERO Plans Pricing
  plan_count: 1
  slug: pzero-studio-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PZERO API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: pzero-studio-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 37.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.36
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: PZERO Authentication
  slug: pzero-studio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PZERO Domain Security
  slug: pzero-studio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-llms-txt
  slug: pzero-studio-get-llms-txt-skill
  url: https://artifacts.apis.io/pzero-studio/skills/pzero-studio-get-llms-txt-skill.md
slug: pzero-studio
tags:
- Artificial Intelligence
- Marketplace
- Frontier
- Private Models
- Credit
website: https://pzero.studio/
---
