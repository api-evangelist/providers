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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: Spook Agentic Access
  operation_count: 63
  slug: tryspook-com-agentic-access
  summary_line: 63 operations · 58 acting
api_count: 1
apis:
- baseURL: https://www.tryspook.com
  baseurl_source: declared
  description: Account API-key-authenticated product actions
  name: Spook Agent API
  slug: tryspook-com-agent-api
- baseURL: https://www.tryspook.com
  baseurl_source: declared
  description: No-auth agent tools (domain teaser)
  name: Spook Agent Public API
  slug: tryspook-com-agent-public-api
- baseURL: https://www.tryspook.com
  baseurl_source: declared
  description: No-auth SEO utilities
  name: Spook Free Tools API
  slug: tryspook-com-free-tools-api
artifact_total: 12
asyncapis:
- description: ''
  name: Tryspook Com Webhooks
  slug: tryspook-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tryspook-com/capabilities/tryspook-com-capability-edges.yml
  title: Spook Business Capability Map
  type: CapabilityMap
  url: capabilities/tryspook-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tryspook-com/agentic-access/tryspook-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tryspook-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tryspook-com/plans/tryspook-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryspook-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tryspook-com/rules/tryspook-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tryspook-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tryspook-com/vocabulary/tryspook-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryspook-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tryspook-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tryspook-com/asyncapi/tryspook-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tryspook-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tryspook-com/errors/tryspook-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tryspook-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tryspook-com/conformance/tryspook-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryspook-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tryspook-com/llms/tryspook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryspook-com-llms.txt
- group: build
  href: https://artifacts.apis.io/tryspook-com/mcp/tryspook-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tryspook-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tryspook-com/mcp/tryspook-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tryspook-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tryspook-com/well-known/tryspook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryspook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryspook-com/hosts/tryspook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryspook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryspook-com/vendors/tryspook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryspook-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tryspook-com/authentication/tryspook-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryspook-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tryspook-com/security/tryspook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryspook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryspook.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tryspook.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tryspook.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.tryspook.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryspook.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryspook.com/terms
- group: design
  title: ''
  type: Webhooks
  url: https://www.tryspook.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tryspook.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.tryspook.com/contact
created: '2026-11-27'
description: Spook is an SEO autopilot platform that helps small websites and businesses increase organic traffic by automatically generating and publishing AI‑written articles. It integrates with Google Search Console and supports publishing to WordPress, Next.js sites, or via webhooks. Founded by independent developer Victor Kildahl in Denmark, Spook offers a free trial and a paid plan at $29 per month for up to 30 articles per site. The service emphasizes winnable queries, high‑quality content, and automated sitemap submission to improve search rankings.
image: https://www.tryspook.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.tryspook.com.
  name: Spook MCP Server
  slug: tryspook-com-mcp-yml
modified: '2026-11-27'
name: Spook
nav: Providers
network: true
overview: 'Spook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent API, Agent Public API, and Free Tools API. Tagged areas include SEO, Automation, Content, Artificial Intelligence, and Marketing.


  The Spook catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spook''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, and 20 more developer resources.'
plans:
- name: Spook Plans Pricing
  plan_count: 1
  slug: tryspook-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Spook API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: tryspook-com-rules
score:
  band: thin
  composite: 39.1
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
    base: 39.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.09
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 55.8
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
  name: Spook Authentication
  slug: tryspook-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spook Domain Security
  slug: tryspook-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: tryspook-com-generate-and-publish-article
  slug: tryspook-com-generate-and-publish-article
  url: https://artifacts.apis.io/tryspook-com/skills/tryspook-com-generate-and-publish-article.md
- name: tryspook-com-generate-meta-and-preview
  slug: tryspook-com-generate-meta-and-preview
  url: https://artifacts.apis.io/tryspook-com/skills/tryspook-com-generate-meta-and-preview.md
slug: tryspook-com
tags:
- SEO
- Automation
- Content
- Artificial Intelligence
- Marketing
- Small Business
website: https://tryspook.com/
---
