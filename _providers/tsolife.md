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
  href: https://artifacts.apis.io/tsolife/hosts/tsolife-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tsolife-hosts.yml
- group: other
  href: https://artifacts.apis.io/tsolife/vendors/tsolife-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tsolife-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tsolife/security/tsolife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsolife-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tsolife.com
- group: company
  title: ''
  type: Blog
  url: https://tsolife.blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tsolife-llc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TSOLife
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://tsolife.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TSOLife is a resident insight and experience platform for senior living operators, designed to empower them with actionable insights that facilitate real-time data-driven decisions. Fueled by artificial intelligence, the platform simplifies data creation through embedded analytics and offers person-centered data that is meant to produce measurable enhancements in residents' quality of life, transformative outcomes for staff, and a redefinition of senior living operations.
layout: provider
modified: '2026-12-25'
name: TSOLife
nav: Providers
network: true
overview: 'TSOLife is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Senior Living, Resident Insights, Resident Experience, Business Intelligence, and Analytics.


  TSOLife''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TSOLife Domain Security
  slug: tsolife-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tsolife
tags:
- Senior Living
- Resident Insights
- Resident Experience
- Business Intelligence
- Analytics
- Artificial Intelligence
- Software-as-a-Service
- Healthcare
website: https://tsolife.com
---
