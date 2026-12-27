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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ticketsministry-com/llms/ticketsministry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ticketsministry-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ticketsministry-com/well-known/ticketsministry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ticketsministry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ticketsministry-com/hosts/ticketsministry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ticketsministry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ticketsministry-com/vendors/ticketsministry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ticketsministry-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TicketsMinistry
- group: auth
  href: https://artifacts.apis.io/ticketsministry-com/security/ticketsministry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticketsministry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ticketsministry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ticketsministry.com/
- group: operate
  title: ''
  type: Support
  url: https://www.ticketsministry.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.ticketsministry.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ticketsministry.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ticketsministry.com/terms-and-conditions
coverage:
  checked: '2026-11-26'
  detail: The provider’s documentation site renders HTML via JavaScript with no machine‑readable spec.
  evidence:
  - status: 404
    url: https://www.ticketsministry.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TicketsMinistry is Sri Lanka’s largest ticketing marketplace, connecting event organizers and audiences through a digital platform that offers ticket sales, event discovery, and seamless payment processing. The company provides tools for promoters, venues, and artists to manage events, track sales, and engage fans, while delivering a secure, fast, and reliable ticketing experience for consumers across concerts, sports, theatre, festivals, and corporate events.
image: https://cdn.ticketsministry.com/common/tickets_ministry_logo.png
layout: provider
modified: '2026-11-26'
name: TicketsMinistry
nav: Providers
network: true
overview: 'TicketsMinistry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ticketing, Marketplace, Sri Lanka, Event, and E-Commerce.


  TicketsMinistry''s developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sri-lanka
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TicketsMinistry Domain Security
  slug: ticketsministry-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ticketsministry-com
tags:
- Ticketing
- Marketplace
- Sri Lanka
- Event
- E-Commerce
website: https://ticketsministry.com/
---
