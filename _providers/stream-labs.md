---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API to access a user''s Streamlabs account: donations, custom alerts, loyalty points, media share, alert profiles, credits, tip jar, wheel spin, and a real-time Socket API. OAuth 2.0 with per-feat'
  name: Streamlabs API
  slug: streamlabs-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/stream-labs/security/stream-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stream-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stream-labs/security/stream-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stream-labs-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/logitech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.streamlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.streamlabs.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dev.streamlabs.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.streamlabs.com/docs/oauth-2
- group: auth
  href: https://artifacts.apis.io/stream-labs/authentication/stream-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stream-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stream-labs/scopes/stream-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stream-labs-scopes.yml
- group: operate
  title: ''
  type: Support
  url: https://support.streamlabs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/streamlabs
- group: company
  title: ''
  type: Website
  url: https://streamlabs.com/
- group: start
  title: ''
  type: SignUp
  url: https://streamlabs.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://streamlabs.com/ultra
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamlabs.com/privacy
- group: design
  href: https://artifacts.apis.io/stream-labs/conventions/stream-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stream-labs-conventions.yml
- group: agent
  href: https://artifacts.apis.io/stream-labs/llms/stream-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stream-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/stream-labs/mcp/stream-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stream-labs-mcp.yml
- group: design
  href: https://artifacts.apis.io/stream-labs/conformance/stream-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stream-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stream-labs/well-known/stream-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stream-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/stream-labs/well-known/stream-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stream-labs-security.txt
- group: design
  href: https://artifacts.apis.io/stream-labs/lifecycle/stream-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stream-labs-lifecycle.yml
created: '2026-07-17'
description: Streamlabs is a live-streaming toolkit for content creators, providing alerts, donations/tips, loyalty points, media share, chat and stream widgets across Twitch, YouTube and other platforms. The Streamlabs API lets developers access a user's Streamlabs account and trigger custom alerts, read and create donations, manage loyalty points, control media-share playback, spin the wheel, empty the tip jar, roll credits, and open a real-time Socket API for live events. Access is authorized with OAuth 2.0 using granular per-feature scopes, and requests are made against the versioned REST base at streamlabs.com/api/v2.0. Streamlabs is backed by Battery Ventures and was acquired by Logitech in 2019.
image: https://cdn.streamlabs.com/static/imgs/logos/kevin-logo.png
layout: provider
modified: '2026-07-21'
name: Stream Labs
nav: Providers
network: true
overview: 'Stream Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Live Streaming, Creator Economy, Alerts, and Donations.


  Stream Labs'' developer surface includes documentation, API reference, getting-started guide, authentication, support, signup flow, pricing, and 16 more developer resources.'
random_paper: 35
scopes:
- name: Stream Labs Scopes
  scope_count: 13
  slug: stream-labs-scopes
  summary_line: 13 scopes
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 26.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 47.7
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 30.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stream-labs/stream-labs-2026-09-02T160957.png
security:
- kind: authentication
  name: Stream Labs Authentication
  slug: stream-labs-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Stream Labs Domain Security
  slug: stream-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stream Labs Vulnerability Disclosure
  slug: stream-labs-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: stream-labs
tags:
- Company
- Live Streaming
- Creator Economy
- Alerts
- Donations
- Loyalty Points
- Media Share
- OAuth
- Real-Time
- Streaming Tools
- Authentication
website: https://streamlabs.com/
---
