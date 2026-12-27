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
  href: https://artifacts.apis.io/press-ganey-associates-inc/llms/press-ganey-associates-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/press-ganey-associates-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/press-ganey-associates-inc/hosts/press-ganey-associates-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/press-ganey-associates-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/press-ganey-associates-inc/vendors/press-ganey-associates-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/press-ganey-associates-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pressganey.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pressganey.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.pressganey.com/resources/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.pressganey.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.pressganey.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/press-ganey-associates-inc/security/press-ganey-associates-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/press-ganey-associates-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pressganey.com
coverage:
  checked: '2026-12-14'
  detail: The developer platform pages are client‑side rendered SPAs with no machine‑readable OpenAPI or other contract available.
  evidence:
  - status: 200
    url: https://www.pressganey.com/platform/hx-platform/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Press Ganey Associates Inc provides healthcare performance improvement solutions, offering data, technology, and guidance to help organizations understand current patient experiences, predict future outcomes, and take actionable steps. Their services aim to transform healthcare experiences through analytics, surveys, and consulting, supporting providers, health systems, and payers in delivering better care.
image: https://www.pressganey.com/wp-content/uploads/2025/10/Healthcare-A.png
layout: provider
modified: '2026-12-14'
name: Press Ganey Associates Inc
nav: Providers
network: true
overview: 'Press Ganey Associates Inc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Patient Experience, Employee Experience, Brand Experience, Safety, and Quality.


  Press Ganey Associates Inc''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 9.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.04
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Press Ganey Associates Inc Domain Security
  slug: press-ganey-associates-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: press-ganey-associates-inc
tags:
- Patient Experience
- Employee Experience
- Brand Experience
- Safety
- Quality
- Healthcare Analytics
- Consulting
website: https://pressganey.com
---
