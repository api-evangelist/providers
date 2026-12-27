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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: tl;dv Agentic Access
  operation_count: 8
  slug: tl-dv-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://pasta.tldv.io
  baseurl_source: declared
  description: List, retrieve, import and download meetings
  name: tl;dv Meetings API
  phrasing_intents:
  - id: getMeetings
    intent: List meetings
    question: Which meetings have been recorded for my account?
  - id: importMeeting
    intent: Import a meeting recording
    question: How do I import a Zoom recording so it gets transcribed?
  - id: getMeeting
    intent: Retrieve a meeting
    question: What are the details of one meeting?
  - id: downloadRecording
    intent: Download a meeting recording
    question: How do I download the recording of a meeting?
  phrasing_ops: 4
  slug: tl-dv-meetings-api
- baseURL: https://pasta.tldv.io
  baseurl_source: declared
  description: Retrieve AI-generated meeting notes
  name: tl;dv Notes API
  phrasing_intents:
  - id: getNotes
    intent: Get the AI notes for a meeting
    question: Can I pull the AI-generated notes for a meeting?
  - id: getHighlights
    intent: Get the highlights of a meeting
    question: What were the key highlights of a meeting?
  phrasing_ops: 2
  slug: tl-dv-notes-api
- baseURL: https://pasta.tldv.io
  baseurl_source: declared
  conformant_ops: 0
  description: Service health
  name: tl;dv System API
  phrasing_intents:
  - id: getHealth
    intent: Check the API service health
    question: Is the tl;dv API up and responding?
  phrasing_ops: 1
  slug: tl-dv-system-api
- baseURL: https://pasta.tldv.io
  baseurl_source: declared
  description: Retrieve meeting transcripts
  name: tl;dv Transcripts API
  phrasing_intents:
  - id: getTranscript
    intent: Get a meeting's transcript
    question: Can I pull the full transcript of a recorded meeting?
  phrasing_ops: 1
  slug: tl-dv-transcripts-api
artifact_total: 22
asyncapis:
- description: Webhook events delivered by tl;dv when a meeting finishes processing or a transcript becomes available. Webhooks are configurable at user, team or organization level.
  name: tl;dv Webhooks
  slug: tl-dv-webhooks
collections:
- collection_type: open
  name: tl;dv Meetings API
  slug: open-tl-dv-meetings-api
- collection_type: open
  name: tl;dv Meetings Notes API
  slug: open-tl-dv-notes-api
- collection_type: open
  name: tl;dv Meetings System API
  slug: open-tl-dv-system-api
- collection_type: open
  name: tl;dv Meetings Transcripts API
  slug: open-tl-dv-transcripts-api
common:
- group: agent
  href: https://artifacts.apis.io/tl-dv/agentic-access/tl-dv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tl-dv-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/tl-dv/skills/tl-dv-import-and-retrieve.md
  title: ''
  type: AgentSkill
  url: skills/tl-dv-import-and-retrieve.md
- group: agent
  href: https://artifacts.apis.io/tl-dv/mcp/tl-dv-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tl-dv-mcp.yml
- group: other
  href: https://artifacts.apis.io/tl-dv/overlays/tl-dv-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tl-dv-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://tldv.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.tldv.io
- group: docs
  title: ''
  type: Documentation
  url: https://doc.tldv.io
- group: docs
  title: ''
  type: APIReference
  url: https://doc.tldv.io
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.tldv.io
- group: company
  title: ''
  type: Blog
  url: https://tldv.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/tldv/en
- group: commercial
  title: ''
  type: Pricing
  url: https://tldv.io/app/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://tldv.io/app/signup
- group: start
  title: ''
  type: Login
  url: https://tldv.io/app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tldv.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tldv.io/privacy/
- group: auth
  title: ''
  type: Security
  url: https://tldv.io/features/security-commitment/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tldv.io/
- group: auth
  title: ''
  type: Compliance
  url: https://tldv.io/features/security-commitment/
- group: agent
  href: https://artifacts.apis.io/tl-dv/llms/tl-dv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tl-dv-llms.txt
- group: auth
  href: https://artifacts.apis.io/tl-dv/security/tl-dv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tl-dv-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tl-dv/well-known/tl-dv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tl-dv-well-known.yml
