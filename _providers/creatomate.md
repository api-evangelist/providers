---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Creatomate Agentic Access
  operation_count: 6
  slug: creatomate-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.creatomate.com/v1
  baseurl_source: declared
  description: Create renders and check their status.
  name: Creatomate Renders API
  slug: creatomate-renders-api
- baseURL: https://api.creatomate.com/v1
  baseurl_source: declared
  description: List and retrieve project templates.
  name: Creatomate Templates API
  slug: creatomate-templates-api
artifact_total: 13
collections:
- collection_type: open
  name: Creatomate Renders API
  slug: open-creatomate-renders-api
- collection_type: open
  name: Creatomate Renders Templates API
  slug: open-creatomate-templates-api
- collection_type: open
  name: Creatomate API
  slug: open-creatomate
common:
- group: agent
  href: https://artifacts.apis.io/creatomate/agentic-access/creatomate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creatomate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/creatomate/security/creatomate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creatomate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/creatomate/authentication/creatomate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creatomate-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/creatomate
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/creatomate
- group: company
  title: ''
  type: Website
  url: https://creatomate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://creatomate.com/docs/api/quick-start/introduction
- group: commercial
  href: https://artifacts.apis.io/creatomate/plans/creatomate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creatomate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/creatomate/rate-limits/creatomate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creatomate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/creatomate/finops/creatomate-finops.yml
  title: ''
  type: FinOps
  url: finops/creatomate-finops.yml
created: '2026-06-20'
description: Creatomate is a media-automation platform that generates videos and images at scale from reusable templates. Its REST API renders MP4/GIF/image output by applying per-element modifications to a template, runs asynchronously, and notifies callers via polling or webhooks. Billing is credit-based per rendered output.
finops:
- has_sources: true
  method: generated
  name: Creatomate Finops
  primary_unit: ''
  service_category: Media and Content
  slug: creatomate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/creatomate.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.creatomate.com over HTTP.
  name: Creatomate MCP Server
  slug: creatomate
modified: '2026-06-20'
name: Creatomate
nav: Providers
network: true
overview: 'Creatomate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Renders API and Templates API. Tagged areas include Media, Video Generation, Image Generation, Automation, and Templates.


  The Creatomate catalog on APIs.io includes 1 Spectral governance ruleset.


  Creatomate''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Creatomate Plans Pricing
  plan_count: 5
  slug: creatomate-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Creatomate Rate Limits
  slug: creatomate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Creatomate API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: creatomate-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.51
      facet: regulatory
      mean: 17.9
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 29.1
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/creatomate/creatomate-2026-06-20T175219.png
security:
- kind: authentication
  name: Creatomate Authentication
  slug: creatomate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Creatomate Domain Security
  slug: creatomate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: creatomate
tags:
- Media
- Video Generation
- Image Generation
- Automation
- Templates
- Rendering
website: https://creatomate.com/
---
