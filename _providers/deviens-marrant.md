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
api_count: 1
apis:
- description: Provides a daily joke JSON endpoint and other humor content.
  name: Deviens Marrant API
  slug: deviens-marrant-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/deviens-marrant/plans/deviens-marrant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deviens-marrant-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/deviens-marrant/llms/deviens-marrant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deviens-marrant-llms.txt
- group: agent
  href: https://artifacts.apis.io/deviens-marrant/well-known/deviens-marrant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deviens-marrant-well-known.yml
- group: other
  href: https://artifacts.apis.io/deviens-marrant/hosts/deviens-marrant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deviens-marrant-hosts.yml
- group: other
  href: https://artifacts.apis.io/deviens-marrant/vendors/deviens-marrant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deviens-marrant-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://deviens-marrant.fr/developers
- group: company
  title: ''
  type: Blog
  url: https://deviens-marrant.fr/blog
- group: auth
  href: https://artifacts.apis.io/deviens-marrant/security/deviens-marrant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deviens-marrant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deviens-marrant.fr
coverage:
  checked: '2026-10-28'
  detail: The provider's developer portal contains only HTML pages without an OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://deviens-marrant.fr/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Deviens Marrant helps people become funny by offering over 140 jokes, 120 witty advice tips, and 80 stand‑up video breakdowns. The French‑language site provides daily jokes via a simple JSON endpoint and aims to improve users’ comedic timing and repartee.
image: https://deviens-marrant.fr/opengraph-image?1e659c12858170e0
layout: provider
modified: '2026-10-28'
name: Deviens Marrant
nav: Providers
network: true
overview: 'Deviens Marrant is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Humor, French, Entertainment, and Jokes.


  Deviens Marrant''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Deviens Marrant Plans Pricing
  plan_count: 1
  slug: deviens-marrant-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deviens-marrant/deviens-marrant-2026-11-03T130612.png
security:
- kind: domain-security
  name: Deviens Marrant Domain Security
  slug: deviens-marrant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deviens-marrant
tags:
- Company
- Humor
- French
- Entertainment
- Jokes
website: https://deviens-marrant.fr
---
