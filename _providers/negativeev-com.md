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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: NegativeEV Agentic Access
  operation_count: 7
  slug: negativeev-com-agentic-access
  summary_line: 7 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://negativeev.com
  baseurl_source: declared
  description: The A2a API from NegativeEV — 1 operation(s) for a2a.
  name: NegativeEV A2a API
  slug: negativeev-com-a2a-api
- baseURL: https://negativeev.com
  baseurl_source: declared
  description: The Keys API from NegativeEV — 2 operation(s) for keys.
  name: NegativeEV Keys API
  slug: negativeev-com-keys-api
- baseURL: https://negativeev.com
  baseurl_source: declared
  description: The Mcp API from NegativeEV — 1 operation(s) for mcp.
  name: NegativeEV MCP API
  slug: negativeev-com-mcp-api
- baseURL: https://negativeev.com
  baseurl_source: declared
  description: The Slate API from NegativeEV — 1 operation(s) for slate.
  name: NegativeEV Slate API
  slug: negativeev-com-slate-api
- baseURL: https://negativeev.com
  baseurl_source: declared
  description: The Usage API from NegativeEV — 1 operation(s) for usage.
  name: NegativeEV Usage API
  slug: negativeev-com-usage-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/negativeev-com/capabilities/negativeev-com-capability-edges.yml
  title: NegativeEV Business Capability Map
  type: CapabilityMap
  url: capabilities/negativeev-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/negativeev-com/agentic-access/negativeev-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/negativeev-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/negativeev-com/rules/negativeev-com-rules.yml
  title: ''
  type: Spectral
  url: rules/negativeev-com-rules.yml
- group: design
  href: https://artifacts.apis.io/negativeev-com/json-ld/negativeev-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/negativeev-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/negativeev-com/vocabulary/negativeev-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/negativeev-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/negativeev-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/negativeev-com/data-model/negativeev-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/negativeev-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/negativeev-com/authentication/negativeev-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/negativeev-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/negativeev-com/errors/negativeev-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/negativeev-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/negativeev-com/conformance/negativeev-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/negativeev-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/negativeev-com/llms/negativeev-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/negativeev-com-llms.txt
- group: other
  href: https://artifacts.apis.io/negativeev-com/a2a/negativeev-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/negativeev-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/negativeev-com/well-known/negativeev-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/negativeev-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/negativeev-com/hosts/negativeev-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/negativeev-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/negativeev-com/vendors/negativeev-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/negativeev-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/negativeev-com/security/negativeev-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/negativeev-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://negativeev.com/
- group: docs
  title: ''
  type: Documentation
  url: https://negativeev.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://negativeev.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://negativeev.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://negativeev.com/privacy
created: '2026-11-19'
description: NegativeEV provides a sports betting analysis platform that simulates millions of game outcomes to evaluate bet fairness. It offers tools like a parlay calculator, EV calculators, and detailed research pages covering various sports and betting markets. The service aims to help users avoid losing money by giving data-driven insights, not gambling advice. It is built by Jesse and the team, with continuous updates as of 2026.
image: https://negativeev.com/icon-512.png
json_schemas:
- name: Agent key, just minted
  property_count: 5
  slug: negativeev-com-agent-key-created
- name: Agent key
  property_count: 6
  slug: negativeev-com-agent-key
- name: JSON-RPC 2.0 request
  property_count: 4
  slug: negativeev-com-json-rpc-request
- name: JSON-RPC 2.0 response
  property_count: 4
  slug: negativeev-com-json-rpc-response
- name: Slate state
  property_count: 4
  slug: negativeev-com-slate
- name: Caller allowance
  property_count: 5
  slug: negativeev-com-usage
jsonld:
- class_count: 8
  name: Negativeev Com Context
  property_count: 27
  slug: negativeev-com-context
layout: provider
modified: '2026-11-19'
name: NegativeEV
nav: Providers
network: true
overview: 'NegativeEV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Keys API, MCP API, and 2 more. Tagged areas include Sports Betting, simulation analysis, parlay calculator, and AI Agents.


  The NegativeEV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NegativeEV''s developer surface includes authentication, documentation, API reference, and 18 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: NegativeEV API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: negativeev-com-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NegativeEV Authentication
  slug: negativeev-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NegativeEV Domain Security
  slug: negativeev-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: negativeev-com-manage-agent-keys
  slug: negativeev-com-manage-agent-keys
  url: https://artifacts.apis.io/negativeev-com/skills/negativeev-com-manage-agent-keys.md
slug: negativeev-com
tags:
- Sports Betting
- simulation analysis
- parlay calculator
- AI Agents
website: https://negativeev.com/
---
