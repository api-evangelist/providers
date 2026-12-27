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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Qase Agentic Access
  operation_count: 37
  slug: qase-agentic-access
  summary_line: 37 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.qase.io/v1
  baseurl_source: declared
  description: Test cases stored in a project repository.
  name: Qase Cases API
  slug: qase-cases-api
- baseURL: https://api.qase.io/v1
  baseurl_source: declared
  description: Defects raised against failed test results.
  name: Qase Defects API
  slug: qase-defects-api
- baseURL: https://api.qase.io/v1
  baseurl_source: declared
  description: Test plans - reusable selections of test cases.
  name: Qase Plans API
  slug: qase-plans-api
- baseURL: https://api.qase.io/v1
  baseurl_source: declared
  description: Test projects that contain cases, suites, runs, and results.
  name: Qase Projects API
  slug: qase-projects-api
- baseURL: https://api.qase.io/v1
  baseurl_source: declared
  description: Test run results, including bulk publishing from CI/automation.
  name: Qase Results API
  slug: qase-results-api
- baseURL: https://api.qase.io/v1
  baseurl_source: declared
  description: Test runs - executions of selected test cases in a project.
  name: Qase Runs API
  slug: qase-runs-api
- baseURL: https://api.qase.io/v1
  baseurl_source: declared
  description: Test suites that group and organize test cases.
  name: Qase Suites API
  slug: qase-suites-api
artifact_total: 22
collections:
- collection_type: open
  name: Qase TestOps API v1 cases API
  slug: open-qase-cases-api
- collection_type: open
  name: Qase TestOps API v1 cases defects API
  slug: open-qase-defects-api
- collection_type: open
  name: Qase TestOps API v1 cases plans API
  slug: open-qase-plans-api
- collection_type: open
  name: Qase TestOps API v1 cases projects API
  slug: open-qase-projects-api
- collection_type: open
  name: Qase TestOps API v1 cases results API
  slug: open-qase-results-api
- collection_type: open
  name: Qase TestOps API v1 cases runs API
  slug: open-qase-runs-api
- collection_type: open
  name: Qase TestOps API v1 cases suites API
  slug: open-qase-suites-api
- collection_type: open
  name: Qase TestOps API v1
  slug: open-qase
common:
- group: auth
  href: https://artifacts.apis.io/qase/security/qase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qase-domain-security.yml
- group: other
  href: https://artifacts.apis.io/qase/capabilities/qase-capability-edges.yml
  title: Qase Business Capability Map
  type: CapabilityMap
  url: capabilities/qase-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/qase-tms/specs/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/qase-tms/.github/blob/master/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/qase-tms/specs/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/qase/agentic-access/qase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qase/authentication/qase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qase-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qase-tms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qaseio
- group: company
  title: ''
  type: Website
  url: https://qase.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.qase.io
- group: commercial
  href: https://artifacts.apis.io/qase/plans/qase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qase/rate-limits/qase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qase/finops/qase-finops.yml
  title: ''
  type: FinOps
  url: finops/qase-finops.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/qase-tms/specs
- group: company
  title: ''
  type: Blog
  url: https://qase.io/blog/
- group: commercial
  href: https://artifacts.apis.io/qase/terms/qase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qase-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/qase/data-license/qase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qase-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qase-tms/qase-quality-supervisor
created: '2026-07-11'
description: Qase is a cloud test management platform (TestOps) for QA and engineering teams to author test cases, organize them into suites and plans, launch and complete test runs, publish automated results from CI pipelines, and track defects. The Qase TestOps API v1 is a token-authenticated REST API at https://api.qase.io/v1 covering Projects, Test Cases, Suites, Test Runs, Test Results, Defects, and Plans, with a machine-readable OpenAPI specification published on GitHub (qase-tms/specs) and pre-generated clients for PHP, Python, JavaScript/TypeScript, Java, and Go. Automation reporters use the bulk results endpoint to publish test run results directly from CI.
finops:
- has_sources: true
  method: generated
  name: Qase Finops
  primary_unit: ''
  service_category: Software - Test Management
  slug: qase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qase.png
layout: provider
modified: '2026-07-11'
name: Qase
nav: Providers
network: true
overview: 'Qase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cases API, Defects API, Plans API, and 4 more. Tagged areas include Test Runs, Test Management, Test Cases, QA, and Testing.


  The Qase catalog on APIs.io includes 1 Spectral governance ruleset.


  Qase''s developer surface includes authentication, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Qase Plans Pricing
  plan_count: 4
  slug: qase-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Qase Rate Limits
  slug: qase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Qase API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 6
  slug: qase-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: base
      contribution: -2.04
      facet: open_source
      score: 15.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 15.0
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qase/qase-2026-09-02T152417.png
security:
- kind: authentication
  name: Qase Authentication
  slug: qase-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qase Domain Security
  slug: qase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qase
tags:
- Test Runs
- Test Management
- Test Cases
- QA
- Testing
- Test Ops
- Test Results
- Defects
- Quality Assurance
- Test Automation
website: https://qase.io
---
