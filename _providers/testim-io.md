---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.testim.io
  baseurl_source: declared
  description: List, create, delete and merge branches
  name: Testim Io Branches API
  slug: testim-io-branches-api
- baseURL: https://api.testim.io
  baseurl_source: declared
  description: Get execution results
  name: Testim Io Executions API
  slug: testim-io-executions-api
- baseURL: https://api.testim.io
  baseurl_source: declared
  description: Execute labels
  name: Testim Io Labels API
  slug: testim-io-labels-api
- baseURL: https://api.testim.io
  baseurl_source: declared
  description: The Mobile Applications API from Testim Io — 2 operation(s) for mobile applications.
  name: Testim Io Mobile Applications API
  slug: testim-io-mobile-applications-api
- baseURL: https://api.testim.io
  baseurl_source: declared
  description: Search suites by name, and execute suites
  name: Testim Io Suites API
  slug: testim-io-suites-api
- baseURL: https://api.testim.io
  baseurl_source: declared
  description: Search test plans by name, and execute test plans
  name: Testim Io Test plans API
  slug: testim-io-test-plans-api
- baseURL: https://api.testim.io
  baseurl_source: declared
  description: List tests by branch, search by test name, and execute tests
  name: Testim Io Tests API
  slug: testim-io-tests-api
artifact_total: 23
collections:
- collection_type: open
  name: Testim.io Public Branches API
  slug: open-testim-io-branches-api
- collection_type: open
  name: Testim.io Public Branches Executions API
  slug: open-testim-io-executions-api
- collection_type: open
  name: Testim.io Public Branches Labels API
  slug: open-testim-io-labels-api
- collection_type: open
  name: Testim.io Public Branches Mobile Applications API
  slug: open-testim-io-mobile-applications-api
- collection_type: open
  name: Testim.io Public Branches Suites API
  slug: open-testim-io-suites-api
- collection_type: open
  name: Testim.io Public Branches Test plans API
  slug: open-testim-io-test-plans-api
- collection_type: open
  name: Testim.io Public Branches Tests API
  slug: open-testim-io-tests-api
common:
- group: commercial
  href: https://artifacts.apis.io/testim-io/plans/testim-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testim-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/testim-io/capabilities/testim-io-capability-edges.yml
  title: Testim Business Capability Map
  type: CapabilityMap
  url: capabilities/testim-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/testim-io/overlays/testim-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/testim-io-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/testim-io/security/testim-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testim-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/testim-io/authentication/testim-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/testim-io-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tricentis.com/testim/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tricentis.com/testim/content/administration/api-access.htm
- group: docs
  title: ''
  type: APIReference
  url: https://raw.githubusercontent.com/testimio/public-openapi/main/api.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.testim.io/docs/api-access
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/testimio
- group: company
  title: ''
  type: Blog
  url: https://www.testim.io/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tricentis.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.testim.io/changelog
- group: build
  href: https://artifacts.apis.io/testim-io/packages/testim-io-packages.yml
  title: ''
  type: Packages
  url: packages/testim-io-packages.yml
- group: build
  href: https://artifacts.apis.io/testim-io/packages/testim-io-packages.yml
  title: ''
  type: SDKs
  url: packages/testim-io-packages.yml
- group: build
  href: https://artifacts.apis.io/testim-io/cli/testim-io-cli.yml
  title: ''
  type: CLI
  url: cli/testim-io-cli.yml
- group: agent
  href: https://artifacts.apis.io/testim-io/mcp/testim-io-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/testim-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/testim-io/llms/testim-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/testim-io-llms.txt
- group: design
  href: https://artifacts.apis.io/testim-io/conventions/testim-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/testim-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/testim-io/errors/testim-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/testim-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/testim-io/conformance/testim-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/testim-io-conformance.yml
- group: design
  href: https://artifacts.apis.io/testim-io/lifecycle/testim-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/testim-io-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/testim-io/changelog/testim-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/testim-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/testim-io/data-model/testim-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/testim-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/testim-io/security/testim-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/testim-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/testim-io/security/testim-io-trust-center.yml
  title: ''
  type: Compliance
  url: security/testim-io-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/testim-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Blog
  url: https://www.testim.io/feed/
- group: company
  title: ''
  type: Website
  url: https://www.testim.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.testim.io/docs/testim-overview
created: '2026-07-17'
description: Testim is an AI-powered functional test automation platform for web and mobile applications, using machine learning to author, run, and self-heal UI tests. Acquired by Tricentis in 2022, Testim is offered as part of the Tricentis quality-engineering portfolio. It exposes a public REST API (api.testim.io, with an EU host at api.eu.testim.io) and an official npm CLI (@testim/testim-cli) so teams can manage test branches; look up and execute tests, suites, labels and test plans from CI/CD; read execution and step-level results; and manage mobile application binaries. Testim was backed by Lightspeed Venture Partners prior to acquisition.
finops:
- has_sources: true
  method: derived
  name: Testim Finops
  primary_unit: ''
  service_category: ''
  slug: testim-io-finops
  template: true
image: https://github.com/testimio.png
layout: provider
modified: '2026-07-21'
name: Testim
nav: Providers
network: true
overview: 'Testim publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Io Branches API, Io Executions API, Io Labels API, and 4 more. Tagged areas include API Testing, Test Automation, Quality Assurance, CI/CD, and Mobile Testing.


  The Testim catalog on APIs.io includes 1 Spectral governance ruleset.


  Testim''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, changelog, CLI, and 23 more developer resources.'
plans:
- name: Testim Plans Pricing
  plan_count: 3
  slug: testim-io-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Testim API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: testim-io-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.85
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 48.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/testim-io/testim-io-2026-08-17T082328.png
security:
- kind: authentication
  name: Testim Authentication
  slug: testim-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Testim Domain Security
  slug: testim-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Testim Trust Center
  slug: testim-io-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022
skill_count: 3
skills:
- name: testim-io-manage-branches
  slug: testim-io-manage-branches
  url: https://artifacts.apis.io/testim-io/skills/testim-io-manage-branches.md
- name: testim-io-manage-mobile-apps
  slug: testim-io-manage-mobile-apps
  url: https://artifacts.apis.io/testim-io/skills/testim-io-manage-mobile-apps.md
- name: testim-io-run-and-read-tests
  slug: testim-io-run-and-read-tests
  url: https://artifacts.apis.io/testim-io/skills/testim-io-run-and-read-tests.md
slug: testim-io
tags:
- API Testing
- Test Automation
- Quality Assurance
- CI/CD
- Mobile Testing
- Software Testing
- DevOps
- Company
- Developer Tools
- Testing
- QA
- AI Testing
- End-to-End Testing
website: https://www.testim.io/
---
