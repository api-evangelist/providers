---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Comunicate.eu Agentic Access
  operation_count: 39
  slug: comunicate-eu-agentic-access
  summary_line: 39 operations · 12 acting
api_count: 2
apis:
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  conformant_ops: 3
  description: 'Seven routes that work with no key at all: the network’s niches, one niche with sample publications, catalogue search, the budget plan, the catalogue figures, the market statistics and the campaign ty'
  name: Comunicate.eu Public catalogue API
  slug: comunicate-eu-public-catalogue-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: A publication ties an article to a publisher site. It is the only place in the API that spends credits or money.
  name: Comunicate.eu Publications API
  slug: comunicate-eu-publications-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: 'The API starts no generation. You place an order, we see it, we write it or decline it with a reason, and you learn the outcome the same way. The reason is simple: a key runs inside a script and can a'
  name: Comunicate.eu Writing orders API
  slug: comunicate-eu-writing-orders-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: 'An article enters the platform four ways: written by you as HTML, imported from a document, taken from a Drive folder, or written by the platform from a brief. All produce the same thing — a draft tha'
  name: Comunicate.eu Articles API
  slug: comunicate-eu-articles-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: The Balance and reports API from Comunicate.eu — 3 operation(s) for balance and reports.
  name: Comunicate.eu Balance and reports API
  slug: comunicate-eu-balance-and-reports-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: Grouping articles and publications by client or project. The equivalent of "projects" on other platforms.
  name: Comunicate.eu Campaigns API
  slug: comunicate-eu-campaigns-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: Which publications exist, what each campaign type costs, and whether your packages cover them.
  name: Comunicate.eu Catalogue API
  slug: comunicate-eu-catalogue-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: 'What can be said about an article without calling any model: the SEO analysis and the campaign-type fit. Both are rule-based, so they cost nothing, are not rate-limited, and give the same answer every'
  name: Comunicate.eu Checks API
  slug: comunicate-eu-checks-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: 'A full check of a domain: PageSpeed on mobile and desktop with every category, real Chrome field data, Safe Browsing, and — when we have access to the property — Search Console.'
  name: Comunicate.eu Domain audit API
  slug: comunicate-eu-domain-audit-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: 'The first call of any integration: who the key is and what it may do. This is also where you see whether the organisation enabled "AI assistants may order and publish" — the switch that decides what a'
  name: Comunicate.eu Key and permissions API
  slug: comunicate-eu-key-and-permissions-api
- baseURL: https://app.comunicate.eu/api/v1
  baseurl_source: declared
  description: The Media API from Comunicate.eu — 1 operation(s) for media.
  name: Comunicate.eu Media API
  slug: comunicate-eu-media-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/comunicate-eu/capabilities/comunicate-eu-capability-edges.yml
  title: Comunicate.eu Business Capability Map
  type: CapabilityMap
  url: capabilities/comunicate-eu-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/comunicate-eu/security/comunicate-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/comunicate-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comunicate-eu/well-known/comunicate-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comunicate-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/comunicate-eu/well-known/comunicate-eu-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comunicate-eu-app-security.txt
- group: docs
  title: ''
  type: APIReference
  url: https://comunicate.eu/llms.txt
- group: auth
  href: https://artifacts.apis.io/comunicate-eu/security/comunicate-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comunicate-eu-vulnerability-disclosure.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://comunicate.eu/apis.json
- group: other
  title: ''
  type: X-APICatalog
  url: https://comunicate.eu/.well-known/api-catalog
- group: other
  title: ''
  type: X-UCP
  url: https://comunicate.eu/.well-known/ucp.json
- group: other
  title: ''
  type: X-ContentSignals
  url: https://comunicate.eu/robots.txt
- group: auth
  title: ''
  type: X-AuthMD
  url: https://comunicate.eu/auth.md
- group: agent
  title: ''
  type: X-AgentSkillsIndex
  url: https://comunicate.eu/.well-known/agent-skills/index.json
- group: auth
  title: ''
  type: SecurityTxt
  url: https://comunicate.eu/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/comunicate-eu/agentic-access/comunicate-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comunicate-eu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/comunicate-eu/rate-limits/comunicate-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comunicate-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/comunicate-eu/plans/comunicate-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comunicate-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/comunicate-eu/rules/comunicate-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/comunicate-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/comunicate-eu/vocabulary/comunicate-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comunicate-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/comunicate-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/comunicate-eu/conventions/comunicate-eu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/comunicate-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/comunicate-eu/conventions/comunicate-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comunicate-eu-conventions.yml
- group: operate
  href: https://artifacts.apis.io/comunicate-eu/lifecycle/comunicate-eu-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/comunicate-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comunicate-eu/lifecycle/comunicate-eu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comunicate-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comunicate-eu/errors/comunicate-eu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/comunicate-eu-error-codes.yml
- group: design
  href: https://artifacts.apis.io/comunicate-eu/errors/comunicate-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/comunicate-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/comunicate-eu/conformance/comunicate-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comunicate-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/comunicate-eu/llms/comunicate-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comunicate-eu-llms.txt
