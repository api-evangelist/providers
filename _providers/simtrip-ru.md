---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SimTrip Agentic Access
  operation_count: 1
  slug: simtrip-ru-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read‑only API providing country list and eSIM package pricing.
  name: SimTrip eSIM API
  slug: simtrip-esim-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/simtrip-ru/agentic-access/simtrip-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simtrip-ru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/simtrip-ru/rules/simtrip-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/simtrip-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/simtrip-ru/json-ld/simtrip-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simtrip-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/simtrip-ru/vocabulary/simtrip-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simtrip-ru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simtrip-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simtrip-ru/data-model/simtrip-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simtrip-ru-data-model.yml
- group: design
  href: https://artifacts.apis.io/simtrip-ru/conformance/simtrip-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simtrip-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simtrip-ru/llms/simtrip-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simtrip-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/simtrip-ru/mcp/simtrip-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simtrip-ru-mcp.yml
- group: other
  href: https://artifacts.apis.io/simtrip-ru/hosts/simtrip-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simtrip-ru-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simtrip.ru/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://simtrip.ru/press/
- group: company
  title: ''
  type: Blog
  url: https://simtrip.ru/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://simtrip.ru/llms.txt
- group: auth
  href: https://artifacts.apis.io/simtrip-ru/security/simtrip-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simtrip-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simtrip.ru
- group: docs
  title: ''
  type: Documentation
  url: https://simtrip.ru/ai/openapi.json
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://api.simtrip.ru/api/mcp
  - status: 200
    url: https://simtrip.ru
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: SimTrip provides a Russian eSIM travel service, offering digital SIM cards for tourists to access mobile data across multiple countries. The platform lists available countries, package prices, and supports various payment methods such as SBP, T‑Pay, and SberPay. It exposes a read‑only OpenAPI at /ai/openapi.json for country and pricing data, and an MCP endpoint for tool integration. Contact is available via Telegram @simtrip_support and email simtrip.ru@yandex.com.
image: https://simtrip.ru/og-simtrip-v2.png
jsonld:
- class_count: 4
  name: Simtrip Ru Context
  property_count: 16
  slug: simtrip-ru-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.simtrip.ru.
  name: SimTrip MCP Server
  slug: simtrip-ru-mcp-yml
modified: '2026-12-13'
name: SimTrip
nav: Providers
network: true
overview: 'SimTrip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Travel, Mobile Data, and Russia.


  The SimTrip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SimTrip''s developer surface includes engineering blog, API reference, documentation, and 14 more developer resources.'
plans:
- name: SimTrip Plans Pricing
  plan_count: 0
  slug: simtrip-ru-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SimTrip API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: simtrip-ru-rules
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 19.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 20.3
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SimTrip Domain Security
  slug: simtrip-ru-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-plans
  slug: simtrip-ru-get-plans
  url: https://artifacts.apis.io/simtrip-ru/skills/simtrip-ru-get-plans.md
slug: simtrip-ru
tags:
- Company
- eSIM
- Travel
- Mobile Data
- Russia
website: https://simtrip.ru
---
