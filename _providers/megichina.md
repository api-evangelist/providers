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
- description: Provides accounting related endpoints such as Accounts, Banks, Contacts, etc., as documented in the developer portal.
  name: Megichina API
  slug: megichina-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/megichina/plans/megichina-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/megichina-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/megichina/hosts/megichina-hosts.yml
  title: ''
  type: Hosts
  url: hosts/megichina-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://main.megichina.com/Account/Register
- group: docs
  title: ''
  type: Documentation
  url: https://developer.megichina.com/
- group: auth
  href: https://artifacts.apis.io/megichina/security/megichina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/megichina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.megichina.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.megichina.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.megichina.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.megichina.com/
coverage:
  checked: '2026-12-14'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://developer.megichina.com/
  - status: 404
    url: https://developer.megichina.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Megichina provides cloud‑based accounting software tailored for businesses operating in China and broader Asia. The platform offers multi‑currency handling, Fapiao (VAT receipt) management, bank reconciliation, expense claims, fixed‑asset tracking, and comprehensive financial reporting. It supports Chinese regulatory requirements, offers a Chinese‑language interface, and integrates with local banking systems, aiming to simplify bookkeeping for SMEs and larger enterprises alike.
layout: provider
modified: '2026-12-14'
name: Megichina
nav: Providers
network: true
overview: 'Megichina is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Cloud Software, China, Software-as-a-Service, and Business Finance.


  Megichina''s developer surface includes signup flow, documentation, pricing, engineering blog, and 5 more developer resources.'
plans:
- name: Megichina Plans Pricing
  plan_count: 1
  slug: megichina-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 15.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Megichina Domain Security
  slug: megichina-domain-security
  summary_line: no transport/DNS hardening detected
slug: megichina
tags:
- Accounting
- Cloud Software
- China
- Software-as-a-Service
- Business Finance
- Company
website: https://www.megichina.com
---
