---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Stashbase public REST API allows programmatic interaction with projects, environments, secrets, and more.
  name: Stashbase REST API
  slug: stashbase-rest-api
- baseURL: https://api.stashbase.dev
  baseurl_source: declared
  description: Stashbase API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider's own document.
  name: Stashbase API
  slug: stashbase-dev-api
artifact_total: 7
asyncapis:
- description: ''
  name: Stashbase Dev Webhooks
  slug: stashbase-dev-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/stashbase-dev/plans/stashbase-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stashbase-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stashbase-dev/rules/stashbase-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/stashbase-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/stashbase-dev/vocabulary/stashbase-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stashbase-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stashbase-dev/asyncapi/stashbase-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stashbase-dev-webhooks.yml
- group: build
  href: https://artifacts.apis.io/stashbase-dev/cli/stashbase-dev-cli.yml
  title: ''
  type: CLI
  url: cli/stashbase-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/stashbase-dev/authentication/stashbase-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stashbase-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/stashbase-dev/conformance/stashbase-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stashbase-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/stashbase-dev/hosts/stashbase-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stashbase-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/stashbase-dev/vendors/stashbase-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stashbase-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/stashbase-dev/packages/stashbase-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/stashbase-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/stashbase-dev/packages/stashbase-dev-packages.yml
  title: ''
  type: Packages
  url: packages/stashbase-dev-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://stashbase.dev/security
- group: start
  title: ''
  type: Login
  url: https://app.stashbase.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stashbase
- group: auth
  href: https://artifacts.apis.io/stashbase-dev/security/stashbase-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stashbase-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stashbase.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stashbase.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stashbase.dev/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stashbase.dev/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://stashbase.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stashbase.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stashbase.dev/privacy
- group: company
  title: ''
  type: Blog
  url: https://stashbase.dev/blog
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI/AsyncAPI/GraphQL spec is published; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://api.stashbase.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Stashbase provides a platform for running coding agents in a sandboxed environment without exposing credentials. It offers virtual machines, Docker containers, and server deployments where agents can interact with APIs, manage secrets, and automate workflows securely. The service includes a CLI, integrations with popular AI models, and tools for scanning code for vulnerabilities, all aimed at simplifying secure automation for developers and teams.
image: https://stashbase.dev/og-image-v7.png
layout: provider
modified: '2026-11-25'
name: Stashbase
nav: Providers
network: true
overview: 'Stashbase is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform, Security, Automation, and Artificial Intelligence.


  The Stashbase catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Stashbase''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Stashbase Plans Pricing
  plan_count: 3
  slug: stashbase-dev-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Stashbase API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: stashbase-dev-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 41.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.22
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stashbase Authentication
  slug: stashbase-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stashbase Domain Security
  slug: stashbase-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stashbase-dev
tags:
- Company
- Platform
- Security
- Automation
- Artificial Intelligence
- Sandbox
website: https://stashbase.dev/
---
