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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/monbatchcooking-fr/llms/monbatchcooking-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monbatchcooking-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/monbatchcooking-fr/hosts/monbatchcooking-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monbatchcooking-fr-hosts.yml
- group: auth
  href: https://artifacts.apis.io/monbatchcooking-fr/security/monbatchcooking-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monbatchcooking-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monbatchcooking.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://monbatchcooking.fr/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://monbatchcooking.fr/guide
- group: operate
  title: ''
  type: Support
  url: https://monbatchcooking.fr/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monbatchcooking.fr/mentions-legales
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monbatchcooking.fr/mentions-legales
coverage:
  checked: '2026-11-19'
  detail: MCP endpoint requires JSON-RPC POST which returned 400, indicating authentication is required.
  evidence:
  - status: 405
    url: https://api.monbatchcooking.fr/mcp
  reason: auth-required
  state: gated
created: '2026-11-19'
description: MonBatchCooking is a French free application that helps users plan and prepare batch cooking meals. It offers a complete, balanced weekly menu, timed cooking sessions, ingredient lists, and personalized preferences such as dietary restrictions, calorie goals, and appliance compatibility. The service generates meal plans automatically using AI, provides detailed recipes, and supports various kitchen devices like air fryers and robot cookers. It aims to simplify home cooking, reduce time spent in the kitchen, and promote healthy eating habits.
image: https://monbatchcooking.fr/images/partage.jpg
layout: provider
modified: '2026-11-19'
name: MonBatchCooking
nav: Providers
network: true
overview: 'MonBatchCooking is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cooking, Meal Planning, Artificial Intelligence, French, and Free.


  MonBatchCooking''s developer surface includes documentation, getting-started guide, support, and 6 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MonBatchCooking Domain Security
  slug: monbatchcooking-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: monbatchcooking-fr
tags:
- Cooking
- Meal Planning
- Artificial Intelligence
- French
- Free
website: https://monbatchcooking.fr/
---
