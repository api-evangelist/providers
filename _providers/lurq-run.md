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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: lurq provides an MCP server and HTTP API for package verification and security signals.
  name: lurq API
  slug: lurq-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lurq-run/plans/lurq-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lurq-run-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lurq-run/authentication/lurq-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lurq-run-authentication.yml
- group: agent
  href: https://artifacts.apis.io/lurq-run/llms/lurq-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lurq-run-llms.txt
- group: auth
  href: https://artifacts.apis.io/lurq-run/well-known/lurq-run-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lurq-run-security.txt
- group: auth
  href: https://artifacts.apis.io/lurq-run/well-known/lurq-run-lurq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lurq-run-lurq-security.txt
- group: agent
  href: https://artifacts.apis.io/lurq-run/well-known/lurq-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lurq-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/lurq-run/hosts/lurq-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lurq-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/lurq-run/vendors/lurq-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lurq-run-vendors.yml
- group: build
  href: https://artifacts.apis.io/lurq-run/packages/lurq-run-packages.yml
  title: ''
  type: SDKs
  url: packages/lurq-run-packages.yml
- group: build
  href: https://artifacts.apis.io/lurq-run/packages/lurq-run-packages.yml
  title: ''
  type: Packages
  url: packages/lurq-run-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lurq.run/terms
- group: auth
  title: ''
  type: Security
  url: https://www.lurq.run/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lurq.run/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lurq.run/docs/plans-and-troubleshooting
- group: start
  title: ''
  type: Login
  url: https://www.lurq.run/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.lurq.run/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lurq.run/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/lurq-run/security/lurq-run-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lurq-run-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lurq-run/security/lurq-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lurq-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lurq.run/
created: '2026-11-17'
description: lurq is a developer‑focused service that verifies npm packages before an AI coding agent installs them. It analyses package health, version compatibility, security advisories, and usage metrics, exposing results via an MCP server, CLI, HTTP API, and installable skill. By surfacing real‑time signals from npm, GitHub, and deps.dev, lurq helps prevent models from installing outdated, vulnerable, or non‑existent dependencies, improving code reliability and security for AI‑assisted development.
image: https://www.lurq.run/opengraph-image.jpg?opengraph-image.1-lm-ov19p0mu.jpg
layout: provider
modified: '2026-11-17'
name: lurq
nav: Providers
network: true
overview: 'lurq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, npm, Package Security, Verification, and Developer Tools.


  lurq''s developer surface includes authentication, pricing, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: lurq Plans Pricing
  plan_count: 4
  slug: lurq-run-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    base: 23.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.1
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: lurq Authentication
  slug: lurq-run-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: lurq Domain Security
  slug: lurq-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: lurq Vulnerability Disclosure
  slug: lurq-run-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lurq-run
tags:
- Artificial Intelligence
- npm
- Package Security
- Verification
- Developer Tools
website: https://www.lurq.run/
---
