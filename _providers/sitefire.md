---
access_model:
  confidence: high
  label: Paid with free trial
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://sitefire.ai/pricing
  - https://sitefire.ai/docs/quick-start.md
  trial: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Sitefire Agentic Access
  operation_count: 2
  slug: sitefire-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://sitefire.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Book Demo API from Sitefire — 2 operation(s) for book demo.
  name: Sitefire Book Demo API
  phrasing_intents:
  - id: getBookDemoSlots
    intent: List available demo slots
    question: Which product demo slots are still free for a given date?
  - id: bookDemo
    intent: Book a demo slot
    question: How do I book a product demo for a specific time?
  phrasing_ops: 2
  slug: sitefire-book-demo-api
artifact_total: 16
collections:
- collection_type: open
  name: Sitefire Book-a-Demo Book Demo API
  slug: open-sitefire-book-demo-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://sitefire.ai/feed.xml
- group: agent
  href: https://artifacts.apis.io/sitefire/agentic-access/sitefire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sitefire-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/sitefire/mcp/sitefire-mcp.yml
  title: Sitefire MCP (Spark)
  type: MCPServer
  url: mcp/sitefire-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sitefire/skills/_index.yml
  title: Sitefire Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sitefire/llms/sitefire-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/sitefire-llms.txt
- group: operate
  href: https://artifacts.apis.io/sitefire/changelog/sitefire-changelog.yml
  title: Product updates
  type: ChangeLog
  url: changelog/sitefire-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sitefire/security/sitefire-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/sitefire-domain-security.yml
- group: docs
  title: Documentation
  type: Documentation
  url: https://sitefire.ai/docs/index.md
- group: start
  title: Quick Start
  type: Quickstart
  url: https://sitefire.ai/docs/quick-start.md
- group: company
  title: Blog
  type: Blog
  url: https://sitefire.ai/blog
- group: commercial
  title: Pricing
  type: Pricing
  url: https://sitefire.ai/pricing
- group: start
  title: Sign Up
  type: SignUp
  url: https://app.sitefire.ai/signup
- group: start
  title: Login
  type: Login
  url: https://app.sitefire.ai/login
- group: commercial
  title: Terms
  type: TermsOfService
  url: https://sitefire.ai/terms
- group: commercial
  title: Data Privacy
  type: PrivacyPolicy
  url: https://sitefire.ai/data-privacy
- group: operate
  title: Support
  type: Support
  url: mailto:support@sitefire.ai
- group: build
  title: GitHub
  type: GitHubOrganization
  url: https://github.com/sitefire-ai
- group: company
  title: Website
  type: Website
  url: https://sitefire.ai
- group: build
  href: https://artifacts.apis.io/sitefire/mcp/sitefire-tool-crosswalk.yml
  title: MCP tool / REST operation crosswalk
  type: ToolCrosswalk
  url: mcp/sitefire-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/sitefire/authentication/sitefire-authentication.yml
  title: Authentication profile
  type: Authentication
  url: authentication/sitefire-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sitefire/scopes/sitefire-scopes.yml
  title: OAuth scopes (MCP)
  type: OAuthScopes
  url: scopes/sitefire-scopes.yml
- group: design
  href: https://artifacts.apis.io/sitefire/conventions/sitefire-conventions.yml
  title: API conventions
  type: Conventions
  url: conventions/sitefire-conventions.yml
- group: design
  href: https://artifacts.apis.io/sitefire/errors/sitefire-problem-types.yml
  title: Error catalog
  type: ErrorCatalog
  url: errors/sitefire-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sitefire/lifecycle/sitefire-lifecycle.yml
  title: Lifecycle and availability
  type: Lifecycle
  url: lifecycle/sitefire-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sitefire/conformance/sitefire-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/sitefire-conformance.yml
- group: auth
  title: GDPR and DPA compliance statement
  type: Compliance
  url: https://sitefire.ai/data-privacy
- group: design
  href: https://artifacts.apis.io/sitefire/data-model/sitefire-data-model.yml
  title: Data model
  type: DataModel
  url: data-model/sitefire-data-model.yml
- group: build
  href: https://artifacts.apis.io/sitefire/packages/sitefire-packages.yml
  title: Packages
  type: Packages
  url: packages/sitefire-packages.yml
