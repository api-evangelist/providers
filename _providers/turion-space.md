---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party REST API gateway behind the STARFIRE customer dashboard. Route prefixes observed in the provider's own published dashboard bundle include /api/v1/tasking-orders, /api/v1/images/, /api/v1/t
  name: Turion Space STARFIRE API
  slug: turion-space-starfire-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/turion-space/plans/turion-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turion-space-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turion-space/rate-limits/turion-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turion-space-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/turion-space/security/turion-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turion-space-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/turion-space/llms/turion-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turion-space-llms.txt
- group: design
  href: https://artifacts.apis.io/turion-space/conformance/turion-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turion-space-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.turionspace.com/
- group: company
  title: ''
  type: About
  url: https://turionspace.com/about
- group: company
  title: ''
  type: Blog
  url: https://turionspace.com/news
- group: operate
  title: ''
  type: Contact
  url: https://turionspace.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Turion-Space
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/turion-space
- group: start
  title: ''
  type: Login
  url: https://app.turionspace.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turionspace.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turionspace.com/terms-conditions
- group: other
  href: https://artifacts.apis.io/turion-space/privacy/turion-space-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/turion-space-privacy-policy.yml
coverage:
  checked: '2026-09-01'
  detail: Turion Space runs a real first-party REST API — its own runtime config at app.turionspace.com/config.js names URL_API_GATEWAY as https://api.app.turionspace.com, and the gateway answers live — but there is no /developers, /docs or /pricing page anywhere in the turionspace.com sitemap, and the only entry point is the STARFIRE dashboard SPA, which serves a login shell and holds the entire reference behind an authenticated customer session.
  evidence:
  - status: 200
    url: https://starfire.turionspace.com/
  - status: 404
    url: https://turionspace.com/developers
  - status: 404
    url: https://api.app.turionspace.com/openapi.json
  - status: 404
    url: https://www.turionspace.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-09-01'
description: Turion Space is an Irvine, California aerospace company founded in 2021 (Y Combinator S21) that designs, builds and operates DROID maneuverable spacecraft for space domain awareness, non-earth imaging and in-orbit servicing, alongside the STARFIRE software platform for mission planning, autonomous tasking and command-and-control across Turion and third-party constellations. Its customer-facing surface is the STARFIRE dashboard at starfire.turionspace.com, backed by a first-party REST API gateway at api.app.turionspace.com that issues per-user API keys and meters imagery tasking and Starfire NEXUS jobs against a Stripe-billed credit balance. The company publishes no public developer portal, API reference, or machine-readable specification; the entire contract sits behind the STARFIRE customer login.
image: https://www.turionspace.com/images/turion-favicon.svg
layout: provider
modified: '2026-09-01'
name: Turion Space
nav: Providers
network: true
overview: 'Turion Space is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Satellite, Space Domain Awareness, and Non-Earth Imaging.


  Turion Space''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: Turion Space Plans Pricing
  plan_count: 0
  slug: turion-space-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Turion Space Rate Limits
  slug: turion-space-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 11.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/turion-space/turion-space-2026-09-02T164540.png
security:
- kind: authentication
  name: Turion Space Authentication
  slug: turion-space-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Turion Space Domain Security
  slug: turion-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turion-space
tags:
- Company
- Space
- Satellite
- Space Domain Awareness
- Non-Earth Imaging
- Earth Observation
- Aerospace
- Defense
- Geospatial
- Imagery
website: https://www.turionspace.com/
---
