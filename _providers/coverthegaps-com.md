---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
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
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets students and teachers connect Claude, ChatGPT or Gemini to their CoverTheGaps account to list and save homework, run daily lessons, review flashcards, cre
  name: CoverTheGaps MCP Server
  slug: coverthegaps-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/coverthegaps-com/plans/coverthegaps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coverthegaps-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/coverthegaps-com/authentication/coverthegaps-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coverthegaps-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coverthegaps-com/scopes/coverthegaps-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coverthegaps-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/coverthegaps-com/conformance/coverthegaps-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coverthegaps-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coverthegaps-com/mcp/coverthegaps-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coverthegaps-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coverthegaps-com/well-known/coverthegaps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coverthegaps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coverthegaps-com/hosts/coverthegaps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coverthegaps-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coverthegaps-com/integrations/coverthegaps-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coverthegaps-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/coverthegaps-com/security/coverthegaps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coverthegaps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coverthegaps.com/
- group: docs
  title: Connect Your AI Assistant (MCP)
  type: Documentation
  url: https://coverthegaps.com/agents/
- group: company
  title: ''
  type: Blog
  url: https://coverthegaps.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://coverthegaps.com/users/plans/
- group: operate
  title: ''
  type: Support
  url: https://coverthegaps.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://coverthegaps.com/contact/
- group: company
  title: ''
  type: About
  url: https://coverthegaps.com/about/
- group: start
  title: ''
  type: SignUp
  url: https://coverthegaps.com/users/register/
- group: start
  title: ''
  type: Login
  url: https://coverthegaps.com/users/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coverthegaps.com/documents/4/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coverthegaps.com/documents/3/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/coverthegaps/
- group: other
  title: ''
  type: Telegram
  url: https://t.me/coverthegaps
- group: commercial
  href: https://artifacts.apis.io/coverthegaps-com/terms/coverthegaps-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coverthegaps-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coverthegaps-com/privacy/coverthegaps-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coverthegaps-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coverthegaps-com/eligibility/coverthegaps-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coverthegaps-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coverthegaps-com/ai-preferences/coverthegaps-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coverthegaps-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coverthegaps-com/data-license/coverthegaps-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coverthegaps-com-data-license.yml
created: '2026-11-04'
description: CoverTheGaps (Cover The Gaps, coverthegaps.com) is an online workspace for independent language teachers and their students. It connects lessons, homework, interactive exercises, timezone-safe scheduling and student progress in one place and drafts teaching content for teachers, alongside free study tools (irregular verbs, speech-to-text transcription, text-to-speech, interview prescreening and an English level test). Its site also publishes a remote MCP server at https://coverthegaps.com/mcp so students can connect Claude, ChatGPT or Gemini to list homework, save answers, run daily lessons and review flashcards. Founded by English teacher Maria Lepskaya with developer Talgat Vakhitov.
image: https://coverthegaps.com/static/images/brand/og-image-1200x630.png
layout: provider
mcp_servers:
- description: CoverTheGaps' own hosted remote MCP server (streamable HTTP). Students and teachers use it to connect Claude, ChatGPT or Gemini to their CoverTheGaps account to list and save homework, run daily lesso
  name: CoverTheGaps MCP Server
  slug: coverthegaps-mcp-server
modified: '2026-11-04'
name: CoverTheGaps
nav: Providers
network: true
overview: 'CoverTheGaps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Language Learning, English Teaching, and Tutoring.


  CoverTheGaps'' developer surface includes authentication, documentation, engineering blog, pricing, support, signup flow, and 21 more developer resources.'
plans:
- name: CoverTheGaps Plans Pricing
  plan_count: 1
  slug: coverthegaps-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: CoverTheGaps Rate Limits
  slug: coverthegaps-com-rate-limits
scopes:
- name: CoverTheGaps Scopes
  scope_count: 3
  slug: coverthegaps-com-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 18.4
      score: 26.9
      weight: 0.15
    base: 28.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 29.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoverTheGaps Authentication
  slug: coverthegaps-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CoverTheGaps Domain Security
  slug: coverthegaps-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coverthegaps-com
tags:
- Company
- Education
- Language Learning
- English Teaching
- Tutoring
- Homework
- MCP
- AI Assistant
website: https://coverthegaps.com/
---
