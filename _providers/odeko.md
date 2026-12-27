---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://odeko.com/
- group: start
  title: ''
  type: Login
  url: https://portal.odeko.com/signin
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.odeko.com/knowledge
- group: company
  title: ''
  type: Blog
  url: https://odeko.com/blogs/resources
- group: operate
  title: ''
  type: Support
  url: https://odeko.com/pages/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odeko.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://odeko.com/pages/terms-of-use
- group: agent
  href: https://artifacts.apis.io/odeko/well-known/odeko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odeko-well-known.yml
- group: agent
  href: https://artifacts.apis.io/odeko/llms/odeko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odeko-llms.txt
- group: agent
  href: https://artifacts.apis.io/odeko/mcp/odeko-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/odeko-mcp.yml
- group: auth
  href: https://artifacts.apis.io/odeko/security/odeko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odeko-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/odeko/terms/odeko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/odeko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/odeko/privacy/odeko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/odeko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/odeko/eligibility/odeko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/odeko-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/odeko/ai-preferences/odeko-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/odeko-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/odeko/data-license/odeko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/odeko-data-license.yml
created: '2026-07-17'
description: Odeko is a cafe operations platform that keeps independent coffee shops and cafes stocked by combining predictive ordering, overnight supply delivery, and mobile ordering plus rewards management through a single dashboard. It was surfaced as a portfolio company of GGV Capital and Y Combinator and added to the API Evangelist network. Odeko publishes no first-party developer API; its public odeko.com storefront runs on Shopify, which provisions agentic-commerce surfaces (llms.txt, UCP profile, and a UCP shopping MCP endpoint) on the domain. This profile captures those real domain artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/odeko.png
layout: provider
mcp_servers:
- description: Remote MCP server at lpelletier-b620.myshopify.com.
  name: Odeko Store (Shopify UCP Shopping)
  slug: odeko-store-shopify-ucp-shopping
modified: '2026-07-20'
name: Odeko
nav: Providers
network: true
overview: 'Odeko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Cafe, Coffee, and Supply Chain.


  Odeko''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 15.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/odeko/odeko-2026-08-07T185957.png
security:
- kind: domain-security
  name: Odeko Domain Security
  slug: odeko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: odeko
tags:
- Company
- Food
- Cafe
- Coffee
- Supply Chain
- Logistics
- Commerce
- Shopify
website: https://odeko.com/
---
