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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/pinpic-app/plans/pinpic-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinpic-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinpic-app/conformance/pinpic-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinpic-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinpic-app/llms/pinpic-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinpic-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/pinpic-app/well-known/pinpic-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinpic-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinpic-app/hosts/pinpic-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinpic-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinpic-app/vendors/pinpic-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinpic-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pinpic.app/security/
- group: start
  title: ''
  type: GettingStarted
  url: https://pinpic.app/blog/getting-started-interactive-images/
- group: auth
  href: https://artifacts.apis.io/pinpic-app/security/pinpic-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinpic-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinpic.app
- group: docs
  title: ''
  type: Documentation
  url: https://pinpic.app/api-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://pinpic.app/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinpic.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinpic.app/privacy/
- group: company
  title: ''
  type: Blog
  url: https://pinpic.app/blog/
coverage:
  checked: '2026-12-07'
  detail: API documentation page returns HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://pinpic.app/api-docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-07'
description: PinPic provides an interactive image platform that lets creators embed clickable hotspots, AI‑assisted content suggestions, and visual storytelling features into static images. Users can generate interactive embeds, track engagement analytics, and integrate the service via a premium API key. The service targets SEO teams and content marketers looking to increase on‑page time and improve AI‑generated linkbacks.
image: https://files.devani.io/ytg8xRSfwxUG0KnoDvNs.png
layout: provider
modified: '2026-12-07'
name: PinPic
nav: Providers
network: true
overview: 'PinPic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Interactive Images, E-Commerce, Food and Beverage, Business Collaboration, and Marketing.


  PinPic''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: PinPic Plans Pricing
  plan_count: 3
  slug: pinpic-app-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.38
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PinPic Domain Security
  slug: pinpic-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pinpic-app
tags:
- Interactive Images
- E-Commerce
- Food and Beverage
- Business Collaboration
- Marketing
website: https://pinpic.app
---
