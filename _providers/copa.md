---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The copa command line interface used to patch container images. The core subcommand `copa patch` accepts an image reference and an optional vulnerability report and produces a new tagged image with OS
  name: Copa CLI
  slug: cli
- description: 'Copa exposes a plugin interface that allows third-party vulnerability scanners to feed reports into the patcher. Out of the box, Copa supports Trivy JSON reports and provides documentation for adding '
  name: Copa Scanner Plugin Interface
  slug: scanner-plugins
- description: 'Copa can emit a Vulnerability Exchange (VEX) document describing which CVEs were patched. VEX documents help security teams and downstream consumers verify that an image has been remediated and track '
  name: Copa VEX Output
  slug: vex
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/copa/plans/copa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/copa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/copa/rate-limits/copa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/copa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/copa/finops/copa-finops.yml
  title: ''
  type: FinOps
  url: finops/copa-finops.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/project-copacetic/copacetic/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/project-copacetic/copacetic/blob/main/CODE_OF_CONDUCT.md
- group: company
  title: ''
  type: Website
  url: https://project-copacetic.github.io/copacetic/website/
- group: docs
  title: ''
  type: Documentation
  url: https://project-copacetic.github.io/copacetic/website/quick-start/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/project-copacetic/copacetic
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/project-copacetic
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/project-copacetic/copacetic/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/project-copacetic/copacetic/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/project-copacetic/copacetic/blob/main/LICENSE
- group: operate
  title: ''
  type: Community
  url: https://github.com/project-copacetic/copacetic/blob/main/CONTRIBUTING.md
- group: commercial
  href: https://artifacts.apis.io/copa/terms/copa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/copa-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/copa/data-license/copa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/copa-data-license.yml
created: '2025-01-01'
description: Project Copacetic (Copa) is an open source command line tool that patches container images directly using BuildKit, without requiring a full image rebuild. Copa parses vulnerability scan reports from Trivy and other scanners, applies the corresponding OS package updates via the appropriate package manager (apt, apk, dnf, tdnf, yum, zypper), and produces a new container image with a patched layer. Copa supports multi-platform images, distroless images, and custom scanner plugins through the Vulnerability Exchange (VEX) and pluggable scanner interface.
finops:
- has_sources: false
  method: generated
  name: Copa (Project Copacetic) Finops
  primary_unit: request
  service_category: API
  slug: copa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/copa.png
layout: provider
modified: '2026-04-28'
name: Copa (Project Copacetic)
nav: Providers
network: true
overview: 'Copa (Project Copacetic) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Build Kit, CLI, CNCF Sandbox, Container Patching, and Containers.


  Copa (Project Copacetic)''s developer surface includes documentation, changelog, and 13 more developer resources.'
plans:
- name: Copa (Project Copacetic) Plans Pricing
  plan_count: 3
  slug: copa-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Copa (Project Copacetic) Rate Limits
  slug: copa-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/copa/copa-2026-06-20T175009.png
slug: copa
tags:
- Build Kit
- CLI
- CNCF Sandbox
- Container Patching
- Containers
- Open Source
- Security
- Trivy
- Vulnerability Management
website: https://project-copacetic.github.io/copacetic/website/
---
