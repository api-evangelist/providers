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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP, OAuth 2.1 with PKCE) giving AI assistants access to a signed-in user''s own meetnotes meetings: search meetings, get minutes, decisions, action it'
  name: meetnotes MCP Server
  slug: meetnotes-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/meetnotes-io/plans/meetnotes-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meetnotes-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/meetnotes-io/authentication/meetnotes-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meetnotes-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/meetnotes-io/llms/meetnotes-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meetnotes-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/meetnotes-io/mcp/meetnotes-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meetnotes-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meetnotes-io/well-known/meetnotes-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meetnotes-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/meetnotes-io/hosts/meetnotes-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meetnotes-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/meetnotes-io/vendors/meetnotes-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meetnotes-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/meetnotes-io/security/meetnotes-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetnotes-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meetnotes.io/
- group: docs
  title: ''
  type: Documentation
  url: https://meetnotes.io/en/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://meetnotes.io/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meetnotes.io/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meetnotes.io/en/terms
- group: operate
  title: ''
  type: Support
  url: https://meetnotes.io/en/contact
- group: start
  title: ''
  type: SignUp
  url: https://meetnotes.io/auth?mode=signup&lang=en
- group: start
  title: ''
  type: Login
  url: https://meetnotes.io/auth?lang=en
- group: company
  title: ''
  type: About
  url: https://meetnotes.io/en/about
- group: other
  title: ''
  type: Subprocessors
  url: https://meetnotes.io/en/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://meetnotes.io/en/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://meetnotes.io/en/data-processing-agreement
- group: operate
  title: ''
  type: IncidentNotification
  url: https://meetnotes.io/en/data-processing-agreement
- group: other
  title: ''
  type: ExitAssistance
  url: https://meetnotes.io/en/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://meetnotes.io/mcp
  - status: 200
    url: https://meetnotes.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: meetnotes is an AI meeting-minutes service from Denmark, developed and run by Q-Analytics ApS (CVR 42163627, Allerød), for European businesses. Users record a meeting in the browser (in person, or Teams, Zoom and Google Meet without a bot) or upload a file, and get minutes with a summary, decisions, tasks with owners and deadlines, a transcript and a mind map. Data is stored in the EU (Ireland). meetnotes publishes a remote MCP server at https://meetnotes.io/mcp (OAuth sign-in, listed in the official MCP Registry) that lets AI assistants search meetings, read minutes and transcripts, list and update action items and add notes; its llms.txt also mentions signed webhooks and an API-key REST API over the user's own meetings, minutes and tasks, for which no public reference was found.
image: https://meetnotes.io/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server that lets a signed-in meetnotes user query their own meetings, minutes, transcripts and action items from an AI assistant, and make limited changes (update an action item, add a meet
  name: meetnotes MCP server
  slug: meetnotes-mcp-server
modified: '2026-12-25'
name: meetnotes
nav: Providers
network: true
overview: 'meetnotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meeting Minutes, Transcription, Artificial Intelligence, and MCP.


  meetnotes'' developer surface includes authentication, documentation, pricing, support, signup flow, and 17 more developer resources.'
plans:
- name: meetnotes Plans Pricing
  plan_count: 4
  slug: meetnotes-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: meetnotes Rate Limits
  slug: meetnotes-io-rate-limits
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    base: 24.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: meetnotes Authentication
  slug: meetnotes-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: meetnotes Domain Security
  slug: meetnotes-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meetnotes-io
tags:
- Company
- Meeting Minutes
- Transcription
- Artificial Intelligence
- MCP
- Productivity
- Speech-to-Text
- Denmark
website: https://meetnotes.io/
---
