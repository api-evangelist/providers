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
- group: operate
  href: https://artifacts.apis.io/conveyal/changelog/conveyal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conveyal-changelog.yml
- group: other
  href: https://artifacts.apis.io/conveyal/hosts/conveyal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conveyal-hosts.yml
- group: other
  href: https://artifacts.apis.io/conveyal/vendors/conveyal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conveyal-vendors.yml
- group: build
  href: https://artifacts.apis.io/conveyal/packages/conveyal-packages.yml
  title: ''
  type: SDKs
  url: packages/conveyal-packages.yml
- group: build
  href: https://artifacts.apis.io/conveyal/packages/conveyal-packages.yml
  title: ''
  type: Packages
  url: packages/conveyal-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conveyal
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.conveyal.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.conveyal.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.conveyal.com/prepare-inputs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conveyal.com/
- group: auth
  href: https://artifacts.apis.io/conveyal/security/conveyal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conveyal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conveyal.com/
coverage:
  checked: '2026-11-09'
  detail: Documentation is available at https://docs.conveyal.com but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.conveyal.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Conveyal offers a cloud‑based platform for rapid, detailed accessibility analysis of transportation and land‑use scenarios. It enables users to create multimodal networks automatically from open data sources, evaluate access to opportunities, and collaborate securely through a web browser without installing software. The service is aimed at public‑sector agencies, NGOs, consultants, and researchers working on urban and regional planning.
layout: provider
modified: '2026-11-09'
name: Conveyal
nav: Providers
network: true
overview: 'Conveyal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Planning, Analytics, and Open Source.


  Conveyal''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 12.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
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
    developer_ergonomics: 30.2
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Conveyal Domain Security
  slug: conveyal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conveyal
tags:
- Company
- Transportation
- Planning
- Analytics
- Open Source
website: https://conveyal.com/
---
