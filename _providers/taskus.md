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
- description: TaskUs does not expose a public developer API; its services are delivered via internal platforms.
  name: TaskUs API
  slug: taskus-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/taskus/llms/taskus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskus-llms.txt
- group: other
  href: https://artifacts.apis.io/taskus/hosts/taskus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskus-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskus/vendors/taskus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskus-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.taskus.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taskus.com/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://www.taskus.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.taskus.com/blog/pride-month-2023/
- group: auth
  href: https://artifacts.apis.io/taskus/security/taskus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskus.com
coverage:
  checked: '2026-12-14'
  detail: TaskUs provides BPO services without a public developer API.
  evidence:
  - status: 200
    url: https://www.taskus.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: TaskUs is a global provider of business process outsourcing (BPO) and digital transformation services. Founded in 2002, the company offers a range of solutions including customer experience, sales as a service, AI and data operations, and specialized industry services such as financial services, healthcare, and retail. With a focus on technology-driven workforce solutions, TaskUs serves enterprises worldwide, emphasizing employee well-being, compliance, and innovative automation to improve operational efficiency and customer satisfaction.
image: https://www.taskus.com/wp-content/uploads/2025/01/TaskUsLogo_TM-1.webp
layout: provider
modified: '2026-12-14'
name: Taskus
nav: Providers
network: true
overview: 'Taskus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include BPO, Digital Transformation, Outsourcing, Artificial Intelligence, and Services.


  Taskus'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 15.1
      score: 12.5
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taskus Domain Security
  slug: taskus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taskus
tags:
- BPO
- Digital Transformation
- Outsourcing
- Artificial Intelligence
- Services
website: https://taskus.com
---
