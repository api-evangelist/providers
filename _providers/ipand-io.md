---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: iPand Agentic Access
  operation_count: 20
  slug: ipand-io-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets a third-party AI assistant read an organization's iPand data -- AI visibility, cited sources, prompts and recommendations -- read-only,
  name: iPand MCP Server
  slug: ipand-mcp
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The AI traffic (Google) API from iPand, for ai traffic (google).
  name: iPand AI traffic (Google) API
  slug: ipand-io-ai-traffic-google-api
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The Brands API from iPand, for brands.
  name: iPand Brands API
  slug: ipand-io-brands-api
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The Market API from iPand, for market.
  name: iPand Market API
  slug: ipand-io-market-api
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The Perception API from iPand, for perception.
  name: iPand Perception API
  slug: ipand-io-perception-api
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The Prompts API from iPand, for prompts.
  name: iPand Prompts API
  slug: ipand-io-prompts-api
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The Recommendations and tasks API from iPand, for recommendations and tasks.
  name: iPand Recommendations and tasks API
  slug: ipand-io-recommendations-and-tasks-api
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The Sources API from iPand, for sources.
  name: iPand Sources API
  slug: ipand-io-sources-api
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The Technical API from iPand, for technical.
  name: iPand Technical API
  slug: ipand-io-technical-api
- baseURL: https://api.ipand.io/v1
  baseurl_source: declared
  description: The Visibility API from iPand, for visibility.
  name: iPand Visibility API
  slug: ipand-io-visibility-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/ipand-io/mcp/ipand-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ipand-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ipand-io/agentic-access/ipand-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ipand-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ipand-io/rate-limits/ipand-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ipand-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ipand-io/plans/ipand-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipand-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ipand-io/rules/ipand-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ipand-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ipand-io/json-ld/ipand-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipand-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipand-io/vocabulary/ipand-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipand-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ipand-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ipand-io/data-model/ipand-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipand-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ipand-io/changelog/ipand-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ipand-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ipand-io/conventions/ipand-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ipand-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://ipand.io/public-api
- group: design
  href: https://artifacts.apis.io/ipand-io/lifecycle/ipand-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ipand-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ipand-io/errors/ipand-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ipand-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ipand-io/conformance/ipand-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipand-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipand-io/llms/ipand-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipand-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ipand-io/well-known/ipand-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ipand-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ipand-io/hosts/ipand-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ipand-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ipand-io/integrations/ipand-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ipand-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/ipand-io/authentication/ipand-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ipand-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ipand-io/security/ipand-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipand-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipand.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ipand.io/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://api.ipand.io/v1/docs
- group: company
  title: ''
  type: Blog
  url: https://ipand.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://ipand.io/whats-new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iPand-AI
- group: start
  title: ''
  type: Login
  url: https://app.ipand.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.ipand.io/sign-up?lang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://ipand.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://ipand.io/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipand.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipand.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ipand.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ipand.io/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://ipand.io/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://ipand.io/dpa
created: '2026-12-25'
description: iPand is a French online service, published by CODEVIUM SAS in Paris, that measures the visibility of a brand, product or business in the answers of AI assistants (ChatGPT, Gemini, Google AI Overviews, Google AI Mode, Microsoft Copilot, Perplexity), with cited sources, perception, competitors, technical analysis and GEO tasks. Its data is readable through a read-only REST API at api.ipand.io/v1 and a remote MCP server at mcp.ipand.io, sharing one monthly quota.
image: https://mcp.ipand.io/ipand-mcp-512.png
json_schemas:
- name: City
  property_count: 3
  slug: ipand-io-city
- name: Location
  property_count: 2
  slug: ipand-io-location
- name: Scope
  property_count: 8
  slug: ipand-io-scope
- name: TopBrand
  property_count: 3
  slug: ipand-io-top-brand
jsonld:
- class_count: 5
  name: Ipand Io Context
  property_count: 14
  slug: ipand-io-context
layout: provider
mcp_servers:
- description: 'Your iPand data in your AI assistant: AI visibility, cited sources, prompts and recommendations.'
  name: iPand MCP Server
  slug: io-ipand-mcp
modified: '2026-12-25'
name: iPand
nav: Providers
network: true
overview: 'iPand publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI traffic (Google) API, Brands API, Market API, and 7 more. Tagged areas include Company, AI Visibility, Generative Engine Optimization, SEO, and Brand Monitoring.


  The iPand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iPand''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, signup flow, pricing, and 30 more developer resources.'
plans:
- name: iPand Plans Pricing
  plan_count: 8
  slug: ipand-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 7
  name: iPand Rate Limits
  slug: ipand-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: iPand API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: ipand-io-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    base: 56.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.14
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 32.0
    discoverability: 76.7
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: iPand Authentication
  slug: ipand-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: iPand Domain Security
  slug: ipand-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: ipand-brand-visibility-report
  slug: ipand-io-brand-visibility-report
  url: https://artifacts.apis.io/ipand-io/skills/ipand-io-brand-visibility-report.md
- name: ipand-review-prompt-answers
  slug: ipand-io-review-prompt-answers
  url: https://artifacts.apis.io/ipand-io/skills/ipand-io-review-prompt-answers.md
slug: ipand-io
tags:
- Company
- AI Visibility
- Generative Engine Optimization
- SEO
- Brand Monitoring
- Analytics
- MCP
website: https://ipand.io/
---
