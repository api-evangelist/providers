---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 3
  name: Scope Agentic Access
  operation_count: 46
  slug: scope-online-agentic-access
  summary_line: 46 operations · 16 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://scope.online/v1
  baseurl_source: declared
  description: The action API from Scope — 16 operation(s) for action.
  name: Scope Action API
  slug: scope-online-action-api
- baseURL: https://scope.online/v1
  baseurl_source: declared
  description: The Openapi.json API from Scope — 1 operation(s) for openapi.json.
  name: Scope Openapi.json API
  slug: scope-online-openapi-json-api
- baseURL: https://scope.online/v1
  baseurl_source: declared
  description: The read API from Scope — 28 operation(s) for read.
  name: Scope Read API
  slug: scope-online-read-api
- baseURL: https://scope.online/v1
  baseurl_source: declared
  description: The Scope API API from Scope — 1 operation(s) for scope api.
  name: Scope Scope API
  slug: scope-online-scope-api-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/scope-online/agentic-access/scope-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scope-online-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scope-online/plans/scope-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scope-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scope-online/rules/scope-online-rules.yml
  title: ''
  type: Spectral
  url: rules/scope-online-rules.yml
- group: design
  href: https://artifacts.apis.io/scope-online/json-ld/scope-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scope-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/scope-online/vocabulary/scope-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scope-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scope-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scope-online/data-model/scope-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scope-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/scope-online/conventions/scope-online-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scope-online-conventions.yml
- group: design
  href: https://artifacts.apis.io/scope-online/conventions/scope-online-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scope-online-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scope-online/authentication/scope-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scope-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/scope-online/errors/scope-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scope-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scope-online/conformance/scope-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scope-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scope-online/llms/scope-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scope-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/scope-online/well-known/scope-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scope-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/scope-online/hosts/scope-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scope-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/scope-online/vendors/scope-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scope-online-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://scope.online/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://scope.online/docs
- group: auth
  href: https://artifacts.apis.io/scope-online/security/scope-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scope-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scope.online/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scope.online/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scope.online/terms
- group: operate
  title: ''
  type: Support
  url: https://scope.online/support
- group: commercial
  title: ''
  type: Pricing
  url: https://scope.online/pricing
created: '2026-11-23'
description: Scope Online Inc. provides an AI‑driven visibility platform that automatically scans, creates, and updates business listings across major AI search engines such as ChatGPT, Claude, Gemini, Google AI, and Perplexity. By submitting a website URL, businesses receive a free 60‑second scan and can enable autopilot monitoring to keep their AI presence up‑to‑date. The service includes content generation, continuous monitoring, and support, helping companies stay discoverable in AI‑powered search results without manual SEO effort.
jsonld:
- class_count: 6
  name: Scope Online Context
  property_count: 37
  slug: scope-online-context
layout: provider
modified: '2026-11-23'
name: Scope
nav: Providers
network: true
overview: 'Scope publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Action API, Openapi.json API, Read API, and 1 more. Tagged areas include Artificial Intelligence, Marketing, Automation, SEO, and Visibility.


  The Scope catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scope''s developer surface includes authentication, getting-started guide, API reference, support, pricing, and 19 more developer resources.'
plans:
- name: Scope Plans Pricing
  plan_count: 2
  slug: scope-online-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Scope API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 9
  slug: scope-online-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 57.5
    developer_ergonomics: 41.2
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scope Authentication
  slug: scope-online-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Scope Domain Security
  slug: scope-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scope-online
tags:
- Artificial Intelligence
- Marketing
- Automation
- SEO
- Visibility
- Company
website: https://scope.online/
---
