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
- description: Playtomic provides a platform for booking racket‑sport courts and club‑management tools. The public website offers documentation but no machine‑readable contract was found.
  name: Playtomic API
  slug: playtomic-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/playtomic/conformance/playtomic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/playtomic-conformance.yml
- group: other
  href: https://artifacts.apis.io/playtomic/hosts/playtomic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/playtomic-hosts.yml
- group: other
  href: https://artifacts.apis.io/playtomic/vendors/playtomic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/playtomic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/playtomic/security/playtomic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playtomic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playtomic.com
- group: commercial
  title: ''
  type: Pricing
  url: https://playtomic.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playtomic.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playtomic.com/legal-conditions
- group: company
  title: ''
  type: Blog
  url: https://playtomic.com/blog
coverage:
  checked: '2026-12-19'
  detail: The Playtomic website provides documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://playtomic.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Playtomic is a Spanish technology company that provides a leading mobile platform for racket‑sport players and clubs to discover, book and manage court reservations. The app connects millions of users with thousands of partner clubs across more than 50 countries, offering features such as real‑time availability, match‑making, coaching tools, and community events. Playtomic also supplies club‑management software for venue owners to handle bookings, payments and customer engagement.
image: https://playtomic.com/og-homepage.jpg
layout: provider
modified: '2026-12-19'
name: Playtomic
nav: Providers
network: true
overview: 'Playtomic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Mobile App, Booking, Community, and Spain.


  Playtomic''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 13.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Playtomic Domain Security
  slug: playtomic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playtomic
tags:
- Sports
- Mobile App
- Booking
- Community
- Spain
website: https://playtomic.com
---
