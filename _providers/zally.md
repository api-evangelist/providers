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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Zally Agentic Access
  operation_count: 4
  slug: zally-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://zally.on.inter.net
  baseurl_source: declared
  description: The Api Violations API from Zally — 2 operation(s) for api violations.
  name: Zally Api Violations API
  slug: zally-api-violations-api
- baseURL: https://zally.on.inter.net
  baseurl_source: declared
  description: The Review Statistics API from Zally — 1 operation(s) for review statistics.
  name: Zally Review Statistics API
  slug: zally-review-statistics-api
- baseURL: https://zally.on.inter.net
  baseurl_source: declared
  description: The Supported Rules API from Zally — 1 operation(s) for supported rules.
  name: Zally Supported Rules API
  slug: zally-supported-rules-api
artifact_total: 54
collections:
- collection_type: postman
  name: Zally - Zalando's API Linter Api Violations API
  slug: postman-zally-api-violations-api
- collection_type: postman
  name: Zally - Zalando's API Linter Api Violations Review Statistics API
  slug: postman-zally-review-statistics-api
- collection_type: postman
  name: Zally - Zalando's API Linter Api Violations Supported Rules API
  slug: postman-zally-supported-rules-api
- collection_type: open
  name: Zally - Zalando's API Linter Api Violations API
  slug: open-zally-api-violations-api
- collection_type: open
  name: Zally - Zalando's API Linter
  slug: open-zally-api
- collection_type: open
  name: Zally - Zalando's API Linter Api Violations Supported Rules API
  slug: open-zally-supported-rules-api
common:
- group: commercial
  href: https://artifacts.apis.io/zally/plans/zally-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zally-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zally/rate-limits/zally-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zally-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zally/finops/zally-finops.yml
  title: ''
  type: FinOps
  url: finops/zally-finops.yml
- group: other
  href: https://artifacts.apis.io/zally/capabilities/zally-capability-edges.yml
  title: Zally Business Capability Map
  type: CapabilityMap
  url: capabilities/zally-capability-edges.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/zalando/zally/blob/main/SECURITY
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/zalando/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/zalando/zally/blob/main/CONTRIBUTING
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zally/overview
- group: agent
  href: https://artifacts.apis.io/zally/agentic-access/zally-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zally-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zally/security/zally-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zally-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zally/authentication/zally-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zally-authentication.yml
- group: company
  title: Zally Project Website
  type: Website
  url: https://opensource.zalando.com/zally/
- group: docs
  title: Zally README
  type: Documentation
  url: https://github.com/zalando/zally#readme
- group: build
  title: Zalando Zally Repository
  type: GitHubRepository
  url: https://github.com/zalando/zally
- group: build
  title: Zalando GitHub Organization
  type: GitHubOrganization
  url: https://github.com/zalando
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/zalando/zally/blob/main/LICENSE
- group: operate
  title: GitHub Issues
  type: Issues
  url: https://github.com/zalando/zally/issues
- group: operate
  title: Releases
  type: ChangeLog
  url: https://github.com/zalando/zally/releases
- group: build
  title: Zally CLI
  type: CLI
  url: https://github.com/zalando/zally/tree/main/cli
- group: build
  title: Zally Web UI
  type: SDKs
  url: https://github.com/zalando/zally/tree/main/web-ui
- group: docs
  title: Zalando RESTful API Guidelines
  type: Specification
  url: https://opensource.zalando.com/restful-api-guidelines/
- group: design
  title: Zally Spectral Ruleset
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/zally/refs/heads/main/rules/zally-rules.yml
- group: design
  title: Zally Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/zally/refs/heads/main/vocabulary/zally-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/zally/terms/zally-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zally-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/zally/data-license/zally-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zally-data-license.yml
created: '2026-03-25'
description: Zally is an open source API linter from Zalando that validates OpenAPI 2 and 3 specifications against configurable rule sets for API design consistency. It exposes a REST API, command-line interface, and web UI for checking API designs against Zalando's RESTful API Guidelines or custom rule sets.
examples:
- key_count: 4
  name: Zally Api Linting Request Example
  slug: zally-api-linting-request-example
- key_count: 4
  name: Zally Api Linting Response Example
  slug: zally-api-linting-response-example
- key_count: 8
  name: Zally Api Review Statistics Response Example
  slug: zally-api-review-statistics-response-example
- key_count: 5
  name: Zally Api Rule Example
  slug: zally-api-rule-example
- key_count: 1
  name: Zally Api Supported Rules Response Example
  slug: zally-api-supported-rules-response-example
