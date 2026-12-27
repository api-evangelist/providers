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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://coteach.ai/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/coteach/security/coteach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coteach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coteach.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coteach.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.coteach.ai/chat?login=true
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coteach.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coteach.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.coteach.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.coteach.ai/faqs
- group: operate
  title: ''
  type: Roadmap
  url: https://coteach.feedbear.com/roadmap
- group: agent
  href: https://artifacts.apis.io/coteach/llms/coteach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coteach-llms.txt
- group: agent
  href: https://artifacts.apis.io/coteach/well-known/coteach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coteach-well-known.yml
- group: agent
  href: https://artifacts.apis.io/coteach/mcp/coteach-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coteach-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coteach/authentication/coteach-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coteach-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coteach/scopes/coteach-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coteach-scopes.yml
- group: design
  href: https://artifacts.apis.io/coteach/conformance/coteach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coteach-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/coteach/terms/coteach-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coteach-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coteach/privacy/coteach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coteach-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coteach/eligibility/coteach-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coteach-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coteach/ai-preferences/coteach-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coteach-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coteach/data-license/coteach-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coteach-data-license.yml
created: '2026-07-17'
description: CoTeach is an AI-powered curriculum co-planning assistant for K-12 mathematics teachers, built by Teaching Lab and deeply integrated with the Illustrative Mathematics (IM v.360) curriculum. Through a chat interface, teachers adapt lessons, generate curriculum-aligned practice problems and worksheets, build scaffolds and differentiated supports for multilingual learners and students with IEPs, and produce IM-style math diagrams (number lines, tape diagrams, area models), exporting to PDF or Google Docs. CoTeach preserves IM's pedagogical framework, collects no student data, and meters usage by message credits. It also exposes a hosted, OAuth-protected Model Context Protocol (MCP) server (the "Coteach Claude connector") and publishes an llms.txt so AI agents can discover the product and hand off to it.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coteach.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.coteach.ai over HTTP.
  name: Coteach Claude connector
  slug: coteach-claude-connector
modified: '2026-10-06'
name: CoTeach
nav: Providers
network: true
overview: 'CoTeach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Mathematics, and K-12.


  CoTeach''s developer surface includes pricing, engineering blog, support, authentication, and 17 more developer resources.'
random_paper: 7
scopes:
- name: CoTeach Scopes
  scope_count: 4
  slug: coteach-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 18.4
      score: 30.2
      weight: 0.15
    base: 22.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 24.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coteach/coteach-2026-07-25T210502.png
security:
- kind: authentication
  name: CoTeach Authentication
  slug: coteach-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: CoTeach Domain Security
  slug: coteach-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coteach
tags:
- Company
- Education
- EdTech
- Mathematics
- K-12
- Teachers
- Curriculum
- Lesson Planning
- AI Assistant
- Illustrative Mathematics
- MCP
website: https://www.coteach.ai
---
