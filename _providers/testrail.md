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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: TestRail Agentic Access
  operation_count: 56
  slug: testrail-agentic-access
  summary_line: 56 operations · 32 acting
api_count: 1
apis:
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Reusable test cases in the repository.
  name: TestRail Cases API
  slug: testrail-cases-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Configuration groups (e.g. browsers, OSes) plan entries expand across.
  name: TestRail Configurations API
  slug: testrail-configurations-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Releases and deadlines that runs and plans report toward.
  name: TestRail Milestones API
  slug: testrail-milestones-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Groups of runs, optionally across configurations.
  name: TestRail Plans API
  slug: testrail-plans-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Top-level containers owning suites, cases, runs, plans, and milestones.
  name: TestRail Projects API
  slug: testrail-projects-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Recorded outcomes for tests and cases.
  name: TestRail Results API
  slug: testrail-results-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Executions of a set of test cases (test runs).
  name: TestRail Runs API
  slug: testrail-runs-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Folder-like grouping of test cases inside a suite.
  name: TestRail Sections API
  slug: testrail-sections-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Collections of test cases within a project.
  name: TestRail Suites API
  slug: testrail-suites-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: Instances of a case within a specific run.
  name: TestRail Tests API
  slug: testrail-tests-api
- baseURL: https://{instance}.testrail.io/index.php?/api/v2
  baseurl_source: declared
  description: TestRail user lookup.
  name: TestRail Users API
  slug: testrail-users-api
artifact_total: 30
collections:
- collection_type: open
  name: TestRail API (v2) Cases API
  slug: open-testrail-cases-api
- collection_type: open
  name: TestRail API (v2) Cases Configurations API
  slug: open-testrail-configurations-api
- collection_type: open
  name: TestRail API (v2) Cases Milestones API
  slug: open-testrail-milestones-api
- collection_type: open
  name: TestRail API (v2) Cases Plans API
  slug: open-testrail-plans-api
- collection_type: open
  name: TestRail API (v2) Cases Projects API
  slug: open-testrail-projects-api
- collection_type: open
  name: TestRail API (v2) Cases Results API
  slug: open-testrail-results-api
- collection_type: open
  name: TestRail API (v2) Cases Runs API
  slug: open-testrail-runs-api
- collection_type: open
  name: TestRail API (v2) Cases Sections API
  slug: open-testrail-sections-api
- collection_type: open
  name: TestRail API (v2) Cases Suites API
  slug: open-testrail-suites-api
- collection_type: open
  name: TestRail API (v2) Cases Tests API
  slug: open-testrail-tests-api
- collection_type: open
  name: TestRail API (v2) Cases Users API
  slug: open-testrail-users-api
- collection_type: open
  name: TestRail API (v2)
  slug: open-testrail
common:
- group: auth
  href: https://artifacts.apis.io/testrail/security/testrail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testrail-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.testrail.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.testrail.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/testrail/capabilities/testrail-capability-edges.yml
  title: TestRail Business Capability Map
  type: CapabilityMap
  url: capabilities/testrail-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/testrail/agentic-access/testrail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/testrail-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/testrail/authentication/testrail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/testrail-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/testrail
- group: company
  title: ''
  type: Website
  url: https://www.testrail.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.testrail.com/hc/en-us/articles/7077083596436-Introduction-to-the-TestRail-API
- group: commercial
  href: https://artifacts.apis.io/testrail/plans/testrail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testrail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/testrail/rate-limits/testrail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/testrail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/testrail/finops/testrail-finops.yml
  title: ''
  type: FinOps
  url: finops/testrail-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.testrail.com/pricing/
created: '2026-07-11'
description: TestRail is a web-based test case management and QA platform (originally by Gurock, now part of IDERA) for organizing test cases, running test runs and test plans, and recording test results across manual and automated testing. Its HTTP API (v2) exposes projects, suites, sections, cases, runs, plans, tests, results, milestones, configurations, and users so teams can push automated results, create and close test runs, and sync test cases programmatically. The API is available on TestRail Cloud (per-instance host, e.g. https://{instance}.testrail.io) and on self-hosted TestRail Server/Enterprise, and uses the distinctive index.php?/api/v2/ URL style with HTTP Basic authentication (email plus password or API key).
finops:
- has_sources: true
  method: generated
  name: TestRail Finops
  primary_unit: ''
  service_category: Software and Development Tools
  slug: testrail-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/testrail.png
layout: provider
modified: '2026-10-06'
name: TestRail
nav: Providers
network: true
overview: 'TestRail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Cases API, Configurations API, Milestones API, and 8 more. Tagged areas include Test Runs, Test Management, QA, Test Cases, and Test Results.


  The TestRail catalog on APIs.io includes 1 Spectral governance ruleset.


  TestRail''s developer surface includes engineering blog, authentication, documentation, pricing, and 9 more developer resources.'
plans:
- name: TestRail Plans Pricing
  plan_count: 4
  slug: testrail-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: TestRail Rate Limits
  slug: testrail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: TestRail API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: testrail-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 52.2
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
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
screenshot: https://apis.io/screenshots/testrail/testrail-2026-09-02T163239.png
security:
- kind: authentication
  name: TestRail Authentication
  slug: testrail-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TestRail Domain Security
  slug: testrail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: testrail
tags:
- Test Runs
- Test Management
- QA
- Test Cases
- Test Results
- Test Plans
- Testing
- Test Automation
website: https://www.testrail.com
---
