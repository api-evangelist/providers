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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only REST API for accessing your Cosmonote audio notes, transcripts, summaries and action items (GET /api/v1/notes, GET /api/v1/notes/{noteId}, action items), authenticated with an API key passed
  name: Cosmonote API
  slug: cosmonote-api
- description: Read-only remote MCP server that lets AI assistants such as Claude and ChatGPT read a user's Cosmonote recordings, transcripts, summaries and action items, authenticated with a Cosmonote API key.
  name: Cosmonote MCP Server
  slug: cosmonote-mcp
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/cosmonote-ai/integrations/cosmonote-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cosmonote-ai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cosmonote-ai/plans/cosmonote-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cosmonote-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cosmonote-ai/conventions/cosmonote-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cosmonote-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cosmonote-ai/authentication/cosmonote-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cosmonote-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/cosmonote-ai/lifecycle/cosmonote-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cosmonote-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cosmonote-ai/conformance/cosmonote-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cosmonote-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cosmonote-ai/llms/cosmonote-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cosmonote-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cosmonote-ai/mcp/cosmonote-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cosmonote-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cosmonote-ai/well-known/cosmonote-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cosmonote-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cosmonote-ai/hosts/cosmonote-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cosmonote-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cosmonote-ai/vendors/cosmonote-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cosmonote-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cosmonote-ai/security/cosmonote-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosmonote-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cosmonote.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://cosmonote.ai/en/api/
- group: docs
  title: ''
  type: Documentation
  url: https://cosmonote.ai/en/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://cosmonote.ai/en/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cosmonote.ai/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cosmonote.ai/en/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cosmonote.ai/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cosmonote-ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@cosmonote.ai
- group: commercial
  href: https://artifacts.apis.io/cosmonote-ai/terms/cosmonote-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cosmonote-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cosmonote-ai/privacy/cosmonote-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cosmonote-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cosmonote-ai/eligibility/cosmonote-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cosmonote-ai-eligibility.yml
created: '2026-11-04'
description: Cosmonote is an AI note-taker for iOS, Android and Mac that records, transcribes and summarizes meetings, lectures and voice notes, and scans documents or imported links into structured notes with summaries, key points, decisions and action items that you can ask questions about. It publishes a read-only REST API (Bearer API key created in the app under Settings, API keys) at nebula.cosmonote.ai for listing notes, fetching a note with transcript segments and summary, and listing action items, plus a read-only remote MCP server so assistants such as Claude and ChatGPT can query a user's own notes.
image: https://cosmonote.ai/og/en.png
layout: provider
mcp_servers:
- description: Read-only remote MCP server, published by Cosmonote, that lets AI assistants (Claude, Claude Code, ChatGPT, Cursor, Windsurf, Zed) read a user's own Cosmonote recordings, transcripts, summaries and ac
  name: Cosmonote MCP Server
  slug: cosmonote
modified: '2026-11-04'
name: Cosmonote
nav: Providers
network: true
overview: 'Cosmonote is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Note Taking, Transcription, and Meetings.


  Cosmonote''s developer surface includes authentication, API reference, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: Cosmonote Plans Pricing
  plan_count: 6
  slug: cosmonote-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Cosmonote Rate Limits
  slug: cosmonote-ai-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 28.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cosmonote Authentication
  slug: cosmonote-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cosmonote Domain Security
  slug: cosmonote-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cosmonote-ai
tags:
- Company
- Artificial Intelligence
- Note Taking
- Transcription
- Meetings
- Summarization
- MCP
- Productivity
website: https://cosmonote.ai/
---
