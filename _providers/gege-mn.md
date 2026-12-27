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
- group: auth
  href: https://artifacts.apis.io/gege-mn/well-known/gege-mn-nuruu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gege-mn-nuruu-security.txt
- group: agent
  href: https://artifacts.apis.io/gege-mn/well-known/gege-mn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gege-mn-well-known.yml
- group: other
  href: https://artifacts.apis.io/gege-mn/hosts/gege-mn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gege-mn-hosts.yml
- group: other
  href: https://artifacts.apis.io/gege-mn/vendors/gege-mn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gege-mn-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.gege.mn/
- group: docs
  title: ''
  type: APIReference
  url: https://gege.mn/directory/mn/reference
- group: docs
  title: ''
  type: Documentation
  url: https://dev.gege.mn/
- group: auth
  href: https://artifacts.apis.io/gege-mn/security/gege-mn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gege-mn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gege.mn/
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are rendered via JavaScript and contain no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://gege.mn/directory/mn/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Gege is a creative studio based in Ulaanbaatar, Mongolia, developing new software, high-quality digital products, and supporting the education sector. The studio focuses on innovative solutions, digital typography, and collaborative projects, offering services such as web development, graphic design, and custom font creation.
image: https://gege.mn/og.png
layout: provider
modified: '2026-11-09'
name: gege
nav: Providers
network: true
overview: 'gege is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Creative Studio, Software Development, Digital Products, Education, and Mongolia.


  gege''s developer surface includes engineering blog, API reference, documentation, and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mongolia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gege-mn/gege-mn-2026-12-08T211518.png
security:
- kind: domain-security
  name: gege Domain Security
  slug: gege-mn-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: gege-mn
tags:
- Creative Studio
- Software Development
- Digital Products
- Education
- Mongolia
website: https://gege.mn/
---
