---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dial provides a communication stack for AI agents via a REST API.
  name: Dial REST API
  slug: dial-rest-api
artifact_total: 6
asyncapis:
- description: ''
  name: Getdial Ai Webhooks
  slug: getdial-ai-webhooks
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getdial.ai/documentation/get-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getdial.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/getdial-ai/plans/getdial-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getdial-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getdial-ai/asyncapi/getdial-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getdial-ai-webhooks.yml
- group: build
  href: https://artifacts.apis.io/getdial-ai/cli/getdial-ai-cli.yml
  title: ''
  type: CLI
  url: cli/getdial-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/getdial-ai/changelog/getdial-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getdial-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/getdial-ai/authentication/getdial-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getdial-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/getdial-ai/conformance/getdial-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getdial-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getdial-ai/llms/getdial-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getdial-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getdial-ai/mcp/getdial-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getdial-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getdial-ai/well-known/getdial-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getdial-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/getdial-ai/well-known/getdial-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getdial-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getdial-ai/hosts/getdial-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getdial-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getdial-ai/vendors/getdial-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getdial-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/getdial-ai/packages/getdial-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/getdial-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/getdial-ai/packages/getdial-ai-packages.yml
  title: ''
  type: Packages
  url: packages/getdial-ai-packages.yml
- group: start
  title: ''
  type: Login
  url: https://getdial.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getdial.ai/documentation/changelog/changelog
- group: auth
  href: https://artifacts.apis.io/getdial-ai/security/getdial-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdial-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdial.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getdial.ai/
- group: company
  title: ''
  type: Blog
  url: https://getdial.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetDial-AI
- group: commercial
  title: ''
  type: Pricing
  url: https://getdial.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getdial.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getdial.ai/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getdial.ai/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.getdial.ai/openapi.json
  - status: null
    url: https://docs.getdial.ai/mcp
  - status: 401
    url: https://getdial.ai/mcp
  - status: 200
    url: https://getdial.ai/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Dial provides a communication stack for AI agents, offering programmable phone numbers, SMS, iMessage, WhatsApp, and voice calls through a single REST API or Model Context Protocol (MCP) server. It enables AI agents to send and receive calls, messages, and verification codes globally, with support for phone verification, OTP automation, and robust developer tools.
image: https://getdial.ai/opengraph-image?082bfdd634d259a8
layout: provider
mcp_servers:
- description: Remote MCP server at docs.getdial.ai.
  name: Dial MCP Server
  slug: getdial-ai-mcp-yml
modified: '2026-11-09'
name: Dial
nav: Providers
network: true
overview: 'Dial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Communications, Telephony, Messaging, and Voice.


  The Dial catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Dial''s developer surface includes getting-started guide, API reference, CLI, changelog, authentication, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Dial Plans Pricing
  plan_count: 4
  slug: getdial-ai-plans-pricing
random_paper: 17
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    base: 48.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 64.4
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getdial-ai/getdial-ai-2026-12-08T212031.png
security:
- kind: authentication
  name: Dial Authentication
  slug: getdial-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dial Domain Security
  slug: getdial-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getdial-ai
tags:
- Artificial Intelligence
- Communications
- Telephony
- Messaging
- Voice
website: https://getdial.ai/
---
