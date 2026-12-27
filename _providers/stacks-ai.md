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
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Stacks Ai Agentic Access
  operation_count: 13
  slug: stacks-ai-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.stack-ai.com
  baseurl_source: declared
  description: The analytics API from Stacks Ai — 2 operation(s) for analytics.
  name: Stacks Ai Analytics API
  phrasing_intents:
  - id: getAnalyticsDataApi
    intent: List runs of a flow
    question: How do I see the run history of one flow?
  - id: get_org_analytics_data_api_organizations_analytics_projects_run_summary_get
    intent: Summarize all project runs
    question: How do I get an org-wide summary of every project run?
  phrasing_ops: 2
  slug: stacks-ai-analytics-api
- baseURL: https://api.stack-ai.com
  baseurl_source: declared
  description: The Knowledge Base Resources API from Stacks Ai — 2 operation(s) for knowledge base resources.
  name: Stacks Ai Knowledge Base Resources API
  phrasing_intents:
  - id: listKnowledgeBaseResources
    intent: List files in a knowledge base
    question: Which files are in my knowledge base?
  - id: uploadKnowledgeBaseResource
    intent: Upload a file to a knowledge base
    question: How do I add a file to a knowledge base so it gets indexed?
  - id: getKnowledgeBaseResource
    intent: Get a knowledge base file
    question: How do I look up one file in a knowledge base by its ID?
  - id: deleteKnowledgeBaseResource
    intent: Delete a knowledge base file
    question: How do I remove a file from a knowledge base?
  phrasing_ops: 4
  slug: stacks-ai-knowledge-base-resources-api
- baseURL: https://api.stack-ai.com
  baseurl_source: declared
  description: The Knowledge Base Sync API from Stacks Ai — 1 operation(s) for knowledge base sync.
  name: Stacks Ai Knowledge Base Sync API
  phrasing_intents:
  - id: syncKnowledgeBase
    intent: Synchronize a knowledge base
    question: How do I force a knowledge base to sync its files?
  phrasing_ops: 1
  slug: stacks-ai-knowledge-base-sync-api
- baseURL: https://api.stack-ai.com
  baseurl_source: declared
  description: The Knowledge Bases API from Stacks Ai — 5 operation(s) for knowledge bases.
  name: Stacks Ai Knowledge Bases API
  phrasing_intents:
  - id: listKnowledgeBaseResources
    intent: List files in a knowledge base
    question: Which files are in my knowledge base?
  - id: uploadKnowledgeBaseResource
    intent: Upload a file to a knowledge base
    question: How do I add a document to a knowledge base so it gets indexed?
  - id: getKnowledgeBaseResource
    intent: Get a file resource in a knowledge base
    question: What are the details of one file in my knowledge base?
  - id: deleteKnowledgeBaseResource
    intent: Delete a file from a knowledge base
    question: How do I remove a file from a knowledge base?
  - id: syncKnowledgeBase
    intent: Re-sync a knowledge base
    question: How do I force a knowledge base to re-sync its files?
  - id: listKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases exist in my organization?
  - id: createKnowledgeBase
    intent: Create a knowledge base
    question: How do I create a new knowledge base?
  - id: getKnowledgeBase
    intent: Get a knowledge base
    question: What are the details of one knowledge base?
  phrasing_ops: 10
  slug: stacks-ai-knowledge-bases-api
- baseURL: https://api.stack-ai.com
  baseurl_source: declared
  description: The Run Flow API from Stacks Ai — 1 operation(s) for run flow.
  name: Stacks Ai Run Flow API
  phrasing_intents:
  - id: runDeployedFlow
    intent: Run a deployed agentic flow
    question: How do I trigger a deployed flow and get its result?
  phrasing_ops: 1
  slug: stacks-ai-run-flow-api
artifact_total: 21
collections:
- collection_type: open
  name: StackAI analytics API
  slug: open-stacks-ai-analytics-api
- collection_type: open
  name: StackAI analytics Knowledge Base Resources API
  slug: open-stacks-ai-knowledge-base-resources-api
- collection_type: open
  name: StackAI analytics Knowledge Base Sync API
  slug: open-stacks-ai-knowledge-base-sync-api
- collection_type: open
  name: StackAI analytics Knowledge Bases API
  slug: open-stacks-ai-knowledge-bases-api
