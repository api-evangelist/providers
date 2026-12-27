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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ParseHub Agentic Access
  operation_count: 8
  slug: parsehub-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.parsehub.com/api/v2
  baseurl_source: declared
  description: The Projects API from ParseHub — 4 operation(s) for projects.
  name: ParseHub Projects API
  slug: parsehub-projects-api
- baseURL: https://www.parsehub.com/api/v2
  baseurl_source: declared
  description: The Runs API from ParseHub — 3 operation(s) for runs.
  name: ParseHub Runs API
  slug: parsehub-runs-api
artifact_total: 12
collections:
- collection_type: open
  name: ParseHub Projects API
  slug: open-parsehub-projects-api
- collection_type: open
  name: ParseHub Projects Runs API
  slug: open-parsehub-runs-api
- collection_type: open
  name: ParseHub API
  slug: open-parsehub
common:
- group: commercial
  href: https://artifacts.apis.io/parsehub/plans/parsehub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parsehub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parsehub/rate-limits/parsehub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parsehub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parsehub/finops/parsehub-finops.yml
  title: ''
  type: FinOps
  url: finops/parsehub-finops.yml
- group: agent
  href: https://artifacts.apis.io/parsehub/agentic-access/parsehub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parsehub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parsehub/security/parsehub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsehub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parsehub/authentication/parsehub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parsehub-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.parsehub.com/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parsehub
- group: company
  title: ''
  type: Website
  url: https://www.parsehub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.parsehub.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.parsehub.com/docs/ref/api/v2/
created: '2026-03-29'
description: ParseHub is a visual web scraping tool that turns any website into an API with a point-and-click interface for data extraction.
finops:
- has_sources: false
  method: generated
  name: ParseHub Finops
  primary_unit: request
  service_category: API
  slug: parsehub-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parsehub.png
layout: provider
modified: '2026-05-19'
name: ParseHub
nav: Providers
network: true
overview: 'ParseHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Projects API and Runs API. Tagged areas include Data Extraction, Web Scraping, and Visual Scraping.


  The ParseHub catalog on APIs.io includes 1 Spectral governance ruleset.


  ParseHub''s developer surface includes authentication, engineering blog, documentation, API reference, and 7 more developer resources.'
plans:
- name: ParseHub Plans Pricing
  plan_count: 3
  slug: parsehub-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: ParseHub Rate Limits
  slug: parsehub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ParseHub API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: parsehub-rules
score:
  band: emerging
  composite: 22.5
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
    base: 24.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.53
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 22.5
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
screenshot: https://apis.io/screenshots/parsehub/parsehub-2026-06-20T191423.png
security:
- kind: authentication
  name: ParseHub Authentication
  slug: parsehub-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ParseHub Domain Security
  slug: parsehub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parsehub
tags:
- Data Extraction
- Web Scraping
- Visual Scraping
website: https://www.parsehub.com/
---
