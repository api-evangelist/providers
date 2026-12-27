---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Zep Cloud API delivers agent memory and temporal knowledge graph services over REST. It exposes endpoints for users, sessions, messages, memory retrieval, the per-user graph, facts, summaries, and
  name: Zep Cloud API
  slug: cloud-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/zep/plans/zep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zep/rate-limits/zep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zep/finops/zep-finops.yml
  title: ''
  type: FinOps
  url: finops/zep-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/getzep/zep/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/getzep/zep/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/getzep/zep/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/getzep/zep/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/getzep/zep/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/getzep/zep/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/zep/security/zep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zep-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zep/security/zep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getzep.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.getzep.com
- group: company
  title: ''
  type: Blog
  url: https://blog.getzep.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getzep
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getzep.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getzep.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getzep.com/privacy-policy
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/W8Kw6bsgXQ
- group: other
  title: ''
  type: X
  url: https://x.com/zep_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zep-ai
- group: commercial
  href: https://artifacts.apis.io/zep/terms/zep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zep/compliance/zep-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zep-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/zep/data-license/zep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zep-data-license.yml
created: '2026-05-23'
description: Zep is a context engineering and agent memory platform that assembles relevant context from chat history, business data, and user interactions for AI agents. It builds a temporal knowledge graph per user that evolves as new facts arrive, automatically extracts entities, and invalidates facts that are superseded. Zep exposes a Graph RAG layer with customizable context blocks for fast personalization. The platform offers Cloud and self-hosted community editions with Python, TypeScript, and Go SDKs and integrations with LangChain, LangGraph, LlamaIndex, CrewAI, and AutoGen. Zep targets sub-200ms p95 retrieval latency and is SOC 2 Type II and HIPAA aligned for enterprise deployments.
finops:
- has_sources: false
  method: generated
  name: Zep Finops
  primary_unit: ''
  service_category: API
  slug: zep-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zep.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.getzep.com over HTTP.
  name: Zep MCP Server
  slug: zep
modified: '2026-05-23'
name: Zep
nav: Providers
network: true
overview: 'Zep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Memory, AI Agents, Knowledge Graph, Temporal Graph, and Graph RAG.


  Zep''s developer surface includes documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Zep Plans Pricing
  plan_count: 1
  slug: zep-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Zep Rate Limits
  slug: zep-rate-limits
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: base
      contribution: 6.89
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 31.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 38.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zep/zep-2026-06-20T201828.png
security:
- kind: domain-security
  name: Zep Domain Security
  slug: zep-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Zep Trust Center
  slug: zep-trust-center
  summary_line: SOC 2, HIPAA
slug: zep
tags:
- Memory
- AI Agents
- Knowledge Graph
- Temporal Graph
- Graph RAG
- Context Engineering
- LangChain
- LlamaIndex
- CrewAI
- LLM
- Personalization
- Retrieval
website: https://www.getzep.com
---