- group: commercial
  href: https://artifacts.apis.io/sitefire/plans/sitefire-plans-pricing.yml
  title: Plans and pricing
  type: Plans
  url: plans/sitefire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sitefire/rate-limits/sitefire-rate-limits.yml
  title: Quotas and rate limits
  type: RateLimits
  url: rate-limits/sitefire-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/sitefire/well-known/sitefire-robots.txt
  title: Content-Signal AI usage preferences
  type: ContentSignal
  url: well-known/sitefire-robots.txt
- group: commercial
  href: https://artifacts.apis.io/sitefire/terms/sitefire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sitefire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sitefire/privacy/sitefire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sitefire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sitefire/compliance/sitefire-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sitefire-compliance.yml
- group: other
  href: https://artifacts.apis.io/sitefire/eligibility/sitefire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sitefire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sitefire/ai-preferences/sitefire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sitefire-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sitefire/data-license/sitefire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sitefire-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sitefire-ai/slop-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sitefire-ai/skills
created: '2026-07-17'
description: Sitefire is a Generative Engine Optimization (GEO) platform — the marketing suite for the agentic web and a self-described System of Record for AI visibility. It monitors how AI models (ChatGPT, Gemini, Perplexity, DeepSeek, Google AI Mode and AI Overviews) mention and cite a brand across tracked topics, diagnoses why content is or isn't cited using its 4C content classification, and generates actionable briefings plus AI-optimized articles that publish directly to CMS platforms such as Webflow and Framer. Sitefire connects to analytics (GA4, Cloudflare, AWS CloudFront) to measure AI referral and crawler traffic, and exposes its data and content workflows to AI agents through an official hosted MCP server (Spark) and a published Agent Skills bundle. A small public, unauthenticated REST API books product demos. Sitefire is a Y Combinator (W2026) company.
finops:
- has_sources: true
  method: derived
  name: Sitefire Finops
  primary_unit: subscription
  service_category: ''
  slug: sitefire-finops
  template: false
image: https://sitefire.ai/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.sitefire.ai over HTTP requiring OAuth; 10 tools listed.
  name: Sitefire MCP (Spark)
  slug: sitefire
modified: '2026-10-06'
name: Sitefire
nav: Providers
network: true
overview: 'Sitefire publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Book Demo API. Tagged areas include Company, Generative Engine Optimization, AI Visibility, Marketing, and SEO.


  The Sitefire catalog on APIs.io includes 1 Spectral governance ruleset.


  Sitefire''s developer surface includes changelog, documentation, quickstart, engineering blog, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: Sitefire Plans Pricing
  plan_count: 3
  slug: sitefire-plans-pricing
- name: Sitefire Price Estimates
  plan_count: 0
  slug: sitefire-price-estimates
random_paper: 19
rate_limits:
- limit_count: 8
  name: Sitefire Rate Limits
  slug: sitefire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Sitefire API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: sitefire-rules
scopes:
- name: Sitefire Scopes
  scope_count: 5
  slug: sitefire-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 15.1
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.14
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sitefire/sitefire-2026-08-17T081906.png
security:
- kind: authentication
  name: Sitefire Authentication
  slug: sitefire-authentication
  summary_line: oauth2/none · 2 schemes
- kind: domain-security
  name: Sitefire Domain Security
  slug: sitefire-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: sitefire-actions
  slug: sitefire-actions
  url: https://artifacts.apis.io/sitefire/skills/sitefire-actions.md
- name: sitefire-discover
  slug: sitefire-discover
  url: https://artifacts.apis.io/sitefire/skills/sitefire-discover.md
- name: sitefire
  slug: sitefire-product-knowledge
  url: https://artifacts.apis.io/sitefire/skills/sitefire-product-knowledge.md
- name: sitefire-write-all
  slug: sitefire-write-all
  url: https://artifacts.apis.io/sitefire/skills/sitefire-write-all.md
slug: sitefire
tags:
- Company
- Generative Engine Optimization
- AI Visibility
- Marketing
- SEO
- Analytics
- Artificial Intelligence
- Content Generation
- MCP
- Agents
website: https://sitefire.ai
---
