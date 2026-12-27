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
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'screenshotink-com API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-10-31); not the provider''s own document.'
  name: screenshotink-com API
  slug: screenshotink-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/screenshotink-com/plans/screenshotink-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenshotink-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screenshotink-com/rules/screenshotink-com-rules.yml
  title: ''
  type: Spectral
  url: rules/screenshotink-com-rules.yml
- group: design
  href: https://artifacts.apis.io/screenshotink-com/vocabulary/screenshotink-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/screenshotink-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/screenshotink-com/conventions/screenshotink-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/screenshotink-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/screenshotink-com/authentication/screenshotink-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/screenshotink-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/screenshotink-com/errors/screenshotink-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/screenshotink-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/screenshotink-com/conformance/screenshotink-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenshotink-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/screenshotink-com/llms/screenshotink-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenshotink-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/screenshotink-com/mcp/screenshotink-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/screenshotink-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/screenshotink-com/well-known/screenshotink-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screenshotink-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/screenshotink-com/hosts/screenshotink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenshotink-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenshotink-com/vendors/screenshotink-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenshotink-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/screenshotink-com/packages/screenshotink-com-packages.yml
  title: ''
  type: SDKs
  url: packages/screenshotink-com-packages.yml
- group: build
  href: https://artifacts.apis.io/screenshotink-com/packages/screenshotink-com-packages.yml
  title: ''
  type: Packages
  url: packages/screenshotink-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://screenshotink.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://screenshotink.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/screenshotink-com/security/screenshotink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenshotink-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenshotink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screenshotink.com/docs
- group: company
  title: ''
  type: Blog
  url: https://screenshotink.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://screenshotink.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenshotink.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenshotink.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bikker/screenshotink-mcp
- group: commercial
  href: https://artifacts.apis.io/screenshotink-com/terms/screenshotink-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/screenshotink-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/screenshotink-com/privacy/screenshotink-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/screenshotink-com-privacy-policy.yml
created: '2026-10-31'
description: ScreenshotInk offers a fast, EU‑hosted Screenshot API that captures full‑page screenshots of any URL, supports bulk capture, visual diff, Lighthouse audits, and includes an MCP server for AI agents. It provides a developer portal with documentation, quick‑start guides, pricing plans, a blog, and open‑source tools, with a free tier of 100 captures per month.
image: https://screenshotink.com/assets/og/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.screenshotink.com requiring OAuth.
  name: screenshotink-com MCP Server
  slug: screenshotink-com-mcp-yml
modified: '2026-10-31'
name: screenshotink-com
nav: Providers
network: true
overview: 'screenshotink-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Screenshots, Automation, Monitoring, and MCP.


  The screenshotink-com catalog on APIs.io includes 1 Spectral governance ruleset.


  screenshotink-com''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: screenshotink-com Plans Pricing
  plan_count: 4
  slug: screenshotink-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: screenshotink-com Rate Limits
  slug: screenshotink-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: screenshotink-com API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: screenshotink-com-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 41.9
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/screenshotink-com/screenshotink-com-2026-11-03T142844.png
security:
- kind: authentication
  name: screenshotink-com Authentication
  slug: screenshotink-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: screenshotink-com Domain Security
  slug: screenshotink-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: screenshotink-com
tags:
- Screenshots
- Automation
- Monitoring
- MCP
website: https://screenshotink.com/
---
