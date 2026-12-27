---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Optic CLI provides OpenAPI diffing, linting and breaking-change detection from the command line, comparing two versions of an OpenAPI specification with behaviour-aware diffing and applying style-
  name: Optic CLI
  slug: optic-cli
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/optic/plans/optic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/optic/rate-limits/optic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/optic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/optic/finops/optic-finops.yml
  title: ''
  type: FinOps
  url: finops/optic-finops.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/opticdev/optic
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/opticdev/optic/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/opticdev/optic/wiki
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/opticdev/optic
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opticdev
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/opticdev/optic/issues
- group: operate
  title: ''
  type: Support
  url: https://github.com/opticdev/optic/discussions
- group: operate
  title: ''
  type: Releases
  url: https://github.com/opticdev/optic/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/opticdev/optic/blob/main/LICENSE
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/useoptic
- group: operate
  href: https://artifacts.apis.io/optic/changelog/optic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/optic-changelog.yml
- group: design
  href: https://artifacts.apis.io/optic/lifecycle/optic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/optic-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/optic/cli/optic-cli.yml
  title: ''
  type: CLI
  url: cli/optic-cli.yml
- group: build
  href: https://artifacts.apis.io/optic/packages/optic-packages.yml
  title: ''
  type: Packages
  url: packages/optic-packages.yml
- group: build
  href: https://artifacts.apis.io/optic/packages/optic-packages.yml
  title: ''
  type: SDKs
  url: packages/optic-packages.yml
- group: design
  href: https://artifacts.apis.io/optic/conventions/optic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optic-conventions.yml
- group: design
  href: https://artifacts.apis.io/optic/conformance/optic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/optic/well-known/optic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optic-well-known.yml
- group: auth
  href: https://artifacts.apis.io/optic/well-known/optic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/optic-security.txt
- group: auth
  href: https://artifacts.apis.io/optic/security/optic-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/optic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/optic/security/optic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/optic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/optic/security/optic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/optic/llms/optic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/optic/terms/optic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/optic-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/optic/data-license/optic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/optic-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Optic never shipped a callable API and the company no longer exists as an independent surface — Optic Labs was absorbed by Atlassian in April 2024, the Optic Cloud REST backend named in its own open-source client (api.useoptic.com) and the docs host (www.useoptic.com) both return NXDOMAIN, useoptic.com 301s to the GitHub repository, and that repository was archived read-only in January 2026 with no sunset notice.
  evidence:
  - status: 301
    url: https://useoptic.com/
  - status: 0
    url: https://www.useoptic.com/docs
  - status: 0
    url: https://api.useoptic.com/openapi.json
  - status: 200
    url: https://github.com/opticdev/optic
  - status: 200
    url: https://github.com/opticdev/optic/wiki
  reason: defunct
  state: none
created: '2026-03-25'
description: Optic is an MIT-licensed command-line tool for OpenAPI linting, diffing and testing. It compares two versions of an OpenAPI document with behaviour-aware diffing to catch breaking changes before they ship, enforces style-guide rulesets (breaking-changes, documentation, examples, naming-changes, Spectral and lintgpt), and generates or verifies OpenAPI from captured test traffic via HAR files, Postman collections or a local proxy. Optic Labs was acquired by Atlassian in April 2024; the hosted Optic Cloud service was disconnected from the CLI at v1.0.0 in August 2024, the documentation site was retired in favour of the GitHub Wiki, and the source repository was archived read-only in January 2026 after a final v1.0.9 release. Optic publishes no callable API of its own — it is a tool that consumes and governs other people's contracts.
finops:
- has_sources: false
  method: generated
  name: Optic Finops
  primary_unit: request
  service_category: API
  slug: optic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/optic.png
layout: provider
modified: '2026-08-29'
name: Optic
nav: Providers
network: true
overview: 'Optic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Governance, Breaking Changes, Contract Testing, Diff, and Linting.


  Optic''s developer surface includes documentation, getting-started guide, support, changelog, CLI, and 23 more developer resources.'
plans:
- name: Optic Plans Pricing
  plan_count: 0
  slug: optic-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Optic Rate Limits
  slug: optic-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    - against: base
      contribution: 0.36
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 21.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.71
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 25.0
  previous_composite: 22.7
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/optic/optic-2026-08-07T190759.png
security:
- kind: domain-security
  name: Optic Domain Security
  slug: optic-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Optic Vulnerability Disclosure
  slug: optic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: optic
tags:
- API Governance
- Breaking Changes
- Contract Testing
- Diff
- Linting
- OpenAPI
- Testing
- CLI
- Open Source
- Archived
---
