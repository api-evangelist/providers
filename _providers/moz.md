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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The Moz API is a JSON-RPC 2.0 API accessed through HTTP POST requests to a single universal endpoint, https://api.moz.com/jsonrpc. The method name in the request body selects the operation. 62 public '
  name: Moz API
  slug: moz-api
- description: Beta remote Model Context Protocol server exposing Moz Data API tools (site metrics, links, keywords, rankings) to LLM hosts such as Claude Desktop, ChatGPT Desktop and Claude Code. Streamable HTTP tr
  name: Moz MCP Server - Data
  slug: moz-mcp-server-data
- description: 'Beta remote Model Context Protocol server exposing Moz Local tools for managing and reporting on business locations and listings. Streamable HTTP transport; OAuth 2.1 sign-in inside the client, or an '
  name: Moz MCP Server - Local
  slug: moz-mcp-server-local
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/moz/security/moz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://moz.com/products/api
- group: docs
  title: ''
  type: Documentation
  url: https://moz.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://moz.com/api/docs/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://moz.com/api/docs/guides/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://moz.com/products/api/pricing
- group: start
  title: ''
  type: Login
  url: https://moz.com/api/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moz.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moz.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://moz.com/help
- group: operate
  title: ''
  type: Community
  url: https://moz.com/community
- group: company
  title: ''
  type: Blog
  url: https://moz.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seomoz
- group: agent
  href: https://artifacts.apis.io/moz/mcp/moz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moz-mcp.yml
- group: docs
  href: https://artifacts.apis.io/moz/json-schema/moz-api-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/moz-api-schema.json
- group: auth
  href: https://artifacts.apis.io/moz/authentication/moz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moz/scopes/moz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moz-scopes.yml
- group: design
  href: https://artifacts.apis.io/moz/errors/moz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moz/conventions/moz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moz-conventions.yml
- group: design
  href: https://artifacts.apis.io/moz/data-model/moz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moz-data-model.yml
- group: design
  href: https://artifacts.apis.io/moz/lifecycle/moz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moz/conformance/moz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moz-conformance.yml
- group: operate
  href: https://artifacts.apis.io/moz/rate-limits/moz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moz/plans/moz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moz-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/moz/packages/moz-packages.yml
  title: ''
  type: Packages
  url: packages/moz-packages.yml
- group: agent
  href: https://artifacts.apis.io/moz/well-known/moz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moz-well-known.yml
- group: auth
  href: https://artifacts.apis.io/moz/well-known/moz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moz-security.txt
- group: auth
  href: https://artifacts.apis.io/moz/security/moz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moz-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/moz/llms/moz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moz-llms.txt
- group: agent
  href: https://artifacts.apis.io/moz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/moz/examples/moz-examples.yml
  title: ''
  type: Examples
  url: examples/moz-examples.yml
- group: auth
  href: https://artifacts.apis.io/moz/security/moz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moz-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/moz/terms/moz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moz/privacy/moz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moz/eligibility/moz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moz/ai-preferences/moz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moz/data-license/moz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moz-data-license.yml
created: '2026-08-26'
description: 'Moz is a Seattle-based search-marketing software company, founded in 2004 as SEOmoz and part of Ziff Davis since 2021, whose products include Moz Pro, Moz Local, STAT and Moz Data. Its developer surface is the Moz API, a JSON-RPC 2.0 API served from a single universal endpoint at https://api.moz.com/jsonrpc, exposing 62 public methods across five namespaces: site metrics (Domain Authority, Page Authority, Brand Authority, Spam Score), the Moz Link Index (links, linking root domains, anchor text, link intersect, link status, final redirect), keyword metrics (volume, difficulty, opportunity, priority, search intent, related keywords), ranking and top-page data, and Moz Local location, group, account, listing-network and Google Business Profile insight management. Requests are authenticated with a Moz API token in an x-moz-token header, billed against a row-based monthly quota, and Moz additionally runs two beta remote MCP servers - Moz Data and Moz Local - at https://api.moz.com/mcp/v1/data
  and https://api.moz.com/mcp/v1/local, protected by OAuth 2.1 with PKCE and RFC 9728 protected-resource metadata.'
finops:
- has_sources: true
  method: derived
  name: Moz Finops
  primary_unit: rows/mo
  service_category: ''
  slug: moz-finops
  template: false
image: https://moz.com/images/cms/Moz-OG-Image-2024.jpg
json_schemas:
- name: Moz Api
  property_count: 0
  slug: moz-api
layout: provider
mcp_servers:
- description: Moz operates two first-party remote MCP servers, split by product. Both are documented on the Moz API docs site and both answered a live tools/list probe with an RFC 9728 OAuth challenge, which confir
  name: Moz MCP Servers
  slug: moz-mcp-servers
modified: '2026-08-26'
name: Moz
nav: Providers
network: true
overview: 'Moz is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Search, Marketing, Analytics, and Keywords.


  Moz''s developer surface includes documentation, API reference, getting-started guide, pricing, support, engineering blog, authentication, and 31 more developer resources.'
plans:
- name: Moz Plans Pricing
  plan_count: 7
  slug: moz-plans-pricing
- name: Moz Price Estimates
  plan_count: 0
  slug: moz-price-estimates
random_paper: 22
rate_limits:
- limit_count: 2
  name: Moz Rate Limits
  slug: moz-rate-limits
scopes:
- name: Moz Scopes
  scope_count: 1
  slug: moz-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 46.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.97
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.4
    catalog_earned_first_party: 20.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 16.3
    developer_ergonomics: 57.6
    discoverability: 73.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moz/moz-2026-09-02T150638.png
security:
- kind: authentication
  name: Moz Authentication
  slug: moz-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Moz Domain Security
  slug: moz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Moz Vulnerability Disclosure
  slug: moz-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Moz Trust Center
  slug: moz-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: moz-backlink-profile-review
  slug: moz-backlink-profile-review
  url: https://artifacts.apis.io/moz/skills/moz-backlink-profile-review.md
- name: moz-keyword-research
  slug: moz-keyword-research
  url: https://artifacts.apis.io/moz/skills/moz-keyword-research.md
- name: moz-local-location-onboarding
  slug: moz-local-location-onboarding
  url: https://artifacts.apis.io/moz/skills/moz-local-location-onboarding.md
- name: moz-site-authority-audit
  slug: moz-site-authority-audit
  url: https://artifacts.apis.io/moz/skills/moz-site-authority-audit.md
slug: moz
tags:
- SEO
- Search
- Marketing
- Analytics
- Keywords
- Backlinks
- Local Marketing
- Domain Authority
- Link Index
- JSON-RPC
- MCP
- Company
website: https://moz.com/
---
