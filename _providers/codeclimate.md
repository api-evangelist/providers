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
    openapi_examples: verified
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Code Climate Agentic Access
  operation_count: 15
  slug: codeclimate-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.codeclimate.com/v1
  baseurl_source: declared
  description: The Issues API from Code Climate — 1 operation(s) for issues.
  name: Code Climate Issues API
  slug: codeclimate-issues-api
- baseURL: https://api.codeclimate.com/v1
  baseurl_source: declared
  description: The Organizations API from Code Climate — 2 operation(s) for organizations.
  name: Code Climate Organizations API
  slug: codeclimate-organizations-api
- baseURL: https://api.codeclimate.com/v1
  baseurl_source: declared
  description: The Repositories API from Code Climate — 4 operation(s) for repositories.
  name: Code Climate Repositories API
  slug: codeclimate-repositories-api
- baseURL: https://api.codeclimate.com/v1
  baseurl_source: declared
  description: The Services API from Code Climate — 1 operation(s) for services.
  name: Code Climate Services API
  slug: codeclimate-services-api
- baseURL: https://api.codeclimate.com/v1
  baseurl_source: declared
  description: The Snapshots API from Code Climate — 1 operation(s) for snapshots.
  name: Code Climate Snapshots API
  slug: codeclimate-snapshots-api
- baseURL: https://api.codeclimate.com/v1
  baseurl_source: declared
  description: The Test Coverage API from Code Climate — 5 operation(s) for test coverage.
  name: Code Climate Test Coverage API
  slug: codeclimate-test-coverage-api
artifact_total: 21
collections:
- collection_type: open
  name: Code Climate Quality Issues API
  slug: open-codeclimate-issues-api
- collection_type: open
  name: Code Climate Quality Issues Organizations API
  slug: open-codeclimate-organizations-api
- collection_type: open
  name: Code Climate Quality Issues Repositories API
  slug: open-codeclimate-repositories-api
- collection_type: open
  name: Code Climate Quality Issues Services API
  slug: open-codeclimate-services-api
- collection_type: open
  name: Code Climate Quality Issues Snapshots API
  slug: open-codeclimate-snapshots-api
- collection_type: open
  name: Code Climate Quality Issues Test Coverage API
  slug: open-codeclimate-test-coverage-api
- collection_type: open
  name: Code Climate Quality API
  slug: open-codeclimate
common:
- group: other
  href: https://artifacts.apis.io/codeclimate/capabilities/codeclimate-capability-edges.yml
  title: Code Climate Business Capability Map
  type: CapabilityMap
  url: capabilities/codeclimate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codeclimate/agentic-access/codeclimate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codeclimate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/codeclimate/security/codeclimate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codeclimate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codeclimate/security/codeclimate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeclimate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/codeclimate/authentication/codeclimate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeclimate-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codeclimate
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/code-climate
- group: company
  title: ''
  type: Website
  url: https://codeclimate.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.codeclimate.com/
- group: commercial
  href: https://artifacts.apis.io/codeclimate/plans/codeclimate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeclimate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/codeclimate/rate-limits/codeclimate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codeclimate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codeclimate/finops/codeclimate-finops.yml
  title: ''
  type: FinOps
  url: finops/codeclimate-finops.yml
- group: company
  title: ''
  type: Blog
  url: http://codeclimate.com/blog
created: '2026-06-21'
description: Code Climate provides automated code review and engineering intelligence for software teams. The Quality REST API (v1) exposes organizations, repositories, maintainability and test-coverage analysis, snapshots, and issues, while Velocity surfaces engineering analytics across the software delivery lifecycle.
finops:
- has_sources: true
  method: generated
  name: Code Climate Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: codeclimate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codeclimate.png
layout: provider
modified: '2026-06-21'
name: Code Climate
nav: Providers
network: true
overview: 'Code Climate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Issues API, Organizations API, Repositories API, and 3 more. Tagged areas include Code Quality, Static Analysis, Test Coverage, Engineering Analytics, and DevOps.


  The Code Climate catalog on APIs.io includes 1 Spectral governance ruleset.


  Code Climate''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Code Climate Plans Pricing
  plan_count: 4
  slug: codeclimate-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Code Climate Rate Limits
  slug: codeclimate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Code Climate API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: codeclimate-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.35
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
    contract_quality: 53.2
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/codeclimate/codeclimate-2026-07-25T205913.png
security:
- kind: authentication
  name: Code Climate Authentication
  slug: codeclimate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Code Climate Domain Security
  slug: codeclimate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Code Climate Vulnerability Disclosure
  slug: codeclimate-vulnerability-disclosure
  summary_line: no policy recorded
slug: codeclimate
tags:
- Code Quality
- Static Analysis
- Test Coverage
- Engineering Analytics
- DevOps
- Developer Tools
website: https://codeclimate.com
---
