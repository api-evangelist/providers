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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: EveryInfra Agentic Access
  operation_count: 68
  slug: everyinfra-com-agentic-access
  summary_line: 68 operations · 25 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  description: 'Your own account with an API key: balance, discount tier, rate limit, usage, calls, billing, and with write scopes keys, settings and webhooks'
  name: EveryInfra Account API
  slug: everyinfra-com-account-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 1
  description: OpenAI-compatible AI API, free for accounts that have topped up
  name: EveryInfra AI API
  slug: everyinfra-com-ai-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 2
  description: Health of every product; no API key needed
  name: EveryInfra Availability API
  slug: everyinfra-com-availability-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 1
  description: EverySolve — captcha solving, charged per successful solve
  name: EveryInfra Captcha API
  slug: everyinfra-com-captcha-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Discovery API from EveryInfra — 1 operation(s) for discovery.
  name: EveryInfra Discovery API
  slug: everyinfra-com-discovery-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Email API from EveryInfra — 9 operation(s) for email.
  name: EveryInfra Email API
  slug: everyinfra-com-email-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Marketplace API from EveryInfra — 5 operation(s) for marketplace.
  name: EveryInfra Marketplace API
  slug: everyinfra-com-marketplace-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Proxy API from EveryInfra — 3 operation(s) for proxy.
  name: EveryInfra Proxy API
  slug: everyinfra-com-proxy-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 1
  description: EverySearch — web retrieval across mechanism-distinct chains
  name: EveryInfra Search API
  slug: everyinfra-com-search-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 2
  description: The SMS API from EveryInfra — 8 operation(s) for sms.
  name: EveryInfra SMS API
  slug: everyinfra-com-sms-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  conformant_ops: 2
  description: Universal social & search endpoint
  name: EveryInfra Social API
  slug: everyinfra-com-social-api
- baseURL: https://api.everyinfra.com
  baseurl_source: declared
  description: Human support tickets opened with any API key; free
  name: EveryInfra Support API
  slug: everyinfra-com-support-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/everyinfra-com/capabilities/everyinfra-com-capability-edges.yml
  title: EveryInfra Business Capability Map
  type: CapabilityMap
  url: capabilities/everyinfra-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/everyinfra-com/agentic-access/everyinfra-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everyinfra-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/everyinfra-com/plans/everyinfra-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everyinfra-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/everyinfra-com/rules/everyinfra-com-rules.yml
  title: ''
  type: Spectral
  url: rules/everyinfra-com-rules.yml
- group: design
  href: https://artifacts.apis.io/everyinfra-com/vocabulary/everyinfra-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everyinfra-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everyinfra-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/everyinfra-com/authentication/everyinfra-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everyinfra-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/everyinfra-com/errors/everyinfra-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everyinfra-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everyinfra-com/conformance/everyinfra-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everyinfra-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/everyinfra-com/llms/everyinfra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everyinfra-com-llms.txt
- group: build
  href: https://artifacts.apis.io/everyinfra-com/mcp/everyinfra-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/everyinfra-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/everyinfra-com/mcp/everyinfra-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everyinfra-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/everyinfra-com/well-known/everyinfra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everyinfra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/everyinfra-com/hosts/everyinfra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everyinfra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/everyinfra-com/vendors/everyinfra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everyinfra-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/everyinfra-com/packages/everyinfra-com-packages.yml
  title: ''
  type: SDKs
  url: packages/everyinfra-com-packages.yml
- group: build
  href: https://artifacts.apis.io/everyinfra-com/packages/everyinfra-com-packages.yml
  title: ''
  type: Packages
  url: packages/everyinfra-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://everyinfra.com/products/search/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/everyinfra/analysis-skills/releases/download/v0.4.1/everyinfra-analysis-skills-v0.4.1.zip
- group: company
  title: ''
  type: Blog
  url: https://everyinfra.com/blog
- group: auth
  href: https://artifacts.apis.io/everyinfra-com/security/everyinfra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everyinfra-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/everyinfra-com/security/everyinfra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everyinfra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everyinfra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://everyinfra.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://everyinfra.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://everyinfra.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everyinfra.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everyinfra.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://everyinfra.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/everyinfra
- group: commercial
  href: https://artifacts.apis.io/everyinfra-com/terms/everyinfra-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everyinfra-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everyinfra-com/privacy/everyinfra-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everyinfra-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everyinfra-com/eligibility/everyinfra-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everyinfra-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/seo-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everyinfra-router-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everyinfra-research-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everydata-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everyai-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everysolve-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everysearch-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everyproxy-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everynumber-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everymail-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everyinfra-data-export-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/everyinfra-agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/everyinfra/jev-radar
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://everyinfra.com/.well-known/agent-skills/index.json
created: '2026-11-07'
description: AI 时代的基础设施平台:106 个平台、573 项数据能力，以及全网搜索、验证码识别和充值用户免费的 AI 接口。一把 API Key、一个钱包通吃 106 个平台、573 项能力；API、MCP、SDK 三种接入。提供统一的 API 接口，支持 REST 与 MCP，帮助开发者快速集成多平台数据。
image: https://everyinfra.com/brand/everyinfra-mark.svg
layout: provider
mcp_servers:
- description: Remote MCP server at everyinfra.com.
  name: EveryInfra MCP Server
  slug: everyinfra-com-mcp-yml
modified: '2026-11-07'
name: EveryInfra
nav: Providers
network: true
overview: 'EveryInfra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, AI API, Availability API, and 9 more. Tagged areas include Artificial Intelligence, Infrastructure, Data, and Platform.


  The EveryInfra catalog on APIs.io includes 1 Spectral governance ruleset.


  EveryInfra''s developer surface includes authentication, changelog, engineering blog, documentation, API reference, pricing, and 41 more developer resources.'
plans:
- name: EveryInfra Plans Pricing
  plan_count: 6
  slug: everyinfra-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: EveryInfra Rate Limits
  slug: everyinfra-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: EveryInfra API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 8
  slug: everyinfra-com-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.92
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 52.5
    developer_ergonomics: 43.5
    discoverability: 60.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EveryInfra Authentication
  slug: everyinfra-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EveryInfra Domain Security
  slug: everyinfra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search
  slug: everyinfra-com-search
slug: everyinfra-com
tags:
- Artificial Intelligence
- Infrastructure
- Data
- Platform
website: https://everyinfra.com/
---
