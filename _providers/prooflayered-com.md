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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/prooflayered-com/plans/prooflayered-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prooflayered-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/prooflayered-com/llms/prooflayered-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prooflayered-com-llms.txt
- group: other
  href: https://artifacts.apis.io/prooflayered-com/hosts/prooflayered-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prooflayered-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prooflayered-com/vendors/prooflayered-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prooflayered-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prooflayered.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prooflayered.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://prooflayered.com/guides/
- group: auth
  href: https://artifacts.apis.io/prooflayered-com/security/prooflayered-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prooflayered-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prooflayered.com/
coverage:
  checked: '2026-11-22'
  detail: The provider's documentation site lists API references but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract is published.
  evidence:
  - status: 200
    url: https://prooflayered.com/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Prooflayered provides printable and editable Excel budget planners and spreadsheets for personal and household financial planning. Operated by FinalFlow (Thomas Hansen) in Denmark, the company offers a range of themed planners, including monthly, wedding, travel, and freelancer budgets, as well as Notion templates and customization studio options. All products are digital downloads with a one‑time purchase model, no subscriptions, and a 14‑day refund policy.
image: https://prooflayered.com/assets/social-card.png
layout: provider
modified: '2026-11-21'
name: Prooflayered
nav: Providers
network: true
overview: 'Prooflayered is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Budgeting, Excel, Digital Products, and Denmark.


  Prooflayered''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Prooflayered Plans Pricing
  plan_count: 9
  slug: prooflayered-com-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prooflayered Domain Security
  slug: prooflayered-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prooflayered-com
tags:
- Finance
- Budgeting
- Excel
- Digital Products
- Denmark
website: https://prooflayered.com/
---
