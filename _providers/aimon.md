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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for AIMon LLM monitoring and evaluation — manage users, models, applications, evaluations and evaluation runs, retrieve evaluation and production metrics, and manage datasets, records, and da
  name: AIMon API
  slug: aimon-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/aimon/security/aimon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aimon-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.aimon.ai/trust
- group: company
  title: ''
  type: Website
  url: https://www.aimon.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aimon.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aimon.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aimon.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/aimonlabs/aimon-typescript-sdk/blob/main/api.md
- group: company
  title: ''
  type: Blog
  url: https://www.aimon.ai/blog/all
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aimonlabs
- group: start
  title: ''
  type: SignUp
  url: https://app.aimon.ai/?screen=signup
- group: start
  title: ''
  type: Login
  url: https://app.aimon.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aimon.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimon.ai/docs/privacy-policy.pdf
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/Cp6YZ9qTdm
- group: build
  href: https://artifacts.apis.io/aimon/packages/aimon-packages.yml
  title: ''
  type: Packages
  url: packages/aimon-packages.yml
- group: build
  href: https://artifacts.apis.io/aimon/packages/aimon-packages.yml
  title: ''
  type: SDKs
  url: packages/aimon-packages.yml
- group: auth
  href: https://artifacts.apis.io/aimon/authentication/aimon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimon-authentication.yml
- group: start
  href: https://artifacts.apis.io/aimon/sandbox/aimon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aimon-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/aimon/mcp/aimon-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aimon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aimon/llms/aimon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimon-llms.txt
- group: auth
  href: https://artifacts.apis.io/aimon/security/aimon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimon-domain-security.yml
- group: other
  href: https://artifacts.apis.io/aimon/privacy/aimon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aimon-privacy-policy.yml
created: '2026-07-17'
description: AIMon (AIMon Labs) is an enterprise AI monitoring, evaluation, and governance platform that helps teams ship trustworthy LLM, RAG, and agentic AI applications. Its API and SDKs detect hallucinations and quality issues (instruction adherence, context quality, conciseness, completeness, toxicity) across offline evaluation, continuous production monitoring, and inline/real-time detection. Developers create applications and models, run evaluations and evaluation runs, retrieve evaluation and production metrics, and manage datasets, dataset records, and dataset collections through a REST API (base https://sdkbe-production.aimon.ai) with Bearer API-key authentication, plus official Python and TypeScript SDKs and a LlamaIndex integration. Surfaced as a portfolio company of Bessemer Venture Partners; sector ai-ml.
image: https://www.aimon.ai/favicon.ico
layout: provider
modified: '2026-07-17'
name: AIMon
nav: Providers
network: true
overview: 'AIMon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM Observability, AI Monitoring, and Evaluation.


  AIMon''s developer surface includes documentation, getting-started guide, API reference, engineering blog, signup flow, pricing, support, and 15 more developer resources.'
random_paper: 12
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 27.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 27.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aimon/aimon-2026-07-25T195355.png
security:
- kind: authentication
  name: AIMon Authentication
  slug: aimon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AIMon Domain Security
  slug: aimon-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: AIMon Trust Center
  slug: aimon-trust-center
  summary_line: SOC 2, HIPAA
slug: aimon
tags:
- Company
- Artificial Intelligence
- LLM Observability
- AI Monitoring
- Evaluation
- Hallucination Detection
- LLM Guardrails
- RAG
- AI Governance
- TrustworthyAI
website: https://www.aimon.ai/
---
