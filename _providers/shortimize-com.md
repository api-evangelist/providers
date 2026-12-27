---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 6
  name: Shortimize Agentic Access
  operation_count: 35
  slug: shortimize-com-agentic-access
  summary_line: 35 operations · 20 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.shortimize.com
  baseurl_source: declared
  description: Manage and track social media accounts
  name: Shortimize Account Management API
  slug: shortimize-com-account-management-api
- baseURL: https://api.shortimize.com
  baseurl_source: declared
  description: API authentication and validation
  name: Shortimize Authentication API
  slug: shortimize-com-authentication-api
- baseURL: https://api.shortimize.com
  baseurl_source: declared
  description: Organize accounts and videos into collections
  name: Shortimize Collection Management API
  slug: shortimize-com-collection-management-api
- baseURL: https://api.shortimize.com
  baseurl_source: declared
  description: Refresh and update tracked data
  name: Shortimize Data Operations API
  slug: shortimize-com-data-operations-api
- baseURL: https://api.shortimize.com
  baseurl_source: declared
  description: MCP server and integration endpoints
  name: Shortimize Integration API
  slug: shortimize-com-integration-api
- baseURL: https://api.shortimize.com
  baseurl_source: declared
  description: Organisation-wide metrics and historical data
  name: Shortimize Organisation Management API
  slug: shortimize-com-organisation-management-api
- baseURL: https://api.shortimize.com
  baseurl_source: declared
  description: Get aggregated statistics and counts
  name: Shortimize Statistics API
  slug: shortimize-com-statistics-api
- baseURL: https://api.shortimize.com
  baseurl_source: declared
  description: Manage and track video content
  name: Shortimize Video Management API
  slug: shortimize-com-video-management-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/shortimize-com/agentic-access/shortimize-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shortimize-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shortimize-com/plans/shortimize-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shortimize-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shortimize-com/rules/shortimize-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shortimize-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shortimize-com/vocabulary/shortimize-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shortimize-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shortimize-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/shortimize-com/authentication/shortimize-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shortimize-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shortimize-com/errors/shortimize-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shortimize-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shortimize-com/conformance/shortimize-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shortimize-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shortimize-com/llms/shortimize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shortimize-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shortimize-com/mcp/shortimize-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shortimize-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/shortimize-com/hosts/shortimize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shortimize-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shortimize-com/vendors/shortimize-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shortimize-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shortimize.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shortimize.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shortimize.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.shortimize.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shortimize.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shortimize.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.shortimize.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shortimize.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/shortimize-com/security/shortimize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortimize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shortimize.com/
created: '2026-11-24'
description: Shortimize provides a unified dashboard for tracking and analyzing short-form video performance across major platforms such as TikTok, Instagram, YouTube, Facebook, Snapchat, and Twitter. It offers real-time analytics, AI-powered insights, and tools for creators, agencies, and brands to scale their video content, monitor cross‑platform metrics, and discover viral trends. The platform aims to simplify video marketing and optimize audience engagement through comprehensive data visualizations and actionable recommendations.
image: https://shortimize.com/meta.webp
layout: provider
mcp_servers:
- description: Remote MCP server at api.shortimize.com.
  name: Shortimize MCP Server
  slug: shortimize-com-mcp-yml
modified: '2026-11-24'
name: Shortimize
nav: Providers
network: true
overview: 'Shortimize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account Management API, Authentication API, Collection Management API, and 5 more. Tagged areas include Video Analytics, Marketing, Social Media, Software-as-a-Service, and Dashboards.


  The Shortimize catalog on APIs.io includes 1 Spectral governance ruleset.


  Shortimize''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 16 more developer resources.'
plans:
- name: Shortimize Plans Pricing
  plan_count: 2
  slug: shortimize-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Shortimize API Rules
  rule_count: 45
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 9
  slug: shortimize-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Shortimize Authentication
  slug: shortimize-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Shortimize Domain Security
  slug: shortimize-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: shortimize-com-track-and-retrieve-video
  slug: shortimize-com-track-and-retrieve-video
  url: https://artifacts.apis.io/shortimize-com/skills/shortimize-com-track-and-retrieve-video.md
slug: shortimize-com
tags:
- Video Analytics
- Marketing
- Social Media
- Software-as-a-Service
- Dashboards
website: https://www.shortimize.com/
---
