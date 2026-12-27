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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Maisa''s developer REST API. Key-authenticated (X-API-Key), base URL https://api.maisa.ai, all operations under /v1. Surfaces: capabilities (compare/extract/summarize over text and media), models (embe'
  name: Maisa API
  slug: maisa-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/maisa/security/maisa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maisa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/maisa/llms/maisa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maisa-llms.txt
- group: agent
  href: https://artifacts.apis.io/maisa/well-known/maisa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maisa-well-known.yml
- group: build
  href: https://artifacts.apis.io/maisa/packages/maisa-packages.yml
  title: ''
  type: Packages
  url: packages/maisa-packages.yml
- group: build
  href: https://artifacts.apis.io/maisa/packages/maisa-packages.yml
  title: ''
  type: SDKs
  url: packages/maisa-packages.yml
- group: auth
  href: https://artifacts.apis.io/maisa/authentication/maisa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maisa-authentication.yml
- group: design
  href: https://artifacts.apis.io/maisa/conventions/maisa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maisa-conventions.yml
- group: design
  href: https://artifacts.apis.io/maisa/errors/maisa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maisa-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/maisa/mcp/maisa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/maisa-mcp.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.maisa.ai/docs/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maisaai
- group: company
  title: ''
  type: Website
  url: https://maisa.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.maisa.ai/
- group: company
  title: ''
  type: Blog
  url: https://maisa.ai/agentic-insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://maisa.ai/agentic-insights/feed/
- group: operate
  title: ''
  type: Support
  url: https://maisa.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maisa.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maisa.ai/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/maisa/terms/maisa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maisa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maisa/privacy/maisa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maisa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maisa/eligibility/maisa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maisa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maisa/ai-preferences/maisa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maisa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maisa/data-license/maisa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maisa-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/maisaai/symlink-plugin-test
created: '2026-07-17'
description: Maisa is an enterprise agentic-AI company whose platform, Maisa Studio, lets non-technical teams build, deploy, and manage "Digital Workers" — AI agents that automate complex, regulated, end-to-end business processes. Its proprietary Knowledge Processing Unit (KPU) and Chain-of-Work approach combine large and small language models to deliver deterministic, auditable, hallucination-resistant execution rather than probabilistic responses, making it regulator-ready from day one. Maisa targets highly regulated verticals — banking and financial services, insurance, manufacturing and supply chain, and engineering/infrastructure — with an employee-based pricing model instead of per-token API billing. Maisa also exposes a developer REST API at api.maisa.ai (API-key authenticated via X-API-Key) with capabilities (compare/extract/summarize over text and media), models (embeddings, rerank), a KPU run endpoint, a file-interpreter (PDF/DOCX/HTML/image/audio), and Mainet search — with official
  first-party Python and Node SDKs both named "maisa"; the Maisa Studio product and the docs portal (docs.maisa.ai) sit behind an AWS Cognito login. Backed by Creandum and ForgePoint, Maisa has raised a $25M seed round and been named a Gartner front-runner in agentic AI. This profile was enriched from Maisa's public marketing surface, llms.txt, and the official open-source SDK repositories.
image: https://maisa.ai/favicon.ico
layout: provider
modified: '2026-07-20'
name: Maisa
nav: Providers
network: true
overview: 'Maisa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Digital Workers, and Business Process Automation.


  Maisa''s developer surface includes authentication, API reference, documentation, engineering blog, support, and 19 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    base: 20.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 20.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maisa/maisa-2026-07-25T225927.png
security:
- kind: authentication
  name: Maisa Authentication
  slug: maisa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Maisa Domain Security
  slug: maisa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maisa
tags:
- Company
- Artificial Intelligence
- AI Agents
- Digital Workers
- Business Process Automation
- Enterprise Automation
- Banking
- Insurance
website: https://maisa.ai/
---