- key_count: 8
  name: Zally Api Violation Example
  slug: zally-api-violation-example
- key_count: 5
  name: Zally Api Violations Count Example
  slug: zally-api-violations-count-example
features:
- description: Validate OpenAPI 2/3 specifications against rule sets to enforce design consistency.
  name: API Linting
- description: Customize default Zalando RESTful API Guidelines rules or define custom rule sets.
  name: Configurable Rules
- description: REST API for programmatic access, CLI for local checking, and Web UI for visual review.
  name: Multiple Interfaces
- description: Use x-zally-ignore extension in specs to selectively bypass rules.
  name: Ignore Extension
- description: Rules categorized as MUST, SHOULD, COULD, MAY, and HINT for graduated enforcement.
  name: Rule Severity Levels
- description: Track linting requests and aggregate review statistics over time.
  name: Linting Statistics
finops:
- has_sources: false
  method: generated
  name: Zally Finops
  primary_unit: request
  service_category: API
  slug: zally-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zally.png
integrations:
- description: Run Zally linting in GitHub Actions workflows on PRs.
  name: GitHub Actions
- description: Translate Zally rule sets to Spectral rulesets for OpenAPI 3 alignment.
  name: Spectral
- description: Default rule set ships with rules from Zalando's public API guidelines.
  name: Zalando RESTful API Guidelines
json_schemas:
- name: LintingRequest
  property_count: 4
  slug: zally-api-linting-request
- name: LintingResponse
  property_count: 4
  slug: zally-api-linting-response
- name: ReviewStatisticsResponse
  property_count: 8
  slug: zally-api-review-statistics-response
- name: Rule
  property_count: 5
  slug: zally-api-rule
- name: RuleType
  property_count: 0
  slug: zally-api-rule-type
- name: SupportedRulesResponse
  property_count: 1
  slug: zally-api-supported-rules-response
- name: Violation
  property_count: 8
  slug: zally-api-violation
- name: ViolationsCount
  property_count: 5
  slug: zally-api-violations-count
json_structures:
- name: Zally Api Linting Request Structure
  property_count: 4
  slug: zally-api-linting-request-structure
- name: Zally Api Linting Response Structure
  property_count: 4
  slug: zally-api-linting-response-structure
- name: Zally Api Review Statistics Response Structure
  property_count: 8
  slug: zally-api-review-statistics-response-structure
- name: Zally Api Rule Structure
  property_count: 5
  slug: zally-api-rule-structure
- name: Zally Api Rule Type Structure
  property_count: 0
  slug: zally-api-rule-type-structure
- name: Zally Api Supported Rules Response Structure
  property_count: 1
  slug: zally-api-supported-rules-response-structure
- name: Zally Api Violation Structure
  property_count: 8
  slug: zally-api-violation-structure
- name: Zally Api Violations Count Structure
  property_count: 5
  slug: zally-api-violations-count-structure
jsonld:
- class_count: 10
  name: Zally Context
  property_count: 29
  slug: zally-context
layout: provider
modified: '2026-05-19'
name: Zally
nav: Providers
network: true
overview: 'Zally publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Api Violations API, Review Statistics API, and Supported Rules API. Tagged areas include API Design, API Linting, API Quality, Open Source, and OpenAPI.


  The Zally catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zally''s developer surface includes authentication, documentation, changelog, CLI, and 21 more developer resources.'
plans:
- name: Zally Plans Pricing
  plan_count: 3
  slug: zally-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Zally Rate Limits
  slug: zally-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zally — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zally-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 18
  extends: []
  name: Zally API Rules
  rule_count: 18
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 13
  slug: zally-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.55
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.7
    catalog_earned_first_party: 0.0
    catalog_gap: 52.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 67.1
    developer_ergonomics: 45.3
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 40.6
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
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zally/zally-2026-06-20T201756.png
security:
- kind: authentication
  name: Zally Authentication
  slug: zally-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zally Domain Security
  slug: zally-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zally
tags:
- API Design
- API Linting
- API Quality
- Open Source
- OpenAPI
- Zalando
use_cases:
- description: Review OpenAPI specs in pull requests to enforce design standards before merge.
  name: API Design Review
- description: Enforce organizational API guidelines across teams via shared rule sets.
  name: API Governance
- description: Block API releases that violate critical MUST rules in CI/CD pipelines.
  name: API Quality Gate
- description: Encode an API style guide as executable rules and apply consistently.
  name: Style Guide Enforcement
website: https://opensource.zalando.com/zally/
---
