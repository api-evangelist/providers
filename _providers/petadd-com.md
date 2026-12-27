---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_server: documented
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public JSON file listing every product on sale wholesale on PETADD from approved suppliers, with page URL, brand, supplier, category, animal, minimum order quantity in units, stock state and last chan
  name: PETADD Wholesale Catalogue Feed
  slug: products-feed
- description: Public JSON file listing every approved supplier on PETADD with profile URL, business type, country of registration, ship-from and ship-to countries, brands, product count, lead time, approval date, t
  name: PETADD Approved Suppliers Feed
  slug: suppliers-feed
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/petadd-com/plans/petadd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/petadd-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/petadd-com/conventions/petadd-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/petadd-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/petadd-com/security/petadd-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/petadd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/petadd-com/authentication/petadd-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/petadd-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/petadd-com/llms/petadd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petadd-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/petadd-com/well-known/petadd-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/petadd-com-security.txt
- group: agent
  href: https://artifacts.apis.io/petadd-com/well-known/petadd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/petadd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/petadd-com/hosts/petadd-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/petadd-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/petadd-com/integrations/petadd-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/petadd-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/petadd-com/vendors/petadd-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/petadd-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/petadd-com/security/petadd-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/petadd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/petadd-com/security/petadd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petadd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.petadd.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.petadd.com/llms-full.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.petadd.com/llms.txt
- group: docs
  title: ''
  type: Guides
  url: https://www.petadd.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.petadd.com/guides/rss.xml
- group: company
  title: ''
  type: Newsroom
  url: https://www.petadd.com/press
- group: company
  title: ''
  type: About
  url: https://www.petadd.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.petadd.com/help
- group: operate
  title: ''
  type: Contact
  url: https://www.petadd.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.petadd.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.petadd.com/sell#fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.petadd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.petadd.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/144040778/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/petaddcom
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/petadd_com/
created: '2026-12-24'
description: PETADD is a business-to-business wholesale marketplace for the pet trade, operated by BRAVE ROBOTS LTD (company number 17312266, London, United Kingdom) and founded in 2026. Independent pet shops discover pet-product brands, browse wholesale catalogues and order directly from suppliers; brands and distributors list products and receive orders from verified shops. Accounts are verified before wholesale prices, ordering and messaging open. PETADD publishes public JSON feeds of its wholesale product catalogue and approved suppliers (without prices or contacts), RSS feeds, and llms.txt / llms-full.txt descriptions for AI assistants.
image: https://www.petadd.com/og-image.png
json_schemas:
- name: PETADD products feed
  property_count: 8
  slug: petadd-com-products-feed
- name: PETADD suppliers feed
  property_count: 8
  slug: petadd-com-suppliers-feed
layout: provider
mcp_servers:
- description: 'Remote MCP endpoint on www.petadd.com, advertised as the protected resource in PETADD''s OAuth protected-resource metadata. An unauthenticated MCP initialize returns 401 with a WWW-Authenticate Bearer '
  name: PETADD MCP Server
  slug: petadd-mcp-server
modified: '2026-12-24'
name: PETADD
nav: Providers
network: true
overview: 'PETADD is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Wholesale, B2B, and Pet Supplies.


  PETADD''s developer surface includes authentication, documentation, engineering blog, support, signup flow, pricing, and 22 more developer resources.'
plans:
- name: PETADD Plans Pricing
  plan_count: 3
  slug: petadd-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: PETADD Rate Limits
  slug: petadd-com-rate-limits
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 29.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.4
    catalog_earned_first_party: 12.0
    catalog_gap: 65.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 27.9
    discoverability: 78.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PETADD Authentication
  slug: petadd-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PETADD Domain Security
  slug: petadd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PETADD Vulnerability Disclosure
  slug: petadd-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: petadd-com
tags:
- Company
- Marketplace
- Wholesale
- B2B
- Pet Supplies
- Retail
- E-Commerce
- JSON Feeds
website: https://www.petadd.com
---
