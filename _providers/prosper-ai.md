---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://voice.getprosperapp.com
  baseurl_source: declared
  description: The API Keys API from Prosper AI — 1 operation(s) for api keys.
  name: Prosper AI API Keys API
  slug: prosper-ai-api-keys-api
- baseURL: https://voice.getprosperapp.com
  baseurl_source: declared
  description: The Call Logs API from Prosper AI — 2 operation(s) for call logs.
  name: Prosper AI Call Logs API
  slug: prosper-ai-call-logs-api
- baseURL: https://voice.getprosperapp.com
  baseurl_source: declared
  description: The Campaigns API from Prosper AI — 7 operation(s) for campaigns.
  name: Prosper AI Campaigns API
  slug: prosper-ai-campaigns-api
- baseURL: https://voice.getprosperapp.com
  baseurl_source: declared
  description: The Live Calls API from Prosper AI — 1 operation(s) for live calls.
  name: Prosper AI Live Calls API
  slug: prosper-ai-live-calls-api
- baseURL: https://voice.getprosperapp.com
  baseurl_source: declared
  description: The Status API from Prosper AI — 1 operation(s) for status.
  name: Prosper AI Status API
  slug: prosper-ai-status-api
- baseURL: https://voice.getprosperapp.com
  baseurl_source: declared
  description: The Targets API from Prosper AI — 1 operation(s) for targets.
  name: Prosper AI Targets API
  slug: prosper-ai-targets-api
artifact_total: 19
collections:
- collection_type: open
  name: Prosper Voice API Keys API
  slug: open-prosper-ai-api-keys-api
- collection_type: open
  name: Prosper Voice API Keys Call Logs API
  slug: open-prosper-ai-call-logs-api
- collection_type: open
  name: Prosper Voice API Keys Campaigns API
  slug: open-prosper-ai-campaigns-api
- collection_type: open
  name: Prosper Voice API Keys Live Calls API
  slug: open-prosper-ai-live-calls-api
- collection_type: open
  name: Prosper Voice API Keys Status API
  slug: open-prosper-ai-status-api
- collection_type: open
  name: Prosper Voice API Keys Targets API
  slug: open-prosper-ai-targets-api
common:
- group: other
  href: https://artifacts.apis.io/prosper-ai/overlays/prosper-ai-voice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prosper-ai-voice-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/prosper-ai/security/prosper-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosper-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.getprosperapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getprosperapp.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getprosperapp.com/api-reference/call-logs/list-call-logs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getprosperapp.com/quickstart/campaign-call
- group: agent
  href: https://artifacts.apis.io/prosper-ai/mcp/prosper-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prosper-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prosper-ai/llms/prosper-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prosper-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/prosper-ai/well-known/prosper-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prosper-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/prosper-ai/authentication/prosper-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prosper-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/prosper-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/prosper-ai/conformance/prosper-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/prosper-ai-conformance.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.getprosper.ai/get-started
- group: start
  title: ''
  type: Login
  url: https://platform.getprosperapp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getprosper.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getprosper.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.getprosper.ai/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.getprosper.ai/faq
- group: build
  title: ''
  type: Integrations
  url: https://www.getprosper.ai/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prospertechnologies
- group: commercial
  href: https://artifacts.apis.io/prosper-ai/terms/prosper-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prosper-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prosper-ai/privacy/prosper-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prosper-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prosper-ai/eligibility/prosper-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prosper-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prosper-ai/ai-preferences/prosper-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prosper-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prosper-ai/data-license/prosper-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prosper-ai-data-license.yml
created: '2026-07-17'
description: 'Prosper AI is an AI-native voice automation platform for healthcare operations, founded in 2023 and backed by Andreessen Horowitz (a16z), Emergence Capital, Base10, Company Ventures and Y Combinator. Prosper runs the voice-heavy work of clinic and revenue-cycle operations end-to-end: answering and placing patient phone calls, appointment scheduling directly into the EHR, insurance eligibility and benefits verification, prior authorization, and patient billing follow-up. The platform integrates with 80+ EHR, practice-management and clearinghouse systems (Epic, athenahealth, Cerner, MEDITECH, NextGen, Nextech, Allscripts/Altera, Availity, Healthie). Prosper exposes a public REST API (Prosper Voice, /api/v1) for driving campaigns, targets, live calls and call-log export, plus a hosted, OAuth-protected Model Context Protocol (MCP) server for agent access. Prosper is HIPAA compliant and SOC 2 Type II attested and signs Business Associate Agreements.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prosper-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at voice.getprosperapp.com over HTTP.
  name: Prosper AI MCP Server
  slug: prosper-voice-mcp
modified: '2026-07-20'
name: Prosper AI
nav: Providers
network: true
overview: 'Prosper AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including API Keys API, Call Logs API, Campaigns API, and 3 more. Tagged areas include Company, Healthcare, Voice AI, Revenue Cycle Management, and Patient Access.


  The Prosper AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Prosper AI''s developer surface includes documentation, API reference, getting-started guide, authentication, signup flow, engineering blog, and 19 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Prosper AI API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 4
  slug: prosper-ai-rules
scopes:
- name: Prosper AI Scopes
  scope_count: 1
  slug: prosper-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 12.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.34
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 44.1
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 43.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prosper-ai/prosper-ai-2026-08-17T081402.png
security:
- kind: authentication
  name: Prosper AI Authentication
  slug: prosper-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Prosper AI Domain Security
  slug: prosper-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Export call logs and outcomes from a Prosper campaign
  slug: prosper-ai-export-call-data
  url: https://artifacts.apis.io/prosper-ai/skills/prosper-ai-export-call-data.md
- name: Add targets and launch calls in a Prosper campaign
  slug: prosper-ai-launch-campaign-calls
  url: https://artifacts.apis.io/prosper-ai/skills/prosper-ai-launch-campaign-calls.md
slug: prosper-ai
tags:
- Company
- Healthcare
- Voice AI
- Revenue Cycle Management
- Patient Access
- EHR Integration
- AI Agents
- MCP
website: https://platform.getprosperapp.com/
---
