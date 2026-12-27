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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 6
  name: MockServer Agentic Access
  operation_count: 10
  slug: mockserver-agentic-access
  summary_line: 10 operations · 10 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: http://localhost:1080/
  baseurl_source: declared
  description: Manage state or process (both MockServer & MockServer Proxy)
  name: MockServer Control API
  slug: mockserver-control-api
- baseURL: http://localhost:1080/
  baseurl_source: declared
  description: Create or update expectations - updates if the id matches an existing expectations (only supported by MockServer)
  name: MockServer Expectation API
  slug: mockserver-expectation-api
- baseURL: http://localhost:1080/
  baseurl_source: declared
  description: Verify requests (both MockServer & MockServer Proxy)
  name: MockServer Verify API
  slug: mockserver-verify-api
artifact_total: 14
collections:
- collection_type: open
  name: MockServer control API
  slug: open-mockserver-control-api
- collection_type: open
  name: MockServer control expectation API
  slug: open-mockserver-expectation-api
- collection_type: open
  name: MockServer API
  slug: open-mockserver-openapi-original
- collection_type: open
  name: MockServer control verify API
  slug: open-mockserver-verify-api
common:
- group: commercial
  href: https://artifacts.apis.io/mockserver/plans/mockserver-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mockserver-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mockserver/rate-limits/mockserver-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mockserver-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mockserver/finops/mockserver-finops.yml
  title: ''
  type: FinOps
  url: finops/mockserver-finops.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mock-server/mockserver/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/mock-server/mockserver-monorepo/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/mock-server/mockserver-monorepo/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/mock-server/mockserver-monorepo/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/mockserver/agentic-access/mockserver-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mockserver-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mockserver/security/mockserver-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mockserver-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mockserver/security/mockserver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mockserver-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mockserver
- group: company
  title: ''
  type: Website
  url: https://www.mock-server.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mock-server.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mock-server
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mock-server.com/mock_server/getting_started.html
- group: operate
  title: ''
  type: Issues
  url: https://github.com/mock-server/mockserver/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/mock-server/mockserver/blob/master/LICENSE.md
- group: agent
  title: ''
  type: LlmsText
  url: https://mock-server.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/mockserver/terms/mockserver-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mockserver-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/mockserver/data-license/mockserver-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mockserver-data-license.yml
created: '2025-01-08'
description: MockServer enables easy mocking of any system you integrate with via HTTP or HTTPS (e.g. services, web sites, etc) with clients in Java, JavaScript, and Ruby and a simple REST API. MockServer can be used to mock APIs that are not yet fully developed, isolate the system under test for reliable testing, simulate slow or faulty endpoints, and record/replay requests.
finops:
- has_sources: false
  method: generated
  name: MockServer Finops
  primary_unit: request
  service_category: API
  slug: mockserver-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mockserver.png
layout: provider
modified: '2026-05-19'
name: MockServer
nav: Providers
network: true
overview: 'MockServer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Control API, Expectation API, and Verify API. Tagged areas include Mocking, Mock Servers, Testing, Service Virtualization, and HTTP.


  The MockServer catalog on APIs.io includes 1 Spectral governance ruleset.


  MockServer''s developer surface includes documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: MockServer Plans Pricing
  plan_count: 3
  slug: mockserver-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: MockServer Rate Limits
  slug: mockserver-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: MockServer API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: mockserver-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    - against: base
      contribution: 7.06
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 40.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mockserver/mockserver-2026-06-20T185638.png
security:
- kind: domain-security
  name: MockServer Domain Security
  slug: mockserver-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MockServer Vulnerability Disclosure
  slug: mockserver-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mockserver
tags:
- Mocking
- Mock Servers
- Testing
- Service Virtualization
- HTTP
- REST API
- Platform
website: https://www.mock-server.com/
---
