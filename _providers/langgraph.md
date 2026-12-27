---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: LangGraph Agentic Access
  operation_count: 61
  slug: langgraph-agentic-access
  summary_line: 61 operations · 28 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.host.langchain.com
  baseurl_source: declared
  description: The Agent Connections (v2) API from LangGraph — 2 operation(s) for agent connections (v2).
  name: LangGraph Agent Connections (v2) API
  slug: langgraph-agent-connections-v2-api
- baseURL: https://api.host.langchain.com
  baseurl_source: declared
  description: The Auth Service (v2) API from LangGraph — 13 operation(s) for auth service (v2).
  name: LangGraph Auth Service (v2) API
  slug: langgraph-auth-service-v2-api
- baseURL: https://api.host.langchain.com
  baseurl_source: declared
  description: The Deployments (v2) API from LangGraph — 5 operation(s) for deployments (v2).
  name: LangGraph Deployments (v2) API
  slug: langgraph-deployments-v2-api
- baseURL: https://api.host.langchain.com
  baseurl_source: declared
  description: The Integrations (v1) API from LangGraph — 4 operation(s) for integrations (v1).
  name: LangGraph Integrations (v1) API
  slug: langgraph-integrations-v1-api
- baseURL: https://api.host.langchain.com
  baseurl_source: declared
  description: The Listeners (v2) API from LangGraph — 2 operation(s) for listeners (v2).
  name: LangGraph Listeners (v2) API
  slug: langgraph-listeners-v2-api
- baseURL: https://api.host.langchain.com
  baseurl_source: declared
  description: The Integrations (v2) API from LangGraph — 8 operation(s) for integrations (v2).
  name: LangGraph Integrations (v2) API
  slug: langgraph-integrations-v2-api
artifact_total: 19
collections:
- collection_type: open
  name: LangSmith Deployment Control Plane Agent Connections (v2) Agent Connections (v2) Agent Connections (v2) API
  slug: open-langgraph-agent-connections-v2-api
- collection_type: open
  name: LangSmith Deployment Control Plane Agent Connections (v2) Agent Connections (v2) Auth Service (v2) API
  slug: open-langgraph-auth-service-v2-api
- collection_type: open
  name: LangSmith Deployment Control Plane Agent Connections (v2) Agent Connections (v2) Deployments (v2) API
  slug: open-langgraph-deployments-v2-api
- collection_type: open
  name: LangSmith Deployment Control Plane Agent Connections (v2) Agent Connections (v2) Integrations (v1) API
  slug: open-langgraph-integrations-v1-api
- collection_type: open
  name: LangSmith Deployment Control Plane Agent Connections (v2) Agent Connections (v2) Listeners (v2) API
  slug: open-langgraph-listeners-v2-api
- collection_type: open
  name: LangSmith Deployment Control Plane API
  slug: open-langgraph
common:
- group: commercial
  href: https://artifacts.apis.io/langgraph/plans/langgraph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/langgraph-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/langgraph/rate-limits/langgraph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/langgraph-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/langgraph/finops/langgraph-finops.yml
  title: ''
  type: FinOps
  url: finops/langgraph-finops.yml
- group: other
  href: https://artifacts.apis.io/langgraph/capabilities/langgraph-capability-edges.yml
  title: LangGraph Business Capability Map
  type: CapabilityMap
  url: capabilities/langgraph-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/langchain-ai/langgraph/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/langchain-ai/langgraph/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/langchain-ai/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/langchain-ai/.github/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/langchain-ai/langgraph/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/langgraph/agentic-access/langgraph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/langgraph-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/langgraph/security/langgraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/langgraph-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/langgraph/authentication/langgraph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/langgraph-authentication.yml
- group: company
  title: LangGraph
  type: Website
  url: https://www.langchain.com/langgraph
- group: docs
  title: LangGraph Documentation
  type: Documentation
  url: https://docs.langchain.com/langgraph-platform
- group: build
  title: LangGraph GitHub
  type: GitHub
  url: https://github.com/langchain-ai/langgraph
- group: other
  title: LangChain
  type: ParentCompany
  url: https://www.langchain.com/
- group: build
  title: ''
  type: Integrations
  url: https://docs.langchain.com/oss/python/integrations/providers/overview
- group: company
  title: ''
  type: Blog
  url: https://www.langchain.com/blog/rss.xml
created: '2026-01-02'
description: LangGraph is an open-source framework from LangChain for building stateful, multi-actor agent workflows with low-level primitives for greater control over agent behavior. LangGraph Platform (LangSmith Deployment) provides managed infrastructure for running agents in production with assistants, threads, and runs.
finops:
- has_sources: false
  method: generated
  name: LangGraph Finops
  primary_unit: request
  service_category: API
  slug: langgraph-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/langgraph.png
layout: provider
modified: '2026-05-19'
name: LangGraph
nav: Providers
network: true
overview: 'LangGraph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agent Connections (v2) API, Auth Service (v2) API, Deployments (v2) API, and 3 more. Tagged areas include Agents, Artificial Intelligence, LLM, Workflows, and Orchestration.


  The LangGraph catalog on APIs.io includes 1 Spectral governance ruleset.


  LangGraph''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 14 more developer resources.'
plans:
- name: LangGraph Plans Pricing
  plan_count: 3
  slug: langgraph-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: LangGraph Rate Limits
  slug: langgraph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: LangGraph API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 13
  slug: langgraph-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    - against: base
      contribution: 3.2
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 61.6
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/langgraph/langgraph-2026-06-20T184305.png
security:
- kind: authentication
  name: LangGraph Authentication
  slug: langgraph-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LangGraph Domain Security
  slug: langgraph-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: langgraph
tags:
- Agents
- Artificial Intelligence
- LLM
- Workflows
- Orchestration
website: https://www.langchain.com/langgraph
---
