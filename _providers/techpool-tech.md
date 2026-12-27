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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/techpool-tech/plans/techpool-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/techpool-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/techpool-tech/conformance/techpool-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/techpool-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/techpool-tech/llms/techpool-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/techpool-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/techpool-tech/hosts/techpool-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/techpool-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/techpool-tech/vendors/techpool-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/techpool-tech-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.techpool.tech/go/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.techpool.tech/
- group: auth
  href: https://artifacts.apis.io/techpool-tech/security/techpool-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/techpool-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://techpool.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://www.techpool.tech/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.techpool.tech/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.techpool.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.techpool.tech/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.techpool.tech/support
coverage:
  checked: '2026-11-25'
  detail: The developer portal at https://dev.techpool.tech/ serves only JavaScript‑rendered HTML with no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://dev.techpool.tech/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Techpool provides a unified platform for field operations, enabling scheduling, time tracking, expense management, reporting, and invoicing across various trades such as HVAC, plumbing, electrical, and industrial maintenance. The solution captures on-site data via photos, voice notes, and readings, then leverages AI to generate detailed reports and invoices. It supports individual operators, small crews, and large enterprises, offering customizable plans, instant capture features, and integration with existing workflows, all without extensive implementation projects.
image: https://www.techpool.tech/images/og-techpool.jpg
layout: provider
modified: '2026-11-25'
name: Techpool
nav: Providers
network: true
overview: 'Techpool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Field Operations, Scheduling, Invoicing, Artificial Intelligence, and Software-as-a-Service.


  Techpool''s developer surface includes documentation, pricing, support, and 11 more developer resources.'
plans:
- name: Techpool Plans Pricing
  plan_count: 5
  slug: techpool-tech-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 24.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Techpool Domain Security
  slug: techpool-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: techpool-tech
tags:
- Field Operations
- Scheduling
- Invoicing
- Artificial Intelligence
- Software-as-a-Service
website: https://techpool.tech/
---
