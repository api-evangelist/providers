---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/scanbase/plans/scanbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scanbase-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/scanbase/hosts/scanbase-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scanbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/scanbase/vendors/scanbase-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scanbase-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scanbase/security/scanbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scanbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scanbase.com
- group: company
  title: ''
  type: Blog
  url: https://www.scanbase.com/blog
- group: other
  title: ''
  type: Leadership
  url: https://www.scanbase.com/team
- group: operate
  title: ''
  type: Contact
  url: https://www.scanbase.com/contact
coverage:
  checked: '2026-12-23'
  detail: www.scanbase.com is a Webflow marketing site for its diagnostic-test photo interpretation platform with no developer, docs or API pages (/developers and /api 404, docs/developers/api.scanbase.com do not resolve) and only an unlinked enterprise pricing calculator.
  evidence:
  - status: 200
    url: https://www.scanbase.com/
  - status: 404
    url: https://www.scanbase.com/developers
  - status: 404
    url: https://www.scanbase.com/api
  - status: 404
    url: https://www.scanbase.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Scanbase is a Y Combinator-backed San Francisco company that uses computer vision to convert smartphone photos of at-home rapid diagnostic tests (lateral flow, UTI, drug and STD test kits) into positive or negative results. It sells the Scanbase Platform to diagnostic-test makers and healthcare companies, alongside custom algorithm design, system integration and equipment modernization services. It publishes no public developer API, documentation or SDK.
image: https://i.ibb.co/1Gd9Y5Nr/Scanbase-Large-Logo-Black-Square.png
layout: provider
modified: '2026-12-23'
name: Scanbase
nav: Providers
network: true
overview: 'Scanbase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Diagnostics, Computer Vision, and Artificial Intelligence.


  Scanbase''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Scanbase Plans Pricing
  plan_count: 2
  slug: scanbase-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scanbase Domain Security
  slug: scanbase-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scanbase
tags:
- Company
- Healthcare
- Diagnostics
- Computer Vision
- Artificial Intelligence
- Medical Devices
website: https://www.scanbase.com
---
