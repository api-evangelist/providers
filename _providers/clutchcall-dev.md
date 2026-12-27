---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Control-plane API for the call lifecycle (originate, get, transfer, hangup), keyed off call_sid. Per the docs it is exposed through the Voice SDK (ClutchCallClient) as typed control-plane RPCs (voice.
  name: ClutchCall Voice Control-Plane API
  slug: clutchcall-dev-voice-control-plane
- description: OpenAI-compatible HTTP surface for deployed clutch-layers models (/chat/completions, /audio/transcriptions, /audio/speech, /models, /health) over HTTP/2 and HTTP/3 with bearer API keys. The docs state
  name: ClutchCall OpenAI-Compatible Inference API
  slug: clutchcall-dev-inference
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/clutchcall-dev/rate-limits/clutchcall-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clutchcall-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clutchcall-dev/plans/clutchcall-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clutchcall-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clutchcall-dev/components/clutchcall-dev-components.yml
  title: ''
  type: Components
  url: components/clutchcall-dev-components.yml
- group: build
  href: https://artifacts.apis.io/clutchcall-dev/cli/clutchcall-dev-cli.yml
  title: ''
  type: CLI
  url: cli/clutchcall-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/clutchcall-dev/changelog/clutchcall-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clutchcall-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/clutchcall-dev/conventions/clutchcall-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clutchcall-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/clutchcall-dev/conventions/clutchcall-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clutchcall-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/clutchcall-dev/sandbox/clutchcall-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clutchcall-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/clutchcall-dev/authentication/clutchcall-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clutchcall-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clutchcall-dev/scopes/clutchcall-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clutchcall-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/clutchcall-dev/lifecycle/clutchcall-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clutchcall-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clutchcall-dev/errors/clutchcall-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clutchcall-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clutchcall-dev/errors/clutchcall-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clutchcall-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clutchcall-dev/conformance/clutchcall-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clutchcall-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clutchcall-dev/llms/clutchcall-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clutchcall-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/clutchcall-dev/mcp/clutchcall-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clutchcall-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clutchcall-dev/mcp/clutchcall-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clutchcall-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clutchcall-dev/well-known/clutchcall-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clutchcall-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/clutchcall-dev/hosts/clutchcall-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clutchcall-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/clutchcall-dev/integrations/clutchcall-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clutchcall-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clutchcall-dev/vendors/clutchcall-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clutchcall-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/clutchcall-dev/packages/clutchcall-dev-packages.yml
  title: ''
  type: Packages
  url: packages/clutchcall-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/clutchcall-dev/security/clutchcall-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clutchcall-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clutchcall.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.clutchcall.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clutchcall.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clutchcall.dev/start
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clutchcall.dev/modalities/voice/api/calls
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.clutchcall.dev/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://clutchcall.instatus.com
- group: commercial
  title: ''
  type: Pricing
  url: https://clutchcall.dev/#pricing
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.clutchcall.dev/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clutchcall
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clutchcall.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clutchcall.dev/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/clutchcall-dev/terms/clutchcall-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clutchcall-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clutchcall-dev/privacy/clutchcall-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clutchcall-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clutchcall-dev/eligibility/clutchcall-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clutchcall-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clutchcall-dev/ai-preferences/clutchcall-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clutchcall-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clutchcall-dev/data-license/clutchcall-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clutchcall-dev-data-license.yml
created: '2026-11-04'
description: 'ClutchCall (clutchcall.dev, operated by Throughgen Innovations Private Limited) builds real-time infrastructure for physical and multimodal AI: one QUIC transport and one C++ runtime carrying robot teleoperation, live video streaming, voice AI and telephony (SIP, phone calls, contact-centre agents), and GPU inference output on a single connection. Its documentation covers voice agents, SIP trunking and number provisioning, WebTransport/WebRTC clients, live-stream relays, robotics fleets, netcode SDKs and a control-plane API for calls, sessions and agents.'
image: https://clutchcall.dev/clutchcall/logo.png
layout: provider
mcp_servers:
- description: 'ClutchCall publishes two official hosted MCP servers. The Platform MCP server (https://portal.clutchcall.dev/mcp) operates the control plane (calls, agents, telephony, CDRs, billing, robotics, infra) '
  name: ClutchCall MCP Servers
  slug: clutchcall-platform
modified: '2026-11-04'
name: ClutchCall
nav: Providers
network: true
overview: 'ClutchCall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Real-Time Communication, QUIC, and Telephony.


  ClutchCall''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, API reference, and 33 more developer resources.'
plans:
- name: ClutchCall Plans Pricing
  plan_count: 3
  slug: clutchcall-dev-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: ClutchCall Rate Limits
  slug: clutchcall-dev-rate-limits
scopes:
- name: ClutchCall Scopes
  scope_count: 41
  slug: clutchcall-dev-scopes
  summary_line: 41 scopes
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 17.9
      score: 27.1
      weight: 0.15
    base: 38.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClutchCall Authentication
  slug: clutchcall-dev-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: ClutchCall Domain Security
  slug: clutchcall-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: clutchcall-dev
tags:
- Company
- Voice AI
- Real-Time Communication
- QUIC
- Telephony
- SIP
- Live Streaming
- Robotics
- Inference
- Web Transport
website: https://clutchcall.dev/
---
