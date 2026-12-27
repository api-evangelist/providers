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
api_count: 1
apis:
- description: The Learning Explorer platform provides a help and support portal with resources for teachers and students. No public machine‑readable API contract was found.
  name: Learning Explorer API
  slug: learning-explorer-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/learning-explorer/vendors/learning-explorer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/learning-explorer-vendors.yml
- group: other
  href: https://artifacts.apis.io/learning-explorer/hosts/learning-explorer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/learning-explorer-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.learningexplorer.com/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://learningexplorer.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://learningexplorer.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://learningexplorer.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.learningexplorer.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.learningexplorer.com/support/solutions/73000024590
- group: docs
  title: ''
  type: Documentation
  url: https://help.learningexplorer.com/
- group: auth
  href: https://artifacts.apis.io/learning-explorer/security/learning-explorer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/learning-explorer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://learningexplorer.com/
coverage:
  checked: '2026-12-05'
  detail: The provider's help site only offers HTML documentation without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://help.learningexplorer.com/support/home
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Learning Explorer provides the Pathways Learning Studio, a suite of tools that includes individualized learning paths, standards‑aligned assessment modules, integrated reporting and analytics, and classroom‑ready instructional resources. The products are designed for K‑12 educators and districts to support personalized instruction, track student growth, and streamline lesson planning.
image: https://learningexplorer.com/wp-content/uploads/2026/04/PLS-Logo-Horizontal-on-Dark.webp
layout: provider
modified: '2026-12-05'
name: Learning Explorer
nav: Providers
network: true
overview: 'Learning Explorer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Assessment, Analytics, and Classroom Resources.


  Learning Explorer''s developer surface includes support, engineering blog, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 27.9
    discoverability: 51.8
    operational_transparency: 0.0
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
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/learning-explorer/learning-explorer-2026-12-08T224219.png
security:
- kind: domain-security
  name: Learning Explorer Domain Security
  slug: learning-explorer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: learning-explorer
tags:
- Assessment
- Analytics
- Classroom Resources
website: https://learningexplorer.com/
---
