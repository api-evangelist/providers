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
- description: Manheim API Developer Portal providing access to vehicle remarketing services.
  name: Manheim API
  slug: manheim-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://www.coxautoinc.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/manheim/well-known/manheim-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/manheim-www-security.txt
- group: auth
  href: https://artifacts.apis.io/manheim/well-known/manheim-site-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/manheim-site-security.txt
- group: auth
  href: https://artifacts.apis.io/manheim/well-known/manheim-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/manheim-security.txt
- group: auth
  href: https://artifacts.apis.io/manheim/well-known/manheim-publish-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/manheim-publish-security.txt
- group: agent
  href: https://artifacts.apis.io/manheim/well-known/manheim-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manheim-well-known.yml
- group: other
  href: https://artifacts.apis.io/manheim/hosts/manheim-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manheim-hosts.yml
- group: other
  href: https://artifacts.apis.io/manheim/vendors/manheim-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manheim-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://site.manheim.com/en/help/mmr.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/manheim
- group: auth
  href: https://artifacts.apis.io/manheim/security/manheim-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/manheim-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/manheim/security/manheim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manheim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manheim.com/
- group: docs
  title: ''
  type: Documentation
  url: https://site.manheim.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://site.manheim.com/
- group: company
  title: ''
  type: About
  url: https://site.manheim.com/en/about-manheim.html
coverage:
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.manheim.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Manheim, a Cox Automotive brand founded in 1945, operates the world’s largest automotive wholesale marketplace. It connects dealers, automakers, rental companies, and financial institutions to buy and sell used vehicles across physical and digital channels. Offering end‑to‑end solutions—including financing, assurance, reconditioning, and logistics—Manheim helps clients increase profits and operational efficiency. With over 80 locations and a robust online platform, the company delivers scale, trust, and innovation in the used‑vehicle industry.
image: https://site.manheim.com/wp-content/uploads/sites/2/Marketing-Digital-Assets/Testimonials/Testimonial-our-mission.png
layout: provider
modified: '2026-11-16'
name: Manheim
nav: Providers
network: true
overview: 'Manheim is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Marketplace, Wholesale, Vehicles, and Cox Automotive.


  Manheim''s developer surface includes support, documentation, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 13.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manheim/manheim-2026-12-08T225923.png
security:
- kind: domain-security
  name: Manheim Domain Security
  slug: manheim-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Manheim Vulnerability Disclosure
  slug: manheim-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: manheim
tags:
- Automotive
- Marketplace
- Wholesale
- Vehicles
- Cox Automotive
website: https://manheim.com/
---
