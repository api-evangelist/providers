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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.appsforbharat.com/feed/
- group: agent
  href: https://artifacts.apis.io/appsforbharat/llms/appsforbharat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appsforbharat-llms.txt
- group: other
  href: https://artifacts.apis.io/appsforbharat/hosts/appsforbharat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appsforbharat-hosts.yml
- group: other
  href: https://artifacts.apis.io/appsforbharat/vendors/appsforbharat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appsforbharat-vendors.yml
- group: auth
  href: https://artifacts.apis.io/appsforbharat/security/appsforbharat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appsforbharat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.appsforbharat.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.appsforbharat.com/en
- group: company
  title: ''
  type: Blog
  url: https://blog.appsforbharat.com/
- group: operate
  title: ''
  type: Support
  url: https://www.appsforbharat.com/en/contact-us
coverage:
  checked: 2026-09-25
  detail: The documentation site https://www.appsforbharat.com/en is a JavaScript‑rendered single‑page app, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.appsforbharat.com/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: Appsforbharat is a digital platform dedicated to serving the devotional and spiritual needs of millions of devotees in India and abroad. It offers a suite of products such as Sri Mandir, daily darshan, puja booking, and spiritual content, aiming to provide a trusted, end‑to‑end tech solution for religious practices and community engagement.
layout: provider
modified: '2026-10-06'
name: Appsforbharat
nav: Providers
network: true
overview: 'Appsforbharat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spiritual Tech, Platform, India, and Community.


  Appsforbharat''s developer surface includes documentation, engineering blog, support, and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 4.6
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
screenshot: https://apis.io/screenshots/appsforbharat/appsforbharat-2026-10-11T100033.png
security:
- kind: domain-security
  name: Appsforbharat Domain Security
  slug: appsforbharat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appsforbharat
tags:
- Company
- Spiritual Tech
- Platform
- India
- Community
website: https://www.appsforbharat.com
---
