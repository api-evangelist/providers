---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for LooperTask time‑tracking, invoicing and AI automation
  name: LooperTask API
  slug: loopertask-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/loopertask-com/plans/loopertask-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loopertask-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loopertask-com/conventions/loopertask-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/loopertask-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/loopertask-com/conventions/loopertask-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loopertask-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/loopertask-com/authentication/loopertask-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loopertask-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/loopertask-com/conformance/loopertask-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loopertask-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loopertask-com/llms/loopertask-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loopertask-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/loopertask-com/well-known/loopertask-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loopertask-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loopertask-com/hosts/loopertask-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loopertask-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loopertask-com/vendors/loopertask-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loopertask-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://loopertask.com/pricing
- group: auth
  href: https://artifacts.apis.io/loopertask-com/security/loopertask-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopertask-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loopertask.com/
- group: docs
  title: ''
  type: Documentation
  url: https://loopertask.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://loopertask.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loopertask.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loopertask.com/terms
- group: company
  title: ''
  type: About
  url: https://loopertask.com/about
- group: other
  title: ''
  type: Imprint
  url: https://loopertask.com/imprint
coverage:
  checked: '2026-11-17'
  detail: Docs are a Vue SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://loopertask.com/docs/quickstart
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LooperTask provides time‑tracking, invoicing, and project management tools tailored for studios, agencies, and small teams. Built with AI agents, it lets developers claim tasks, add comments, and move cards via its MCP API, enabling fully automated workflows without exposing code. The platform offers customizable boards, rate‑markup, financial reporting, and integrates with popular AI assistants for seamless task automation.
image: https://loopertask.com/og-cover-v2.png
layout: provider
modified: '2026-11-17'
name: LooperTask
nav: Providers
network: true
overview: 'LooperTask is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking, Invoicing, AI Automation, Studio, and Agencies.


  LooperTask''s developer surface includes authentication, pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: LooperTask Plans Pricing
  plan_count: 1
  slug: loopertask-com-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 21.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loopertask-com/loopertask-com-2026-12-08T225314.png
security:
- kind: authentication
  name: LooperTask Authentication
  slug: loopertask-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LooperTask Domain Security
  slug: loopertask-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loopertask-com
tags:
- Time Tracking
- Invoicing
- AI Automation
- Studio
- Agencies
website: https://loopertask.com/
---
