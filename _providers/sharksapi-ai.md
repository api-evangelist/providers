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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: SharksAPI.AI Agentic Access
  operation_count: 32
  slug: sharksapi-ai-agentic-access
  summary_line: 32 operations · 3 acting
api_count: 1
apis:
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Authentication API from SharksAPI.AI — 1 operation(s) for authentication.
  name: SharksAPI.AI Authentication API
  slug: sharksapi-ai-authentication-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Advertising API from SharksAPI.AI — 2 operation(s) for marketing - advertising.
  name: SharksAPI.AI Marketing - Advertising API
  slug: sharksapi-ai-marketing-advertising-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Brand Monitoring API from SharksAPI.AI — 2 operation(s) for marketing - brand monitoring.
  name: SharksAPI.AI Marketing - Brand Monitoring API
  slug: sharksapi-ai-marketing-brand-monitoring-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Email API from SharksAPI.AI — 2 operation(s) for marketing - email.
  name: SharksAPI.AI Marketing - Email API
  slug: sharksapi-ai-marketing-email-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Google Analytics API from SharksAPI.AI — 2 operation(s) for marketing - google analytics.
  name: SharksAPI.AI Marketing - Google Analytics API
  slug: sharksapi-ai-marketing-google-analytics-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Local SEO API from SharksAPI.AI — 3 operation(s) for marketing - local seo.
  name: SharksAPI.AI Marketing - Local SEO API
  slug: sharksapi-ai-marketing-local-seo-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Overview API from SharksAPI.AI — 1 operation(s) for marketing - overview.
  name: SharksAPI.AI Marketing - Overview API
  slug: sharksapi-ai-marketing-overview-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Search Console API from SharksAPI.AI — 6 operation(s) for marketing - search console.
  name: SharksAPI.AI Marketing - Search Console API
  slug: sharksapi-ai-marketing-search-console-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Social Media API from SharksAPI.AI — 10 operation(s) for marketing - social media.
  name: SharksAPI.AI Marketing - Social Media API
  slug: sharksapi-ai-marketing-social-media-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - Web Scraper API from SharksAPI.AI — 1 operation(s) for marketing - web scraper.
  name: SharksAPI.AI Marketing - Web Scraper API
  slug: sharksapi-ai-marketing-web-scraper-api
- baseURL: https://sharksapi.ai
  baseurl_source: declared
  description: The Marketing - WordPress API from SharksAPI.AI — 1 operation(s) for marketing - wordpress.
  name: SharksAPI.AI Marketing - WordPress API
  slug: sharksapi-ai-marketing-wordpress-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/sharksapi-ai/capabilities/sharksapi-ai-capability-edges.yml
  title: SharksAPI.AI Business Capability Map
  type: CapabilityMap
  url: capabilities/sharksapi-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sharksapi-ai/agentic-access/sharksapi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sharksapi-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sharksapi-ai/plans/sharksapi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharksapi-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sharksapi-ai/rules/sharksapi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sharksapi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sharksapi-ai/vocabulary/sharksapi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sharksapi-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sharksapi-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/sharksapi-ai/security/sharksapi-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sharksapi-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sharksapi-ai/errors/sharksapi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sharksapi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sharksapi-ai/conformance/sharksapi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharksapi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sharksapi-ai/llms/sharksapi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharksapi-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sharksapi-ai/a2a/sharksapi-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sharksapi-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sharksapi-ai/mcp/sharksapi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sharksapi-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sharksapi-ai/well-known/sharksapi-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sharksapi-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/sharksapi-ai/well-known/sharksapi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sharksapi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sharksapi-ai/hosts/sharksapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharksapi-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharksapi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharksapi.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sharksapi.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://sharksapi.ai/blog/category/guides
- group: company
  title: ''
  type: Blog
  url: https://sharksapi.ai/blog
- group: auth
  href: https://artifacts.apis.io/sharksapi-ai/authentication/sharksapi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sharksapi-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sharksapi-ai/security/sharksapi-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sharksapi-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sharksapi-ai/security/sharksapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharksapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharksapi.ai/
created: '2026-11-24'
description: SharksAPI.AI is an AI‑powered marketing platform built by Marketing Sharks OÜ in Estonia. It offers small and medium businesses a full digital‑agency team – a marketing director, SEO, Google Ads, Meta Ads, Google Maps specialists – all operating within the user’s own accounts. The platform provides AI agents, dashboards, approvals, spend limits and integrates with Claude, Gemini, Hermes and other LLMs. It aims to deliver agency‑level results at a fraction of traditional costs, with transparent data handling and a privacy‑first approach.
image: https://sharksapi.ai/images/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at sharksapi.ai requiring OAuth.
  name: SharksAPI.AI MCP Server
  slug: sharksapi-ai-mcp-yml
modified: '2026-11-24'
name: SharksAPI.AI
nav: Providers
network: true
overview: 'SharksAPI.AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Authentication API, Marketing - Advertising API, Marketing - Brand Monitoring API, and 8 more. Tagged areas include Company, Artificial Intelligence, Marketing, Automation, and Software-as-a-Service.


  The SharksAPI.AI catalog on APIs.io includes 1 Spectral governance ruleset.


  SharksAPI.AI''s developer surface includes pricing, documentation, engineering blog, authentication, and 20 more developer resources.'
plans:
- name: SharksAPI.AI Plans Pricing
  plan_count: 3
  slug: sharksapi-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SharksAPI.AI API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: sharksapi-ai-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.03
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 50.2
    developer_ergonomics: 29.5
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SharksAPI.AI Authentication
  slug: sharksapi-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SharksAPI.AI Domain Security
  slug: sharksapi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SharksAPI.AI Vulnerability Disclosure
  slug: sharksapi-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-current-user
  slug: sharksapi-ai-getCurrentUser
  url: https://artifacts.apis.io/sharksapi-ai/skills/sharksapi-ai-getCurrentUser.md
slug: sharksapi-ai
tags:
- Company
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
- Estonia
website: https://sharksapi.ai/
---
