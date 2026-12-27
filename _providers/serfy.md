---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Serfy''s marketing page describes an open REST API (it says the API is documented in OpenAPI 3.0) and real-time outgoing webhooks. It is meant to send work order, inventory and technician data to ERP, '
  name: Serfy REST API
  slug: serfy-rest-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/serfy/plans/serfy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serfy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serfy/conventions/serfy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serfy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/serfy/authentication/serfy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serfy-authentication.yml
- group: design
  href: https://artifacts.apis.io/serfy/lifecycle/serfy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/serfy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/serfy/conformance/serfy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serfy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serfy/llms/serfy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serfy-llms.txt
- group: agent
  href: https://artifacts.apis.io/serfy/well-known/serfy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serfy-well-known.yml
- group: other
  href: https://artifacts.apis.io/serfy/hosts/serfy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serfy-hosts.yml
- group: build
  href: https://artifacts.apis.io/serfy/integrations/serfy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/serfy-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/serfy/security/serfy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serfy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serfy.io
- group: company
  title: ''
  type: About
  url: https://serfy.io/about
- group: company
  title: ''
  type: Blog
  url: https://serfy.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://serfy.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://serfy.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://serfy.io/contact
- group: start
  title: ''
  type: Login
  url: https://serfy.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serfy.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serfy.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/serfyio
coverage:
  checked: '2026-12-24'
  detail: Serfy's Enterprise Security & API page says it has "OpenAPI 3.0 documented REST endpoints" and outgoing webhooks, but the site links to no API reference, spec or developer portal; /docs, /developers and /integrations all return 404, and api.serfy.io does not resolve.
  evidence:
  - status: 200
    url: https://serfy.io/features/enterprise-security-api
  - status: 404
    url: https://serfy.io/docs
  - status: 404
    url: https://serfy.io/developers
  - status: 200
    url: https://serfy.io/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: 'Serfy (UAB Serfy, Vilnius, Lithuania) makes field service management software for commercial service teams: scheduling and AI-assisted dispatch of technicians, work orders and tasks, an offline-first iOS and Android mobile app, quotes, live job costing and automated invoicing, QR asset registries, preventive maintenance, van stock inventory, a client portal, subcontractor access, custom digital forms and SLA reporting, aimed at facility management, CMMS/CAFM and technical trades such as HVAC, electrical, plumbing and refrigeration.'
image: https://serfy.io/serfy-icon.png
layout: provider
modified: '2026-12-24'
name: Serfy
nav: Providers
network: true
overview: 'Serfy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Field Service Management, Facility Management, CMMS, and Work Orders.


  Serfy''s developer surface includes authentication, engineering blog, changelog, pricing, support, and 15 more developer resources.'
plans:
- name: Serfy Plans Pricing
  plan_count: 2
  slug: serfy-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Serfy Rate Limits
  slug: serfy-rate-limits
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 26.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Serfy Authentication
  slug: serfy-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Serfy Domain Security
  slug: serfy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: serfy
tags:
- Company
- Field Service Management
- Facility Management
- CMMS
- Work Orders
- Dispatch
- Maintenance Management
- Software-as-a-Service
website: https://serfy.io
---
