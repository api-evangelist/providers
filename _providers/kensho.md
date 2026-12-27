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
    agent_skills: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Asynchronous speech-to-text transcription API that turns audio and video into text with high accuracy. Supports batch, real-time, and human-in-the-loop transcription, multipart and remote-URL submissi
  name: Kensho Scribe
  slug: kensho-scribe
- description: 'Document intelligence API that transforms PDF documents into structured JSON, with hierarchical extraction, optical character recognition (OCR), enhanced table extraction, and bounding-box locations. '
  name: Kensho Extract
  slug: kensho-extract
- description: Named Entity Recognition and Disambiguation API that identifies and links concepts in text to knowledge bases (Wikimedia for general entities, S&P Capital IQ for financial organizations and people), r
  name: Kensho NERD
  slug: kensho-nerd
- description: LLM-ready API that connects LLMs, agents, and AI applications to S&P Global's trusted data through flexible retrieval, Adaptive Retrieval data agents, a Python library (kensho-kfinance), and a hosted,
  name: Kensho LLM-ready API (kfinance)
  slug: kensho-llm-ready-api-kfinance
artifact_total: 10
asyncapis:
- description: ''
  name: Kensho Scribe Webhooks
  slug: kensho-scribe-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://kensho.com/news
- group: company
  title: ''
  type: Website
  url: https://kensho.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kensho.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kensho.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kensho.com/llmreadyapi/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kensho.com/authentication/personal-token
- group: auth
  href: https://artifacts.apis.io/kensho/authentication/kensho-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kensho-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kensho/scopes/kensho-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kensho-scopes.yml
- group: start
  title: ''
  type: SignUp
  url: https://services.kensho.com/free-trial
- group: operate
  title: ''
  type: Support
  url: https://docs.kensho.com/llmreadyapi/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kensho.com/llmreadyapi/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kensho-technologies
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kensho.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kensho.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kensho.com/
- group: agent
  href: https://artifacts.apis.io/kensho/mcp/kensho-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kensho-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kensho/well-known/kensho-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kensho-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kensho/well-known/kensho-well-known.yml
  title: ''
  type: SecurityTxt
  url: well-known/kensho-well-known.yml
- group: build
  href: https://artifacts.apis.io/kensho/packages/kensho-packages.yml
  title: ''
  type: Packages
  url: packages/kensho-packages.yml
- group: build
  href: https://artifacts.apis.io/kensho/packages/kensho-packages.yml
  title: ''
  type: SDKs
  url: packages/kensho-packages.yml
- group: design
  href: https://artifacts.apis.io/kensho/conventions/kensho-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kensho-conventions.yml
- group: design
  href: https://artifacts.apis.io/kensho/conformance/kensho-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kensho-conformance.yml
- group: design
  href: https://artifacts.apis.io/kensho/lifecycle/kensho-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kensho-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kensho/changelog/kensho-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kensho-changelog.yml
- group: design
  href: https://artifacts.apis.io/kensho/asyncapi/kensho-scribe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kensho-scribe-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kensho/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kensho/errors/kensho-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kensho-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/kensho/llms/kensho-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kensho-llms.txt
- group: auth
  href: https://artifacts.apis.io/kensho/security/kensho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kensho-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kensho-technologies/spglobal-agent-skills
created: '2026-07-17'
description: 'Kensho Technologies is the AI innovation hub of S&P Global, building machine learning and AI systems that structure, connect, and extract meaning from the world''s financial and business data. Kensho''s developer platform exposes a suite of production APIs: Scribe for speech-to-text transcription of audio and video, Extract for turning PDF documents into structured JSON, NERD for named-entity recognition and disambiguation against Wikimedia and S&P Capital IQ knowledge bases, and the LLM-ready API (kfinance) that connects LLMs, agents, and AI applications to S&P Global''s trusted data through Adaptive Retrieval and a hosted, OAuth-secured Model Context Protocol (MCP) server. Authentication is bearer-token based, issued from Kensho''s services platform via personal tokens or production key pairs, with OAuth 2.0 (authorization code, client credentials, and refresh token flows, PKCE, and dynamic client registration) for the MCP surface.'
image: https://services.kensho.com/icons/favicon-32x32.png
layout: provider
mcp_servers:
- description: ''
  name: Kensho MCP Server
  slug: mcp
modified: '2026-10-06'
name: Kensho
nav: Providers
network: true
overview: 'Kensho is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Financial Data, and Speech-to-Text.


  The Kensho catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Kensho''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, signup flow, support, and 23 more developer resources.'
random_paper: 8
scopes:
- name: Kensho Scopes
  scope_count: 2
  slug: kensho-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 42.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.29
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 45.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kensho/kensho-2026-07-25T223619.png
security:
- kind: authentication
  name: Kensho Authentication
  slug: kensho-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Kensho Domain Security
  slug: kensho-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kensho Trust Center
  slug: kensho-trust-center
  summary_line: SOC 2
slug: kensho
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Financial Data
- Speech-to-Text
- Transcription
- Document Extraction
- Named Entity Recognition
- Natural Language Processing
- LLM
- MCP
- Retrieval
- S&P Global
website: https://kensho.com/
---
