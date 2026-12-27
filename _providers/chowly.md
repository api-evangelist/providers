---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Chowly Agentic Access
  operation_count: 3
  slug: chowly-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Connects third-party delivery marketplaces (DoorDash, Uber Eats, Grubhub, and 150+ channels) and 50+ native POS systems (Toast, Square, SpotOn, Clover, and others). Marketplace and POS partners integr
  name: Chowly Integrations API
  slug: integrations
- baseURL: https://api.chowlyinc.com
  baseurl_source: declared
  description: Retrieve the menu synchronized across ordering channels.
  name: Chowly Menu API
  slug: chowly-menu-api
- baseURL: https://api.chowlyinc.com
  baseurl_source: declared
  description: Create and retrieve orders injected into the restaurant POS.
  name: Chowly Orders API
  slug: chowly-orders-api
artifact_total: 13
collections:
- collection_type: open
  name: Chowly POS Integration Menu API
  slug: open-chowly-menu-api
- collection_type: open
  name: Chowly POS Integration Menu Orders API
  slug: open-chowly-orders-api
- collection_type: open
  name: Chowly POS Integration API
  slug: open-chowly
common:
- group: agent
  href: https://artifacts.apis.io/chowly/agentic-access/chowly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chowly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chowly/security/chowly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chowly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chowly/authentication/chowly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chowly-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Chowly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chowly
- group: company
  title: ''
  type: Website
  url: https://www.chowly.com
- group: docs
  title: ''
  type: Documentation
  url: https://chowly.help/s/faqs
- group: commercial
  href: https://artifacts.apis.io/chowly/plans/chowly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chowly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chowly/rate-limits/chowly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chowly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chowly/finops/chowly-finops.yml
  title: ''
  type: FinOps
  url: finops/chowly-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://chowly.com/resources/blogs/
created: '2026-06-21'
description: Chowly is a restaurant digital-ordering and delivery-integration platform that connects third-party delivery marketplaces (DoorDash, Uber Eats, Grubhub, and 150+ others) and direct online ordering into a restaurant's point-of-sale (POS) system. The Chowly platform injects third-party orders directly into the POS, synchronizes menus across every channel, and manages locations. Its developer surface is a partner-gated POS integration API keyed per location; the most commonly referenced operations are menu retrieval and order creation/retrieval.
finops:
- has_sources: true
  method: generated
  name: Chowly Finops
  primary_unit: ''
  service_category: Business Application Services
  slug: chowly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chowly.png
layout: provider
modified: '2026-06-21'
name: Chowly
nav: Providers
network: true
overview: 'Chowly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Menu API, Orders API, and 1 more. Tagged areas include Restaurant, Online Ordering, Delivery, POS Integration, and Menu Sync.


  The Chowly catalog on APIs.io includes 1 Spectral governance ruleset.


  Chowly''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Chowly Plans Pricing
  plan_count: 1
  slug: chowly-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Chowly Rate Limits
  slug: chowly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Chowly API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: chowly-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chowly/chowly-2026-07-25T205258.png
security:
- kind: authentication
  name: Chowly Authentication
  slug: chowly-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Chowly Domain Security
  slug: chowly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chowly
tags:
- Restaurant
- Online Ordering
- Delivery
- POS Integration
- Menu Sync
- Food and Beverage
website: https://www.chowly.com
---
