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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 5
  name: widewired-com Agentic Access
  operation_count: 103
  slug: widewired-com-agentic-access
  summary_line: 103 operations · 49 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dev-api.widewired.com
  baseurl_source: declared
  description: The account API from widewired-com, for account.
  name: widewired-com Account API
  slug: widewired-com-account-api
- baseURL: https://dev-api.widewired.com
  baseurl_source: declared
  description: The billing API from widewired-com, for billing.
  name: widewired-com Billing API
  slug: widewired-com-billing-api
- baseURL: https://dev-api.widewired.com
  baseurl_source: declared
  description: The controller API from widewired-com, for controller.
  name: widewired-com Controller API
  slug: widewired-com-controller-api
- baseURL: https://dev-api.widewired.com
  baseurl_source: declared
  description: The livechat API from widewired-com, for livechat.
  name: widewired-com Livechat API
  slug: widewired-com-livechat-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/widewired-com/capabilities/widewired-com-capability-edges.yml
  title: widewired-com Business Capability Map
  type: CapabilityMap
  url: capabilities/widewired-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/widewired-com/agentic-access/widewired-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/widewired-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/widewired-com/rules/widewired-com-rules.yml
  title: ''
  type: Spectral
  url: rules/widewired-com-rules.yml
- group: design
  href: https://artifacts.apis.io/widewired-com/vocabulary/widewired-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/widewired-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/widewired-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/widewired-com/errors/widewired-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/widewired-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/widewired-com/conformance/widewired-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/widewired-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/widewired-com/llms/widewired-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/widewired-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/widewired-com/well-known/widewired-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/widewired-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/widewired-com/well-known/widewired-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/widewired-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/widewired-com/hosts/widewired-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/widewired-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/widewired-com/vendors/widewired-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/widewired-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.widewired.com/page/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.widewired.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.widewired.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/widewired-com/authentication/widewired-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/widewired-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/widewired-com/security/widewired-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/widewired-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://widewired.com/
created: '2026-11-28'
description: 'widewired-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-28'
name: widewired-com
nav: Providers
network: true
overview: 'widewired-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Billing API, Controller API, and 1 more. Tagged areas include Company.


  The widewired-com catalog on APIs.io includes 1 Spectral governance ruleset.


  widewired-com''s developer surface includes getting-started guide, documentation, API reference, authentication, and 14 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: widewired-com API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: widewired-com-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 52.1
    developer_ergonomics: 45.8
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: widewired-com Authentication
  slug: widewired-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: widewired-com Domain Security
  slug: widewired-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: widewired-com
tags:
- Company
website: https://widewired.com/
---
