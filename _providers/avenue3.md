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
  href: https://artifacts.apis.io/avenue3/security/avenue3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avenue3-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avenue3.com/
- group: company
  title: ''
  type: Blog
  url: https://avenue3.com/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Avenue3-dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avenue3.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/avenue3/packages/avenue3-packages.yml
  title: ''
  type: Packages
  url: packages/avenue3-packages.yml
- group: agent
  href: https://artifacts.apis.io/avenue3/llms/avenue3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avenue3-llms.txt
- group: other
  href: https://artifacts.apis.io/avenue3/privacy/avenue3-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avenue3-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: Avenue3 is a Leeds openEHR consultancy that sells engagements, not software; its Webflow site has no developer section at all and every contract-discovery path on avenue3.com (/openapi.json, /swagger.json, /graphql, /api-docs, /docs, /llms.txt) returns the site 404, with the openEHR REST APIs it implements being published by openEHR International and operated by its clients.
  evidence:
  - status: 404
    url: https://avenue3.com/openapi.json
  - status: 404
    url: https://avenue3.com/graphql
  - status: 404
    url: https://avenue3.com/.well-known/agent-card.json
  - status: 200
    url: https://avenue3.com/sitemap.xml
  - status: 200
    url: https://github.com/Avenue3-dev
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: 'Avenue3 Limited is a UK open data and openEHR technology consultancy headquartered at Platform, New Station Street, Leeds. Founded in November 2020 (Companies House 13040131), the firm positions itself as a trusted public sector partner delivering strategy, discovery, architecture and full-stack engineering services that separate clinical data from the applications that write it. Its practice is built around openEHR — the vendor-neutral health record standard used by NHS organisations across England, Scotland and Wales and by national programmes in Norway, Germany, Slovenia and Australia — and it is a listed openEHR Industry Partner. Avenue3 sells consulting engagements rather than a software product: it publishes no developer portal, no API documentation and no machine-readable contract of its own, and the APIs it builds are operated by its clients. Its only public technical surface is the Avenue3-dev GitHub organisation, which ships a small set of general-purpose open-source
  developer libraries to npm and NuGet. Avenue3 is also listed on the UK Digital Marketplace as a G-Cloud 14 supplier.'
image: https://cdn.prod.website-files.com/67a1e583d74401a6c4059731/67cebf97f47c8a1eee0fbb34_logo-avenue-3-256.png
layout: provider
modified: '2026-09-02'
name: Avenue3
nav: Providers
network: true
overview: 'Avenue3 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Healthcare, openEHR, and Open Data.


  Avenue3''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avenue3/avenue3-2026-10-11T101127.png
security:
- kind: domain-security
  name: Avenue3 Domain Security
  slug: avenue3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avenue3
tags:
- Company
- Consulting
- Healthcare
- openEHR
- Open Data
- Interoperability
- Health IT
- United Kingdom
- NHS
- Professional Services
website: https://avenue3.com/
---
