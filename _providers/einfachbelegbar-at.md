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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/einfachbelegbar-at/llms/einfachbelegbar-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/einfachbelegbar-at-llms.txt
- group: other
  href: https://artifacts.apis.io/einfachbelegbar-at/hosts/einfachbelegbar-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/einfachbelegbar-at-hosts.yml
- group: other
  href: https://artifacts.apis.io/einfachbelegbar-at/vendors/einfachbelegbar-at-vendors.yml
  title: ''
  type: Vendors
  url: vendors/einfachbelegbar-at-vendors.yml
- group: auth
  href: https://artifacts.apis.io/einfachbelegbar-at/security/einfachbelegbar-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/einfachbelegbar-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://einfachbelegbar.at/
- group: docs
  title: ''
  type: Documentation
  url: https://einfachbelegbar.at/funktionen
- group: start
  title: ''
  type: GettingStarted
  url: https://einfachbelegbar.at/so-funktioniert-es
- group: commercial
  title: ''
  type: Pricing
  url: https://einfachbelegbar.at/preise
- group: operate
  title: ''
  type: Contact
  url: https://einfachbelegbar.at/kontakt
- group: company
  title: ''
  type: About
  url: https://einfachbelegbar.at/ueber-uns
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the API host.
  evidence:
  - status: no-response
    url: https://api.einfachbelegbar.at/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Belegbar is an Austrian SaaS platform offering simple bookkeeping and invoicing for freelancers and small businesses. It consolidates income, expenses, invoices and receipts in one place, providing clear financial overviews and automated reporting. Users can test the service for free for 14 days without a credit card, and pricing starts at €4.80 per month per company.
image: https://einfachbelegbar.at/og-belegbar.jpg?v=company-pricing
layout: provider
modified: '2026-11-06'
name: Belegbar
nav: Providers
network: true
overview: 'Belegbar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Software-as-a-Service, Austria, Bookkeeping, and Invoicing.


  Belegbar''s developer surface includes documentation, getting-started guide, pricing, and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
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
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Belegbar Domain Security
  slug: einfachbelegbar-at-domain-security
  summary_line: TLSv1.3 · DMARC
slug: einfachbelegbar-at
tags:
- Accounting
- Software-as-a-Service
- Austria
- Bookkeeping
- Invoicing
website: https://einfachbelegbar.at/
---
