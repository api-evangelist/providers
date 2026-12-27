---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    pagination_ratio: paginated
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Nected Agentic Access
  operation_count: 12
  slug: nected-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.nected.ai
  baseurl_source: declared
  description: The Dev API from Nected — 7 operation(s) for dev.
  name: Nected Dev API
  slug: nected-dev-api
- baseURL: https://api.nected.ai
  baseurl_source: declared
  description: The Nected API from Nected — 2 operation(s) for nected.
  name: Nected API
  slug: nected-nected-api
artifact_total: 12
collections:
- collection_type: open
  name: Nected Dev API
  slug: open-nected-dev-api
- collection_type: open
  name: Dev Nected API
  slug: open-nected-nected-api
- collection_type: open
  name: Nected API
  slug: open-nected
common:
- group: commercial
  href: https://artifacts.apis.io/nected/plans/nected-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nected-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nected/rate-limits/nected-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nected-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nected/finops/nected-finops.yml
  title: ''
  type: FinOps
  url: finops/nected-finops.yml
- group: agent
  href: https://artifacts.apis.io/nected/agentic-access/nected-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nected-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nected/security/nected-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nected-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nected/authentication/nected-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nected-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nected
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nected-ai
- group: company
  title: ''
  type: Website
  url: https://www.nected.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nected.ai
- group: company
  title: ''
  type: Blog
  url: https://www.nected.ai/blog
created: '2026-03-27'
description: Nected is a low-code workflow automation and decision engine platform for building business rules and automated processes. The API supports triggering rules and workflows, managing global variables, listing entities, retrieving audit logs, and checking usage.
finops:
- has_sources: false
  method: generated
  name: Nected Finops
  primary_unit: request
  service_category: API
  slug: nected-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nected.png
layout: provider
modified: '2026-09-16'
name: Nected
nav: Providers
network: true
overview: 'Nected publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Dev API, and 1 more. Tagged areas include Low-Code, Workflow Automation, Decision Engine, and Business Rules.


  The Nected catalog on APIs.io includes 1 Spectral governance ruleset.


  Nected''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Nected Plans Pricing
  plan_count: 3
  slug: nected-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Nected Rate Limits
  slug: nected-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Nected API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: nected-rules
score:
  band: thin
  composite: 27.5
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
    base: 29.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 27.5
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
screenshot: https://apis.io/screenshots/nected/nected-2026-06-20T190119.png
security:
- kind: authentication
  name: Nected Authentication
  slug: nected-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nected Domain Security
  slug: nected-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nected
tags:
- Low-Code
- Workflow Automation
- Decision Engine
- Business Rules
website: https://www.nected.ai
---
