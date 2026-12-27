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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/catio/plans/catio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/catio-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/catio/llms/catio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catio-llms.txt
- group: other
  href: https://artifacts.apis.io/catio/hosts/catio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catio-hosts.yml
- group: other
  href: https://artifacts.apis.io/catio/vendors/catio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catio-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.thecatiocompany.com/blog
- group: auth
  href: https://artifacts.apis.io/catio/security/catio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thecatiocompany.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.thecatiocompany.com/mcp
  - status: 200
    url: https://www.thecatiocompany.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Catio, also known as The Catio Company, designs and builds custom outdoor cat enclosures (catios) for homeowners in the Pacific Northwest. They offer bespoke catios, DIY plans, and accessories, focusing on safety, durability, and aesthetic integration with homes. Their services include design consultation, custom fabrication, and installation, catering to cat owners seeking secure outdoor spaces for their pets.
image: https://static.wixstatic.com/media/a63977_9b90612e81e342db83dfe769547a37df~mv2.jpg/v1/fill/w_2500,h_2003,al_c/a63977_9b90612e81e342db83dfe769547a37df~mv2.jpg
layout: provider
modified: '2026-10-07'
name: Catio
nav: Providers
network: true
overview: 'Catio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cat Enclosures, Custom Design, DIY Plans, and Pacific Northwest.


  Catio''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Catio Plans Pricing
  plan_count: 5
  slug: catio-plans-pricing
random_paper: 8
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.2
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
screenshot: https://apis.io/screenshots/catio/catio-2026-11-03T123522.png
security:
- kind: domain-security
  name: Catio Domain Security
  slug: catio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: catio
tags:
- Company
- Cat Enclosures
- Custom Design
- DIY Plans
- Pacific Northwest
website: https://www.thecatiocompany.com/
---
