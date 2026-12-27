---
access_model:
  confidence: high
  label: Free and open source
  onboarding: unknown
  pricing: free
  public: true
  source:
  - license
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Dredd is a language-agnostic command-line tool for validating an API description document against a backend implementation. It supports API Blueprint, OpenAPI 2.0, and OpenAPI 3.0, and provides hooks '
  name: Dredd
  slug: dredd
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/dredd/finops/dredd-finops.yml
  title: ''
  type: FinOps
  url: finops/dredd-finops.yml
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apiaryio/dredd/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/apiaryio/dredd/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/dredd/security/dredd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dredd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dredd.org
- group: docs
  title: ''
  type: Documentation
  url: https://dredd.org/en/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apiaryio
- group: start
  title: Dredd quickstart
  type: GettingStarted
  url: https://dredd.org/en/latest/quickstart/
- group: operate
  title: Bug tracker (GitHub issues, repository archived and read-only)
  type: Support
  url: https://github.com/apiaryio/dredd/issues
- group: other
  title: apiaryio/dredd
  type: DockerImage
  url: https://hub.docker.com/r/apiaryio/dredd
- group: build
  href: https://artifacts.apis.io/dredd/packages/dredd-packages.yml
  title: Dredd packages and hooks handlers
  type: Packages
  url: packages/dredd-packages.yml
- group: build
  href: https://artifacts.apis.io/dredd/packages/dredd-packages.yml
  title: First-party hooks handler libraries
  type: SDKs
  url: packages/dredd-packages.yml
- group: build
  href: https://artifacts.apis.io/dredd/cli/dredd-cli.yml
  title: Dredd command-line surface
  type: CLI
  url: cli/dredd-cli.yml
- group: operate
  href: https://artifacts.apis.io/dredd/changelog/dredd-changelog.yml
  title: Dredd releases
  type: ChangeLog
  url: changelog/dredd-changelog.yml
- group: design
  href: https://artifacts.apis.io/dredd/lifecycle/dredd-lifecycle.yml
  title: Versioning, maintenance state and archival
  type: Lifecycle
  url: lifecycle/dredd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dredd/conventions/dredd-conventions.yml
  title: Dredd operating conventions
  type: Conventions
  url: conventions/dredd-conventions.yml
- group: design
  href: https://artifacts.apis.io/dredd/conformance/dredd-conformance.yml
  title: Supported description and validation standards
  type: Conformance
  url: conformance/dredd-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dredd/llms/dredd-llms.txt
  title: Dredd llms.txt
  type: LLMsTxt
  url: llms/dredd-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dredd/plans/dredd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dredd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dredd/rate-limits/dredd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dredd-rate-limits.yml
created: '2026-03-25'
description: Dredd is a language-agnostic, MIT-licensed open source command-line tool that validates a running HTTP API against its own API description document. It compiles every request/response pair documented in an API Blueprint, OpenAPI 2.0 or (experimentally) OpenAPI 3.0 file into an HTTP transaction, calls the API under test, and reports where the implementation and the documentation disagree. Hooks written in Node.js, Ruby, Python, PHP, Perl, Go or Rust handle per-transaction test setup and teardown, and pluggable reporters (xunit, dot, markdown, html) wire it into CI. Dredd publishes no API of its own — it is a client you install and run. The project has been archived and unmaintained since November 2024; the last release, 14.1.0, shipped in November 2021.
finops:
- has_sources: false
  method: generated
  name: Dredd Finops
  primary_unit: request
  service_category: API
  slug: dredd-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dredd.png
layout: provider
modified: '2026-09-13'
name: Dredd
nav: Providers
network: true
overview: 'Dredd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Contract Testing, API Testing, OpenAPI, API Blueprint, and Tooling.


  Dredd''s developer surface includes documentation, getting-started guide, support, CLI, changelog, and 15 more developer resources.'
plans:
- name: Dredd Plans Pricing
  plan_count: 0
  slug: dredd-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Dredd Rate Limits
  slug: dredd-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: 3.13
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 18.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.29
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 20.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dredd/dredd-2026-06-20T180221.png
security:
- kind: domain-security
  name: Dredd Domain Security
  slug: dredd-domain-security
  summary_line: TLSv1.3
slug: dredd
tags:
- Contract Testing
- API Testing
- OpenAPI
- API Blueprint
- Tooling
- Developer Tools
- Command Line
- Continuous Integration
- JSON Schema
- Open Source
website: https://dredd.org
---
