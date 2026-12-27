---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AutoRFP.ai Agentic Access
  operation_count: 15
  slug: autorfp-ai-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 1
apis:
- baseURL: https://autorfp.ai
  baseurl_source: declared
  description: Public machine-readable resources for agents and API clients.
  name: AutoRFP.ai Discovery API
  slug: autorfp-ai-discovery-api
- baseURL: https://autorfp.ai
  baseurl_source: declared
  description: The authenticated AutoRFP.ai Model Context Protocol endpoint.
  name: AutoRFP.ai MCP API
  slug: autorfp-ai-mcp-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/autorfp-ai/capabilities/autorfp-ai-capability-edges.yml
  title: AutoRFP.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/autorfp-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autorfp-ai/agentic-access/autorfp-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autorfp-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/autorfp-ai/plans/autorfp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autorfp-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autorfp-ai/rules/autorfp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/autorfp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/autorfp-ai/json-ld/autorfp-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autorfp-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/autorfp-ai/vocabulary/autorfp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autorfp-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/autorfp-ai/data-model/autorfp-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autorfp-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://autorfp.ai/trust
- group: design
  href: https://artifacts.apis.io/autorfp-ai/errors/autorfp-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autorfp-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autorfp-ai/conformance/autorfp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autorfp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autorfp-ai/llms/autorfp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autorfp-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/autorfp-ai/well-known/autorfp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autorfp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/autorfp-ai/hosts/autorfp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autorfp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/autorfp-ai/vendors/autorfp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autorfp-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://autorfp.ai/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autorfp.ai/legal/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://autorfp.ai/skills/customer-brief-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AutoRFP
- group: auth
  href: https://artifacts.apis.io/autorfp-ai/scopes/autorfp-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autorfp-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/autorfp-ai/authentication/autorfp-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autorfp-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autorfp-ai/security/autorfp-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autorfp-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/autorfp-ai/security/autorfp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autorfp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autorfp.ai
- group: docs
  title: ''
  type: Documentation
  url: https://autorfp.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://autorfp.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://autorfp.ai/pricing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/autorfp/rfp-response-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/autorfp/bid-manager-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/autorfp/autorfp-ai-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/autorfp/mcp
created: '2026-12-02'
description: AutoRFP.ai provides an AI‑powered platform that automates the creation of responses to public tenders, security questionnaires, and due‑diligence questionnaires (DDQs). Teams across sales, bid‑management, compliance, and investor relations can feed approved content into the system, which then generates draft answers, cites sources, and routes unresolved items to human reviewers. The service integrates with major AI assistants such as Claude, ChatGPT, and Copilot via an MCP server, and offers a web portal with features like opportunity search, go/no‑go qualification, response generation, content management, collaboration, project tracking, and reporting. AutoRFP.ai serves SaaS, fintech, financial services, asset management, and other industries, promising higher win rates and significant time savings.
image: https://autorfp.ai/_astro/og-default.BZGnkr71_2iBuH2.jpg
json_schemas:
- name: AgentResources
  property_count: 9
  slug: autorfp-ai-agent-resources
- name: JsonRpcRequest
  property_count: 4
  slug: autorfp-ai-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: autorfp-ai-json-rpc-response
- name: McpDiscovery
  property_count: 7
  slug: autorfp-ai-mcp-discovery
- name: SiteIdentity
  property_count: 12
  slug: autorfp-ai-site-identity
jsonld:
- class_count: 7
  name: Autorfp Ai Context
  property_count: 26
  slug: autorfp-ai-context
layout: provider
modified: '2026-12-02'
name: AutoRFP.ai
nav: Providers
network: true
overview: 'AutoRFP.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and MCP API. Tagged areas include Company, Artificial Intelligence, RFP, Automation, and Software-as-a-Service.


  The AutoRFP.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AutoRFP.ai''s developer surface includes getting-started guide, authentication, documentation, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: AutoRFP.ai Plans Pricing
  plan_count: 8
  slug: autorfp-ai-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: AutoRFP.ai API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: autorfp-ai-rules
scopes:
- name: AutoRFP.ai Scopes
  scope_count: 6
  slug: autorfp-ai-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.64
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/autorfp-ai/autorfp-ai-2026-12-08T193422.png
security:
- kind: authentication
  name: AutoRFP.ai Authentication
  slug: autorfp-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: AutoRFP.ai Domain Security
  slug: autorfp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AutoRFP.ai Trust Center
  slug: autorfp-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: autorfp-ai
tags:
- Company
- Artificial Intelligence
- RFP
- Automation
- Software-as-a-Service
- Fintech
website: https://autorfp.ai
---
