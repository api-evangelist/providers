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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://mtnops.com/blogs/journal
- group: company
  title: ''
  type: BlogRSS
  url: https://mtnops.com/blogs/journal.atom
- group: company
  title: ''
  type: Website
  url: https://mtnops.com
- group: operate
  title: ''
  type: Support
  url: https://mtnops.com/pages/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://mtnops.com/account/register
- group: start
  title: ''
  type: Login
  url: https://mtnops.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mtnops.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mtnops.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/mtnops/well-known/mtnops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mtnops-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mtnops/authentication/mtnops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mtnops-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mtnops/llms/mtnops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mtnops-llms.txt
- group: auth
  href: https://artifacts.apis.io/mtnops/security/mtnops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtnops-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mtnops/terms/mtnops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mtnops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mtnops/privacy/mtnops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mtnops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mtnops/eligibility/mtnops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mtnops-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mtnops/data-license/mtnops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mtnops-data-license.yml
created: '2026-07-17'
description: MTN OPS is an American-owned outdoor performance nutrition and lifestyle brand founded in 2014 and headquartered in Fruit Heights, Utah. The company develops, manufactures, and sells energy and nutrition supplements (pre-workout, protein, hydration, creatine, and energy bars) alongside apparel and gear for hunters, tactical professionals, military, and outdoor athletes, running a "Conquer Hunger" program that donates one meal for every order placed. MTN OPS is a direct-to-consumer, internet-first retailer operating on the Shopify platform and is backed by Norwest Venture Partners. It publishes no bespoke developer API; the only machine-readable surfaces on its domain are the Shopify New Customer Accounts OIDC discovery documents and a Shopify-generated agent-commerce llms.txt. This profile was surfaced as a Norwest portfolio lead and enriched from the provider's live public surface.
image: https://mtnops.com/cdn/shop/files/Stretch_Logo_-_Grey-Orange_881ebcf3-f902-459c-ad2e-a8d5d95c3632.svg?v=1704300859
layout: provider
mcp_servers:
- description: Remote MCP server at mtnops.com over HTTP; 13 tools listed.
  name: MTN OPS MCP Server
  slug: mtnops
modified: '2026-10-06'
name: MTN OPS
nav: Providers
network: true
overview: 'MTN OPS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Consumer Products, and Nutrition.


  MTN OPS''s developer surface includes engineering blog, support, signup flow, authentication, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mtnops/mtnops-2026-08-07T184431.png
security:
- kind: authentication
  name: MTN OPS Authentication
  slug: mtnops-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MTN OPS Domain Security
  slug: mtnops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mtnops
tags:
- Company
- E-Commerce
- Retail
- Consumer Products
- Nutrition
- Supplements
- Outdoor
- Shopify
website: https://mtnops.com
---
