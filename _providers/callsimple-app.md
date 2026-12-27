---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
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
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that users add as a custom connector in Claude or a custom MCP app in ChatGPT so the assistant can have CallSimple's AI voice place phone calls on their behalf. Ac
  name: CallSimple MCP Server
  slug: callsimple-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/callsimple-app/integrations/callsimple-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/callsimple-app-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/callsimple-app/rate-limits/callsimple-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callsimple-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callsimple-app/plans/callsimple-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callsimple-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callsimple-app/conventions/callsimple-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callsimple-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/callsimple-app/authentication/callsimple-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callsimple-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/callsimple-app/scopes/callsimple-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/callsimple-app-scopes.yml
- group: design
  href: https://artifacts.apis.io/callsimple-app/conformance/callsimple-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callsimple-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/callsimple-app/well-known/callsimple-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callsimple-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/callsimple-app/hosts/callsimple-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callsimple-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/callsimple-app/vendors/callsimple-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callsimple-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callsimple-app/security/callsimple-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callsimple-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callsimple.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://callsimple.app/claude
- group: docs
  title: ''
  type: Documentation
  url: https://callsimple.app/chatgpt
- group: commercial
  title: ''
  type: Pricing
  url: https://callsimple.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://callsimple.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callsimple.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callsimple.app/privacy
- group: commercial
  href: https://artifacts.apis.io/callsimple-app/terms/callsimple-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callsimple-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callsimple-app/privacy/callsimple-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callsimple-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callsimple-app/eligibility/callsimple-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callsimple-app-eligibility.yml
created: '2026-11-03'
description: CallSimple is an AI phone-calling service run by Indianappguy Tech Pvt Ltd (Bengaluru, India). You tell ChatGPT or Claude (or the web app) who to call and what to say; CallSimple's AI voice calls them from an Indian +91 number in Hindi or English, delivers the message, asks your questions and reports back what they said. It is offered as an MCP server (https://callsimple.app/mcp) that users add as a custom connector in Claude or a custom MCP app in ChatGPT, with prepaid call packs billed only when the callee picks up.
image: https://callsimple.app/og.png
layout: provider
modified: '2026-11-03'
name: CallSimple
nav: Providers
network: true
overview: 'CallSimple is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Voice Agents, Phone Calls, MCP, and ChatGPT Apps.


  CallSimple''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: CallSimple Plans Pricing
  plan_count: 4
  slug: callsimple-app-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: CallSimple Rate Limits
  slug: callsimple-app-rate-limits
scopes:
- name: CallSimple Scopes
  scope_count: 2
  slug: callsimple-app-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 31.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callsimple-app/callsimple-app-2026-12-08T195225.png
security:
- kind: authentication
  name: CallSimple Authentication
  slug: callsimple-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CallSimple Domain Security
  slug: callsimple-app-domain-security
  summary_line: TLSv1.3
slug: callsimple-app
tags:
- Company
- AI Voice Agents
- Phone Calls
- MCP
- ChatGPT Apps
- Claude Connectors
- Voice
- India
website: https://callsimple.app/
---
