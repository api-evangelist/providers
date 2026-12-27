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
- group: other
  href: https://artifacts.apis.io/rendalomaq/hosts/rendalomaq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rendalomaq-hosts.yml
- group: other
  href: https://artifacts.apis.io/rendalomaq/vendors/rendalomaq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rendalomaq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rendalomaq/security/rendalomaq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rendalomaq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rendalomaq.com/
- group: company
  title: ''
  type: Blog
  url: https://rendalomaq.com/es-CL/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rendalomaq.com/es-CL/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rendalomaq.com/es-CL/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rendalomaq.com/
- group: start
  title: ''
  type: Login
  url: https://rcm.rendalomaq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rendalomaq
coverage:
  checked: '2026-12-23'
  detail: RendaloMaq (rendalomaq.com) is a machinery-rental marketplace whose site, sitemap and footer link no developer, API or integrations page; its only non-marketing surface is the RCM customer portal, which redirects to a login (rcm.rendalomaq.com/login), and its GitHub org holds only forks and internal tooling.
  evidence:
  - status: 200
    url: https://www.rendalomaq.com/
  - status: 200
    url: https://rendalomaq.com/sitemap.xml
  - status: 200
    url: https://rcm.rendalomaq.com/
  - status: 404
    url: https://rendalomaq.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: RendaloMaq (operated by Rendalo Chile SpA) is a Y Combinator-backed online marketplace for renting, buying and selling construction and industrial machinery in Chile, covering scissor lifts, articulated and telescopic booms, earthmoving equipment, trucks, cranes and material handling, with quotes, tenders and a customer management portal (RCM). It publishes no public developer program, API documentation or machine-readable API contract.
image: https://rendalomaq.com/images/og_image_cover.jpg
layout: provider
modified: '2026-12-23'
name: RendaloMaq
nav: Providers
network: true
overview: 'RendaloMaq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Equipment Rental, Machinery, and Marketplace.


  RendaloMaq''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RendaloMaq Domain Security
  slug: rendalomaq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rendalomaq
tags:
- Company
- Construction
- Equipment Rental
- Machinery
- Marketplace
- Chile
website: https://www.rendalomaq.com/
---
