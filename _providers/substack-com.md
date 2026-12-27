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
  href: https://artifacts.apis.io/substack-com/llms/substack-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/substack-com-llms.txt
- group: other
  href: https://artifacts.apis.io/substack-com/hosts/substack-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/substack-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/substack-com/vendors/substack-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/substack-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.superhuman.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.superhuman.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://superhuman.com/plans
- group: start
  title: ''
  type: Login
  url: https://superhuman.com/auth/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://superhuman.com/products/whats-new
- group: company
  title: ''
  type: Blog
  url: https://blog.superhuman.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.superhuman.com/hc/en-us/articles/47423940514317
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superhuman.com/
- group: auth
  href: https://artifacts.apis.io/substack-com/security/substack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/substack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superhuman.com/
coverage:
  checked: '2026-12-24'
  detail: platohq.com 308-redirects to the deactivated Plato Substack, whose about page says Plato was acquired by Coda in 2024 and sunset after Coda joined Grammarly (now Superhuman); no Plato API surface remains.
  evidence:
  - status: 308
    url: https://platohq.com/
  - status: 308
    url: https://www.platohq.com/
  - status: 200
    url: https://platocommunity.substack.com/about
  reason: defunct
  state: none
created: '2026-12-23'
description: Plato (PlatoHQ, YC W16) was a mentorship platform and community for engineering leaders, offering mentorship sessions, webinars on leadership and management, and in-person dinners. Plato was acquired by Coda in 2024; Coda then joined Grammarly, which rebranded as Superhuman, and Plato was sunset -- platohq.com now redirects to a deactivated Substack publication announcing the shutdown. Plato did not publish a public API. This record is a duplicate harvest stub of the Plato profile at all/plato; its slug comes from the Substack host of the shutdown notice, not from Substack the company.
image: https://superhumanstatic.com/vwfkeyj6n9ac/70d5WBekIRRrA200BtyOob/7ecef93df6ed744b4e7df600140732e1/HP-Meta-Image-8-12-2026__1_.gif
layout: provider
modified: '2026-12-24'
name: Plato
nav: Providers
network: true
overview: 'Plato is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Mentorship, Engineering Leadership, and Acquired.


  Plato''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plato Domain Security
  slug: substack-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: substack-com
tags:
- Company
- Defunct
- Mentorship
- Engineering Leadership
- Acquired
website: https://superhuman.com/
---
