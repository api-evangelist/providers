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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://blog.printpal.io/
- group: commercial
  href: https://artifacts.apis.io/printpal-io/plans/printpal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/printpal-io-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://printpal.io/help
- group: agent
  href: https://artifacts.apis.io/printpal-io/llms/printpal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/printpal-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/printpal-io/well-known/printpal-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/printpal-io-security.txt
- group: agent
  href: https://artifacts.apis.io/printpal-io/well-known/printpal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/printpal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/printpal-io/hosts/printpal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/printpal-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/printpal-io/vendors/printpal-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/printpal-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://printpal.io/login
- group: auth
  href: https://artifacts.apis.io/printpal-io/security/printpal-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/printpal-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/printpal-io/security/printpal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printpal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://printpal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://printpal.io/api/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://printpal.io/api/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://printpal.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://printpal.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://printpal.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://printpal.io/help
coverage:
  checked: '2026-11-22'
  detail: Documentation page loads a JavaScript UI with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://printpal.io/api/documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Printpal provides an AI‑powered platform for generating 3D printable models, maps, and custom designs. Users can create models from text prompts, images, or CAD tools, and download ready‑to‑print STL files. The service offers a range of specialized generators such as map makers, name sign creators, and articulated model tools, catering to hobbyists, designers, and educators. Printpal also hosts competitions, projects, and a community wiki, supporting collaborative creation and sharing of 3D assets.
image: https://printpal.io/static/assets/img/printpal-icon.png
layout: provider
modified: '2026-11-21'
name: Printpal
nav: Providers
network: true
overview: 'Printpal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Printing, AI Generators, Design Tools, CAD, and Maker.


  Printpal''s developer surface includes engineering blog, documentation, API reference, pricing, support, and 13 more developer resources.'
plans:
- name: Printpal Plans Pricing
  plan_count: 7
  slug: printpal-io-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Printpal Domain Security
  slug: printpal-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Printpal Vulnerability Disclosure
  slug: printpal-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: printpal-io
tags:
- 3D Printing
- AI Generators
- Design Tools
- CAD
- Maker
website: https://printpal.io/
---
