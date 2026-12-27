---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/remode-app/plans/remode-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remode-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/remode-app/llms/remode-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remode-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/remode-app/well-known/remode-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remode-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/remode-app/hosts/remode-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remode-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/remode-app/vendors/remode-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remode-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remode.app/terms
- group: operate
  title: ''
  type: Support
  url: https://remode.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remode.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://remode.app/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://remode.app/press/
- group: company
  title: ''
  type: Blog
  url: https://remode.app/blog/
- group: auth
  href: https://artifacts.apis.io/remode-app/security/remode-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remode-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remode.app/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are HTML rendered without machine‑readable OpenAPI or other specs.
  evidence:
  - status: 200
    url: https://remode.app/pricing/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Remode is a buyer‑side fashion agent that helps users find exact or similar clothing items at the best price, offering price‑drop alerts, second‑hand options, and personalized styling through its app and browser extensions. Founded by Farshid Abdi in Bern, Switzerland, Remode combines AI‑driven search with human stylists to provide honest recommendations without affiliate bias.
image: https://remode.app/og-early.png
layout: provider
modified: '2026-11-22'
name: Remode
nav: Providers
network: true
overview: 'Remode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fashion, Shopping, Artificial Intelligence, Personalization, and Marketplace.


  Remode''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Remode Plans Pricing
  plan_count: 1
  slug: remode-app-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remode Domain Security
  slug: remode-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: remode-app
tags:
- Fashion
- Shopping
- Artificial Intelligence
- Personalization
- Marketplace
- Company
website: https://remode.app/
---
