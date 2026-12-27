---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, protocol 2025-06-18, serverInfo name call-me) that lets an AI agent ring the user''s phone through the /call-me app, speak or play audio, send texts and collect the '
  name: /call-me MCP Server
  slug: call-me-mcp
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/callmemcp-com/rate-limits/callmemcp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callmemcp-com-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/callmemcp-com/cli/callmemcp-com-cli.yml
  title: ''
  type: CLI
  url: cli/callmemcp-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/callmemcp-com/changelog/callmemcp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/callmemcp-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/callmemcp-com/conventions/callmemcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callmemcp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/callmemcp-com/security/callmemcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/callmemcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callmemcp-com/authentication/callmemcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callmemcp-com-authentication.yml
- group: build
  href: https://artifacts.apis.io/callmemcp-com/mcp/callmemcp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/callmemcp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/callmemcp-com/mcp/callmemcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callmemcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/callmemcp-com/well-known/callmemcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/callmemcp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/callmemcp-com/well-known/callmemcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callmemcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/callmemcp-com/hosts/callmemcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callmemcp-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/callmemcp-com/integrations/callmemcp-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/callmemcp-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/callmemcp-com/vendors/callmemcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callmemcp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callmemcp-com/security/callmemcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callmemcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callmemcp-com/security/callmemcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callmemcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callmemcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/radres/call-me
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/radres
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callmemcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callmemcp.com/privacy
- group: commercial
  href: https://artifacts.apis.io/callmemcp-com/terms/callmemcp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callmemcp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callmemcp-com/privacy/callmemcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callmemcp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callmemcp-com/eligibility/callmemcp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callmemcp-com-eligibility.yml
created: '2026-11-03'
description: /call-me (callmemcp.com) is a phone-call bridge for AI agents, made by Serdar Oztetik (Oztetik Solutions, Bærum, Norway, Org.nr. 933 445 410). When an agent needs a decision it rings the user's iPhone or Android phone through the /call-me app; the user answers out loud and the transcribed reply goes back to the agent as text. It is exposed as a remote MCP server at https://callmemcp.com/mcp that works with Claude Code, Codex, Cursor, ChatGPT, claude.ai, Gemini CLI and other MCP clients, plus a Claude Code plugin and agent skill published on GitHub. Access is a subscription started in the mobile app; no account or API key is required.
examples:
- key_count: 3
  name: /call-me Mcp Tools List
  slug: callmemcp-com-mcp-tools-list
image: https://callmemcp.com/assets/og.png
json_schemas:
- name: callArguments
  property_count: 6
  slug: callmemcp-com-call-input
- name: hang_upArguments
  property_count: 3
  slug: callmemcp-com-hang-up-input
- name: play_audioArguments
  property_count: 7
  slug: callmemcp-com-play-audio-input
- name: poll_resultArguments
  property_count: 2
  slug: callmemcp-com-poll-result-input
- name: sayArguments
  property_count: 4
  slug: callmemcp-com-say-input
- name: set_thread_titleArguments
  property_count: 2
  slug: callmemcp-com-set-thread-title-input
- name: setupArguments
  property_count: 0
  slug: callmemcp-com-setup-input
- name: textArguments
  property_count: 4
  slug: callmemcp-com-text-input
- name: wait_for_replyArguments
  property_count: 3
  slug: callmemcp-com-wait-for-reply-input
layout: provider
mcp_servers:
- description: 'Official remote MCP server for /call-me: rings the user''s phone through the /call-me app, speaks or plays audio, sends texts and returns the spoken or typed reply as text.'
  name: /call-me MCP Server
  slug: call-me-mcp-server
modified: '2026-11-03'
name: /call-me
nav: Providers
network: true
overview: '/call-me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Voice, and Phone Calls.


  /call-me''s developer surface includes CLI, changelog, authentication, documentation, and 19 more developer resources.'
plans:
- name: /call-me Plans Pricing
  plan_count: 0
  slug: callmemcp-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 6
  name: /call-me Rate Limits
  slug: callmemcp-com-rate-limits
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 28.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.5
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.4
    catalog_earned_first_party: 12.0
    catalog_gap: 60.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 30.2
    discoverability: 78.3
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callmemcp-com/callmemcp-com-2026-12-08T195222.png
security:
- kind: authentication
  name: /call-me Authentication
  slug: callmemcp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: /call-me Domain Security
  slug: callmemcp-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: /call-me Vulnerability Disclosure
  slug: callmemcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: callmemcp-com
tags:
- Company
- MCP
- AI Agents
- Voice
- Phone Calls
- Notification
- Mobile
- Developer Tools
website: https://callmemcp.com/
---
