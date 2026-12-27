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
  href: https://artifacts.apis.io/transastra-corporation/hosts/transastra-corporation-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transastra-corporation-hosts.yml
- group: other
  href: https://artifacts.apis.io/transastra-corporation/vendors/transastra-corporation-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transastra-corporation-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transastra-corporation/security/transastra-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transastra-corporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transastra.com
- group: company
  title: ''
  type: Blog
  url: https://www.transastra.com/news/featured
- group: operate
  title: ''
  type: Support
  url: https://www.transastra.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transastra.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TransAstra-Corp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trans-astronautica-corporation/
- group: other
  title: ''
  type: X
  url: https://x.com/TransAstra_Corp
coverage:
  checked: '2026-12-24'
  detail: TransAstra sells telescopes, capture systems and its Theia detection software as hardware and services; www.transastra.com (a Vercel SPA) links no docs, API reference or developer portal, its sitemap lists only product, news and company pages, and its GitHub organization TransAstra-Corp holds zero public repositories.
  evidence:
  - status: 200
    url: https://www.transastra.com
  - status: 200
    url: https://www.transastra.com/products/theia-software
  - status: 200
    url: https://www.transastra.com/sitemap.xml
  - status: 200
    url: https://api.github.com/users/TransAstra-Corp/repos
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'TransAstra (legal entity Trans Astronautica Corporation) is a Y Combinator-backed space company building in-space logistics: Sutter turnkey telescope observatories and the patented Theia detection software for space domain awareness in MEO, GEO and cislunar space, Mantis inflatable Capture Bag systems for orbital debris removal (demonstrated on the International Space Station in 2025), the Worker Bee spacecraft powered by Omnivore propulsion, and SolarForge for processing asteroid resources. It publishes no public developer API.'
layout: provider
modified: '2026-12-24'
name: TransAstra
nav: Providers
network: true
overview: 'TransAstra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Space Domain Awareness, and Orbital Debris.


  TransAstra''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 8.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TransAstra Domain Security
  slug: transastra-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: transastra-corporation
tags:
- Company
- Space
- Aerospace
- Space Domain Awareness
- Orbital Debris
- Asteroid Mining
- Telescopes
website: https://www.transastra.com
---
