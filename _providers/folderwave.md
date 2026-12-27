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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/folderwave/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/folderwave/hosts/folderwave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/folderwave-hosts.yml
- group: other
  href: https://artifacts.apis.io/folderwave/vendors/folderwave-vendors.yml
  title: ''
  type: Vendors
  url: vendors/folderwave-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://folderwave.com/sign-up-for-updates/
- group: company
  title: ''
  type: Newsroom
  url: https://folderwave.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/folderwave/security/folderwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/folderwave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://folderwave.com/
coverage:
  checked: '2026-12-02'
  detail: No public API contracts or documentation were found after probing the known API host.
  evidence:
  - status: unreachable
    url: https://api.folderwave.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: FolderWave provides a comprehensive pathway platform for schools, students, and educators to plan educational and career journeys. Their solution includes college and career planning tools, assessments, skill mapping, goal setting, school ILP support, financial literacy resources, and scholarship tools. By integrating interactive features, FolderWave helps students explore options early, make informed decisions about majors and colleges, and track progress toward academic and career goals, supporting both K‑12 and higher‑education institutions.
image: https://folderwave.com/wp-content/uploads/2025/02/FolderWave-Pathway-Symbol.png
layout: provider
modified: '2026-12-01'
name: FolderWave
nav: Providers
network: true
overview: 'FolderWave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Career Planning, Software-as-a-Service, and Platform.


  FolderWave''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/folderwave/folderwave-2026-12-08T210322.png
security:
- kind: domain-security
  name: FolderWave Domain Security
  slug: folderwave-domain-security
  summary_line: TLSv1.3
slug: folderwave
tags:
- Company
- Education
- Career Planning
- Software-as-a-Service
- Platform
website: https://folderwave.com/
---
