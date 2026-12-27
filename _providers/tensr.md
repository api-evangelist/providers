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
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/github-cli/github-cli/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensr.com/
- group: other
  href: https://artifacts.apis.io/tensr/hosts/tensr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tensr-hosts.yml
- group: other
  href: https://artifacts.apis.io/tensr/vendors/tensr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tensr-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.tensr.com/
- group: auth
  href: https://artifacts.apis.io/tensr/security/tensr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tensr-domain-security.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.tensr.com/team
- group: company
  title: ''
  type: Newsroom
  url: https://www.tensr.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.tensr.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.tensr.com/contact
- group: other
  title: ''
  type: X
  url: https://x.com/tensrinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tensr-industries/
coverage:
  checked: '2026-12-24'
  detail: tensr.com is a robotics contract-manufacturing marketing site with no developer, API or docs links, and docs.tensr.com is a private GitHub Pages site that redirects to a GitHub sign-in; no contract was found on tensr.com, www.tensr.com, docs.tensr.com or api.tensr.com.
  evidence:
  - status: 200
    url: https://www.tensr.com/
  - status: 302
    url: https://docs.tensr.com/
  - status: 404
    url: https://www.tensr.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tensr, Inc. is a Bay Area (Emeryville, California) robotics manufacturer building a robotic factory that builds robots, turning manufacturing into an end-to-end learning system that uses data from every build to train the models that plan and run production. It offers contract manufacturing in the US (SMT electronics, machining and joining, additive and injection molding, assembly cells), is working toward a fully autonomous dark factory with capacity provisioned on demand, and has announced an ISS National Lab partnership for in-space manufacturing. Backed by Y Combinator. Tensr publishes no public developer program or API.
image: https://tensr.com/posters/table-front.jpg
layout: provider
modified: '2026-12-24'
name: Tensr
nav: Providers
network: true
overview: 'Tensr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Manufacturing, Hardware, and Automation.


  Tensr''s developer surface includes getting-started guide, documentation, and 10 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.43
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tensr Domain Security
  slug: tensr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tensr
tags:
- Company
- Robotics
- Manufacturing
- Hardware
- Automation
- Space
website: https://www.tensr.com/
---
