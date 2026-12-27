---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: LPSignal Agentic Access
  operation_count: 29
  slug: lpsignal-app-agentic-access
  summary_line: 29 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lpsignal.app
  baseurl_source: declared
  description: The account API from LPSignal — 7 operation(s) for account.
  name: LPSignal Account API
  slug: lpsignal-app-account-api
- baseURL: https://api.lpsignal.app
  baseurl_source: declared
  description: The agents API from LPSignal — 2 operation(s) for agents.
  name: LPSignal Agents API
  slug: lpsignal-app-agents-api
- baseURL: https://api.lpsignal.app
  baseurl_source: declared
  description: The meta API from LPSignal — 3 operation(s) for meta.
  name: LPSignal Meta API
  slug: lpsignal-app-meta-api
- baseURL: https://api.lpsignal.app
  baseurl_source: declared
  description: The pools API from LPSignal — 4 operation(s) for pools.
  name: LPSignal Pools API
  slug: lpsignal-app-pools-api
- baseURL: https://api.lpsignal.app
  baseurl_source: declared
  description: The signals API from LPSignal — 3 operation(s) for signals.
  name: LPSignal Signals API
  slug: lpsignal-app-signals-api
- baseURL: https://api.lpsignal.app
  baseurl_source: declared
  description: The smart LPs API from LPSignal — 4 operation(s) for smart lps.
  name: LPSignal smart LPs API
  slug: lpsignal-app-smart-lps-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/lpsignal-app/capabilities/lpsignal-app-capability-edges.yml
  title: LPSignal Business Capability Map
  type: CapabilityMap
  url: capabilities/lpsignal-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lpsignal-app/agentic-access/lpsignal-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lpsignal-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lpsignal-app/plans/lpsignal-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lpsignal-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lpsignal-app/rules/lpsignal-app-rules.yml
  title: ''
  type: Spectral
  url: rules/lpsignal-app-rules.yml
- group: design
  href: https://artifacts.apis.io/lpsignal-app/json-ld/lpsignal-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lpsignal-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/lpsignal-app/vocabulary/lpsignal-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lpsignal-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lpsignal-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lpsignal-app/data-model/lpsignal-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lpsignal-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/lpsignal-app/errors/lpsignal-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lpsignal-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lpsignal-app/conformance/lpsignal-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lpsignal-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lpsignal-app/llms/lpsignal-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lpsignal-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/lpsignal-app/well-known/lpsignal-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lpsignal-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lpsignal-app/hosts/lpsignal-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lpsignal-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/lpsignal-app/packages/lpsignal-app-packages.yml
  title: ''
  type: SDKs
  url: packages/lpsignal-app-packages.yml
- group: build
  href: https://artifacts.apis.io/lpsignal-app/packages/lpsignal-app-packages.yml
  title: ''
  type: Packages
  url: packages/lpsignal-app-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lpsignal.app/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://lpsignal.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/lpsignal-app/authentication/lpsignal-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lpsignal-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lpsignal-app/security/lpsignal-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lpsignal-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lpsignal.app/
- group: docs
  title: ''
  type: Documentation
  url: https://lpsignal.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://lpsignal.app/pricing
created: '2026-11-17'
description: LPSignal provides a platform that monitors concentrated‑liquidity liquidity‑provider (LP) opportunities across multiple decentralized exchanges and blockchains. It back‑tests pool fee growth hourly, calculates net APR (fees minus impermanent loss), and publishes signals, risk alerts, and a smart‑LP leaderboard. Free and paid plans offer API access (REST, WebSocket, webhooks), SDKs for Node.js and Python, and MCP endpoints for AI agents.
image: https://lpsignal.app/og.png
json_schemas:
- name: Account
  property_count: 8
  slug: lpsignal-app-account
- name: PoolListItem
  property_count: 12
  slug: lpsignal-app-pool-list-item
- name: RuleInput
  property_count: 14
  slug: lpsignal-app-rule-input
- name: Rule
  property_count: 18
  slug: lpsignal-app-rule
- name: Signal
  property_count: 14
  slug: lpsignal-app-signal
jsonld:
- class_count: 5
  name: Lpsignal App Context
  property_count: 44
  slug: lpsignal-app-context
layout: provider
modified: '2026-11-17'
name: LPSignal
nav: Providers
network: true
overview: 'LPSignal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Agents API, Meta API, and 3 more. Tagged areas include LP Signals and Impermanent Loss.


  The LPSignal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LPSignal''s developer surface includes API reference, authentication, documentation, pricing, and 18 more developer resources.'
plans:
- name: LPSignal Plans Pricing
  plan_count: 3
  slug: lpsignal-app-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: LPSignal API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 3
  slug: lpsignal-app-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 42.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: LPSignal Authentication
  slug: lpsignal-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LPSignal Domain Security
  slug: lpsignal-app-domain-security
  summary_line: DMARC
skill_count: 1
skills:
- name: lpsignal-app-manage-account-rules
  slug: lpsignal-app-manage-account-rules
  url: https://artifacts.apis.io/lpsignal-app/skills/lpsignal-app-manage-account-rules.md
slug: lpsignal-app
tags:
- LP Signals
- Impermanent Loss
website: https://lpsignal.app/
---
