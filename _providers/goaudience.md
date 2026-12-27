---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/goaudience/security/goaudience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goaudience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goaudience.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://goaudience.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://business.goaudience.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goaudience.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goaudience.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://goaudience.com/contact
- group: commercial
  href: https://artifacts.apis.io/goaudience/plans/goaudience-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goaudience-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/goaudience/llms/goaudience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goaudience-llms.txt
coverage:
  checked: '2026-08-13'
  detail: GoAudience sells a Shopify merchant app and runs no developer program — goaudience.com returns a hard 404 on /docs, /api, /developers and /blog, the GoAudience GitHub organization has zero public repositories, and the merchant console at business.goaudience.com is a create-react-app SPA whose catch-all answers 200 with the same HTML shell for every path including ones that do not exist.
  evidence:
  - status: 404
    url: https://goaudience.com/developers
  - status: 404
    url: https://goaudience.com/docs
  - status: 404
    url: https://goaudience.com/api
  - status: 200
    url: https://api.github.com/orgs/GoAudience/repos
  - status: 200
    url: https://business.goaudience.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: GoAudience is a customer-intelligence platform for Shopify ecommerce brands that turns first-party customer data into marketing decisions. It builds stable customer personas from real store data, surfaces findings and recommended actions ranked by impact, and syncs directly into Klaviyo, Meta, TikTok and other marketing tools. Features include a natural-language command surface for asking grounded questions about customers, a weekly "Monday Brief" digest of at-risk, lapsed and recovered customers with revenue impact, and a 90-day email audit. GoAudience is a Techstars-backed company; this profile was added to the API Evangelist network as an enrichment lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goaudience.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.goaudience.com over HTTP.
  name: GoAudience MCP Server
  slug: goaudience
modified: '2026-08-13'
name: GoAudience
nav: Providers
network: true
overview: 'GoAudience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Intelligence, E-Commerce, Shopify, and Marketing.


  GoAudience''s developer surface includes pricing, signup flow, support, and 6 more developer resources.'
plans:
- name: GoAudience Plans Pricing
  plan_count: 5
  slug: goaudience-plans-pricing
random_paper: 4
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goaudience/goaudience-2026-07-25T220010.png
security:
- kind: domain-security
  name: GoAudience Domain Security
  slug: goaudience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goaudience
tags:
- Company
- Customer Intelligence
- E-Commerce
- Shopify
- Marketing
- Customer Data Platform
- Personas
- Decision Intelligence
website: https://goaudience.com/
---
