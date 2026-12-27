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
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Universal Commerce Protocol Shopping service that Omaze UK exposes over the Model Context Protocol, advertised by Omaze in its own /agents.md and /llms.txt and described by the merchant profile at
  name: Omaze UK UCP Shopping MCP
  slug: omaze-uk-ucp-shopping-mcp
- description: The German-market counterpart of the Omaze UCP Shopping service, exposed over MCP at omaze.de/api/ucp/mcp and described by the merchant profile at omaze.de/.well-known/ucp. Same protocol version (2026
  name: Omaze Germany UCP Shopping MCP
  slug: omaze-de-ucp-shopping-mcp
- description: The anonymous, read-only JSON surface of the Omaze UK storefront, documented by Omaze itself in /agents.md for agents that only need to read store data without transacting. Covers product listings (/p
  name: Omaze UK Storefront JSON
  slug: omaze-uk-storefront-json
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/omaze/security/omaze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omaze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omaze.com
- group: company
  title: ''
  type: Website
  url: https://omaze.co.uk
- group: company
  title: ''
  type: Website
  url: https://omaze.de
- group: start
  title: ''
  type: DeveloperPortal
  url: https://omaze.co.uk/agents.md
- group: docs
  title: ''
  type: Documentation
  url: https://omaze.co.uk/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://omaze.co.uk/llms.txt
- group: agent
  href: https://artifacts.apis.io/omaze/llms/omaze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omaze-llms.txt
- group: agent
  href: https://artifacts.apis.io/omaze/mcp/omaze-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/omaze-mcp.yml
- group: agent
  href: https://artifacts.apis.io/omaze/well-known/omaze-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omaze-well-known.yml
- group: auth
  href: https://artifacts.apis.io/omaze/authentication/omaze-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omaze-authentication.yml
- group: auth
  href: https://artifacts.apis.io/omaze/scopes/omaze-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/omaze-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://omaze.co.uk/.well-known/openid-configuration
- group: design
  href: https://artifacts.apis.io/omaze/conventions/omaze-conventions.yml
  title: ''
  type: Conventions
  url: conventions/omaze-conventions.yml
- group: operate
  href: https://artifacts.apis.io/omaze/rate-limits/omaze-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/omaze-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/omaze/errors/omaze-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omaze-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omaze/lifecycle/omaze-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/omaze-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/omaze/conformance/omaze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omaze-conformance.yml
- group: agent
  href: https://artifacts.apis.io/omaze/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://omaze.co.uk/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://omaze.co.uk/pages/faqs
- group: company
  title: ''
  type: Blog
  url: https://omaze.co.uk/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Omaze
- group: start
  title: ''
  type: SignUp
  url: https://omaze.co.uk/account/register
- group: start
  title: ''
  type: Login
  url: https://omaze.co.uk/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omaze.co.uk/pages/legal-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omaze.co.uk/policies/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://omaze.company/careers.html
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/omaze_stock/
- group: commercial
  href: https://artifacts.apis.io/omaze/terms/omaze-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omaze-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omaze/privacy/omaze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omaze-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omaze/eligibility/omaze-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omaze-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/omaze/ai-preferences/omaze-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/omaze-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/omaze/data-license/omaze-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/omaze-data-license.yml
created: '2026-08-02'
description: 'Omaze is a for-profit social-impact entertainment company that runs online prize draws to raise money for charity. Founded in 2012 in Culver City, California by Matthew Pohlson and Ryan Cummins, it lets people enter draws for houses, supercars, cash and once-in-a-lifetime experiences, with a share of every entry going to a partner nonprofit; the company reports raising more than $250 million for over 600 charities and creating 50+ millionaires. Its live consumer operations today are the United Kingdom (omaze.co.uk) and Germany (omaze.de), both built on Shopify, while omaze.com serves as the corporate and brand site. Omaze publishes no developer program, no OpenAPI and no SDKs, but both storefronts do expose a genuine machine-readable agent surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a UCP Shopping MCP endpoint at /api/ucp/mcp, published agent instructions at /llms.txt and /agents.md, anonymous read-only storefront product JSON, and a standards-compliant
  OpenID Connect authorization server for customer accounts.'
image: https://omaze.co.uk/cdn/shop/files/social_image-2.png?v=1753698911
layout: provider
mcp_servers:
- description: Omaze does not operate a general-purpose developer MCP server. What it does operate — on both of its live storefronts — is a Universal Commerce Protocol (UCP) Shopping service exposed over MCP, provis
  name: Omaze MCP Server
  slug: omaze-mcp-yml
modified: '2026-08-02'
name: Omaze
nav: Providers
network: true
overview: 'Omaze is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Charity, Fundraising, Non-Profit, and Prize Draws.


  Omaze''s developer surface includes documentation, getting-started guide, authentication, support, engineering blog, signup flow, and 28 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 0
  name: Omaze Rate Limits
  slug: omaze-rate-limits
scopes:
- name: Omaze Scopes
  scope_count: 4
  slug: omaze-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.6
    discoverability: 80.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - united-kingdom-ireland
  previous_composite: 31.7
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omaze/omaze-2026-08-07T190133.png
security:
- kind: authentication
  name: Omaze Authentication
  slug: omaze-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Omaze Domain Security
  slug: omaze-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: omaze-uk-enter-prize-draw
  slug: omaze-uk-enter-prize-draw
  url: https://artifacts.apis.io/omaze/skills/omaze-uk-enter-prize-draw.md
slug: omaze
tags:
- Company
- Charity
- Fundraising
- Non-Profit
- Prize Draws
- Sweepstakes
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- United Kingdom
- Germany
website: https://www.omaze.com
---
