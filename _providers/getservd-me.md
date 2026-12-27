---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Servd MCP (Machine Control Protocol) API for managing venues and AI ordering.
  name: Servd MCP
  slug: servd-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getservd-me/mcp/getservd-me-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/getservd-me-hosted-mcp.yml
- group: build
  href: https://artifacts.apis.io/getservd-me/cli/getservd-me-cli.yml
  title: ''
  type: CLI
  url: cli/getservd-me-cli.yml
- group: operate
  href: https://artifacts.apis.io/getservd-me/changelog/getservd-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getservd-me-changelog.yml
- group: design
  href: https://artifacts.apis.io/getservd-me/conformance/getservd-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getservd-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getservd-me/llms/getservd-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getservd-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/getservd-me/well-known/getservd-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getservd-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/getservd-me/hosts/getservd-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getservd-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/getservd-me/vendors/getservd-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getservd-me-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://getservd.me/en/changelog
- group: auth
  href: https://artifacts.apis.io/getservd-me/security/getservd-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getservd-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getservd.me/
- group: docs
  title: ''
  type: Documentation
  url: https://getservd.me/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.getservd.me/
- group: docs
  title: ''
  type: APIReference
  url: https://getservd.me/en/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://getservd.me/en/why-servd
- group: operate
  title: ''
  type: Support
  url: https://getservd.me/en/help
- group: company
  title: ''
  type: Blog
  url: https://getservd.me/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getservd.me/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getservd.me/en/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.getservd.me/signup
- group: commercial
  href: https://artifacts.apis.io/getservd-me/terms/getservd-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getservd-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getservd-me/privacy/getservd-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getservd-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getservd-me/eligibility/getservd-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getservd-me-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getservd-me/ai-preferences/getservd-me-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getservd-me-ai-preferences.yml
coverage:
  checked: '2026-10-30'
  detail: The MCP API reference page provides HTML documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://getservd.me/en/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Servd (getservd.me) is a food commerce platform that enables restaurants and food businesses to create online ordering pages, manage menus, process payments, and integrate with various sales channels. The service offers tools for quick setup, menu bulk uploads, AI ordering, and a unified dashboard for operations, payments, and analytics. It targets small cafés to multi-location groups, providing a single platform to replace multiple subscriptions.
image: https://getservd.me/og-en.png
layout: provider
modified: '2026-10-30'
name: getservd-me
nav: Providers
network: true
overview: 'getservd-me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Commerce, Software-as-a-Service, and Restaurant.


  getservd-me''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 17 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.22
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 26.2
  provenance:
    conformance: first-party
    mcp: first-party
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
screenshot: https://apis.io/screenshots/getservd-me/getservd-me-2026-11-03T132756.png
security:
- kind: domain-security
  name: getservd-me Domain Security
  slug: getservd-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getservd-me
tags:
- Company
- Food Tech
- Commerce
- Software-as-a-Service
- Restaurant
website: https://getservd.me/
---
