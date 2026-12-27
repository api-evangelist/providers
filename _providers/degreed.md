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
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Degreed REST API provides HTTP-based access to manage learning data within the Degreed platform. It covers user management, learning content (articles, books, courses, videos, podcasts, events), p
  name: Degreed API
  slug: degreed-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://degreed.com/experience/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://degreed.com/experience/feed/
- group: company
  title: ''
  type: Website
  url: https://degreed.com
- group: auth
  href: https://artifacts.apis.io/degreed/security/degreed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/degreed-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/degreed/security/degreed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/degreed-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/degreed/refs/heads/main/plans/degreed-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/degreed/refs/heads/main/rate-limits/degreed-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/degreed/refs/heads/main/finops/degreed-finops.yml
- group: other
  href: https://artifacts.apis.io/degreed/compliance/degreed-compliance.yml
  title: ''
  type: Attestations
  url: compliance/degreed-compliance.yml
created: 2026-06-13
description: Degreed is a learning experience platform with a REST API for managing learning pathways, tracking skill development, accessing content integrations, and reporting workforce upskilling data. The API enables organizations to manage users, content, completions, skills, pathways, accomplishments, and social learning features using OAuth 2.0 authentication. Multi-region deployments are supported across US, EU, and Canada data centers.
finops:
- has_sources: false
  method: generated
  name: Degreed Finops
  primary_unit: ''
  service_category: ''
  slug: degreed-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/degreed.png
jsonld:
- class_count: 0
  name: Degreed Context
  property_count: 8
  slug: degreed-context
layout: provider
mcp_servers:
- description: Remote MCP server at degreed.com over HTTP.
  name: Degreed MCP Server
  slug: degreed
modified: '2026-10-06'
name: Degreed
nav: Providers
network: true
overview: 'Degreed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Learning Experience Platform, Skill Development, Learning Pathways, Workforce Upskilling, and E-Learning.


  The Degreed catalog on APIs.io includes 1 JSON-LD context.


  Degreed''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Degreed Plans Pricing
  plan_count: 3
  slug: degreed-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Degreed Rate Limits
  slug: degreed-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 19.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/degreed/degreed-2026-06-20T175855.png
security:
- kind: domain-security
  name: Degreed Domain Security
  slug: degreed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Degreed Trust Center
  slug: degreed-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: degreed
tags:
- Learning Experience Platform
- Skill Development
- Learning Pathways
- Workforce Upskilling
- E-Learning
- HR Technology
website: https://degreed.com
---
