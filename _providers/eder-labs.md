---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Eder Labs Agentic Access
  operation_count: 7
  slug: eder-labs-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 1
apis:
- baseURL: http://localhost:8000/api/v1
  baseurl_source: declared
  description: Getting content into a user's memory
  name: Eder Labs Ingestion API
  slug: eder-labs-ingestion-api
- baseURL: http://localhost:8000/api/v1
  baseurl_source: declared
  description: Service metadata
  name: Eder Labs Meta API
  slug: eder-labs-meta-api
- baseURL: http://localhost:8000/api/v1
  baseurl_source: declared
  description: Retrieving memory via RAG and structured insights
  name: Eder Labs Query API
  slug: eder-labs-query-api
- baseURL: http://localhost:8000/api/v1
  baseurl_source: declared
  description: User (memory namespace) lifecycle
  name: Eder Labs Users API
  slug: eder-labs-users-api
artifact_total: 13
collections:
- collection_type: open
  name: Persona Ingestion API
  slug: open-eder-labs-ingestion-api
- collection_type: open
  name: Persona Ingestion Meta API
  slug: open-eder-labs-meta-api
- collection_type: open
  name: Persona Ingestion Query API
  slug: open-eder-labs-query-api
- collection_type: open
  name: Persona Ingestion Users API
  slug: open-eder-labs-users-api
common:
- group: agent
  href: https://artifacts.apis.io/eder-labs/mcp/eder-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eder-labs-mcp.yml
- group: other
  href: https://artifacts.apis.io/eder-labs/overlays/eder-labs-persona-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eder-labs-persona-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.eder.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.buildpersona.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.buildpersona.ai/quickstart
- group: build
  title: ''
  type: GitHub
  url: https://github.com/saxenauts/persona
- group: agent
  href: https://artifacts.apis.io/eder-labs/llms/eder-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eder-labs-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://github.com/saxenauts/persona/issues
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eder.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eder.io/privacy
- group: agent
  href: https://artifacts.apis.io/eder-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/eder-labs/security/eder-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eder-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/eder-labs/terms/eder-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eder-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eder-labs/privacy/eder-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eder-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eder-labs/eligibility/eder-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eder-labs-eligibility.yml
created: '2026-07-17'
description: Eder Labs builds infrastructure for using personal data in safer, more human ways. Its current focus is Persona, an open-source (MIT) user-memory system for AI agents that turns a person's digital footprint into a Graph-Vector hybrid personal knowledge graph (Neo4j graph plus vector embeddings) and answers natural-language RAG queries or returns structured insights over that memory. Eder Labs also develops Fluid, a platform for exchanging sensitive intelligence and running data science inside secure enclaves without compromising trust. Persona ships as a self-hosted FastAPI service with a small REST API for creating users, ingesting content, and querying memory. Eder Labs is backed by Accel.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eder-labs.png
layout: provider
modified: '2026-07-19'
name: Eder Labs
nav: Providers
network: true
overview: 'Eder Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Ingestion API, Meta API, Query API, and 1 more. Tagged areas include Company, Cloud Saas, AI Agents, Memory, and Knowledge Graph.


  The Eder Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Eder Labs'' developer surface includes documentation, getting-started guide, GitHub presence, support, and 11 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Eder Labs API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 1
  slug: eder-labs-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 56.1
    developer_ergonomics: 34.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eder-labs/eder-labs-2026-07-25T212819.png
security:
- kind: domain-security
  name: Eder Labs Domain Security
  slug: eder-labs-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: Ingest content and recall it with a RAG query
  slug: eder-labs-ingest-and-recall
  url: https://artifacts.apis.io/eder-labs/skills/eder-labs-ingest-and-recall.md
- name: Get structured insights from a user's memory
  slug: eder-labs-structured-insights
  url: https://artifacts.apis.io/eder-labs/skills/eder-labs-structured-insights.md
slug: eder-labs
tags:
- Company
- Cloud Saas
- AI Agents
- Memory
- Knowledge Graph
- Personalization
- Privacy
- Open Source
- Developer Tools
- RAG
website: https://www.eder.io/
---
