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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Open-beta public REST API for programmatic access to a user's Read AI meeting data. Three documented meeting endpoints — list meetings with cursor pagination and epoch-millisecond time filters, retrie
  name: Read AI REST API
  slug: read-ai-rest-api
- description: First-party remote Model Context Protocol server exposing a user's Read AI meeting reports to any MCP client over Streamable HTTP. Two published tools — list_meetings and get_meeting_by_id — return me
  name: Read AI MCP Server
  slug: read-ai-mcp-server
artifact_total: 16
asyncapis:
- description: ''
  name: Read Ai Webhooks
  slug: read-ai-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/read-ai/security/read-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/read-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.read.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.read.ai/hc/en-us/sections/49378920415891-API-and-MCP
- group: docs
  title: ''
  type: Documentation
  url: https://support.read.ai/hc/en-us/articles/49381161088659-API-Reference
- group: docs
  title: ''
  type: APIReference
  url: https://support.read.ai/hc/en-us/articles/49381161088659-API-Reference
- group: start
  title: ''
  type: GettingStarted
  url: https://support.read.ai/hc/en-us/articles/49379985941523-Read-AI-API-and-MCP-Overview
- group: operate
  title: ''
  type: Support
  url: https://support.read.ai/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.read.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Read-AI-Inc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.read.ai/plans-pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.read.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.read.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.read.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/read-ai/security/read-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/read-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://support.read.ai/hc/en-us/articles/25702259763091-Security-Privacy-Overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.read.ai/
- group: build
  title: ''
  type: Integrations
  url: https://www.read.ai/integrations
- group: agent
  href: https://artifacts.apis.io/read-ai/llms/read-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/read-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/read-ai/well-known/read-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/read-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/read-ai/mcp/read-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/read-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/read-ai/mcp/read-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/read-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/read-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/read-ai/authentication/read-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/read-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/read-ai/scopes/read-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/read-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/read-ai/conventions/read-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/read-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/read-ai/errors/read-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/read-ai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/read-ai/rate-limits/read-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/read-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/read-ai/lifecycle/read-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/read-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/read-ai/conformance/read-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/read-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/read-ai/data-model/read-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/read-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/read-ai/packages/read-ai-packages.yml
  title: ''
  type: Packages
  url: packages/read-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/read-ai/asyncapi/read-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/read-ai-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/read-ai/plans/read-ai-plans.yml
  title: ''
  type: Plans
  url: plans/read-ai-plans.yml
- group: commercial
  href: https://artifacts.apis.io/read-ai/terms/read-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/read-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/read-ai/privacy/read-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/read-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/read-ai/compliance/read-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/read-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/read-ai/eligibility/read-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/read-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/read-ai/ai-preferences/read-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/read-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/read-ai/data-license/read-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/read-ai-data-license.yml
created: '2026-08-05'
description: Read AI is an AI-powered meeting intelligence platform that joins Zoom, Microsoft Teams and Google Meet calls as an authorized notetaker and turns them into structured meeting reports — summaries, chapter summaries, action items, key questions, topics, full speaker-attributed transcripts and engagement metrics — plus enterprise search across email, messaging and calendar. Founded in 2021 in Seattle by the team behind Placed and Foursquare, it reports more than five million monthly active users. For developers, Read AI ships an open-beta public REST API at api.read.ai (v1 meetings, live meetings, cursor pagination, expandable fields), a remote Model Context Protocol server at api.read.ai/mcp listed in the Anthropic and ChatGPT connector directories, HMAC-signed user and workspace webhooks, three provider-authored downloadable Agent Skills, and an OAuth 2.1 authorization server with dynamic client registration. It publishes no OpenAPI.
finops:
- has_sources: true
  method: derived
  name: Read AI Finops
  primary_unit: user, billed annually
  service_category: ''
  slug: read-ai-finops
  template: false
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Read AI operates a first-party remote MCP server that exposes a user's meeting reports — metadata, participants, summaries, chapter summaries, action items, key questions, topics, full transcripts, en
  name: Read AI MCP Server
  slug: read-ai
modified: '2026-08-05'
name: Read AI
nav: Providers
network: true
overview: 'Read AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meeting Intelligence, Artificial Intelligence, Transcription, and Productivity.


  The Read AI catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Read AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Read AI Plans
  plan_count: 4
  slug: read-ai-plans
- name: Read AI Price Estimates
  plan_count: 0
  slug: read-ai-price-estimates
random_paper: 19
rate_limits:
- limit_count: 1
  name: Read AI Rate Limits
  slug: read-ai-rate-limits
scopes:
- name: Read AI Scopes
  scope_count: 7
  slug: read-ai-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 55.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.35
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 58.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/read-ai/read-ai-2026-08-17T081449.png
security:
- kind: authentication
  name: Read AI Authentication
  slug: read-ai-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Read AI Domain Security
  slug: read-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Read AI Vulnerability Disclosure
  slug: read-ai-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Read AI Trust Center
  slug: read-ai-trust-center
  summary_line: SOC 2 Type 2, HIPAA, GDPR, EU-U.S. Data Privacy Framework
skill_count: 3
skills:
- name: customer-feedback-digest
  slug: read-ai-customer-feedback-digest
  url: https://artifacts.apis.io/read-ai/skills/read-ai-customer-feedback-digest.md
- name: friday-followups
  slug: read-ai-friday-followups
  url: https://artifacts.apis.io/read-ai/skills/read-ai-friday-followups.md
- name: sales-call-review
  slug: read-ai-sales-call-review
  url: https://artifacts.apis.io/read-ai/skills/read-ai-sales-call-review.md
slug: read-ai
tags:
- Company
- Meeting Intelligence
- Artificial Intelligence
- Transcription
- Productivity
- Collaboration
- MCP
- Agents
- Webhook
- Software-as-a-Service
website: https://www.read.ai/
---
