---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that gives an AI client live access to the open Adobe After Effects composition through the Prism panel, exposing four documented tools (after_ef
  name: After Effects MCP
  slug: after-effects-mcp
- description: Remote Model Context Protocol server (Streamable HTTP) that gives an AI client live access to the open Adobe Premiere Pro project through the Prism panel, exposing four documented tools (premiere_pro_
  name: Premiere Pro MCP
  slug: premiere-pro-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/oneprism-io/rate-limits/oneprism-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oneprism-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oneprism-io/plans/oneprism-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oneprism-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oneprism-io/conventions/oneprism-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oneprism-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oneprism-io/authentication/oneprism-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oneprism-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/oneprism-io/lifecycle/oneprism-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/oneprism-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oneprism-io/lifecycle/oneprism-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oneprism-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oneprism-io/errors/oneprism-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/oneprism-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/oneprism-io/conformance/oneprism-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oneprism-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oneprism-io/llms/oneprism-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneprism-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/oneprism-io/mcp/oneprism-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oneprism-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oneprism-io/well-known/oneprism-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oneprism-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oneprism-io/hosts/oneprism-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oneprism-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/oneprism-io/integrations/oneprism-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oneprism-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/oneprism-io/packages/oneprism-io-packages.yml
  title: ''
  type: SDKs
  url: packages/oneprism-io-packages.yml
- group: build
  href: https://artifacts.apis.io/oneprism-io/packages/oneprism-io-packages.yml
  title: ''
  type: Packages
  url: packages/oneprism-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://oneprism.io/
- group: docs
  title: ''
  type: Documentation
  url: https://oneprism.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://oneprism.io/docs/after-effects/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://oneprism.io/pricing
- group: auth
  title: ''
  type: Security
  url: https://oneprism.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oneprism.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneprism.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.oneprism.io/sign-up
- group: operate
  title: ''
  type: Support
  url: mailto:support@oneprism.io
- group: other
  title: ''
  type: X
  url: https://x.com/OnePrism_io
- group: auth
  href: https://artifacts.apis.io/oneprism-io/security/oneprism-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneprism-io-domain-security.yml
created: '2026-12-24'
description: 'OnePrism (operated as Prism by Kamran Akbar, based in Pakistan) makes After Effects MCP and Premiere Pro MCP: Model Context Protocol servers delivered as a ZXP panel for Adobe After Effects and Premiere Pro that let Claude, ChatGPT, Cursor, Gemini and other remote MCP clients create real layers, keyframes and timeline edits that remain editable by hand. Users install the panel, sign in through the browser and paste the MCP URL into their AI client; a free tier and a paid Prism Pro plan are offered.'
image: https://oneprism.io/og/home.png
layout: provider
mcp_servers:
- description: Prism (OnePrism) publishes two remote Model Context Protocol servers, one per Adobe app, reached through the Prism ZXP panel running in After Effects or Premiere Pro. Each exposes the same four docume
  name: After Effects MCP
  slug: after-effects-mcp
modified: '2026-12-24'
name: OnePrism
nav: Providers
network: true
overview: 'OnePrism is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Adobe After Effects, Premiere Pro, and Motion Graphics.


  OnePrism''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: OnePrism Plans Pricing
  plan_count: 3
  slug: oneprism-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: OnePrism Rate Limits
  slug: oneprism-io-rate-limits
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 35.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OnePrism Authentication
  slug: oneprism-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OnePrism Domain Security
  slug: oneprism-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oneprism-io
tags:
- Company
- MCP
- Adobe After Effects
- Premiere Pro
- Motion Graphics
- Video Editing
- AI Agents
website: https://oneprism.io/
---
