---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Runzumi API as documented publicly: 90 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Runzumi API
  slug: runzumi-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/runzumi-com/rules/runzumi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/runzumi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/runzumi-com/json-ld/runzumi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runzumi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/runzumi-com/vocabulary/runzumi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runzumi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runzumi-com/data-model/runzumi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runzumi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/runzumi-com/authentication/runzumi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runzumi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/runzumi-com/conformance/runzumi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runzumi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runzumi-com/llms/runzumi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runzumi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/runzumi-com/well-known/runzumi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runzumi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runzumi-com/hosts/runzumi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runzumi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/runzumi-com/vendors/runzumi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runzumi-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.runzumi.com/api/auth/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://docs.github.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/github-cli/github-cli/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runzumi
- group: auth
  href: https://artifacts.apis.io/runzumi-com/security/runzumi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runzumi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runzumi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runzumi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runzumi.com/privacy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://runzumi.com/acceptable-use
- group: operate
  title: ''
  type: Support
  url: https://runzumi.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://runzumi.com/compare
created: '2026-11-24'
description: Runzumi provides fast, cost‑effective CI runners for GitHub Actions, offering up to 40% lower per‑minute compute costs compared to GitHub’s native Linux x64 runners. Users can select runner profiles ranging from 2 vCPUs to 16 vCPUs, with per‑second billing and a 20‑second minimum. The platform includes a GitHub App for seamless integration, detailed usage dashboards, spend caps, and support for enterprise pricing. Runzumi aims to reduce CI expenses while maintaining performance and security for developers and organizations.
image: https://runzumi.com/og.png?v=forty-compute
json_schemas:
- name: PostApplicationsClientidTokenRequest
  property_count: 1
  slug: runzumi-com-post-applications-clientid-token-request
jsonld:
- class_count: 1
  name: Runzumi Com Context
  property_count: 1
  slug: runzumi-com-context
layout: provider
modified: '2026-11-24'
name: Runzumi
nav: Providers
network: true
overview: 'Runzumi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CI, GitHub Actions, Cloud Computing, DevOps, and Cost Optimization.


  The Runzumi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Runzumi''s developer surface includes authentication, documentation, getting-started guide, support, pricing, and 16 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Runzumi API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: runzumi-com-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Runzumi Authentication
  slug: runzumi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Runzumi Domain Security
  slug: runzumi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: runzumi-com
tags:
- CI
- GitHub Actions
- Cloud Computing
- DevOps
- Cost Optimization
website: https://runzumi.com/
---
