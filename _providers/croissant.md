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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.getcroissant.com/blog/
- group: company
  title: ''
  type: Website
  url: https://getcroissant.com
- group: commercial
  title: ''
  type: Pricing
  url: https://getcroissant.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://getcroissant.com/signup
- group: operate
  title: ''
  type: Support
  url: https://getcroissant.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcroissant.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcroissant.com/privacy
- group: auth
  href: https://artifacts.apis.io/croissant/security/croissant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/croissant-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/croissant/llms/croissant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/croissant-llms.txt
- group: commercial
  href: https://artifacts.apis.io/croissant/terms/croissant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/croissant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/croissant/privacy/croissant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/croissant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/croissant/eligibility/croissant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/croissant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/croissant/ai-preferences/croissant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/croissant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/croissant/data-license/croissant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/croissant-data-license.yml
created: '2026-07-17'
description: Croissant is the workspace infrastructure layer for distributed teams, letting companies find, book, and manage on-demand access to 700+ coworking spaces across 100+ cities without long-term leases. Founded in 2015, the platform pairs instant workspace booking with spend governance, centralized policy controls, vendor consolidation, and usage-intelligence reporting, giving finance and people teams real-time control over where and how their people work. Croissant serves early-stage, scaling, and enterprise organizations, and exposes Slack, HRIS, stipend, and ERP integrations plus a custom API and integrations on its enterprise tier.
image: https://www.getcroissant.com/images/space.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getcroissant.com over HTTP.
  name: Croissant MCP Server
  slug: croissant
modified: '2026-10-06'
name: Croissant
nav: Providers
network: true
overview: 'Croissant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Co-Working, Workspace Management, Distributed Teams, and Real Estate.


  Croissant''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/croissant/croissant-2026-07-25T210744.png
security:
- kind: domain-security
  name: Croissant Domain Security
  slug: croissant-domain-security
  summary_line: TLSv1.3 · DMARC
slug: croissant
tags:
- Company
- Co-Working
- Workspace Management
- Distributed Teams
- Real Estate
- Spend Management
- Booking
- Software-as-a-Service
website: https://getcroissant.com
---
