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
- description: TaskEasy provides an API for scheduling and managing lawn care services. Documentation is available on the website but no machine‑readable contract was found.
  name: TaskEasy API
  slug: taskeasy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/taskeasy/hosts/taskeasy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskeasy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taskeasy.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taskeasy.com/company/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.taskeasy.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.taskeasy.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.taskeasy.com/blog
- group: auth
  href: https://artifacts.apis.io/taskeasy/security/taskeasy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskeasy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskeasy.com
coverage:
  checked: '2026-12-18'
  detail: No machine‑readable API contract was discovered despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.taskeasy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: TaskEasy provides automated, professional lawn care and yard maintenance services across the United States. Customers can easily book, schedule, and manage lawn care through an online platform that offers instant quotes, affordable pricing, and quality guarantees. The service connects homeowners with vetted local contractors to handle mowing, edging, fertilization, and other landscaping tasks, streamlining the entire process via a user-friendly web interface and mobile app.
image: https://www.taskeasy.com/common/latest/images/play/taskOrdering/bannerImages/mowlawn-meta.png
layout: provider
modified: '2026-12-17'
name: TaskEasy
nav: Providers
network: true
overview: 'TaskEasy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lawn Care, Home Services, Scheduling, and Automation.


  TaskEasy''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TaskEasy Domain Security
  slug: taskeasy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: taskeasy
tags:
- Company
- Lawn Care
- Home Services
- Scheduling
- Automation
website: https://taskeasy.com
---
