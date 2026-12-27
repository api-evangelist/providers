---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation and developer resources for Everyday Labs attendance platform.
  name: Everyday Labs API
  slug: everyday-labs-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/everyday-labs/plans/everyday-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everyday-labs-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/everyday-labs/well-known/everyday-labs-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/everyday-labs-help-security.txt
- group: agent
  href: https://artifacts.apis.io/everyday-labs/well-known/everyday-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everyday-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/everyday-labs/hosts/everyday-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everyday-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/everyday-labs/vendors/everyday-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everyday-labs-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.everydaylabs.com/en/
- group: start
  title: ''
  type: Login
  url: https://auth.everydaylabs.com/oauth/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.everydaylabs.com/
- group: auth
  href: https://artifacts.apis.io/everyday-labs/security/everyday-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everyday-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everydaylabs.com/
- group: company
  title: ''
  type: Blog
  url: https://everydaylabs.com/blog/all
- group: commercial
  title: ''
  type: Pricing
  url: https://everydaylabs.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://everydaylabs.com/contact-us
- group: company
  title: ''
  type: About
  url: https://everydaylabs.com/about
coverage:
  checked: '2026-12-01'
  detail: Developer guides are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://everydaylabs.com/resource-center/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: EveryDay Labs provides a research‑driven attendance solution that helps K‑12 districts improve student attendance and outcomes. By combining data insights with multi‑channel family outreach—texts, mailings, multilingual support—and a 24/7 chatbot, the platform enables educators to identify chronic absenteeism, intervene early, and streamline administrative tasks. The service integrates with school data systems, offers dashboards for attendance trends, and supports evidence‑based strategies to boost student achievement.
image: https://cdn.prod.website-files.com/67c9f61c9219d842dece7000/67ef34a7fdc48a98b8900a3b_OpenGraph.jpg
layout: provider
modified: '2026-12-01'
name: EveryDay Labs
nav: Providers
network: true
overview: 'EveryDay Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Attendance, Education, K-12, and Data Analytics.


  EveryDay Labs'' developer surface includes support, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: EveryDay Labs Plans Pricing
  plan_count: 1
  slug: everyday-labs-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 18.4
      score: 14.4
      weight: 0.15
    base: 18.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EveryDay Labs Domain Security
  slug: everyday-labs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: everyday-labs
tags:
- Company
- Attendance
- Education
- K-12
- Data Analytics
website: https://everydaylabs.com/
---
