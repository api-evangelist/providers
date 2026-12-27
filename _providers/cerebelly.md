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
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cerebelly's Universal Commerce Protocol (UCP) MCP endpoint, served anonymously from the storefront host. A tools/list call returns 13 tools with full JSON Schema draft 2020-12 input schemas covering c
  name: Cerebelly UCP Commerce MCP
  slug: cerebelly-ucp-commerce-mcp
- description: 'The Shopify Storefront GraphQL API as served from cerebelly.com. Answers unauthenticated introspection: 416 types, 35 root queries and 41 mutations covering products, collections, blog articles, pages'
  name: Cerebelly Storefront GraphQL API
  slug: cerebelly-storefront-graphql
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/cerebelly/security/cerebelly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerebelly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cerebelly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cerebelly.com/agents.md
- group: agent
  href: https://artifacts.apis.io/cerebelly/llms/cerebelly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cerebelly-llms.txt
- group: agent
  href: https://artifacts.apis.io/cerebelly/well-known/cerebelly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cerebelly-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cerebelly/authentication/cerebelly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cerebelly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cerebelly/scopes/cerebelly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cerebelly-scopes.yml
- group: design
  href: https://artifacts.apis.io/cerebelly/conventions/cerebelly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cerebelly-conventions.yml
- group: design
  href: https://artifacts.apis.io/cerebelly/conventions/cerebelly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cerebelly-conventions.yml
- group: design
  href: https://artifacts.apis.io/cerebelly/conformance/cerebelly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cerebelly-conformance.yml
- group: design
  href: https://artifacts.apis.io/cerebelly/errors/cerebelly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cerebelly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cerebelly/lifecycle/cerebelly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cerebelly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cerebelly/data-model/cerebelly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cerebelly-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cerebelly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Blog
  url: https://cerebelly.com/blogs/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://cerebelly.com/blogs/news.atom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cerebelly
- group: operate
  title: ''
  type: Support
  url: https://cerebelly.com/pages/contact
- group: start
  title: ''
  type: SignUp
  url: https://cerebelly.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cerebelly.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cerebelly.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://cerebelly.com/policies/refund-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://cerebelly.com/policies/shipping-policy
- group: other
  title: ''
  type: WhereToBuy
  url: https://cerebelly.com/pages/where-to-buy
- group: commercial
  href: https://artifacts.apis.io/cerebelly/terms/cerebelly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cerebelly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cerebelly/privacy/cerebelly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cerebelly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cerebelly/eligibility/cerebelly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cerebelly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cerebelly/ai-preferences/cerebelly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cerebelly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cerebelly/data-license/cerebelly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cerebelly-data-license.yml
created: '2026-08-09'
description: 'Cerebelly is an organic baby and toddler food company founded by a practicing neurosurgeon with a PhD in developmental neurobiology from Stanford, making veggie-first purees, bone-broth protein purees, dairy-free smoothie pouches, Smart Bars and Clever Bars formulated around 16 brain-supporting nutrients. Its direct-to-consumer storefront at cerebelly.com runs on Shopify, and that storefront is its API surface: an anonymous Universal Commerce Protocol (UCP) MCP endpoint exposing 13 catalog, cart and checkout tools, a public Shopify Storefront GraphQL API answering unauthenticated introspection, an OpenID Connect customer-account authorization server, and a published llms.txt / agents.md pair that tells AI shopping agents how to transact. Cerebelly ships no developer program of its own — every machine-readable surface here is the Shopify commerce platform as deployed on Cerebelly''s own hosts.'
image: https://cdn.shopify.com/s/files/1/0745/9091/2725/files/Cerebelly_Pantry_01_6a49ec81-265a-437a-ba3d-b5b94590be47.png?v=1759935945
json_schemas:
- name: Cerebelly UCP Commerce MCP — tool input schemas
  property_count: 0
  slug: cerebelly-ucp-tool-schemas
layout: provider
mcp_servers:
- description: A live, anonymously reachable Model Context Protocol endpoint on Cerebelly's own storefront host. An unauthenticated POST of {"jsonrpc":"2.0","id":1,"method":"tools/list"} returns HTTP 200 with 13 too
  name: Cerebelly UCP Commerce MCP
  slug: cerebelly-ucp-commerce-mcp
modified: '2026-08-09'
name: Cerebelly
nav: Providers
network: true
overview: 'Cerebelly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Baby Food, Consumer Packaged Goods, Food and Beverage, and E-Commerce.


  Cerebelly''s developer surface includes documentation, authentication, engineering blog, support, signup flow, and 24 more developer resources.'
random_paper: 31
scopes:
- name: Cerebelly Scopes
  scope_count: 4
  slug: cerebelly-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.52
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 18.5
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 29.5
  provenance:
    conformance: derived
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cerebelly/cerebelly-2026-09-02T145033.png
security:
- kind: authentication
  name: Cerebelly Authentication
  slug: cerebelly-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Cerebelly Domain Security
  slug: cerebelly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: cerebelly-cart-and-checkout
  slug: cerebelly-cart-and-checkout
  url: https://artifacts.apis.io/cerebelly/skills/cerebelly-cart-and-checkout.md
- name: cerebelly-catalog-sync
  slug: cerebelly-catalog-sync
  url: https://artifacts.apis.io/cerebelly/skills/cerebelly-catalog-sync.md
- name: cerebelly-product-discovery
  slug: cerebelly-product-discovery
  url: https://artifacts.apis.io/cerebelly/skills/cerebelly-product-discovery.md
slug: cerebelly
tags:
- Company
- Baby Food
- Consumer Packaged Goods
- Food and Beverage
- E-Commerce
- Retail
- Direct to Consumer
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- Nutrition
website: https://cerebelly.com/
---
