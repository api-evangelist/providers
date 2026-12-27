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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Mosaiden's AI‑powered classified ads platform. Provides endpoints for listings, search, and user interactions.
  name: Mosaiden API
  slug: mosaiden-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mosaiden-com/plans/mosaiden-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mosaiden-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mosaiden-com/llms/mosaiden-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mosaiden-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mosaiden-com/well-known/mosaiden-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mosaiden-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mosaiden-com/hosts/mosaiden-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mosaiden-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mosaiden-com/vendors/mosaiden-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mosaiden-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mosaiden.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mosaiden.com/help/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mosaiden.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mosaiden.com/plans
- group: docs
  title: ''
  type: Documentation
  url: https://mosaiden.com/blog/category/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mosaiden.com/developers
- group: company
  title: ''
  type: Blog
  url: https://mosaiden.com/blog
- group: auth
  href: https://artifacts.apis.io/mosaiden-com/security/mosaiden-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosaiden-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mosaiden.com/
coverage:
  checked: '2026-11-18'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://mosaiden.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Mosaiden is an AI‑powered classified ads platform based in Saudi Arabia, offering free, commission‑free listings for cars, real‑estate, mobile phones and jobs. Users can post and negotiate ads through a smart assistant that automates publishing and bargaining. The service emphasizes AI‑driven matching and a user‑friendly marketplace experience.
image: https://mosaiden.com/og-cover.png
layout: provider
modified: '2026-11-18'
name: Mosaiden
nav: Providers
network: true
overview: 'Mosaiden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Mosaiden''s developer surface includes support, pricing, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Mosaiden Plans Pricing
  plan_count: 4
  slug: mosaiden-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.06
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mosaiden Domain Security
  slug: mosaiden-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mosaiden-com
tags:
- Company
website: https://mosaiden.com/
---
