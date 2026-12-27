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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Local Model Context Protocol server built into the Quill desktop app. MCP clients on the same computer connect over stdio or the loopback Streamable HTTP address to search and read meetings, transcrip
  name: Quill MCP Server
  slug: quill-mcp-server
- description: 'Outbound webhooks from the Quill desktop app: when a note is generated or a meeting ends (via Automations) or on a manual share, Quill POSTs a JSON payload with a semantic schemaVersion carrying the m'
  name: Quill Custom Webhooks
  slug: quill-custom-webhooks
- description: Open-source command line interface for Quill, backed by the local Quill MCP server, for humans and coding agents to list and search meetings, pull notes and transcripts, generate notes, action items a
  name: Quill CLI
  slug: quill-cli
artifact_total: 12
asyncapis:
- description: ''
  name: Quillmeetings Com Webhooks
  slug: quillmeetings-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/quillmeetings-com/plans/quillmeetings-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quillmeetings-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quillmeetings-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quillmeetings-com/asyncapi/quillmeetings-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quillmeetings-com-webhooks.yml
- group: build
  href: https://artifacts.apis.io/quillmeetings-com/cli/quillmeetings-com-cli.yml
  title: ''
  type: CLI
  url: cli/quillmeetings-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/quillmeetings-com/changelog/quillmeetings-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quillmeetings-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/quillmeetings-com/conventions/quillmeetings-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quillmeetings-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.quillmeetings.com/
- group: auth
  href: https://artifacts.apis.io/quillmeetings-com/security/quillmeetings-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quillmeetings-com-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.quillmeetings.com/docs/trust
- group: auth
  href: https://artifacts.apis.io/quillmeetings-com/security/quillmeetings-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quillmeetings-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quillmeetings-com/authentication/quillmeetings-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quillmeetings-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/quillmeetings-com/lifecycle/quillmeetings-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quillmeetings-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quillmeetings-com/conformance/quillmeetings-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quillmeetings-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quillmeetings-com/llms/quillmeetings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quillmeetings-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/quillmeetings-com/mcp/quillmeetings-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quillmeetings-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/quillmeetings-com/hosts/quillmeetings-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quillmeetings-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/quillmeetings-com/integrations/quillmeetings-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quillmeetings-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quillmeetings-com/vendors/quillmeetings-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quillmeetings-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/quillmeetings-com/packages/quillmeetings-com-packages.yml
  title: ''
  type: SDKs
  url: packages/quillmeetings-com-packages.yml
- group: build
  href: https://artifacts.apis.io/quillmeetings-com/packages/quillmeetings-com-packages.yml
  title: ''
  type: Packages
  url: packages/quillmeetings-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quillmeetings.com/status/all
- group: auth
  href: https://artifacts.apis.io/quillmeetings-com/security/quillmeetings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quillmeetings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quillmeetings.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.quillmeetings.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.quillmeetings.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.quillmeetings.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.quillmeetings.com/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quillmeetings.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quillmeetings.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quillmeetings.com/terms
- group: start
  title: ''
  type: Login
  url: https://app.quillmeetings.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quillmeetings
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.quillmeetings.com/docs/troubleshooting
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.quillmeetings.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.quillmeetings.com/enterprise
created: '2026-12-23'
description: Quill (Quill Notes, Inc.) makes a local-first AI meeting assistant for desktop and mobile that records and transcribes meetings on the user's own computer with no bot joining the call, then generates notes, minutes, action items and follow-ups. Developers and agents reach Quill data through a local MCP server built into the desktop app (stdio or loopback Streamable HTTP, used by Claude Desktop, Claude Code, Codex, Cursor and Windsurf), an open-source CLI (@quillmeetings/cli) backed by that server, and outbound custom webhooks that POST a versioned JSON payload of notes, transcripts and attendees to an endpoint the user controls. Quill publishes no hosted REST API. Enterprise deployments offer SSO (OIDC/SAML), bring-your-own LLM (Azure OpenAI, Amazon Bedrock) and air-gapped options; backed by Basis Set Ventures.
image: https://www.quillmeetings.com/opengraph-image-12gd74?c88a5507e8963f84
layout: provider
mcp_servers:
- description: Quill's local MCP server runs inside the Quill desktop app and gives MCP clients (Claude Desktop, Claude Code, Codex, Cursor, Windsurf, any stdio or Streamable HTTP client) read access to meetings, tr
  name: Quill MCP Server
  slug: quill-mcp-server
modified: '2026-12-23'
name: Quill
nav: Providers
network: true
overview: 'Quill is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Meetings, Transcription, and Note Taking.


  The Quill catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Quill''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Quill Plans Pricing
  plan_count: 4
  slug: quillmeetings-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Quill Rate Limits
  slug: quillmeetings-com-rate-limits
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    base: 52.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.77
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 68.3
    operational_transparency: 50.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Quill Authentication
  slug: quillmeetings-com-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: Quill Domain Security
  slug: quillmeetings-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quill Vulnerability Disclosure
  slug: quillmeetings-com-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Quill Trust Center
  slug: quillmeetings-com-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: meeting-transcript-research
  slug: quillmeetings-com-meeting-transcript-research
  url: https://artifacts.apis.io/quillmeetings-com/skills/quillmeetings-com-meeting-transcript-research.md
slug: quillmeetings-com
tags:
- Company
- Artificial Intelligence
- Meetings
- Transcription
- Note Taking
- Productivity
- MCP
- Webhook
- CLI
- Privacy
website: https://www.quillmeetings.com/
---
