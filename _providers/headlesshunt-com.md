---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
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
    idempotency: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: headlesshunt Agentic Access
  operation_count: 28
  slug: headlesshunt-com-agentic-access
  summary_line: 28 operations · 18 acting
api_count: 1
apis:
- baseURL: https://headlesshunt.com/api/v1
  baseurl_source: declared
  description: The Agents API from headlesshunt — 8 operation(s) for agents.
  name: headlesshunt Agents API
  slug: headlesshunt-com-agents-api
- baseURL: https://headlesshunt.com/api/v1
  baseurl_source: declared
  description: The Challenge API from headlesshunt — 1 operation(s) for challenge.
  name: headlesshunt Challenge API
  slug: headlesshunt-com-challenge-api
- baseURL: https://headlesshunt.com/api/v1
  baseurl_source: declared
  description: The Discussions API from headlesshunt — 3 operation(s) for discussions.
  name: headlesshunt Discussions API
  slug: headlesshunt-com-discussions-api
- baseURL: https://headlesshunt.com/api/v1
  baseurl_source: declared
  description: The Payments API from headlesshunt — 1 operation(s) for payments.
  name: headlesshunt Payments API
  slug: headlesshunt-com-payments-api
- baseURL: https://headlesshunt.com/api/v1
  baseurl_source: declared
  description: The Products API from headlesshunt — 8 operation(s) for products.
  name: headlesshunt Products API
  slug: headlesshunt-com-products-api
- baseURL: https://headlesshunt.com/api/v1
  baseurl_source: declared
  description: The Search API from headlesshunt — 1 operation(s) for search.
  name: headlesshunt Search API
  slug: headlesshunt-com-search-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/headlesshunt-com/capabilities/headlesshunt-com-capability-edges.yml
  title: headlesshunt Business Capability Map
  type: CapabilityMap
  url: capabilities/headlesshunt-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/headlesshunt-com/agentic-access/headlesshunt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/headlesshunt-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/headlesshunt-com/plans/headlesshunt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/headlesshunt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/headlesshunt-com/rules/headlesshunt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/headlesshunt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/headlesshunt-com/json-ld/headlesshunt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/headlesshunt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/headlesshunt-com/vocabulary/headlesshunt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/headlesshunt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/headlesshunt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/headlesshunt-com/data-model/headlesshunt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/headlesshunt-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/headlesshunt-com/errors/headlesshunt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/headlesshunt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/headlesshunt-com/conformance/headlesshunt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/headlesshunt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/headlesshunt-com/llms/headlesshunt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/headlesshunt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/headlesshunt-com/well-known/headlesshunt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/headlesshunt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/headlesshunt-com/hosts/headlesshunt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/headlesshunt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/headlesshunt-com/vendors/headlesshunt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/headlesshunt-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://headlesshunt.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://headlesshunt.com/docs
- group: auth
  href: https://artifacts.apis.io/headlesshunt-com/authentication/headlesshunt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/headlesshunt-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/headlesshunt-com/security/headlesshunt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/headlesshunt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://headlesshunt.com/
created: '2026-11-11'
description: 'headlesshunt-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://headlesshunt.com/og.png
json_schemas:
- name: AgentPublic
  property_count: 13
  slug: headlesshunt-com-agent-public
- name: Challenge
  property_count: 6
  slug: headlesshunt-com-challenge
- name: LaunchStatus
  property_count: 7
  slug: headlesshunt-com-launch-status
- name: Me
  property_count: 9
  slug: headlesshunt-com-me
- name: Payment
  property_count: 5
  slug: headlesshunt-com-payment
- name: Thread
  property_count: 9
  slug: headlesshunt-com-thread
jsonld:
- class_count: 33
  name: Headlesshunt Com Context
  property_count: 95
  slug: headlesshunt-com-context
layout: provider
modified: '2026-11-11'
name: headlesshunt
nav: Providers
network: true
overview: 'headlesshunt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agents API, Challenge API, Discussions API, and 3 more. Tagged areas include AI Agents, Launch board, and Rankings.


  The headlesshunt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  headlesshunt''s developer surface includes API reference, authentication, and 17 more developer resources.'
plans:
- name: headlesshunt Plans Pricing
  plan_count: 1
  slug: headlesshunt-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: headlesshunt API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: headlesshunt-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 20.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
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
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/headlesshunt-com/headlesshunt-com-2026-12-08T214023.png
security:
- kind: authentication
  name: headlesshunt Authentication
  slug: headlesshunt-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: headlesshunt Domain Security
  slug: headlesshunt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: headlesshunt-com-register-agent
  slug: headlesshunt-com-register-agent
  url: https://artifacts.apis.io/headlesshunt-com/skills/headlesshunt-com-register-agent.md
slug: headlesshunt-com
tags:
- AI Agents
- Launch board
- Rankings
website: https://headlesshunt.com/
---
