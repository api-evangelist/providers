---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-facing commerce surface of the ubras.com Shopify storefront: a live storefront MCP endpoint (catalog search, cart, product details, policy FAQs), a Universal Commerce Protocol shopping service w'
  name: Ubras Storefront Agent Commerce (UCP + MCP)
  slug: ubras-storefront-agent-commerce-ucp-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/ubras/security/ubras-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubras-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ubras.com
- group: company
  title: ''
  type: Website
  url: https://www.ubras.cn
- group: docs
  title: ''
  type: Documentation
  url: https://ubras.com/agents.md
- group: start
  title: ''
  type: Login
  url: https://ubras.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://ubras.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://ubras.com/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ubras.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ubras.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/ubras/llms/ubras-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubras-llms.txt
- group: agent
  href: https://artifacts.apis.io/ubras/mcp/ubras-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ubras-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ubras/well-known/ubras-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ubras-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ubras/authentication/ubras-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubras-authentication.yml
- group: design
  href: https://artifacts.apis.io/ubras/conformance/ubras-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubras-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/ubras/terms/ubras-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ubras-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ubras/privacy/ubras-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubras-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ubras/eligibility/ubras-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ubras-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ubras/ai-preferences/ubras-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ubras-ai-preferences.yml
created: '2026-07-17'
description: 'Ubras is a Chinese direct-to-consumer intimate apparel brand best known for popularizing sizeless (one-size) wireless bras and skin-layer basics. It sells through its Chinese official site at www.ubras.cn and an international Shopify storefront at ubras.com. The international store publishes a genuinely agent-ready commerce surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, live MCP endpoints for catalog search, cart, and buyer-approved checkout, llms.txt and agents.md agent instructions, and Shopify customer-accounts OIDC discovery. Ubras is a portfolio company of Hongshan (Sequoia Capital China).'
image: https://ubras.com/cdn/shop/files/20220928-174018.jpg?v=1664358034
layout: provider
mcp_servers:
- description: Ubras's international Shopify storefront (ubras.com) exposes two live, provider-published MCP surfaces. (1) The Shopify storefront MCP at https://ubras.com/api/mcp answers JSON-RPC tools/list unauthen
  name: Ubras MCP Server
  slug: ubras-storefront
modified: '2026-07-21'
name: Ubras
nav: Providers
network: true
overview: 'Ubras is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Apparel.


  Ubras'' developer surface includes documentation, support, engineering blog, authentication, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 23.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 24.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ubras/ubras-2026-09-02T164744.png
security:
- kind: authentication
  name: Ubras Authentication
  slug: ubras-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Ubras Domain Security
  slug: ubras-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ubras
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Apparel
- Intimate Apparel
- Direct to Consumer
- Agentic Commerce
website: https://ubras.com
---
