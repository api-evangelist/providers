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
  band: agent-ready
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Praxos Agentic Access
  operation_count: 8
  slug: praxos-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 2
apis:
- description: First-party local (stdio) MCP server distributed by Praxos for coding agents. Installed by the one-line installer at app.mypraxos.com/claude-code/install.sh, it registers itself with Claude Code, Gemi
  name: Praxos MCP Server
  slug: praxos-mcp-server
- baseURL: https://api.praxos.ai
  baseurl_source: declared
  description: The Environment API from Praxos, for environment.
  name: Praxos Environment API
  slug: praxos-environment-api
- baseURL: https://api.praxos.ai
  baseurl_source: declared
  description: The Extract API from Praxos, for extract.
  name: Praxos Extract API
  slug: praxos-extract-api
- baseURL: https://api.praxos.ai
  baseurl_source: declared
  description: The Ontology API from Praxos, for ontology.
  name: Praxos Ontology API
  slug: praxos-ontology-api
- baseURL: https://api.praxos.ai
  baseurl_source: declared
  description: The Search API from Praxos, for search.
  name: Praxos Search API
  slug: praxos-search-api
- baseURL: https://api.praxos.ai
  baseurl_source: declared
  description: The Sources API from Praxos, for sources.
  name: Praxos Sources API
  slug: praxos-sources-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/praxos/agentic-access/praxos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/praxos-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/praxos/plans/praxos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/praxos-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/praxos/rules/praxos-rules.yml
  title: ''
  type: Spectral
  url: rules/praxos-rules.yml
- group: design
  href: https://artifacts.apis.io/praxos/json-ld/praxos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/praxos-context.jsonld
- group: design
  href: https://artifacts.apis.io/praxos/vocabulary/praxos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/praxos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/praxos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/praxos/data-model/praxos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/praxos-data-model.yml
- group: design
  href: https://artifacts.apis.io/praxos/conventions/praxos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/praxos-conventions.yml
- group: design
  href: https://artifacts.apis.io/praxos/errors/praxos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/praxos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/praxos/conformance/praxos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/praxos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/praxos/llms/praxos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praxos-llms.txt
- group: build
  href: https://artifacts.apis.io/praxos/mcp/praxos-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/praxos-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/praxos/hosts/praxos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/praxos-hosts.yml
- group: build
  href: https://artifacts.apis.io/praxos/integrations/praxos-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/praxos-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/praxos/vendors/praxos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/praxos-vendors.yml
- group: build
  href: https://artifacts.apis.io/praxos/packages/praxos-packages.yml
  title: ''
  type: SDKs
  url: packages/praxos-packages.yml
- group: build
  href: https://artifacts.apis.io/praxos/packages/praxos-packages.yml
  title: ''
  type: Packages
  url: packages/praxos-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.praxos.ai/legal/security
- group: auth
  href: https://artifacts.apis.io/praxos/authentication/praxos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/praxos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.praxos.ai
- group: auth
  href: https://artifacts.apis.io/praxos/security/praxos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praxos-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.praxos.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.praxos.ai/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.praxos.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praxos.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.praxos.ai/legal/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://app.mypraxos.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.mypraxos.com/log-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/praxosAi
- group: operate
  title: ''
  type: Support
  url: https://www.praxos.ai/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://www.praxos.ai/download
- group: docs
  title: ''
  type: Documentation
  url: https://www.praxos.ai/features
- group: other
  title: ''
  type: DataResidency
  url: https://www.praxos.ai/legal/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.praxos.ai/legal/delete-account
created: '2026-12-23'
description: 'Praxos (Praxos Intelligence, Inc., Y Combinator-backed) makes team messaging with memory built in: chats, calls, imported Slack history and teammates'' AI coding sessions feed one shared Space that people and agents can search, resume and act on. Its agent surface is a first-party local MCP server, installed with a one-line shell command into Claude Code, Codex, Gemini CLI, Hermes and other coding agents, that exposes session search, session loading, cross-agent notes, team channels and the Praxos assistant. The company earlier published a knowledge-graph developer API and Python SDK (environments, sources, ontologies, extraction and search) whose host no longer resolves.'
image: https://cdn.ploy.ai/c822fe34-4c5f-4588-8832-538d13c4b9f8/user/6eecfdbf-praxos-home-share-1200x630.webp
json_schemas:
- name: Environment
  property_count: 4
  slug: praxos-environment
- name: Ontology
  property_count: 3
  slug: praxos-ontology
- name: Source
  property_count: 6
  slug: praxos-source
jsonld:
- class_count: 4
  name: Praxos Context
  property_count: 7
  slug: praxos-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 34 tools listed.
  name: Praxos MCP Server
  slug: praxos-mcp-server
modified: '2026-12-23'
name: Praxos
nav: Providers
network: true
overview: 'Praxos publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Environment API, Extract API, Ontology API, and 3 more. Tagged areas include Company, Team Messaging, Collaboration, AI Agents, and AI Memory.


  The Praxos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Praxos'' developer surface includes authentication, engineering blog, pricing, signup flow, support, getting-started guide, documentation, and 27 more developer resources.'
plans:
- name: Praxos Plans Pricing
  plan_count: 3
  slug: praxos-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Praxos Rate Limits
  slug: praxos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Praxos API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 1
  slug: praxos-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 61.7
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Praxos Authentication
  slug: praxos-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Praxos Domain Security
  slug: praxos-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: praxos-create-and-list-ontologies
  slug: praxos-create-and-list-ontologies
  url: https://artifacts.apis.io/praxos/skills/praxos-create-and-list-ontologies.md
- name: praxos-create-and-list-sources
  slug: praxos-create-and-list-sources
  url: https://artifacts.apis.io/praxos/skills/praxos-create-and-list-sources.md
- name: praxos-create-environment
  slug: praxos-create-environment
  url: https://artifacts.apis.io/praxos/skills/praxos-create-environment.md
slug: praxos
tags:
- Company
- Team Messaging
- Collaboration
- AI Agents
- AI Memory
- Knowledge Graph
- MCP
- Coding Agents
- Productivity
website: https://www.praxos.ai
---
