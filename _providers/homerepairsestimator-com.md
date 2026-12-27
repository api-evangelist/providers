---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Home Repairs Estimator Agentic Access
  operation_count: 6
  slug: homerepairsestimator-com-agentic-access
  summary_line: 6 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://homerepairsestimator.com
  baseurl_source: declared
  description: The Calculate API from Home Repairs Estimator — 6 operation(s) for calculate.
  name: Home Repairs Estimator Calculate API
  slug: homerepairsestimator-com-calculate-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/homerepairsestimator-com/agentic-access/homerepairsestimator-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/homerepairsestimator-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/homerepairsestimator-com/rules/homerepairsestimator-com-rules.yml
  title: ''
  type: Spectral
  url: rules/homerepairsestimator-com-rules.yml
- group: design
  href: https://artifacts.apis.io/homerepairsestimator-com/conformance/homerepairsestimator-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homerepairsestimator-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/homerepairsestimator-com/llms/homerepairsestimator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homerepairsestimator-com-llms.txt
- group: other
  href: https://artifacts.apis.io/homerepairsestimator-com/hosts/homerepairsestimator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homerepairsestimator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/homerepairsestimator-com/vendors/homerepairsestimator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homerepairsestimator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homerepairsestimator.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homerepairsestimator.com/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://homerepairsestimator.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://homerepairsestimator.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/homerepairsestimator-com/security/homerepairsestimator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homerepairsestimator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homerepairsestimator.com/
created: '2026-11-11'
description: Home Repairs Estimator provides free, deterministic cost estimation tools for a wide range of home repair and improvement projects. Users can select a project type and city to receive a cost range based on national baselines and local multipliers. The service runs entirely in the browser, requiring no signup, and does not collect personal data or sell leads. It offers calculators for HVAC, roofing, plumbing, electrical, water heaters, solar, and many other home services, helping homeowners plan budgets before contacting contractors.
image: https://homerepairsestimator.com/og/hsa-default.svg
layout: provider
modified: '2026-11-11'
name: Home Repairs Estimator
nav: Providers
network: true
overview: 'Home Repairs Estimator publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Calculate API. Tagged areas include Company, Homes, Repairs, Estimator, and Cost.


  The Home Repairs Estimator catalog on APIs.io includes 1 Spectral governance ruleset.


  Home Repairs Estimator''s developer surface includes API reference and 11 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Home Repairs Estimator API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: homerepairsestimator-com-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/homerepairsestimator-com/homerepairsestimator-com-2026-12-08T214911.png
security:
- kind: domain-security
  name: Home Repairs Estimator Domain Security
  slug: homerepairsestimator-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: homerepairsestimator-com
tags:
- Company
- Homes
- Repairs
- Estimator
- Cost
- Tools
website: https://homerepairsestimator.com/
---
