---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Glean Agentic Access
  operation_count: 61
  slug: glean-agentic-access
  summary_line: 61 operations · 35 acting
api_count: 1
apis:
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: Read and submit activity signals (views, clicks, edits) that improve personalization and ranking across the Glean instance.
  name: Glean Activity API
  slug: glean-activity-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: Build and invoke autonomous agents that reason over enterprise data and perform multi-step workflows on behalf of users.
  name: Glean Agents API
  slug: glean-agents-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The announcements API from Glean — 3 operation(s) for announcements.
  name: Glean Announcements API
  slug: glean-announcements-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The answers API from Glean — 5 operation(s) for answers.
  name: Glean Answers API
  slug: glean-answers-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: Multi-turn generative chat over enterprise content with grounded answers, citations, and tool use.
  name: Glean Chat API
  slug: glean-chat-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The collections API from Glean — 8 operation(s) for collections.
  name: Glean Collections API
  slug: glean-collections-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The documents API from Glean — 3 operation(s) for documents.
  name: Glean Documents API
  slug: glean-documents-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: Administer governance policies, data classification, and access controls across the Glean instance.
  name: Glean Governance API
  slug: glean-governance-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The insights API from Glean — 1 operation(s) for insights.
  name: Glean Insights API
  slug: glean-insights-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: Look up people in the enterprise knowledge graph including profile, expertise, org chart relationships, and activity.
  name: Glean People API
  slug: glean-people-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The pins API from Glean — 5 operation(s) for pins.
  name: Glean Pins API
  slug: glean-pins-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: Run unified semantic and keyword search across all connected enterprise content with permission-aware results, filters, and facets.
  name: Glean Search API
  slug: glean-search-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The shortcuts API from Glean — 5 operation(s) for shortcuts.
  name: Glean Shortcuts API
  slug: glean-shortcuts-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The summarize API from Glean — 1 operation(s) for summarize.
  name: Glean Summarize API
  slug: glean-summarize-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The tools API from Glean — 2 operation(s) for tools.
  name: Glean Tools API
  slug: glean-tools-api
- baseURL: https://{instance}-be.glean.com/rest/api/v1
  baseurl_source: declared
  description: The verification API from Glean — 3 operation(s) for verification.
  name: Glean Verification API
  slug: glean-verification-api
artifact_total: 48
collections:
- collection_type: open
  name: Glean Client REST activity API
  slug: open-glean-activity-api
- collection_type: open
  name: Glean Client REST activity agents API
  slug: open-glean-agents-api
- collection_type: open
  name: Glean Client REST activity announcements API
  slug: open-glean-announcements-api
- collection_type: open
  name: Glean Client REST activity answers API
  slug: open-glean-answers-api
- collection_type: open
  name: Glean Client REST activity chat API
  slug: open-glean-chat-api
- collection_type: open
  name: Glean Client REST activity collections API
  slug: open-glean-collections-api
- collection_type: open
  name: Glean Client REST activity documents API
  slug: open-glean-documents-api
- collection_type: open
  name: Glean Client REST activity governance API
  slug: open-glean-governance-api
- collection_type: open
  name: Glean Client REST activity insights API
  slug: open-glean-insights-api
- collection_type: open
  name: Glean Client REST activity people API
  slug: open-glean-people-api
- collection_type: open
  name: Glean Client REST activity pins API
  slug: open-glean-pins-api
- collection_type: open
  name: Glean Client REST activity search API
  slug: open-glean-search-api
- collection_type: open
  name: Glean Client REST activity shortcuts API
  slug: open-glean-shortcuts-api
- collection_type: open
  name: Glean Client REST activity summarize API
  slug: open-glean-summarize-api
- collection_type: open
  name: Glean Client REST activity tools API
  slug: open-glean-tools-api
- collection_type: open
  name: Glean Client REST activity verification API
  slug: open-glean-verification-api
- collection_type: open
  name: Glean Client REST API
  slug: open-glean
common:
- group: build
  href: https://artifacts.apis.io/glean/packages/glean-packages.yml
  title: ''
  type: SDKs
  url: packages/glean-packages.yml
- group: design
  href: https://artifacts.apis.io/glean/rules/glean-rules.yml
  title: ''
  type: Spectral
  url: rules/glean-rules.yml
- group: design
  href: https://artifacts.apis.io/glean/vocabulary/glean-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glean-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/glean/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/glean/changelog/glean-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/glean-changelog.yml
- group: design
  href: https://artifacts.apis.io/glean/conventions/glean-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glean-conventions.yml
- group: start
  href: https://artifacts.apis.io/glean/sandbox/glean-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/glean-sandbox.yml
- group: design
  href: https://artifacts.apis.io/glean/errors/glean-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glean-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glean/conformance/glean-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glean-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glean/llms/glean-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glean-llms.txt
