---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/selectic-ai/plans/selectic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selectic-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/selectic-ai/llms/selectic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selectic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/selectic-ai/well-known/selectic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/selectic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/selectic-ai/hosts/selectic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/selectic-ai-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://selectic.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://selectic.ai/docs
- group: auth
  href: https://artifacts.apis.io/selectic-ai/security/selectic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selectic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selectic.ai/
- group: other
  title: ''
  type: Games
  url: https://selectic.ai/games/
- group: other
  title: ''
  type: Apps
  url: https://selectic.ai/apps/
- group: build
  title: ''
  type: Tools
  url: https://selectic.ai/tools/
- group: operate
  title: ''
  type: Support
  url: https://selectic.ai/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://selectic.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://selectic.ai/terms.html
- group: other
  title: ''
  type: DeleteData
  url: https://selectic.ai/delete-data.html
coverage:
  checked: '2026-11-24'
  detail: Documentation at https://selectic.ai/docs provides HTML but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://selectic.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Selectic, Inc. provides personal AI solutions, offering customizable AI assistants for games, apps, and tools. Their platform enables users to interact with AI that adapts to individual preferences, handling calls, messages, and daily tasks. Based in Palm Coast, Florida, Selectic focuses on making general AI personal and useful for everyday life, with a suite of products across entertainment and productivity.
image: https://selectic.ai/assets/og.jpg?v=470
layout: provider
modified: '2026-11-24'
name: Selectic, Inc.
nav: Providers
network: true
overview: 'Selectic, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Personalization, Productivity, Entertainment, and Florida.


  Selectic, Inc.''s developer surface includes pricing, documentation, tooling, support, and 11 more developer resources.'
plans:
- name: Selectic, Inc. Plans Pricing
  plan_count: 5
  slug: selectic-ai-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Selectic, Inc. Domain Security
  slug: selectic-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: selectic-ai
tags:
- Artificial Intelligence
- Personalization
- Productivity
- Entertainment
- Florida
website: https://selectic.ai/
---
