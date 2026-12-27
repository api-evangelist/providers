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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Partner API for integrators and channel partners connecting to hotels that run Stayflexi PMS. Partners obtain credentials in the Stayflexi Developer portal, request access to an individual hotel, and '
  name: Stayflexi Channel Manager API
  slug: stayflexi-channel-manager-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/stayflexi/plans/stayflexi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stayflexi-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/stayflexi/authentication/stayflexi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stayflexi-authentication.yml
- group: agent
  href: https://artifacts.apis.io/stayflexi/llms/stayflexi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stayflexi-llms.txt
- group: other
  href: https://artifacts.apis.io/stayflexi/hosts/stayflexi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stayflexi-hosts.yml
- group: build
  href: https://artifacts.apis.io/stayflexi/integrations/stayflexi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stayflexi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stayflexi/vendors/stayflexi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stayflexi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://stayflexi.com/resources/news
- group: auth
  href: https://artifacts.apis.io/stayflexi/security/stayflexi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stayflexi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stayflexi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stayflexi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://stayflexi.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.stayflexi.com/
- group: company
  title: ''
  type: Blog
  url: https://stayflexi.com/resources/blogs
- group: start
  title: ''
  type: Login
  url: https://pms.stayflexi.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stayflexi.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stayflexi.com/terms
- group: build
  title: ''
  type: Integrations
  url: https://stayflexi.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stayflexi
created: '2026-12-23'
description: Stayflexi provides an AI‑powered hospitality operating system that automates reservations, pricing, guest communication, operations, and revenue optimization. The platform combines a property management system, channel manager, booking engine, POS, and revenue manager into a single unified tool for hotels and vacation rentals. It offers 24/7 AI agents such as Aira, IQ, Remy, and Flexi AI that handle voice reception, dynamic pricing, messaging, and analytics directly within the PMS.
image: https://stayflexi.com/og-image.jpg
layout: provider
modified: '2026-12-23'
name: Stayflexi
nav: Providers
network: true
overview: 'Stayflexi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Hotel Management, AI Agents, Property Management System, and Revenue Management.


  Stayflexi''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 13 more developer resources.'
plans:
- name: Stayflexi Plans Pricing
  plan_count: 3
  slug: stayflexi-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Stayflexi Rate Limits
  slug: stayflexi-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 22.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stayflexi Authentication
  slug: stayflexi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stayflexi Domain Security
  slug: stayflexi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stayflexi
tags:
- Hospitality
- Hotel Management
- AI Agents
- Property Management System
- Revenue Management
- Channel Manager
- Booking Engine
- Hotels
- Vacation Rentals
website: https://stayflexi.com/
---
