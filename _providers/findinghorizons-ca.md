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
  href: https://artifacts.apis.io/findinghorizons-ca/plans/findinghorizons-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findinghorizons-ca-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/findinghorizons-ca/well-known/findinghorizons-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findinghorizons-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/findinghorizons-ca/hosts/findinghorizons-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findinghorizons-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/findinghorizons-ca/vendors/findinghorizons-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findinghorizons-ca-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://findinghorizons.ca/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findinghorizons.ca/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findinghorizons.ca/legal/privacy
- group: auth
  href: https://artifacts.apis.io/findinghorizons-ca/security/findinghorizons-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findinghorizons-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findinghorizons.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://findinghorizons.ca/features
- group: commercial
  title: ''
  type: Pricing
  url: https://findinghorizons.ca/pricing
- group: operate
  title: ''
  type: Support
  url: https://findinghorizons.ca/help
coverage:
  checked: '2026-11-08'
  detail: Provider docs are rendered as JavaScript single-page apps with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://findinghorizons.ca/features
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Finding Horizons is a travel inspiration platform that lets users save places from posts, links, and ideas, consolidating them into a personal map. Users can organize saved locations into collections, plan trips, and explore nearby events, all within a mobile‑first experience. The service emphasizes seamless discovery, planning, and post‑trip journaling, offering features like AI‑powered suggestions, real‑time pulse updates, and free roaming navigation.
layout: provider
modified: '2026-11-08'
name: Finding Horizons
nav: Providers
network: true
overview: 'Finding Horizons is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Mapping, Planning, and Mobile.


  Finding Horizons'' developer surface includes documentation, pricing, support, and 9 more developer resources.'
plans:
- name: Finding Horizons Plans Pricing
  plan_count: 3
  slug: findinghorizons-ca-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 15.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finding Horizons Domain Security
  slug: findinghorizons-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: findinghorizons-ca
tags:
- Travel
- Mapping
- Planning
- Mobile
website: https://findinghorizons.ca/
---
