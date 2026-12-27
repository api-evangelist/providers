---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: partial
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 3
  name: Fetchai Agentic Access
  operation_count: 79
  slug: fetchai-agentic-access
  summary_line: 79 operations · 40 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://agentverse.ai
  baseurl_source: declared
  description: The Hosting v1 API from Fetchai, for hosting v1.
  name: Fetchai Hosting v1 API
  slug: fetchai-hosting-v1-api
- baseURL: https://agentverse.ai
  baseurl_source: declared
  description: The Hosting v2 API from Fetchai, for hosting v2.
  name: Fetchai Hosting v2 API
  slug: fetchai-hosting-v2-api
- description: The internal API from Fetchai, for internal.
  name: Fetchai Internal API
  slug: fetchai-internal-api
- description: The search API from Fetchai, for search.
  name: Fetchai Search API
  slug: fetchai-search-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/fetchai/capabilities/fetchai-capability-edges.yml
  title: Fetchai Business Capability Map
  type: CapabilityMap
  url: capabilities/fetchai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fetchai/agentic-access/fetchai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fetchai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fetchai/rate-limits/fetchai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fetchai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fetchai/rules/fetchai-rules.yml
  title: ''
  type: Spectral
  url: rules/fetchai-rules.yml
- group: design
  href: https://artifacts.apis.io/fetchai/json-ld/fetchai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fetchai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fetchai/vocabulary/fetchai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fetchai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fetchai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fetchai/data-model/fetchai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fetchai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fetchai/errors/fetchai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fetchai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fetchai/conformance/fetchai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetchai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetchai/llms/fetchai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetchai-llms.txt
- group: other
  href: https://artifacts.apis.io/fetchai/a2a/fetchai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fetchai-a2a.yml
- group: other
  href: https://artifacts.apis.io/fetchai/hosts/fetchai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fetchai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetchai/vendors/fetchai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fetchai-vendors.yml
- group: build
  href: https://artifacts.apis.io/fetchai/packages/fetchai-packages.yml
  title: ''
  type: SDKs
  url: packages/fetchai-packages.yml
- group: build
  href: https://artifacts.apis.io/fetchai/packages/fetchai-packages.yml
  title: ''
  type: Packages
  url: packages/fetchai-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://innovationlab.fetch.ai/news
- group: start
  title: ''
  type: GettingStarted
  url: https://network.fetch.ai/docs/guides/asi-wallet/asi-wallet-hardware-connection-guide
- group: auth
  href: https://artifacts.apis.io/fetchai/authentication/fetchai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fetchai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fetchai/security/fetchai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetchai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fetch.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.fetch.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.fetch.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fetchai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fetch.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fetch.ai/privacy-policy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fetchai/agentverse-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fetchai/innovation-lab-examples
created: '2026-12-01'
description: Fetch.ai is a decentralized machine learning network that enables autonomous agents to discover, negotiate, and execute tasks across a secure, scalable blockchain infrastructure. The platform provides tools for developers to build AI-powered agents that can interact with data sources, services, and other agents, fostering a marketplace for intelligent automation. Fetch.ai focuses on creating a robust ecosystem for multi-agent systems, supporting use cases in finance, supply chain, IoT, and more, while emphasizing privacy, security, and open standards.
image: https://fetch.ai/Images/Logo.png
json_schemas:
- name: AgentV1
  property_count: 16
  slug: fetchai-agent-v1
- name: AgentV2
  property_count: 9
  slug: fetchai-agent-v2
- name: Envelope
  property_count: 10
  slug: fetchai-envelope
- name: NewAgent
  property_count: 5
  slug: fetchai-new-agent
- name: PublicAgentV1
  property_count: 13
  slug: fetchai-public-agent-v1
- name: UpdateAgent
  property_count: 4
  slug: fetchai-update-agent
jsonld:
- class_count: 50
  name: Fetchai Context
  property_count: 105
  slug: fetchai-context
layout: provider
modified: '2026-12-01'
name: Fetchai
nav: Providers
network: true
overview: 'Fetchai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Hosting v1 API, Hosting v2 API, Internal API, and 1 more. Tagged areas include Company, Artificial Intelligence, Blockchain, Decentralized, and Autonomous Agents.


  The Fetchai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fetchai''s developer surface includes getting-started guide, authentication, documentation, engineering blog, and 24 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 1
  name: Fetchai Rate Limits
  slug: fetchai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Fetchai API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: fetchai-rules
scopes:
- name: Fetchai Scopes
  scope_count: 0
  slug: fetchai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fetchai Authentication
  slug: fetchai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Fetchai Domain Security
  slug: fetchai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: fetchai-create-and-start-hosted-agent
  slug: fetchai-create-and-start-hosted-agent
  url: https://artifacts.apis.io/fetchai/skills/fetchai-create-and-start-hosted-agent.md
- name: fetchai-create-and-update-user-agent
  slug: fetchai-create-and-update-user-agent
  url: https://artifacts.apis.io/fetchai/skills/fetchai-create-and-update-user-agent.md
- name: fetchai-search-agents
  slug: fetchai-search-agents
  url: https://artifacts.apis.io/fetchai/skills/fetchai-search-agents.md
slug: fetchai
tags:
- Company
- Artificial Intelligence
- Blockchain
- Decentralized
- Autonomous Agents
website: https://www.fetch.ai
---