- collection_type: open
  name: StackAI analytics Run Flow API
  slug: open-stacks-ai-run-flow-api
common:
- group: other
  href: https://artifacts.apis.io/stacks-ai/capabilities/stacks-ai-capability-edges.yml
  title: Stacks Ai Business Capability Map
  type: CapabilityMap
  url: capabilities/stacks-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/stacks-ai/plans/stacks-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stacks-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.stackai.com/
- group: agent
  href: https://artifacts.apis.io/stacks-ai/skills/stacks-ai-build-knowledge-base.md
  title: ''
  type: AgentSkill
  url: skills/stacks-ai-build-knowledge-base.md
- group: agent
  href: https://artifacts.apis.io/stacks-ai/mcp/stacks-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stacks-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/stacks-ai/overlays/stacks-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stacks-ai-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/stacks-ai/security/stacks-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stacks-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stacks-ai/security/stacks-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stacks-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/stacks-ai/agentic-access/stacks-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stacks-ai-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.stackai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stackai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stackai.com/interface-and-deployment/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stackai.com/getting-started/start-here
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stackai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.stackai.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stackai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stackai.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.stackai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stack-ai.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.stackai.com/
- group: agent
  href: https://artifacts.apis.io/stacks-ai/well-known/stacks-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stacks-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/stacks-ai/llms/stacks-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stacks-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/stacks-ai/terms/stacks-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stacks-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stacks-ai/privacy/stacks-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stacks-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stacks-ai/compliance/stacks-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stacks-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/stacks-ai/eligibility/stacks-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stacks-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stacks-ai/ai-preferences/stacks-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stacks-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stacks-ai/data-license/stacks-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stacks-ai-data-license.yml
created: '2026-07-17'
description: StackAI (Stack AI, Inc.) is an enterprise AI agent platform that lets teams build, deploy, and govern no-code agentic workflows at scale. Its visual Workflow Builder chains LLMs, knowledge bases, connections, and logic nodes into production agents that can be deployed as a REST API, chat assistant, form, or batch job. The public StackAI API runs deployed flows, manages Knowledge Bases and their file resources (upload, index, sync, cursor-paginated listing), and reads flow-run analytics. The platform targets regulated industries with SOC 2 Type II and ISO 27001 certifications, RBAC/SCIM governance, and multi-tenant, VPC, and on-premise deployment options. Backed by Lightspeed Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Stacks Ai Finops
  primary_unit: subscription
  service_category: ''
  slug: stacks-ai-finops
  template: false
image: https://www.stackai.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Stacks Ai
nav: Providers
network: true
overview: 'Stacks Ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Knowledge Base Resources API, Knowledge Base Sync API, and 2 more. Tagged areas include Company, Artificial Intelligence, Agents, LLM, and No-Code.


  The Stacks Ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Stacks Ai''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 23 more developer resources.'
plans:
- name: Stacks Ai Plans Pricing
  plan_count: 2
  slug: stacks-ai-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Stacks Ai API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 6
  slug: stacks-ai-rules
scopes:
- name: Stacks Ai Scopes
  scope_count: 0
  slug: stacks-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.33
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 55.6
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stacks-ai/stacks-ai-2026-08-17T082059.png
security:
- kind: authentication
  name: Stacks Ai Authentication
  slug: stacks-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Stacks Ai Domain Security
  slug: stacks-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stacks Ai Trust Center
  slug: stacks-ai-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Build and populate a StackAI knowledge base
  slug: stacks-ai-build-knowledge-base
  url: https://artifacts.apis.io/stacks-ai/skills/stacks-ai-build-knowledge-base.md
- name: Monitor StackAI flow-run analytics
  slug: stacks-ai-monitor-flow-runs
  url: https://artifacts.apis.io/stacks-ai/skills/stacks-ai-monitor-flow-runs.md
- name: Run a deployed StackAI flow
  slug: stacks-ai-run-deployed-flow
  url: https://artifacts.apis.io/stacks-ai/skills/stacks-ai-run-deployed-flow.md
slug: stacks-ai
tags:
- Company
- Artificial Intelligence
- Agents
- LLM
- No-Code
- Automation
- Workflows
- RAG
- Knowledge Base
- Enterprise
website: https://www.stackai.com/
---
