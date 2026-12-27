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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface for the ModifyHealth store. A Universal Commerce Protocol (UCP) service exposed over MCP at https://modifyhealth.com/api/ucp/mcp, serving 13 unauthenticated tools for
  name: ModifyHealth UCP Commerce MCP
  slug: modifyhealth-ucp-mcp
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://modifyhealth.com/blogs/blog.atom
- group: company
  title: ''
  type: Website
  url: https://modifyhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://modifyhealth.com/agents.md
- group: agent
  href: https://artifacts.apis.io/modifyhealth/llms/modifyhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modifyhealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/modifyhealth/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/modifyhealth/mcp/modifyhealth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modifyhealth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/modifyhealth/well-known/modifyhealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modifyhealth-well-known.yml
- group: auth
  href: https://artifacts.apis.io/modifyhealth/authentication/modifyhealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modifyhealth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modifyhealth/scopes/modifyhealth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/modifyhealth-scopes.yml
- group: design
  href: https://artifacts.apis.io/modifyhealth/conventions/modifyhealth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modifyhealth-conventions.yml
- group: design
  href: https://artifacts.apis.io/modifyhealth/conventions/modifyhealth-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/modifyhealth-conventions.yml
- group: design
  href: https://artifacts.apis.io/modifyhealth/errors/modifyhealth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modifyhealth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modifyhealth/lifecycle/modifyhealth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modifyhealth-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/modifyhealth/conformance/modifyhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modifyhealth-conformance.yml
- group: design
  href: https://artifacts.apis.io/modifyhealth/data-model/modifyhealth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modifyhealth-data-model.yml
- group: operate
  href: https://artifacts.apis.io/modifyhealth/rate-limits/modifyhealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modifyhealth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/modifyhealth/plans/modifyhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modifyhealth-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/modifyhealth/security/modifyhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modifyhealth-domain-security.yml
- group: build
  href: https://artifacts.apis.io/modifyhealth/packages/modifyhealth-packages.yml
  title: ''
  type: Packages
  url: packages/modifyhealth-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://modifyhealth.com/pages/how-it-works#faq
- group: company
  title: ''
  type: Blog
  url: https://modifyhealth.com/blogs/blog
- group: operate
  title: ''
  type: Support
  url: https://modifyhealth.com/pages/how-can-we-help
- group: start
  title: ''
  type: SignUp
  url: https://modifyhealth.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modifyhealth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modifyhealth.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/modifyhealth/terms/modifyhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modifyhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modifyhealth/privacy/modifyhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modifyhealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modifyhealth/eligibility/modifyhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modifyhealth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/modifyhealth/data-license/modifyhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modifyhealth-data-license.yml
created: '2026-08-26'
description: 'ModifyHealth is a US direct-to-consumer medically tailored meal delivery company that ships fully prepared, dietitian-crafted meal programs nationwide with free shipping. Its programs include Monash University Low FODMAP Certified, Mediterranean, gluten-free, heart-friendly, diabetes-friendly, carb-conscious and GLP-1 support plans, sold to consumers directly and to health plans, employers, case managers and referring clinicians as a food-as-medicine benefit. The storefront runs on Shopify and exposes a real machine surface for agents: a published /llms.txt and /agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and an unauthenticated MCP endpoint at /api/ucp/mcp serving 13 catalog, cart, checkout and order tools. ModifyHealth publishes no developer program, no OpenAPI, and no SDKs.'
image: https://modifyhealth.com/cdn/shop/files/MOD_Icon_Circle_KO_Green_400px_32x32.png?v=1623949729
layout: provider
mcp_servers:
- description: Remote MCP server at modifyhealth.com over HTTP; 13 tools listed.
  name: ModifyHealth MCP Server
  slug: modifyhealth-ucp
modified: '2026-10-06'
name: ModifyHealth
nav: Providers
network: true
overview: 'ModifyHealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Food and Beverage, Nutrition, Meal Delivery, and Food as Medicine.


  ModifyHealth''s developer surface includes documentation, authentication, pricing, engineering blog, support, signup flow, and 23 more developer resources.'
plans:
- name: ModifyHealth Plans Pricing
  plan_count: 0
  slug: modifyhealth-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: ModifyHealth Rate Limits
  slug: modifyhealth-rate-limits
scopes:
- name: ModifyHealth Scopes
  scope_count: 4
  slug: modifyhealth-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 27.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 29.6
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modifyhealth/modifyhealth-2026-09-02T150612.png
security:
- kind: authentication
  name: ModifyHealth Authentication
  slug: modifyhealth-authentication
  summary_line: none/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: ModifyHealth Domain Security
  slug: modifyhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Browse the ModifyHealth meal catalog
  slug: modifyhealth-browse-catalog
  url: https://artifacts.apis.io/modifyhealth/skills/modifyhealth-browse-catalog.md
- name: Build a cart and complete a ModifyHealth checkout
  slug: modifyhealth-cart-and-checkout
  url: https://artifacts.apis.io/modifyhealth/skills/modifyhealth-cart-and-checkout.md
slug: modifyhealth
tags:
- Health
- Food and Beverage
- Nutrition
- Meal Delivery
- Food as Medicine
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Direct to Consumer
website: https://modifyhealth.com/
---
