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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API providing programmatic access to BrightLocal local SEO tools including local rank tracking, listings management, citation building, reputation management, and AI-powered insights. Uses API
  name: BrightLocal API
  slug: brightlocal-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/brightlocal/security/brightlocal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightlocal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightlocal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.brightlocal.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/BrightLocal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bright-local-seo/
- group: company
  title: ''
  type: Blog
  url: https://www.brightlocal.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brightlocal.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brightlocal.com/
- group: other
  title: ''
  type: X
  url: https://x.com/brightlocal
- group: commercial
  href: https://artifacts.apis.io/brightlocal/plans/brightlocal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brightlocal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brightlocal/rate-limits/brightlocal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brightlocal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brightlocal/finops/brightlocal-finops.yml
  title: ''
  type: FinOps
  url: finops/brightlocal-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.brightlocal.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://brightlocal.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: BrightLocal is a local SEO platform offering a REST API for managing local business listings, tracking Google rankings, monitoring reviews, auditing citations, and generating local search reports. Used by 15,000+ agencies and businesses to rank higher in local search.
finops:
- has_sources: false
  method: generated
  name: BrightLocal Finops
  primary_unit: ''
  service_category: ''
  slug: brightlocal-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brightlocal.png
jsonld:
- class_count: 21
  name: Brightlocal Context
  property_count: 24
  slug: brightlocal-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.brightlocal.com over HTTP.
  name: BrightLocal MCP Server
  slug: brightlocal
modified: '2026-06-13'
name: BrightLocal
nav: Providers
network: true
overview: 'BrightLocal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Local SEO, Business Listings, Rank Tracking, Reviews, and Citations.


  The BrightLocal catalog on APIs.io includes 1 JSON-LD context.


  BrightLocal''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: BrightLocal Plans Pricing
  plan_count: 6
  slug: brightlocal-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: BrightLocal Rate Limits
  slug: brightlocal-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 21.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 20.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightlocal/brightlocal-2026-06-20T173703.png
security:
- kind: domain-security
  name: BrightLocal Domain Security
  slug: brightlocal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightlocal
tags:
- Local SEO
- Business Listings
- Rank Tracking
- Reviews
- Citations
website: https://www.brightlocal.com/
---
