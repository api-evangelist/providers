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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/abacus-storage-king/llms/abacus-storage-king-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abacus-storage-king-llms.txt
- group: agent
  href: https://artifacts.apis.io/abacus-storage-king/mcp/abacus-storage-king-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abacus-storage-king-mcp.yml
- group: agent
  href: https://artifacts.apis.io/abacus-storage-king/well-known/abacus-storage-king-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abacus-storage-king-well-known.yml
- group: other
  href: https://artifacts.apis.io/abacus-storage-king/hosts/abacus-storage-king-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abacus-storage-king-hosts.yml
- group: other
  href: https://artifacts.apis.io/abacus-storage-king/vendors/abacus-storage-king-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abacus-storage-king-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.storageking.com.au/pages/releases
- group: auth
  href: https://artifacts.apis.io/abacus-storage-king/security/abacus-storage-king-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abacus-storage-king-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.storageking.com.au/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.storageking.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.storageking.com.au/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.storageking.com.au/pages/advice-and-faqs
- group: company
  title: ''
  type: Blog
  url: https://www.storageking.com.au/blogs/hints-and-tips/
- group: company
  title: ''
  type: About
  url: https://www.storageking.com.au/pages/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.storageking.com.au/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storageking.com.au/pages/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/storage-king
- group: commercial
  href: https://artifacts.apis.io/abacus-storage-king/terms/abacus-storage-king-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abacus-storage-king-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abacus-storage-king/privacy/abacus-storage-king-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abacus-storage-king-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abacus-storage-king/eligibility/abacus-storage-king-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abacus-storage-king-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/abacus-storage-king/data-license/abacus-storage-king-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abacus-storage-king-data-license.yml
created: '2026-10-21'
description: 'Abacus Storage King (ASX: ASK), which now trades as Storage King Group, is an ASX-listed self-storage owner and operator. Its stapled entities are Abacus Storage Operations Limited and Abacus Storage Property Trust. Under the Storage King brand it runs a network of more than 200 owned and managed self-storage facilities across Australia and New Zealand, renting storage units to households and businesses. It publishes no public developer API, documentation or developer portal; its web presence is the consumer storage site www.storageking.com.au and the investor site investors.storageking.com.au.'
image: https://cdn.shopify.com/s/files/1/0349/4497/4893/files/storage-king-business-commercial_op2.jpg?v=1750836986
layout: provider
mcp_servers:
- description: www.storageking.com.au runs on Shopify. Shopify serves a Storefront MCP endpoint at /api/mcp on every storefront, and on this store it answers. Storage King does not document or advertise this endpoin
  name: Storage King Storefront MCP (Shopify platform)
  slug: storage-king-storefront-mcp-shopify-platform
modified: '2026-10-21'
name: Abacus Storage King
nav: Providers
network: true
overview: 'Abacus Storage King is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Self Storage, Real Estate, REIT, and Australia.


  Abacus Storage King''s developer surface includes changelog, support, engineering blog, and 17 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abacus-storage-king/abacus-storage-king-2026-11-03T120141.png
security:
- kind: domain-security
  name: Abacus Storage King Domain Security
  slug: abacus-storage-king-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abacus-storage-king
tags:
- Company
- Self Storage
- Real Estate
- REIT
- Australia
- New Zealand
- ASX Listed
website: https://www.storageking.com.au/
---
