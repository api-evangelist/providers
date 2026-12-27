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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/vetari-ch/well-known/vetari-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vetari-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/vetari-ch/hosts/vetari-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vetari-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/vetari-ch/vendors/vetari-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vetari-ch-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://login.vetari.ch/login/oauth/authorize?client_id=0d8816b4524321812687&response_type=code&redirect_uri=https%3A%2F%2Fapp.vetari.ch%2Fauth%2Fcallback&scope=openid+profile+email&state=eyJpZCI6IjBnTkhaVy1nVGlTWGhrZy0iLCJub25jZSI6ImotNmdiTHhiTmtOQ0xLRUZLVVlKbi0xN2VSVkN4OVM1V2Y5QWVXWXg1RmMiLCJyZXR1cm5UbyI6Ii9hY2NvdW50In0.d0C8ynuIRfwAFB2svzWrt1tFRJPEyzh_NwmMg9F0ULk&code_challenge=Pwqe7BZl1Xbu6qto_np5O9jXFOhVyk4gB7nbTXHrh38&code_challenge_method=S256&language=de
- group: auth
  href: https://artifacts.apis.io/vetari-ch/security/vetari-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetari-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vetari.ch/
- group: company
  title: ''
  type: Blog
  url: https://vetari.ch/de/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetari.ch/de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetari.ch/de/agb
coverage:
  checked: '2026-11-28'
  detail: API endpoints require authentication (401 from https://api.vetari.ch/mcp)
  evidence:
  - status: 401
    url: https://api.vetari.ch/mcp
  reason: auth-required
  state: gated
created: '2026-11-27'
description: Vetari provides Swiss B2B intelligence by continuously monitoring the Swiss commercial register (SHAB) and enriching the data with AI. It offers a digest service and a KI‑Connector that deliver company insights via email or direct integration with AI assistants like Claude and ChatGPT. Operated by devcasa GmbH in Zug, Switzerland, Vetari aims to help advisors, consultants and B2B service providers stay ahead of new company formations and changes across all Swiss cantons.
image: https://vetari.ch/opengraph-image.png
layout: provider
modified: '2026-11-27'
name: Vetari
nav: Providers
network: true
overview: 'Vetari is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Swiss, B2B, Intelligence, Artificial Intelligence, and Register.


  Vetari''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vetari Domain Security
  slug: vetari-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vetari-ch
tags:
- Swiss
- B2B
- Intelligence
- Artificial Intelligence
- Register
- Company
website: https://vetari.ch/
---
