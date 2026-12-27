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
  href: https://artifacts.apis.io/rpmglobal/hosts/rpmglobal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rpmglobal-hosts.yml
- group: other
  href: https://artifacts.apis.io/rpmglobal/vendors/rpmglobal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rpmglobal-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.rpmglobal.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RPMGlobal
- group: auth
  href: https://artifacts.apis.io/rpmglobal/security/rpmglobal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rpmglobal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rpmglobal.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rpmglobal.com/privacy-policy/
- group: other
  title: ''
  type: Software
  url: https://rpmglobal.com/software/
- group: learn
  title: ''
  type: Training
  url: https://rpmglobal.com/training/
- group: company
  title: ''
  type: About
  url: https://rpmglobal.com/company/our-story/
- group: company
  title: ''
  type: InvestorCentre
  url: https://rpmglobal.com/company/investor-centre/
- group: other
  title: ''
  type: Team
  url: https://rpmglobal.com/company/our-team/
- group: company
  title: ''
  type: Careers
  url: https://rpmglobal.com/company/careers/
- group: other
  title: ''
  type: ResourceCentre
  url: https://rpmglobal.com/resource-centre/
- group: other
  title: ''
  type: MediaCentre
  url: https://rpmglobal.com/media-centre/
- group: other
  title: ''
  type: Events
  url: https://rpmglobal.com/events/
- group: operate
  title: ''
  type: Support
  url: https://rpmglobal.com/support/
coverage:
  checked: '2026-11-24'
  detail: The provider's documentation is hosted on help.rpmglobal.com and consists of HTML help pages without any machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 404
    url: https://api.rpmglobal.com/openapi.json
  - status: 404
    url: https://help.rpmglobal.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: RPMGlobal provides mining software and training solutions, delivering technology that improves productivity, reduces costs, and extends asset life across the mining value chain. With almost five decades of experience, the company serves customers in over 125 countries from offices in 14 locations across 10 nations. RPMGlobal’s portfolio includes enterprise software, training programs, and consulting services that address the full spectrum of mining operations, supporting a wide range of commodities and methods while advancing sustainability and zero‑carbon goals.
image: https://rpmglobal.com/wp-content/uploads/2021/11/1200x1200-1.jpg
layout: provider
modified: '2026-11-24'
name: RPMGlobal
nav: Providers
network: true
overview: 'RPMGlobal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Software, Training, and Technology.


  RPMGlobal''s developer surface includes documentation, training material, support, and 14 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RPMGlobal Domain Security
  slug: rpmglobal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rpmglobal
tags:
- Company
- Mining
- Software
- Training
- Technology
- Sustainability
website: https://rpmglobal.com/
---
