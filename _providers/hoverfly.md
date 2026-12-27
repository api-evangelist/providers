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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Hoverfly Agentic Access
  operation_count: 42
  slug: hoverfly-agentic-access
  summary_line: 42 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Inspect and clear the cache of matched request-response pairs.
  name: Hoverfly Cache API
  slug: hoverfly-cache-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Inspect and clear response difference reports.
  name: Hoverfly Diff API
  slug: hoverfly-diff-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Manage Hoverfly runtime configuration.
  name: Hoverfly API
  slug: hoverfly-hoverfly-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Inspect and filter the journal of intercepted requests.
  name: Hoverfly Journal API
  slug: hoverfly-journal-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Retrieve runtime logs.
  name: Hoverfly Logs API
  slug: hoverfly-logs-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Manage post-serve actions executed after responses are served.
  name: Hoverfly Post-Serve Actions API
  slug: hoverfly-post-serve-actions-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Manage simulation request-response pairs and metadata.
  name: Hoverfly Simulation API
  slug: hoverfly-simulation-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Manage stateful keys used during simulation.
  name: Hoverfly State API
  slug: hoverfly-state-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: System-level controls.
  name: Hoverfly System API
  slug: hoverfly-system-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Manage CSV-based templating data sources.
  name: Hoverfly Templating Data API
  slug: hoverfly-templating-data-api
artifact_total: 27
collections:
- collection_type: open
  name: Hoverfly Admin Cache API
  slug: open-hoverfly-cache-api
- collection_type: open
  name: Hoverfly Admin Cache Diff API
  slug: open-hoverfly-diff-api
- collection_type: open
  name: Admin Cache Hoverfly API
  slug: open-hoverfly-hoverfly-api
- collection_type: open
  name: Hoverfly Admin Cache Journal API
  slug: open-hoverfly-journal-api
- collection_type: open
  name: Hoverfly Admin Cache Logs API
  slug: open-hoverfly-logs-api
- collection_type: open
  name: Hoverfly Admin Cache Post-Serve Actions API
  slug: open-hoverfly-post-serve-actions-api
- collection_type: open
  name: Hoverfly Admin Cache Simulation API
  slug: open-hoverfly-simulation-api
- collection_type: open
  name: Hoverfly Admin Cache State API
  slug: open-hoverfly-state-api
- collection_type: open
  name: Hoverfly Admin Cache System API
  slug: open-hoverfly-system-api
- collection_type: open
  name: Hoverfly Admin Cache Templating Data API
  slug: open-hoverfly-templating-data-api
- collection_type: open
  name: Hoverfly Admin API
  slug: open-hoverfly
common:
- group: commercial
  href: https://artifacts.apis.io/hoverfly/plans/hoverfly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hoverfly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hoverfly/rate-limits/hoverfly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hoverfly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hoverfly/finops/hoverfly-finops.yml
  title: ''
  type: FinOps
  url: finops/hoverfly-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://hoverfly.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://hoverfly.io/blog/rss.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SpectoLabs/hoverfly/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/SpectoLabs/hoverfly/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/SpectoLabs/hoverfly/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/SpectoLabs/hoverfly/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/hoverfly/agentic-access/hoverfly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hoverfly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hoverfly/security/hoverfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoverfly-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hoverfly
- group: company
  title: ''
  type: Website
  url: https://hoverfly.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hoverfly.io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/SpectoLabs/hoverfly
- group: commercial
  href: https://artifacts.apis.io/hoverfly/terms/hoverfly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hoverfly-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/hoverfly/data-license/hoverfly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hoverfly-data-license.yml
created: '2026-03-25'
description: Hoverfly is an open source API simulation tool for creating realistic mock services and capturing-replaying HTTP traffic for testing.
finops:
- has_sources: false
  method: generated
  name: Hoverfly Finops
  primary_unit: request
  service_category: API
  slug: hoverfly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hoverfly.png
layout: provider
modified: '2026-10-06'
name: Hoverfly
nav: Providers
network: true
overview: 'Hoverfly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Cache API, Diff API, and 8 more. Tagged areas include Mocking and Testing.


  The Hoverfly catalog on APIs.io includes 1 Spectral governance ruleset.


  Hoverfly''s developer surface includes engineering blog, documentation, and 15 more developer resources.'
plans:
- name: Hoverfly Plans Pricing
  plan_count: 3
  slug: hoverfly-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Hoverfly Rate Limits
  slug: hoverfly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Hoverfly API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: hoverfly-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 2.37
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 26.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.5
    catalog_earned_first_party: 0.0
    catalog_gap: 82.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 44.1
    developer_ergonomics: 18.6
    discoverability: 39.3
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hoverfly/hoverfly-2026-06-20T182852.png
security:
- kind: domain-security
  name: Hoverfly Domain Security
  slug: hoverfly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hoverfly
tags:
- Mocking
- Testing
website: https://hoverfly.io
---
