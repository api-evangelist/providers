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
  band: agent-aware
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to RegAI legal AI services
  name: RegAI API
  slug: regai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/regai-tw/plans/regai-tw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regai-tw-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/regai-tw/llms/regai-tw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regai-tw-llms.txt
- group: agent
  href: https://artifacts.apis.io/regai-tw/well-known/regai-tw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/regai-tw-well-known.yml
- group: other
  href: https://artifacts.apis.io/regai-tw/hosts/regai-tw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regai-tw-hosts.yml
- group: other
  href: https://artifacts.apis.io/regai-tw/vendors/regai-tw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/regai-tw-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://regai.tw/mcp/security
- group: commercial
  title: ''
  type: Pricing
  url: https://regai.tw/pricing
- group: company
  title: ''
  type: Blog
  url: https://regai.tw/blog
- group: auth
  href: https://artifacts.apis.io/regai-tw/security/regai-tw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regai-tw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regai.tw/
- group: docs
  title: ''
  type: Documentation
  url: https://regai.tw/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://regai.tw/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regai.tw/privacy
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://regai.tw/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: RegAI is a Taiwan-based legal AI assistant that provides conversational access to Taiwanese statutes, court judgments, and specialized regulations in finance, economics, and intellectual property. It returns source citations and also offers a legal MCP for integration with Claude and ChatGPT, enabling developers to query Taiwan law programmatically.
image: https://regai.tw/og.png
layout: provider
modified: '2026-11-22'
name: RegAI
nav: Providers
network: true
overview: 'RegAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Legal Tech, Taiwan, Law, and Conversational AI.


  RegAI''s developer surface includes pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: RegAI Plans Pricing
  plan_count: 4
  slug: regai-tw-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 17.9
      score: 19.3
      weight: 0.15
    base: 20.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 20.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RegAI Domain Security
  slug: regai-tw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: regai-tw
tags:
- Artificial Intelligence
- Legal Tech
- Taiwan
- Law
- Conversational AI
website: https://regai.tw/
---
