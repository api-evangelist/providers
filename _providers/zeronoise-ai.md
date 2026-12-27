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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: ZeroNoise AI Agentic Access
  operation_count: 41
  slug: zeronoise-ai-agentic-access
  summary_line: 41 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://zeronoise.ai/api/v1
  baseurl_source: declared
  description: ZeroNoise Agent configuration and lifecycle.
  name: ZeroNoise AI Agents API
  slug: zeronoise-ai-agents-api
- baseURL: https://zeronoise.ai/api/v1
  baseurl_source: declared
  description: Published cited Briefs and generation.
  name: ZeroNoise AI Briefs API
  slug: zeronoise-ai-briefs-api
- baseURL: https://zeronoise.ai/api/v1
  baseurl_source: declared
  description: Agent authoring, feedback, proposals, and action requests.
  name: ZeroNoise AI Chats API
  slug: zeronoise-ai-chats-api
- baseURL: https://zeronoise.ai/api/v1
  baseurl_source: declared
  description: Free Agent follow relationships.
  name: ZeroNoise AI Follows API
  slug: zeronoise-ai-follows-api
- baseURL: https://zeronoise.ai/api/v1
  baseurl_source: declared
  description: Effective caller, organization, workspace, and authorization context.
  name: ZeroNoise AI Identity API
  slug: zeronoise-ai-identity-api
- baseURL: https://zeronoise.ai/api/v1
  baseurl_source: declared
  description: Durable asynchronous execution projections.
  name: ZeroNoise AI Operations API
  slug: zeronoise-ai-operations-api
- baseURL: https://zeronoise.ai/api/v1
  baseurl_source: declared
  description: Agent Source relationships and discovery.
  name: ZeroNoise AI Sources API
  slug: zeronoise-ai-sources-api
- baseURL: https://zeronoise.ai/api/v1
  baseurl_source: declared
  description: Organization billing gate, usage, and remaining allowance.
  name: ZeroNoise AI Usage API
  slug: zeronoise-ai-usage-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/zeronoise-ai/agentic-access/zeronoise-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zeronoise-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zeronoise-ai/rules/zeronoise-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zeronoise-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zeronoise-ai/json-ld/zeronoise-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zeronoise-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zeronoise-ai/vocabulary/zeronoise-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zeronoise-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zeronoise-ai/data-model/zeronoise-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zeronoise-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/zeronoise-ai/conventions/zeronoise-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zeronoise-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/zeronoise-ai/conventions/zeronoise-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zeronoise-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/zeronoise-ai/errors/zeronoise-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zeronoise-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zeronoise-ai/conformance/zeronoise-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeronoise-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zeronoise-ai/llms/zeronoise-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeronoise-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/zeronoise-ai/well-known/zeronoise-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeronoise-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zeronoise-ai/hosts/zeronoise-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zeronoise-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zeronoise-ai/vendors/zeronoise-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zeronoise-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://zeronoise.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://zeronoise.ai/billing/start/team
- group: auth
  href: https://artifacts.apis.io/zeronoise-ai/authentication/zeronoise-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeronoise-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zeronoise-ai/security/zeronoise-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeronoise-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeronoise.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zeronoise.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://zeronoise.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://zeronoise.ai/openapi/zeronoise-v1.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://zeronoise.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeronoise.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeronoise.ai/privacy
created: '2026-11-29'
description: ZeroNoise AI Ltd is an AI‑powered content intelligence platform that lets users create custom agents to monitor selected sources, analyse content, and generate cited briefs. Users can connect popular AI models like Claude or ChatGPT, set up automated research workflows, and access a REST API and CLI for integration. The service offers a free tier for public agents and paid plans starting at $20 per month, with features such as team collaboration, advanced source integrations, and enterprise security controls.
image: https://zeronoise.ai/images/meta/zeronoise-og-image-7e5279bbcac254fad271e1afb037ee8e.png?vsn=d
json_schemas:
- name: AgentConfigurationPatch
  property_count: 11
  slug: zeronoise-ai-agent-configuration-patch
- name: AgentConfiguration
  property_count: 11
  slug: zeronoise-ai-agent-configuration
- name: Agent
  property_count: 14
  slug: zeronoise-ai-agent
- name: Brief
  property_count: 13
  slug: zeronoise-ai-brief
- name: Operation
  property_count: 15
  slug: zeronoise-ai-operation
- name: Proposal
  property_count: 10
  slug: zeronoise-ai-proposal
jsonld:
- class_count: 57
  name: Zeronoise Ai Context
  property_count: 137
  slug: zeronoise-ai-context
layout: provider
modified: '2026-11-29'
name: ZeroNoise AI
nav: Providers
network: true
overview: 'ZeroNoise AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agents API, Briefs API, Chats API, and 5 more. Tagged areas include Artificial Intelligence, Content Intelligence, Automation, Monitoring, and Platform.


  The ZeroNoise AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ZeroNoise AI''s developer surface includes authentication, documentation, API reference, pricing, and 20 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ZeroNoise AI API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 2
  slug: zeronoise-ai-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ZeroNoise AI Authentication
  slug: zeronoise-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ZeroNoise AI Domain Security
  slug: zeronoise-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zeronoise-ai
tags:
- Artificial Intelligence
- Content Intelligence
- Automation
- Monitoring
- Platform
website: https://zeronoise.ai/
---
