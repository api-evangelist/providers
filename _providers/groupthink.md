---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Groupthink's hosted, remote Model Context Protocol (MCP) server and API, served from api.groupthink.com. Authenticated with a Bearer API token minted in the app, it lets an AI assistant join live meet
  name: Groupthink MCP & API
  slug: groupthink-mcp-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.groupthink.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://groupthink.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://groupthink.com/docs/
- group: agent
  href: https://artifacts.apis.io/groupthink/mcp/groupthink-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/groupthink-mcp.yml
- group: auth
  href: https://artifacts.apis.io/groupthink/authentication/groupthink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groupthink-authentication.yml
- group: design
  href: https://artifacts.apis.io/groupthink/conventions/groupthink-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/groupthink-conventions.yml
- group: design
  href: https://artifacts.apis.io/groupthink/conventions/groupthink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groupthink-conventions.yml
- group: operate
  href: https://artifacts.apis.io/groupthink/changelog/groupthink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/groupthink-changelog.yml
- group: design
  href: https://artifacts.apis.io/groupthink/lifecycle/groupthink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groupthink-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/groupthink/conformance/groupthink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groupthink-conformance.yml
- group: auth
  href: https://artifacts.apis.io/groupthink/security/groupthink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groupthink-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/groupthink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Integrations
  url: https://groupthink.com/features/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://groupthink.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.groupthink.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groupthink.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groupthink.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://groupthink.com/releases/
- group: operate
  title: ''
  type: Support
  url: mailto:support@groupthink.com
- group: other
  title: ''
  type: Download
  url: https://groupthink.com/download/
- group: commercial
  href: https://artifacts.apis.io/groupthink/terms/groupthink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groupthink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groupthink/privacy/groupthink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groupthink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/groupthink/eligibility/groupthink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/groupthink-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/groupthink/ai-preferences/groupthink-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/groupthink-ai-preferences.yml
created: '2026-07-17'
description: Groupthink is a note-taker and professional-relationship memory built by Firstparty Labs, Inc. It sends a notetaker bot into Zoom, Google Meet, and Microsoft Teams meetings, transcribes and summarizes them, then organizes what it captures around the people involved rather than around the meetings — building a living relationship record with pre-meeting briefs, structured decisions and action items, and a daily intelligence brief of who needs attention. Groupthink exposes a hosted, remote Model Context Protocol (MCP) server at api.groupthink.com so Claude, Cursor, and other MCP-compatible AI assistants can join live meetings, read transcripts, speak and chat in the call, and query relationship intelligence using Bearer-token API tokens.
image: https://groupthink.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.groupthink.com over HTTP; 15 tools listed.
  name: Groupthink MCP Server
  slug: groupthink
modified: '2026-07-19'
name: Groupthink
nav: Providers
network: true
overview: 'Groupthink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Meetings, Transcription, and Note Taking.


  Groupthink''s developer surface includes documentation, authentication, changelog, pricing, signup flow, engineering blog, support, and 17 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 29.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 29.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groupthink/groupthink-2026-07-25T220349.png
security:
- kind: authentication
  name: Groupthink Authentication
  slug: groupthink-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Groupthink Domain Security
  slug: groupthink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Prepare a relationship brief before a meeting
  slug: groupthink-prep-relationship-brief
  url: https://artifacts.apis.io/groupthink/skills/groupthink-prep-relationship-brief.md
- name: Run a live meeting with the Groupthink bot
  slug: groupthink-run-a-live-meeting
  url: https://artifacts.apis.io/groupthink/skills/groupthink-run-a-live-meeting.md
slug: groupthink
tags:
- Company
- Software-as-a-Service
- Meetings
- Transcription
- Note Taking
- Relationship Intelligence
- MCP
- AI Assistant
- Productivity
- CRM
website: https://www.groupthink.com/
---
