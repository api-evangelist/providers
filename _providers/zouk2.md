---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent shopping surface for Zouk's online store at zouk.co.in. The store's own llms.txt and /.well-known/ucp profile advertise a Universal Commerce Protocol (UCP) MCP endpoint served by Shopify for the
  name: Zouk Storefront Agent Commerce (Shopify UCP MCP)
  slug: zouk-storefront-agent-commerce-shopify-ucp-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/zouk2/llms/zouk2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zouk2-llms.txt
- group: operate
  href: https://artifacts.apis.io/zouk2/rate-limits/zouk2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zouk2-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zouk2/conventions/zouk2-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zouk2-conventions.yml
- group: design
  href: https://artifacts.apis.io/zouk2/conventions/zouk2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zouk2-conventions.yml
- group: start
  href: https://artifacts.apis.io/zouk2/sandbox/zouk2-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zouk2-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/zouk2/authentication/zouk2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zouk2-authentication.yml
- group: design
  href: https://artifacts.apis.io/zouk2/lifecycle/zouk2-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zouk2-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zouk2/conformance/zouk2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zouk2-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zouk2/mcp/zouk2-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zouk2-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zouk2/well-known/zouk2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zouk2-well-known.yml
- group: other
  href: https://artifacts.apis.io/zouk2/hosts/zouk2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zouk2-hosts.yml
- group: build
  href: https://artifacts.apis.io/zouk2/integrations/zouk2-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zouk2-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zouk2/vendors/zouk2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zouk2-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zouk2/security/zouk2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zouk2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zouk.co.in/
- group: company
  title: ''
  type: AboutUs
  url: https://zouk.co.in/pages/about-us
- group: operate
  title: ''
  type: Support
  url: https://zouk.co.in/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zouk.co.in/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zouk.co.in/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zouk
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/zoukbrand
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/zoukonline/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/zoukonline
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCAZeugt1M29zzQURXqvPLeQ
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/zouk2
created: '2026-12-01'
description: Zouk is an Indian direct-to-consumer fashion and lifestyle brand that sells bags, wallets, luggage, footwear and accessories for men and women through its online store at zouk.co.in. Its products use Indian fabrics such as Ikat and are PETA-approved 100% vegan. The company was founded by Disha Singh and Pradeep Krishnakumar, and Zouk is a brand of Sea Turtle Private Limited. Its shares are listed on the EquityZen secondary market. No public developer API, documentation or developer portal was found on its site.
examples:
- key_count: 3
  name: Zouk Ucp Mcp Tools List
  slug: zouk2-ucp-mcp-tools-list
image: https://zouk.co.in/cdn/shop/files/Zouk-Logo.jpg?v=1655954170&width=2048
layout: provider
mcp_servers:
- description: Remote MCP server at zoukbags.myshopify.com; 16 tools listed.
  name: Zouk Storefront UCP MCP (Shopify)
  slug: shopify-universal-commerce-protocol-ucp-mcp-for-zoukbags-myshopify-com
modified: '2026-12-01'
name: Zouk
nav: Providers
network: true
overview: 'Zouk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, E-Commerce, Retail, and Lifestyle.


  Zouk''s developer surface includes sandbox, authentication, support, YouTube channel, and 21 more developer resources.'
plans:
- name: Zouk Plans Pricing
  plan_count: 0
  slug: zouk2-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Zouk Rate Limits
  slug: zouk2-rate-limits
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zouk Authentication
  slug: zouk2-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zouk Domain Security
  slug: zouk2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zouk2
tags:
- Company
- Fashion
- E-Commerce
- Retail
- Lifestyle
- Direct to Consumer
- India
website: https://zouk.co.in/
---