- group: agent
  href: https://artifacts.apis.io/glean/mcp/glean-developer-docs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glean-developer-docs-mcp.yml
- group: auth
  href: https://artifacts.apis.io/glean/well-known/glean-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/glean-community-security.txt
- group: agent
  href: https://artifacts.apis.io/glean/well-known/glean-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glean-well-known.yml
- group: other
  href: https://artifacts.apis.io/glean/hosts/glean-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/glean-hosts.yml
- group: build
  href: https://artifacts.apis.io/glean/integrations/glean-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/glean-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/glean/vendors/glean-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/glean-vendors.yml
- group: build
  href: https://artifacts.apis.io/glean/packages/glean-packages.yml
  title: ''
  type: Packages
  url: packages/glean-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.glean.com/platform/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.glean.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.glean.com/api-info/client/getting-started/basic-usage
- group: operate
  href: https://artifacts.apis.io/glean/rate-limits/glean-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/glean-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/glean/finops/glean-finops.yml
  title: ''
  type: FinOps
  url: finops/glean-finops.yml
- group: commercial
  href: https://artifacts.apis.io/glean/plans/glean-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glean-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/glean/capabilities/glean-capability-edges.yml
  title: Glean Business Capability Map
  type: X-CapabilityMap
  url: capabilities/glean-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/glean/agentic-access/glean-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glean-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/glean/security/glean-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/glean-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/glean/security/glean-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glean-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glean/security/glean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glean-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/glean/authentication/glean-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glean-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.glean.com/
- group: other
  title: ''
  type: Developer
  url: https://developers.glean.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/gleanwork
- group: company
  title: ''
  type: Blog
  url: https://www.glean.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glean.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.glean.com/
- group: operate
  title: ''
  type: Support
  url: https://help.glean.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.glean.com/changelog
- group: build
  title: ''
  type: Integrations
  url: https://www.glean.com/connectors
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.glean.com/llms.txt
- group: other
  href: https://artifacts.apis.io/glean/compliance/glean-compliance.yml
  title: ''
  type: Attestations
  url: compliance/glean-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/glean-agent-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/claude-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/glean-plugins-vnext
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/pluginpack
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/cursor-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/codex-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/configure-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/mcp-server-tester
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/dev-tools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gleanwork/glean-mdm
created: '2026-05-23'
description: Glean is an enterprise AI platform that connects company knowledge, powers search, answers, and AI agents, and helps every team work faster. It integrates with a wide range of apps and data sources, providing unified search, generative answers, and autonomous agents grounded in enterprise knowledge. The platform offers Client, Indexing, Admin, and Activity APIs for developers and administrators.
finops:
- has_sources: false
  method: generated
  name: Glean Finops
  primary_unit: ''
  service_category: API
  slug: glean-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glean.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.glean.com over HTTP.
  name: Glean MCP Server
  slug: glean
- description: Remote MCP server at docs.glean.com over HTTP.
  name: Glean MCP Server
  slug: glean-2
modified: '2026-05-23'
name: Glean
nav: Providers
network: true
overview: 'Glean publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Activity API, Agents API, Announcements API, and 13 more. Tagged areas include Agents, Artificial Intelligence, Answers, Chat, and Connectors.


  The Glean catalog on APIs.io includes 1 Spectral governance ruleset.


  Glean''s developer surface includes changelog, sandbox, getting-started guide, authentication, GitHub presence, engineering blog, pricing, and 44 more developer resources.'
plans:
- name: Glean Plans Pricing
  plan_count: 0
  slug: glean-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Glean Rate Limits
  slug: glean-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Glean API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: glean-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 17.9
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.98
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 45.9
    discoverability: 86.7
    operational_transparency: 52.4
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/glean/glean-2026-06-20T181906.png
security:
- kind: authentication
  name: Glean Authentication
  slug: glean-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Glean Domain Security
  slug: glean-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Glean Vulnerability Disclosure
  slug: glean-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Glean Trust Center
  slug: glean-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: glean-create-collection-with-items
  slug: glean-create-collection-with-items
  url: https://artifacts.apis.io/glean/skills/glean-create-collection-with-items.md
- name: glean-list-and-call-tool
  slug: glean-list-and-call-tool
  url: https://artifacts.apis.io/glean/skills/glean-list-and-call-tool.md
- name: glean-lookup-person-photo
  slug: glean-lookup-person-photo
  url: https://artifacts.apis.io/glean/skills/glean-lookup-person-photo.md
- name: glean-run-agent
  slug: glean-run-agent
  url: https://artifacts.apis.io/glean/skills/glean-run-agent.md
slug: glean
tags:
- Agents
- Artificial Intelligence
- Answers
- Chat
- Connectors
- Enterprise Search
- Generative AI
- Indexing
- Knowledge
- RAG
- Search
- Work Assistant
- Knowledge Management
website: https://www.glean.com/
---
