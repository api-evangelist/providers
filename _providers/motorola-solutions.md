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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Motorola Solutions Agentic Access
  operation_count: 1
  slug: motorola-solutions-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.motorolasolutions.com
  baseurl_source: spec
  description: Public Safety operations
  name: Motorola Solutions Public Safety API
  slug: motorola-solutions-public-safety-api
artifact_total: 10
collections:
- collection_type: open
  name: Motorola Solutions API
  slug: open-motorola-solutions-motorola-api
- collection_type: open
  name: Motorola Solutions Public Safety API
  slug: open-motorola-solutions-public-safety-api
common:
- group: commercial
  href: https://artifacts.apis.io/motorola-solutions/plans/motorola-solutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motorola-solutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/motorola-solutions/rate-limits/motorola-solutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motorola-solutions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/motorola-solutions/finops/motorola-solutions-finops.yml
  title: ''
  type: FinOps
  url: finops/motorola-solutions-finops.yml
- group: company
  title: ''
  type: Website
  url: https://motorolasolutions.com
- group: agent
  href: https://artifacts.apis.io/motorola-solutions/agentic-access/motorola-solutions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/motorola-solutions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/motorola-solutions/security/motorola-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motorola-solutions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/motorola-solutions/authentication/motorola-solutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/motorola-solutions-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MotorolaSolutions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/motorolasolutions
- group: company
  title: ''
  type: Blog
  url: https://www.motorolasolutions.com/en_us/blog/rss.xml
created: '2026-03-21'
description: Motorola Solutions is a Fortune 500 company that provides developer APIs and integration capabilities through its developer platform. Motorola Solutions provides APIs for public safety communications, command center software, and video security integration. The platform enables partners to build on Motorola's public safety infrastructure.
finops:
- has_sources: true
  method: generated
  name: Motorola Solutions Finops
  primary_unit: ''
  service_category: Public Safety / Communications
  slug: motorola-solutions-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/motorola-solutions.png
layout: provider
modified: '2026-09-16'
name: Motorola Solutions
nav: Providers
network: true
overview: 'Motorola Solutions publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public Safety API. Tagged areas include Public Safety, Communications, Video Security, IoT, and Fortune 500.


  The Motorola Solutions catalog on APIs.io includes 1 Spectral governance ruleset.


  Motorola Solutions'' developer surface includes authentication, engineering blog, and 8 more developer resources.'
plans:
- name: Motorola Solutions Plans Pricing
  plan_count: 3
  slug: motorola-solutions-plans-pricing
press:
- date: ''
  title: What is Artificial Intelligence(AI)? - Motorola Solutions
  url: https://www.motorolasolutions.com/en_us/solutions/what-is-ai.html
- date: ''
  title: Motorola Solutions Introduces 'AI Nutrition Labels,' a First for ...
  url: https://www.motorolasolutions.com/newsroom/press-releases/motorola-solutions-introduces-ai-nutrition-labels.html
- date: ''
  title: Motorola Solutions acquires Blue Eye, leading provider of AI ...
  url: https://www.motorolasolutions.com/newsroom/press-releases/motorola-solutions-acquires-blue-eye.html
- date: ''
  title: Motorola Solutions Buys 911 Call Center AI Firm HyperYou
  url: https://www.govtech.com/biz/motorola-solutions-buys-911-call-center-ai-firm-hyperyou
- date: ''
  title: Motorola Solutions Opens New AI and Resilience Software ...
  url: https://www.businesswire.com/news/home/20260521618405/en/Motorola-Solutions-Opens-New-AI-and-Resilience-Software-Hub-in-Boston-Massachusetts
random_paper: 10
rate_limits:
- limit_count: 1
  name: Motorola Solutions Rate Limits
  slug: motorola-solutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Motorola Solutions API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: motorola-solutions-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 27.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/motorola-solutions/motorola-solutions-2026-06-20T185835.png
security:
- kind: authentication
  name: Motorola Solutions Authentication
  slug: motorola-solutions-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Motorola Solutions Domain Security
  slug: motorola-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: motorola-solutions
tags:
- Public Safety
- Communications
- Video Security
- IoT
- Fortune 500
website: https://motorolasolutions.com
---
