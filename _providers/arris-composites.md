---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://arriscomposites.com/feed/
- group: agent
  href: https://artifacts.apis.io/arris-composites/well-known/arris-composites-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arris-composites-well-known.yml
- group: other
  href: https://artifacts.apis.io/arris-composites/hosts/arris-composites-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arris-composites-hosts.yml
- group: other
  href: https://artifacts.apis.io/arris-composites/vendors/arris-composites-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arris-composites-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arriscomposites.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arriscomposites.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://arriscomposites.com/about/media/
- group: auth
  href: https://artifacts.apis.io/arris-composites/security/arris-composites-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arris-composites-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arriscomposites.com/
- group: commercial
  href: https://artifacts.apis.io/arris-composites/terms/arris-composites-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arris-composites-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arris-composites/privacy/arris-composites-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arris-composites-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arris-composites/eligibility/arris-composites-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arris-composites-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arris-composites/ai-preferences/arris-composites-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arris-composites-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arris-composites/data-license/arris-composites-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arris-composites-data-license.yml
coverage:
  checked: 2026-09-26
  detail: The company site is built with Webflow and returns HTML shells for typical spec URLs, providing no machine‑readable API contracts.
  evidence:
  - status: 404
    url: https://arriscomposites.com/openapi.json
  - status: 301
    url: https://arriscomposites.com/.well-known/oauth-protected-resource
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Arris Composites is a Berkeley‑based advanced manufacturing company that develops high‑performance, lightweight carbon‑fiber composite structures using its patented Additive Molding technology. Founded in 2017, it serves aerospace, defense, consumer products, cycling and other industries with sustainable, high‑strength parts at scale.
layout: provider
modified: '2026-10-06'
name: Arris Composites
nav: Providers
network: true
overview: Arris Composites is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Composites, Additive Molding, and Advanced Materials.
random_paper: 4
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.04
  coverage:
    artifact_dirs: 15
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arris-composites/arris-composites-2026-10-11T100345.png
security:
- kind: domain-security
  name: Arris Composites Domain Security
  slug: arris-composites-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arris-composites
tags:
- Company
- Manufacturing
- Composites
- Additive Molding
- Advanced Materials
website: https://arriscomposites.com/
---