- group: build
  href: https://artifacts.apis.io/comunicate-eu/mcp/comunicate-eu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/comunicate-eu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/comunicate-eu/mcp/comunicate-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comunicate-eu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/comunicate-eu/well-known/comunicate-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comunicate-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/comunicate-eu/hosts/comunicate-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comunicate-eu-hosts.yml
- group: build
  href: https://artifacts.apis.io/comunicate-eu/integrations/comunicate-eu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comunicate-eu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/comunicate-eu/vendors/comunicate-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comunicate-eu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/comunicate-eu/authentication/comunicate-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comunicate-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/comunicate-eu/scopes/comunicate-eu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/comunicate-eu-scopes.yml
- group: auth
  href: https://artifacts.apis.io/comunicate-eu/security/comunicate-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comunicate-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comunicate.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://comunicate.eu/ro/documentatie-api
- group: commercial
  title: ''
  type: Pricing
  url: https://comunicate.eu/ro/preturi
- group: company
  title: ''
  type: Blog
  url: https://comunicate.eu/ro/blog
- group: operate
  title: ''
  type: Support
  url: https://comunicate.eu/ro/contact
- group: company
  title: ''
  type: About
  url: https://comunicate.eu/ro/despre
- group: start
  title: ''
  type: SignUp
  url: https://app.comunicate.eu/ro/inregistrare
- group: start
  title: ''
  type: Login
  url: https://app.comunicate.eu/ro/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comunicate.eu/ro/legal/termeni
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comunicate.eu/ro/legal/confidentialitate
- group: commercial
  href: https://artifacts.apis.io/comunicate-eu/terms/comunicate-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comunicate-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comunicate-eu/privacy/comunicate-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comunicate-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comunicate-eu/eligibility/comunicate-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comunicate-eu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/comunicate-eu/data-license/comunicate-eu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comunicate-eu-data-license.yml
created: '2026-11-04'
description: Comunicate.eu is a Romanian platform for publishing advertorials, SEO articles and press releases on a catalogue of 3,800+ publications across 22 niches, with the price, turnaround time and sponsored-content marking stated up front for each site. Its own network publishes an SEO advertorial for 45 lei and a press release for 35 lei (excl. VAT), while partner and publisher-listed sites set their own terms. It is operated by ARC MEDIASOFT SRL, Bucharest (CUI RO32431001, J40/13626/2013), and offers a REST API (public read-only /public/ routes plus key- or OAuth 2.1-authenticated routes) and an MCP server at app.comunicate.eu/mcp.
image: https://comunicate.eu/ro/imagine-og
layout: provider
mcp_servers:
- description: Official hosted MCP server (serverInfo comunicate-eu 1.8.9, protocol 2025-06-18). Catalogue, budget plans, niches and campaign types work without an account; balance, drafts, campaigns and orders need
  name: Comunicate.eu MCP Server
  slug: comunicate-eu-mcp-server
modified: '2026-11-04'
name: Comunicate.eu
nav: Providers
network: true
overview: 'Comunicate.eu publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Public catalogue API, Publications API, Writing orders API, and 8 more. Tagged areas include Company, Press Releases, Advertorials, Content Marketing, and SEO.


  The Comunicate.eu catalog on APIs.io includes 1 Spectral governance ruleset.


  Comunicate.eu''s developer surface includes API reference, authentication, documentation, pricing, engineering blog, support, signup flow, and 43 more developer resources.'
plans:
- name: Comunicate.eu Plans Pricing
  plan_count: 9
  slug: comunicate-eu-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Comunicate.eu Rate Limits
  slug: comunicate-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Comunicate.eu API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 3
  slug: comunicate-eu-rules
scopes:
- name: Comunicate.eu Scopes
  scope_count: 10
  slug: comunicate-eu-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.04
      facet: regulatory
      mean: 13.3
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.79
  coverage:
    artifact_dirs: 32
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 36.6
    discoverability: 91.7
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Comunicate.eu Authentication
  slug: comunicate-eu-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Comunicate.eu Domain Security
  slug: comunicate-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Comunicate.eu Vulnerability Disclosure
  slug: comunicate-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: catalog
  slug: comunicate-eu-catalog
  url: https://artifacts.apis.io/comunicate-eu/skills/comunicate-eu-catalog.md
- name: manage-campaigns-and-reports
  slug: comunicate-eu-manage-campaigns-and-reports
  url: https://artifacts.apis.io/comunicate-eu/skills/comunicate-eu-manage-campaigns-and-reports.md
- name: order-article-writing
  slug: comunicate-eu-order-article-writing
  url: https://artifacts.apis.io/comunicate-eu/skills/comunicate-eu-order-article-writing.md
- name: plan-and-search-catalogue
  slug: comunicate-eu-plan-and-search-catalogue
  url: https://artifacts.apis.io/comunicate-eu/skills/comunicate-eu-plan-and-search-catalogue.md
- name: publish-an-advertorial
  slug: comunicate-eu-publish-an-advertorial
  url: https://artifacts.apis.io/comunicate-eu/skills/comunicate-eu-publish-an-advertorial.md
slug: comunicate-eu
tags:
- Company
- Press Releases
- Advertorials
- Content Marketing
- SEO
- Publishing
- Media Marketplace
- Romania
- MCP
- PR
- Media
- Link Building
- Open Data
- Webhook
- Authentication
website: https://comunicate.eu/
---
