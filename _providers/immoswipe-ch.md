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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Immoswipe API (no public documentation discovered)
  name: Immoswipe API
  slug: immoswipe-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/immoswipe-ch/llms/immoswipe-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immoswipe-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/immoswipe-ch/well-known/immoswipe-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immoswipe-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/immoswipe-ch/hosts/immoswipe-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immoswipe-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/immoswipe-ch/vendors/immoswipe-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immoswipe-ch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://immoswipe.ch/en/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://immoswipe.ch/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immoswipe.ch/en/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://api.immoswipe.ch/admins/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Immoswipe
- group: auth
  href: https://artifacts.apis.io/immoswipe-ch/security/immoswipe-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immoswipe-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immoswipe.ch/
coverage:
  checked: '2026-11-12'
  detail: Homepage renders a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://immoswipe.ch/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Immoswipe is a modern Swiss real‑estate platform that lets users swipe, match and move into apartments or houses across Switzerland. It aggregates over 35,000 listings in cities like Zürich, Geneva, Basel and Bern, offering both rentals and sales. The service is free for renters and updates daily with new properties, aiming to simplify finding a home through a mobile‑first experience. Founded in 2019, Immoswipe Schweiz GmbH operates from Hagenbuch and serves the Swiss market with a focus on convenience and transparency.
image: https://immoswipe.ch/images/common/og-image.png
layout: provider
modified: '2026-11-12'
name: Immoswipe
nav: Providers
network: true
overview: 'Immoswipe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Switzerland, Rentals, Sales, and Mobile App.


  Immoswipe''s developer surface includes support and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.7
  provenance: null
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
screenshot: https://apis.io/screenshots/immoswipe-ch/immoswipe-ch-2026-12-08T220149.png
security:
- kind: domain-security
  name: Immoswipe Domain Security
  slug: immoswipe-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: immoswipe-ch
tags:
- Real Estate
- Switzerland
- Rentals
- Sales
- Mobile App
website: https://immoswipe.ch/
---
