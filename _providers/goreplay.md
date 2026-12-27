---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - pricing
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
    cli: half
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GoReplay captures live HTTP traffic with libpcap and replays it against a test target, letting teams validate deploys, configuration changes and infrastructure changes against real production traffic '
  name: GoReplay
  slug: goreplay-tool
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/goreplay/finops/goreplay-finops.yml
  title: ''
  type: FinOps
  url: finops/goreplay-finops.yml
- group: company
  title: ''
  type: Website
  url: https://goreplay.org
- group: docs
  title: ''
  type: Documentation
  url: https://goreplay.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://goreplay.org/docs/installation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/probelabs/goreplay
- group: operate
  title: ''
  type: Support
  url: https://github.com/probelabs/goreplay/issues
- group: company
  title: ''
  type: Blog
  url: https://goreplay.org/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://goreplay.org/pro/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/probelabs/goreplay/blob/master/COMM-LICENSE
- group: build
  href: https://artifacts.apis.io/goreplay/cli/goreplay-cli.yml
  title: ''
  type: CLI
  url: cli/goreplay-cli.yml
- group: build
  href: https://artifacts.apis.io/goreplay/packages/goreplay-packages.yml
  title: ''
  type: Packages
  url: packages/goreplay-packages.yml
- group: agent
  href: https://artifacts.apis.io/goreplay/llms/goreplay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goreplay-llms.txt
- group: operate
  href: https://artifacts.apis.io/goreplay/changelog/goreplay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goreplay-changelog.yml
- group: design
  href: https://artifacts.apis.io/goreplay/lifecycle/goreplay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goreplay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goreplay/conventions/goreplay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goreplay-conventions.yml
- group: design
  href: https://artifacts.apis.io/goreplay/conformance/goreplay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goreplay-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/goreplay/plans/goreplay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goreplay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/goreplay/rate-limits/goreplay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goreplay-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/goreplay/security/goreplay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goreplay-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/goreplay/terms/goreplay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goreplay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goreplay/eligibility/goreplay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goreplay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/goreplay/data-license/goreplay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goreplay-data-license.yml
created: '2026-03-26'
description: GoReplay is an open source network traffic capture and replay tool, distributed as a single `gor` binary under LGPL-3.0, that records live HTTP traffic on a server and replays it against another environment for shadow testing, load testing with real production traffic, and debugging. It sits off the critical path rather than acting as a proxy, captures via libpcap without application changes, and can filter, rewrite or hand each message to external middleware before replay. A commercial GoReplay PRO edition ($2,950/year) adds Amazon S3 capture storage, binary protocol support, keep-alive TCP session recognition and dedicated support. GoReplay publishes no HTTP API of its own; its machine-readable contract is the CLI flag surface plus a documented middleware STDIN/STDOUT wire protocol.
finops:
- has_sources: false
  method: generated
  name: GoReplay Finops
  primary_unit: request
  service_category: API
  slug: goreplay-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goreplay.png
layout: provider
modified: '2026-09-13'
name: GoReplay
nav: Providers
network: true
overview: 'GoReplay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Testing, HTTP Traffic, Load Testing, Network Capture, and Open Source.


  GoReplay''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, CLI, changelog, and 15 more developer resources.'
plans:
- name: GoReplay Plans Pricing
  plan_count: 2
  slug: goreplay-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: GoReplay Rate Limits
  slug: goreplay-rate-limits
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 27.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.19
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 26.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goreplay/goreplay-2026-06-20T182250.png
security:
- kind: domain-security
  name: GoReplay Domain Security
  slug: goreplay-domain-security
  summary_line: TLSv1.3 · HSTS
slug: goreplay
tags:
- API Testing
- HTTP Traffic
- Load Testing
- Network Capture
- Open Source
- Traffic Replay
website: https://goreplay.org
---
