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
  - rate-limits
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
    dynamic_client_registration: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Shopify Storefront GraphQL API as deployed on Kate Farms' own host. Anonymous introspection succeeded on 2026-08-04, returning 424 types, 35 root query fields and 41 mutations covering products, c
  name: Kate Farms Storefront GraphQL API
  slug: kate-farms-storefront-graphql-api
- description: Kate Farms' storefront advertises the Universal Commerce Protocol (UCP) at /.well-known/ucp and exposes an MCP endpoint for agent-driven commerce — catalog search and lookup, cart, discount, fulfillme
  name: Kate Farms UCP Agentic Commerce (MCP)
  slug: kate-farms-ucp-agentic-commerce-mcp
artifact_total: 10
common:
- group: company
  title: ''
  type: Blog
  url: https://katefarms.com/resources/discover/articles/
- group: company
  title: ''
  type: Website
  url: https://katefarms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.katefarms.com/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://shop.katefarms.com/agents.md
- group: agent
  href: https://artifacts.apis.io/kate-farms/llms/kate-farms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kate-farms-llms.txt
- group: agent
  href: https://artifacts.apis.io/kate-farms/well-known/kate-farms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kate-farms-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kate-farms/authentication/kate-farms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kate-farms-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kate-farms/scopes/kate-farms-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kate-farms-scopes.yml
- group: design
  href: https://artifacts.apis.io/kate-farms/conventions/kate-farms-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kate-farms-conventions.yml
- group: design
  href: https://artifacts.apis.io/kate-farms/conventions/kate-farms-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kate-farms-conventions.yml
- group: design
  href: https://artifacts.apis.io/kate-farms/errors/kate-farms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kate-farms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kate-farms/lifecycle/kate-farms-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kate-farms-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kate-farms/data-model/kate-farms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kate-farms-data-model.yml
- group: design
  href: https://artifacts.apis.io/kate-farms/conformance/kate-farms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kate-farms-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kate-farms/security/kate-farms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kate-farms-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/kate-farms/rate-limits/kate-farms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kate-farms-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/kate-farms/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://katefarms.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://katefarms.com/help
- group: start
  title: ''
  type: SignUp
  url: https://shop.katefarms.com/account/register
- group: start
  title: ''
  type: Login
  url: https://shop.katefarms.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.katefarms.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://katefarms.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://katefarms.com/terms-of-use/
- group: other
  title: ''
  type: Accessibility
  url: https://katefarms.com/accessibility/
- group: company
  title: ''
  type: Careers
  url: https://katefarms.com/careers/
- group: company
  title: ''
  type: About
  url: https://katefarms.com/about/
- group: other
  title: ''
  type: HealthcareProfessionals
  url: https://katefarmsmedical.com/
- group: commercial
  href: https://artifacts.apis.io/kate-farms/terms/kate-farms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kate-farms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kate-farms/privacy/kate-farms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kate-farms-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kate-farms/eligibility/kate-farms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kate-farms-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kate-farms/ai-preferences/kate-farms-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kate-farms-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kate-farms/data-license/kate-farms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kate-farms-data-license.yml
created: '2026-08-04'
description: 'Kate Farms is a Santa Barbara, California nutrition company that makes USDA-certified-organic, plant-based (organic yellow pea protein) medical nutrition formulas and shakes for tube feeding and oral supplemental nutrition, used in more than 1,400 hospitals and prescribed across pediatric and adult care. The company sells direct to consumers through a Shopify storefront at shop.katefarms.com and publishes clinical and reimbursement material for healthcare professionals at katefarmsmedical.com. Its public machine-readable surface is commerce-side rather than a developer product: the storefront exposes an anonymous-introspectable Shopify Storefront GraphQL API, an agent-facing llms.txt / agents.md, and a live Universal Commerce Protocol (UCP) merchant profile with an MCP endpoint for agent-driven catalog search, cart and checkout.'
image: https://cdn.shopify.com/s/files/1/0205/6802/files/KF_Logo_Navy_TM.png
layout: provider
mcp_servers:
- description: Remote MCP server at shop.katefarms.com over HTTP; 5 tools listed.
  name: Kate Farms MCP Server
  slug: kate-farms-ucp-shopping
modified: '2026-10-06'
name: Kate Farms
nav: Providers
network: true
overview: 'Kate Farms is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, Medical Nutrition, Health, and Food and Beverage.


  Kate Farms'' developer surface includes engineering blog, documentation, getting-started guide, authentication, support, signup flow, and 27 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 0
  name: Kate Farms Rate Limits
  slug: kate-farms-rate-limits
scopes:
- name: Kate Farms Scopes
  scope_count: 4
  slug: kate-farms-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.37
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 10.7
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 32.4
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kate-farms/kate-farms-2026-08-07T171111.png
security:
- kind: authentication
  name: Kate Farms Authentication
  slug: kate-farms-authentication
  summary_line: openIdConnect/oauth2/apiKey/none · 5 schemes
- kind: domain-security
  name: Kate Farms Domain Security
  slug: kate-farms-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Transact with Kate Farms over UCP / MCP
  slug: kate-farms-agentic-commerce-ucp
  url: https://artifacts.apis.io/kate-farms/skills/kate-farms-agentic-commerce-ucp.md
- name: Browse the Kate Farms catalog
  slug: kate-farms-browse-catalog
  url: https://artifacts.apis.io/kate-farms/skills/kate-farms-browse-catalog.md
- name: Build a Kate Farms cart and take it to checkout
  slug: kate-farms-build-cart-and-checkout
  url: https://artifacts.apis.io/kate-farms/skills/kate-farms-build-cart-and-checkout.md
slug: kate-farms
tags:
- Company
- Nutrition
- Medical Nutrition
- Health
- Food and Beverage
- Consumer Packaged Goods
- E-Commerce
- Agentic Commerce
- Retail
- Shopify
- GraphQL
website: https://katefarms.com/
---
