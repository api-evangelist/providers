---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Clodo provides AI‑driven people search, enrichment and outreach APIs.
  name: Clodo API
  slug: clodo-api
artifact_total: 8
asyncapis:
- description: ''
  name: Clodo Webhooks
  slug: clodo-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/clodo/rate-limits/clodo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clodo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clodo/plans/clodo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clodo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clodo/rules/clodo-rules.yml
  title: ''
  type: Spectral
  url: rules/clodo-rules.yml
- group: design
  href: https://artifacts.apis.io/clodo/json-ld/clodo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clodo-context.jsonld
- group: design
  href: https://artifacts.apis.io/clodo/vocabulary/clodo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clodo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clodo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clodo/asyncapi/clodo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clodo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clodo/data-model/clodo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clodo-data-model.yml
- group: auth
  href: https://artifacts.apis.io/clodo/authentication/clodo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clodo-authentication.yml
- group: design
  href: https://artifacts.apis.io/clodo/conformance/clodo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clodo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clodo/llms/clodo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clodo-llms.txt
- group: other
  href: https://artifacts.apis.io/clodo/hosts/clodo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clodo-hosts.yml
- group: other
  href: https://artifacts.apis.io/clodo/vendors/clodo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clodo-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://clodo.ai/login
- group: auth
  href: https://artifacts.apis.io/clodo/security/clodo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clodo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clodo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://clodo.ai/api-info
- group: docs
  title: ''
  type: APIReference
  url: https://clodo.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://clodo.ai/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clodo.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clodo.ai/ToS
coverage:
  checked: '2026-12-14'
  detail: Docs provide a base URL but the OpenAPI spec at https://api-public.clodo.ai/openapi.json returns 403, no machine‑readable contract is available.
  evidence:
  - status: 403
    url: https://api-public.clodo.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Clodo provides a planet‑scale people sourcing platform that enables recruiters, sales teams, and go‑to‑market professionals to search, enrich, and sequence target personas. The service offers AI‑driven search, understanding, enrichment, and automated outreach, supporting use‑cases such as recruiting, expert networks, and reinforcement‑learning data generation. Clodo’s API lets developers integrate person search, data enrichment, and multi‑step email sequencing into their workflows, aiming to accelerate pipeline building and reduce manual prospecting effort.
image: https://clodo.ai/images/website_graphic.png
jsonld:
- class_count: 25
  name: Clodo Context
  property_count: 34
  slug: clodo-context
layout: provider
modified: '2026-12-14'
name: Clodo
nav: Providers
network: true
overview: 'Clodo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Artificial Intelligence, People Search, and Automation.


  The Clodo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clodo''s developer surface includes authentication, documentation, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: Clodo Plans Pricing
  plan_count: 1
  slug: clodo-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Clodo Rate Limits
  slug: clodo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Clodo API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 1
  slug: clodo-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 42.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 38.0
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 42.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clodo Authentication
  slug: clodo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clodo Domain Security
  slug: clodo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clodo
tags:
- Company
- Recruiting
- Artificial Intelligence
- People Search
- Automation
website: https://clodo.ai
---
