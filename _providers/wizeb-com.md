---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: WizeB Agentic Access
  operation_count: 2
  slug: wizeb-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://wizeb.com
  baseurl_source: declared
  description: The Index API from WizeB, for index.
  name: WizeB Index API
  slug: wizeb-com-index-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/wizeb-com/agentic-access/wizeb-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wizeb-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wizeb-com/rules/wizeb-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wizeb-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/wizeb-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wizeb-com/errors/wizeb-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wizeb-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wizeb-com/conformance/wizeb-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wizeb-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wizeb-com/llms/wizeb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wizeb-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wizeb-com/mcp/wizeb-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wizeb-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/wizeb-com/hosts/wizeb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wizeb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wizeb-com/vendors/wizeb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wizeb-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wizeb.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wizeb.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rahnas
- group: company
  title: ''
  type: Blog
  url: https://wizeb.com/blog
- group: auth
  href: https://artifacts.apis.io/wizeb-com/authentication/wizeb-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wizeb-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wizeb-com/security/wizeb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wizeb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wizeb.com/
created: '2026-11-28'
description: WizeB provides custom AI agents and automation solutions for businesses, integrating intelligent agents into CRM, workflow automation pipelines, voice AI, document processing, and web/mobile development. Their platform enables AI-driven lead qualification, automated task routing, and AI-powered analytics, targeting enterprises seeking to enhance efficiency and customer engagement through AI.
image: https://wizeb.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at wizeb.com.
  name: WizeB MCP Server
  slug: wizeb-com-mcp-yml
modified: '2026-11-28'
name: WizeB
nav: Providers
network: true
overview: 'WizeB publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Index API. Tagged areas include Artificial Intelligence, Automation, Business, CRM, and Voice.


  The WizeB catalog on APIs.io includes 1 Spectral governance ruleset.


  WizeB''s developer surface includes engineering blog, authentication, and 14 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: WizeB API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: wizeb-com-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WizeB Authentication
  slug: wizeb-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WizeB Domain Security
  slug: wizeb-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: wizeb-com-buy-enhanced-index-report
  slug: wizeb-com-buy-enhanced-index-report
  url: https://artifacts.apis.io/wizeb-com/skills/wizeb-com-buy-enhanced-index-report.md
slug: wizeb-com
tags:
- Artificial Intelligence
- Automation
- Business
- CRM
- Voice
website: https://wizeb.com/
---
