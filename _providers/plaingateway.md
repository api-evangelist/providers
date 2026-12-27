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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: plaingateway Agentic Access
  operation_count: 1
  slug: plaingateway-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.plaingateway.com/api/v1
  baseurl_source: declared
  description: The Chat Completions API from plaingateway — 1 operation(s) for chat completions.
  name: plaingateway Chat Completions API
  slug: plaingateway-chat-completions-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/plaingateway/capabilities/plaingateway-capability-edges.yml
  title: plaingateway Business Capability Map
  type: CapabilityMap
  url: capabilities/plaingateway-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/plaingateway/vocabulary/plaingateway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plaingateway-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plaingateway/data-model/plaingateway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plaingateway-data-model.yml
- group: agent
  href: https://artifacts.apis.io/plaingateway/agentic-access/plaingateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plaingateway-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plaingateway/plans/plaingateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plaingateway-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plaingateway/rules/plaingateway-rules.yml
  title: ''
  type: Spectral
  url: rules/plaingateway-rules.yml
- group: operate
  href: https://artifacts.apis.io/plaingateway/changelog/plaingateway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plaingateway-changelog.yml
- group: auth
  href: https://artifacts.apis.io/plaingateway/authentication/plaingateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plaingateway-authentication.yml
- group: design
  href: https://artifacts.apis.io/plaingateway/errors/plaingateway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plaingateway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plaingateway/conformance/plaingateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plaingateway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plaingateway/llms/plaingateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plaingateway-llms.txt
- group: other
  href: https://artifacts.apis.io/plaingateway/hosts/plaingateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plaingateway-hosts.yml
- group: other
  href: https://artifacts.apis.io/plaingateway/vendors/plaingateway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plaingateway-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plaingateway.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plaingateway.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://plaingateway.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://plaingateway.com/docs/overview/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://plaingateway.com/docs/api/api-keys
- group: auth
  href: https://artifacts.apis.io/plaingateway/security/plaingateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plaingateway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plaingateway.com
- group: docs
  title: ''
  type: Documentation
  url: https://plaingateway.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://plaingateway.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://plaingateway.com/signup
- group: start
  title: ''
  type: Login
  url: https://plaingateway.com/login
created: '2026-11-11'
description: plaingateway is a free OpenRouter alternative offering the same API as OpenRouter at the provider's list price, with 0% platform fee and no subscription. Users can earn up to 20% bonus credit when adding money. The service supports any OpenAI-compatible base URL and model IDs, targeting developers seeking cost-effective LLM access.
json_schemas:
- name: ChatCompletion
  property_count: 0
  slug: plaingateway-chat-completion
- name: ChatRequest
  property_count: 0
  slug: plaingateway-chat-request
layout: provider
modified: '2026-11-11'
name: plaingateway
nav: Providers
network: true
overview: 'plaingateway publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Chat Completions API. Tagged areas include Company, LLM, API Gateway, OpenRouter-Alternative, and Free.


  The plaingateway catalog on APIs.io includes 1 Spectral governance ruleset.


  plaingateway''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, pricing, signup flow, and 17 more developer resources.'
plans:
- name: plaingateway Plans Pricing
  plan_count: 1
  slug: plaingateway-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: plaingateway API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: plaingateway-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 8.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 39.5
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: plaingateway Authentication
  slug: plaingateway-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: plaingateway Domain Security
  slug: plaingateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plaingateway
tags:
- Company
- LLM
- API Gateway
- OpenRouter-Alternative
- Free
website: https://plaingateway.com
---