- group: build
  href: https://artifacts.apis.io/tl-dv/mcp/tl-dv-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tl-dv-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/tl-dv/scopes/tl-dv-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tl-dv-scopes.yml
- group: build
  href: https://artifacts.apis.io/tl-dv/packages/tl-dv-packages.yml
  title: ''
  type: Packages
  url: packages/tl-dv-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tl-dv/plans/tl-dv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tl-dv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tl-dv/rate-limits/tl-dv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tl-dv-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/tl-dv/skills/tl-dv-pull-meeting-intelligence.md
  title: ''
  type: AgentSkill
  url: skills/tl-dv-pull-meeting-intelligence.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tldv-public
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/tldv-public/tldv-mcp-server
- group: commercial
  href: https://artifacts.apis.io/tl-dv/terms/tl-dv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tl-dv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tl-dv/privacy/tl-dv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tl-dv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tl-dv/compliance/tl-dv-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tl-dv-compliance.yml
- group: other
  href: https://artifacts.apis.io/tl-dv/eligibility/tl-dv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tl-dv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tl-dv/ai-preferences/tl-dv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tl-dv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tl-dv/data-license/tl-dv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tl-dv-data-license.yml
created: '2026-07-17'
description: tl;dv is an AI meeting notetaker for Zoom, Google Meet and Microsoft Teams that automatically records, transcribes and summarizes meetings in 30+ languages and syncs the resulting insights into CRMs and productivity tools. Its public API (base URL https://pasta.tldv.io, version v1alpha1) gives developers programmatic access to meetings, speaker-attributed transcripts and AI-generated notes, plus meeting import from a URL and webhook delivery of MeetingReady and TranscriptReady events. Authentication is via an x-api-key header issued from account settings, and API access requires a Business or Enterprise plan. tl;dv also ships an official Model Context Protocol server — an open-source stdio build at github.com/tldv-public/tldv-mcp-server exposing four read tools, plus a live OAuth-protected hosted endpoint at https://mcp.tldv.io/mcp — making meetings, transcripts and highlights callable directly by AI agents.
finops:
- has_sources: true
  method: derived
  name: tl;dv Finops
  primary_unit: seat/month, billed annually
  service_category: ''
  slug: tl-dv-finops
  template: false
image: https://api.tldv.io/assets/images/logo_login.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 4 tools listed.
  name: tl;dv MCP Server
  slug: tldv-server
modified: '2026-08-14'
name: tl;dv
nav: Providers
network: true
overview: 'tl;dv publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Meetings API, Notes API, System API, and 1 more. Tagged areas include Company, Artificial Intelligence, Meetings, Transcription, and Note Taking.


  The tl;dv catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  tl;dv''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: tl;dv Plans Pricing
  plan_count: 4
  slug: tl-dv-plans-pricing
- name: tl;dv Price Estimates
  plan_count: 0
  slug: tl-dv-price-estimates
random_paper: 7
rate_limits:
- limit_count: 0
  name: tl;dv Rate Limits
  slug: tl-dv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: tl;dv API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: tl-dv-rules
scopes:
- name: tl;dv Scopes
  scope_count: 1
  slug: tl-dv-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.88
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 21.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tl-dv/tl-dv-2026-08-17T082359.png
security:
- kind: authentication
  name: tl;dv Authentication
  slug: tl-dv-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: tl;dv Domain Security
  slug: tl-dv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: tl;dv Trust Center
  slug: tl-dv-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 2
skills:
- name: Import a recording into tl;dv and retrieve results
  slug: tl-dv-import-and-retrieve
  url: https://artifacts.apis.io/tl-dv/skills/tl-dv-import-and-retrieve.md
- name: Pull meeting intelligence from tl;dv
  slug: tl-dv-pull-meeting-intelligence
  url: https://artifacts.apis.io/tl-dv/skills/tl-dv-pull-meeting-intelligence.md
slug: tl-dv
tags:
- Company
- Artificial Intelligence
- Meetings
- Transcription
- Note Taking
- Conversation Intelligence
- Productivity
- Video
- Webhook
website: https://tldv.io
---
