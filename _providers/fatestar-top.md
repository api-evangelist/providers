---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FateStar API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FateStar API
  slug: fatestar-top-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/fatestar-top/plans/fatestar-top-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fatestar-top-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fatestar-top/rules/fatestar-top-rules.yml
  title: ''
  type: Spectral
  url: rules/fatestar-top-rules.yml
- group: design
  href: https://artifacts.apis.io/fatestar-top/vocabulary/fatestar-top-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fatestar-top-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fatestar-top/conformance/fatestar-top-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fatestar-top-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fatestar-top/llms/fatestar-top-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fatestar-top-llms.txt
- group: other
  href: https://artifacts.apis.io/fatestar-top/hosts/fatestar-top-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fatestar-top-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fatestar.top/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fatestar.top/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fatestar.top/pricing
- group: start
  title: ''
  type: Login
  url: https://www.fatestar.top/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.fatestar.top/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fatestar.top/finance/developer
- group: company
  title: ''
  type: Blog
  url: https://www.fatestar.top/blog
- group: auth
  href: https://artifacts.apis.io/fatestar-top/security/fatestar-top-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fatestar-top-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fatestar.top/
coverage:
  checked: '2026-11-08'
  detail: Developer pages render via JavaScript and provide no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://www.fatestar.top/finance/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: 免费紫微斗数在线排盘，按三合派规则展示 14 主星、12 宫位与四化，并提供可追溯的 AI 解读和学习资料。Free online Zi Wei Dou Shu (Purple Star Astrology) chart calculator. See the 14 major stars, 12 palaces and Four Transformations under San He school rules, with traceable AI readings and study material for cultural learning and self-reflection.
image: https://www.fatestar.top/og/og-default.png
layout: provider
modified: '2026-11-08'
name: FateStar
nav: Providers
network: true
overview: 'FateStar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The FateStar catalog on APIs.io includes 1 Spectral governance ruleset.


  FateStar''s developer surface includes pricing, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: FateStar Plans Pricing
  plan_count: 4
  slug: fatestar-top-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: FateStar API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: fatestar-top-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 27.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 27.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FateStar Domain Security
  slug: fatestar-top-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fatestar-top
tags:
- Company
website: https://fatestar.top/
---
