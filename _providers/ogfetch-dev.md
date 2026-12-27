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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ogfetch Agentic Access
  operation_count: 9
  slug: ogfetch-dev-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://ogfetch.dev
  baseurl_source: declared
  description: The Account API from ogfetch, for account.
  name: ogfetch Account API
  slug: ogfetch-dev-account-api
- baseURL: https://ogfetch.dev
  baseurl_source: declared
  description: The Checkout API from ogfetch, for checkout.
  name: ogfetch Checkout API
  slug: ogfetch-dev-checkout-api
- baseURL: https://ogfetch.dev
  baseurl_source: declared
  description: The Fetch API from ogfetch, for fetch.
  name: ogfetch Fetch API
  slug: ogfetch-dev-fetch-api
- baseURL: https://ogfetch.dev
  baseurl_source: declared
  description: The Pricing API from ogfetch, for pricing.
  name: ogfetch Pricing API
  slug: ogfetch-dev-pricing-api
- baseURL: https://ogfetch.dev
  baseurl_source: declared
  description: The Signup API from ogfetch, for signup.
  name: ogfetch Signup API
  slug: ogfetch-dev-signup-api
- baseURL: https://ogfetch.dev
  baseurl_source: declared
  description: The Top Up API from ogfetch, for top up.
  name: ogfetch Top Up API
  slug: ogfetch-dev-top-up-api
artifact_total: 19
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://ogfetch.dev/v1/mcp
- group: agent
  href: https://artifacts.apis.io/ogfetch-dev/agentic-access/ogfetch-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ogfetch-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ogfetch-dev/rate-limits/ogfetch-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ogfetch-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ogfetch-dev/plans/ogfetch-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ogfetch-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/rules/ogfetch-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/ogfetch-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/json-ld/ogfetch-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ogfetch-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/vocabulary/ogfetch-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ogfetch-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ogfetch-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/data-model/ogfetch-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ogfetch-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/conventions/ogfetch-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ogfetch-dev-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ogfetch-dev/lifecycle/ogfetch-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ogfetch-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/lifecycle/ogfetch-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ogfetch-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/errors/ogfetch-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ogfetch-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/errors/ogfetch-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ogfetch-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ogfetch-dev/conformance/ogfetch-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ogfetch-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/ogfetch-dev/overlays/ogfetch-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ogfetch-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ogfetch-dev/llms/ogfetch-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ogfetch-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/ogfetch-dev/mcp/ogfetch-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ogfetch-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/ogfetch-dev/hosts/ogfetch-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ogfetch-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/ogfetch-dev/integrations/ogfetch-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ogfetch-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ogfetch-dev/vendors/ogfetch-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ogfetch-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ogfetch-dev/authentication/ogfetch-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ogfetch-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ogfetch-dev/security/ogfetch-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ogfetch-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ogfetch.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://ogfetch.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://ogfetch.dev/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://ogfetch.dev/login/
- group: start
  title: ''
  type: Login
  url: https://ogfetch.dev/login/
- group: other
  title: ''
  type: Playground
  url: https://ogfetch.dev/tools/
created: '2026-12-24'
description: 'ogfetch is a URL metadata API at ogfetch.dev: send it any URL and get back clean JSON with the page title, description, Open Graph and Twitter card tags, favicon, canonical URL, author, keywords, HTTP status, response time and the detected tech stack. It is built for link previews, URL unfurling, SEO audits and AI agents, which can sign up, get a key, check balances and buy prepaid credit packs (card via Stripe or USDC on Solana) without a human; it also runs a remote MCP server.'
json_schemas:
- name: Metadata
  property_count: 13
  slug: ogfetch-dev-metadata
- name: Plan
  property_count: 5
  slug: ogfetch-dev-plan
jsonld:
- class_count: 3
  name: Ogfetch Dev Context
  property_count: 20
  slug: ogfetch-dev-context
layout: provider
mcp_servers:
- description: ''
  name: ogfetch MCP Server
  slug: mcp
modified: '2026-12-24'
name: ogfetch
nav: Providers
network: true
overview: 'ogfetch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Checkout API, Fetch API, and 3 more. Tagged areas include Company, URL Metadata, Open Graph, Link Previews, and Web Scraping.


  The ogfetch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ogfetch''s developer surface includes authentication, documentation, pricing, signup flow, and 25 more developer resources.'
plans:
- name: ogfetch Plans Pricing
  plan_count: 4
  slug: ogfetch-dev-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: ogfetch Rate Limits
  slug: ogfetch-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ogfetch API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: ogfetch-dev-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.26
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.2
    catalog_earned_first_party: 24.0
    catalog_gap: 36.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ogfetch Authentication
  slug: ogfetch-dev-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: ogfetch Domain Security
  slug: ogfetch-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: get-url-metadata
  slug: ogfetch-dev-get-url-metadata
  url: https://artifacts.apis.io/ogfetch-dev/skills/ogfetch-dev-get-url-metadata.md
- name: self-serve-signup
  slug: ogfetch-dev-self-serve-signup
  url: https://artifacts.apis.io/ogfetch-dev/skills/ogfetch-dev-self-serve-signup.md
- name: top-up-credits
  slug: ogfetch-dev-top-up-credits
  url: https://artifacts.apis.io/ogfetch-dev/skills/ogfetch-dev-top-up-credits.md
slug: ogfetch-dev
tags:
- Company
- URL Metadata
- Open Graph
- Link Previews
- Web Scraping
- SEO
- AI Agents
- MCP
website: https://ogfetch.dev/
---
