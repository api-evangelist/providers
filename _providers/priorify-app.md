---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine Control Protocol (MCP) documentation for Priorify, describing API endpoints and usage.
  name: Priorify MCP
  slug: priorify-mcp
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://priorify.app/legal
- group: commercial
  href: https://artifacts.apis.io/priorify-app/plans/priorify-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/priorify-app-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/priorify-app/well-known/priorify-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/priorify-app-security.txt
- group: agent
  href: https://artifacts.apis.io/priorify-app/well-known/priorify-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/priorify-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/priorify-app/hosts/priorify-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/priorify-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/priorify-app/vendors/priorify-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/priorify-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/priorify-app/security/priorify-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/priorify-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/priorify-app/security/priorify-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/priorify-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://priorify.app/
- group: docs
  title: ''
  type: Documentation
  url: https://priorify.app/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://priorify.app/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://priorify.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://priorify.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://priorify.app/terms
coverage:
  checked: '2026-11-21'
  detail: Documentation exists but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is publicly available.
  evidence:
  - status: 200
    url: https://priorify.app/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Priorify provides a product operations platform where autonomous agents report activity and human decision‑makers approve releases. The hub integrates signals from app stores, ads, search and monitoring, presenting them as tasks for agents and reviewers. It emphasizes read‑only data ingestion, human‑in‑the‑loop approvals, and transparent workflow visualizations for product teams. Priorify.app is in public beta, offering free usage while testing.
image: https://priorify.app/og-workflows.png
layout: provider
modified: '2026-11-21'
name: Priorify
nav: Providers
network: true
overview: 'Priorify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Product Ops, Collaboration, Workflows, Automation, and Software-as-a-Service.


  Priorify''s developer surface includes documentation, API reference, pricing, and 11 more developer resources.'
plans:
- name: Priorify Plans Pricing
  plan_count: 4
  slug: priorify-app-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 20.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Priorify Domain Security
  slug: priorify-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Priorify Vulnerability Disclosure
  slug: priorify-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: priorify-app
tags:
- Product Ops
- Collaboration
- Workflows
- Automation
- Software-as-a-Service
website: https://priorify.app/
---
