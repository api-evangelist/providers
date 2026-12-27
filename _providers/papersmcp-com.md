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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Papers MCP Agentic Access
  operation_count: 20
  slug: papersmcp-com-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://papersmcp.com
  baseurl_source: declared
  description: 'Biomedicine: Clinical trials, drugs, medical literature and compounds.'
  name: Papers MCP Biomed API
  slug: papersmcp-com-biomed-api
- baseURL: https://papersmcp.com
  baseurl_source: declared
  description: 'Feedback: Report problems or ask for new data.'
  name: Papers MCP Feedback API
  slug: papersmcp-com-feedback-api
- baseURL: https://papersmcp.com
  baseurl_source: declared
  description: 'Papers: Academic papers, with authors, abstracts, citations and free full text when it exists.'
  name: Papers MCP Papers API
  slug: papersmcp-com-papers-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/papersmcp-com/agentic-access/papersmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/papersmcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/papersmcp-com/plans/papersmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/papersmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/papersmcp-com/rules/papersmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/papersmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/papersmcp-com/json-ld/papersmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/papersmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/papersmcp-com/vocabulary/papersmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/papersmcp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/papersmcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/papersmcp-com/data-model/papersmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/papersmcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/papersmcp-com/security/papersmcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/papersmcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/papersmcp-com/errors/papersmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/papersmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/papersmcp-com/conformance/papersmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/papersmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/papersmcp-com/llms/papersmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/papersmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/papersmcp-com/mcp/papersmcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/papersmcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/papersmcp-com/well-known/papersmcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/papersmcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/papersmcp-com/well-known/papersmcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/papersmcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/papersmcp-com/well-known/papersmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/papersmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/papersmcp-com/hosts/papersmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/papersmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/papersmcp-com/vendors/papersmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/papersmcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://papersmcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://papersmcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://papersmcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://papersmcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://papersmcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://papersmcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://papersmcp.com/connect
- group: auth
  href: https://artifacts.apis.io/papersmcp-com/authentication/papersmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/papersmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/papersmcp-com/security/papersmcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/papersmcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/papersmcp-com/security/papersmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papersmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://papersmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://papersmcp.com/docs
created: '2026-12-16'
description: Papers MCP provides a research papers API and MCP server for AI agents, offering academic papers across all fields with authors, venues, citation counts, references, and citing papers, plus medical journal articles with abstracts and open-access text. Users can access data via a REST API or MCP protocol, with free tier credits and paid options. The service supports integration with AI assistants like Claude, ChatGPT, and development tools, enabling seamless literature retrieval for researchers, students, librarians, and developers.
image: https://papersmcp.com/icon.png
jsonld:
- class_count: 1
  name: Papersmcp Com Context
  property_count: 6
  slug: papersmcp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at papersmcp.com requiring an API key.
  name: Papers MCP MCP Server
  slug: papersmcp-com-mcp-yml
modified: '2026-12-16'
name: Papers MCP
nav: Providers
network: true
overview: 'Papers MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Biomed API, Feedback API, and Papers API. Tagged areas include Research, Academic, Artificial Intelligence, and Data.


  The Papers MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Papers MCP''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, and 24 more developer resources.'
plans:
- name: Papers MCP Plans Pricing
  plan_count: 5
  slug: papersmcp-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Papers MCP API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: papersmcp-com-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 18.4
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 41.2
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Papers MCP Authentication
  slug: papersmcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Papers MCP Domain Security
  slug: papersmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Papers MCP Vulnerability Disclosure
  slug: papersmcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: papers-mcp-tools
  slug: papersmcp-com-tools_skill
  url: https://artifacts.apis.io/papersmcp-com/skills/papersmcp-com-tools_skill.md
slug: papersmcp-com
tags:
- Research
- Academic
- Artificial Intelligence
- Data
website: https://papersmcp.com/
---
