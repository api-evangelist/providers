---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Supermove Agentic Access
  operation_count: 1
  slug: supermove-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://help.supermove.com/hc/en-us/articles/36934839868692-Developer-API-New-Lead-Endpoint
  baseurl_source: declared
  description: The Supermove Developer API New Lead Endpoint API from Supermove — 1 operation(s) for supermove developer api new lead endpoint.
  name: Supermove Developer API New Lead Endpoint API
  slug: supermove-supermove-developer-api-new-lead-endpoint-api
artifact_total: 6
collections:
- collection_type: open
  name: Supermove Developer API - New Lead Endpoint Supermove Developer API New Lead Endpoint API
  slug: open-supermove-supermove-developer-api-new-lead-endpoint-api
common:
- group: other
  href: https://artifacts.apis.io/supermove/capabilities/supermove-capability-edges.yml
  title: Supermove Business Capability Map
  type: CapabilityMap
  url: capabilities/supermove-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/supermove/plans/supermove-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supermove-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://supermove.com
- group: agent
  href: https://artifacts.apis.io/supermove/agentic-access/supermove-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/supermove-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/supermove/security/supermove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supermove-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.supermove.com/blog
created: '2026-07-04'
description: Supermove is a cloud-based moving company operating system that manages the full job lifecycle for residential and commercial movers - sales and booking, estimating, dispatch and operations, a field crew app, storage, payments, and accounting. Supermove's public developer surface is intentionally narrow. Rather than a general REST platform API for jobs, customers, estimates, or invoices, the documented public integration is a single inbound "Developer API" - a per-account New Lead Endpoint. Each Supermove account exposes its own unique webhook URL, and upstream lead providers or a company's own website POST lead data as JSON (Content-Type application/json) to that URL to create leads/projects. The endpoint URL itself scopes the payload to the account, so no separate API keys or organization identifiers are used. Broader platform data and product integrations (QuickBooks Online, HubSpot, Stripe, Google Calendar, Zapier, Thumbtack, and other lead providers) are handled through
  Supermove's own connectors rather than a general outbound public API. Access is not self-serve; Supermove is sold via demo and custom quote.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supermove.png
layout: provider
modified: '2026-09-16'
name: Supermove
nav: Providers
network: true
overview: 'Supermove publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Developer API New Lead Endpoint API. Tagged areas include Moving, Moving Company Software, Logistics, Field Service Management, and Lead Management.


  The Supermove catalog on APIs.io includes 1 Spectral governance ruleset.


  Supermove''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Supermove Plans Pricing
  plan_count: 1
  slug: supermove-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Supermove API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: supermove-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.88
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 23.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/supermove/supermove-2026-09-02T161244.png
security:
- kind: domain-security
  name: Supermove Domain Security
  slug: supermove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supermove
tags:
- Moving
- Moving Company Software
- Logistics
- Field Service Management
- Lead Management
- Dispatch
- Webhook
website: https://supermove.com
---
