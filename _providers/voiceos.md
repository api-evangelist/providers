---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Framework for building custom VoiceOS integrations: a voiceos.integration.json manifest declares tools, fast intents, result and confirmation cards, setup fields, permissions and hooks, and an MCP ser'
  name: VoiceOS Integrations
  slug: voiceos-integrations
- description: Remote MCP server on the VoiceOS documentation host that searches and reads the VoiceOS integration documentation; it answers anonymously over Streamable HTTP.
  name: VoiceOS Docs MCP Server
  slug: voiceos-docs-mcp
artifact_total: 9
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.voiceos.com/
- group: operate
  href: https://artifacts.apis.io/voiceos/rate-limits/voiceos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voiceos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voiceos/plans/voiceos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voiceos-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/voiceos/cli/voiceos-cli.yml
  title: ''
  type: CLI
  url: cli/voiceos-cli.yml
- group: operate
  href: https://artifacts.apis.io/voiceos/changelog/voiceos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voiceos-changelog.yml
- group: design
  href: https://artifacts.apis.io/voiceos/conventions/voiceos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voiceos-conventions.yml
- group: start
  href: https://artifacts.apis.io/voiceos/sandbox/voiceos-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/voiceos-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/voiceos/security/voiceos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voiceos-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/voiceos/security/voiceos-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/voiceos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voiceos/authentication/voiceos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voiceos-authentication.yml
- group: design
  href: https://artifacts.apis.io/voiceos/lifecycle/voiceos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voiceos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voiceos/conformance/voiceos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voiceos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voiceos/llms/voiceos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voiceos-llms.txt
- group: other
  href: https://artifacts.apis.io/voiceos/a2a/voiceos-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/voiceos-a2a.yml
- group: agent
  href: https://artifacts.apis.io/voiceos/mcp/voiceos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voiceos-mcp.yml
- group: agent
  href: https://artifacts.apis.io/voiceos/well-known/voiceos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voiceos-well-known.yml
- group: other
  href: https://artifacts.apis.io/voiceos/hosts/voiceos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voiceos-hosts.yml
- group: build
  href: https://artifacts.apis.io/voiceos/integrations/voiceos-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voiceos-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voiceos/vendors/voiceos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voiceos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voiceos/security/voiceos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voiceos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voiceos/security/voiceos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voiceos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voiceos.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voiceos.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.voiceos.com/integrations/reference/manifest
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.voiceos.com/integrations/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.voiceos.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.voiceos.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voiceos.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voiceos.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voiceos.com/terms
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.voiceos.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.voiceos.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.voiceos.com/security
created: '2026-12-24'
description: 'VoiceOS, made by WakoAI Inc. (Y Combinator), is a cloud-connected voice assistant for Mac and Windows with free unlimited dictation, selected-text editing (Edit Mode) and an Agent Mode that acts in connected apps such as Gmail, Slack, Linear, Notion and Google Drive. Its developer surface is a custom-integration framework: a voiceos.integration.json manifest plus a local (stdio) or remote (Streamable HTTP) MCP server that adds tools, result cards, confirmation cards, setup fields and pipeline hooks to the VoiceOS agent. The earlier VoiceOS developer dashboard is permanently closed, and no public HTTP API is published; the documentation site also serves a remote docs-search MCP server and an A2A agent card.'
image: https://www.voiceos.com/voiceOsOpenGraph.png
layout: provider
mcp_servers:
- description: Remote MCP server published on the VoiceOS documentation host (Mintlify-hosted). It searches and reads the VoiceOS integration documentation; it does not operate the VoiceOS product or a user account.
  name: VoiceOS docs MCP server
  slug: voiceos-api
modified: '2026-12-24'
name: VoiceOS
nav: Providers
network: true
overview: 'VoiceOS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Voice Assistant, Dictation, Speech Recognition, AI Agents, and MCP.


  VoiceOS''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: VoiceOS Plans Pricing
  plan_count: 3
  slug: voiceos-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: VoiceOS Rate Limits
  slug: voiceos-rate-limits
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.74
      facet: regulatory
      mean: 15.1
      score: 46.7
      weight: 0.15
    base: 39.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.13
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 66.7
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VoiceOS Authentication
  slug: voiceos-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: VoiceOS Domain Security
  slug: voiceos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VoiceOS Vulnerability Disclosure
  slug: voiceos-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: VoiceOS Trust Center
  slug: voiceos-trust-center
  summary_line: trust center published
slug: voiceos
tags:
- Voice Assistant
- Dictation
- Speech Recognition
- AI Agents
- MCP
- Productivity
- App Integration
- Privacy
website: https://voiceos.com
---
