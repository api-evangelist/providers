---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Zulily's agent-facing commerce API implementing the Universal Commerce Protocol (UCP) over a JSON-RPC MCP endpoint — search the catalog, build a cart, and run a buyer-approved checkout.
  name: Zulily UCP Shopping (MCP)
  slug: zulily-ucp-shopping-mcp
- description: OpenID Connect / OAuth 2.0 authentication and customer-account access for Zulily shoppers, provided by the Shopify Customer Account API, including an MCP-scoped agent surface.
  name: Zulily Customer Account API (Shopify)
  slug: zulily-customer-account-api-shopify
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/zulily/security/zulily-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zulily-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zulily.com
- group: agent
  href: https://artifacts.apis.io/zulily/llms/zulily-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zulily-llms.txt
- group: agent
  href: https://artifacts.apis.io/zulily/well-known/zulily-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zulily-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zulily/llms/zulily-agents.md
  title: ''
  type: SecurityTxt
  url: llms/zulily-agents.md
- group: agent
  href: https://artifacts.apis.io/zulily/mcp/zulily-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zulily-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zulily/authentication/zulily-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zulily-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zulily/scopes/zulily-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zulily-scopes.yml
- group: design
  href: https://artifacts.apis.io/zulily/conformance/zulily-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zulily-conformance.yml
- group: design
  href: https://artifacts.apis.io/zulily/conventions/zulily-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zulily-conventions.yml
- group: agent
  href: https://artifacts.apis.io/zulily/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zulily.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zulily.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/zulily/terms/zulily-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zulily-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zulily/privacy/zulily-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zulily-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zulily/eligibility/zulily-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zulily-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zulily/ai-preferences/zulily-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zulily-ai-preferences.yml
created: '2026-07-17'
description: 'Zulily is an online retailer of daily deals on apparel, home, toys, and lifestyle goods. After its 2023 shutdown the brand was acquired and relaunched as a Shopify-hosted store. The relaunched storefront is agent-native: it implements the Universal Commerce Protocol (UCP) with a JSON-RPC MCP shopping endpoint, exposes OpenID Connect / OAuth 2.0 authentication via the Shopify Customer Account API (including a customer-account-mcp-api scope), and publishes an llms.txt / agents.md describing how AI shopping agents can discover products and run buyer-approved checkouts. This profile was surfaced as an a16z / Trinity Ventures portfolio company and enriched from Zulily''s real public agent-commerce surface.'
image: https://www.zulily.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.zulily.com over HTTP; 5 tools listed.
  name: Zulily MCP Server
  slug: zulily-ucp-shopping
modified: '2026-07-21'
name: Zulily
nav: Providers
network: true
overview: 'Zulily is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Shopping, and Commerce.


  Zulily''s developer surface includes authentication and 16 more developer resources.'
random_paper: 1
scopes:
- name: Zulily Scopes
  scope_count: 4
  slug: zulily-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 23.4
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zulily/zulily-2026-09-02T171852.png
security:
- kind: authentication
  name: Zulily Authentication
  slug: zulily-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Zulily Domain Security
  slug: zulily-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Shop Zulily as an agent (UCP)
  slug: zulily-agent-shopping
  url: https://artifacts.apis.io/zulily/skills/zulily-agent-shopping.md
slug: zulily
tags:
- Company
- E-Commerce
- Retail
- Shopping
- Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://www.zulily.com
---
