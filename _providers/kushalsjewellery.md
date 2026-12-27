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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Kushals Jewellery storefront.
  name: Kushals API
  slug: kushals-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kushalsjewellery/llms/kushalsjewellery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kushalsjewellery-llms.txt
- group: agent
  href: https://artifacts.apis.io/kushalsjewellery/well-known/kushalsjewellery-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kushalsjewellery-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kushals.com/pages/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kushals.com/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.kushals.com/account/login
- group: other
  href: https://artifacts.apis.io/kushalsjewellery/hosts/kushalsjewellery-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kushalsjewellery-hosts.yml
- group: other
  href: https://artifacts.apis.io/kushalsjewellery/vendors/kushalsjewellery-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kushalsjewellery-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kushalsjewellery/security/kushalsjewellery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kushalsjewellery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kushals.com
coverage:
  checked: '2026-12-05'
  detail: Company appears to be a jewellery retailer with no developer program or API surface.
  evidence:
  - status: 403
    url: https://equityzen.com/company/kushalsjewellery
  reason: not-a-software-company
  state: unreadable
created: '2026-12-05'
description: Kushals Jewellery is an online jewellery retailer offering a curated collection of rings, necklaces, earrings, and bracelets. The company operates a Shopify‑based e‑commerce storefront at kushals.com, showcasing product images, customer reviews, and a blog about jewellery trends. While primarily a consumer‑facing retail site, it provides basic contact information and a returns policy for shoppers.
image: http://www.kushals.com/cdn/shop/files/logo_new.png?v=1738446411&width=1200
layout: provider
modified: '2026-12-05'
name: Kushals Jewellery
nav: Providers
network: true
overview: Kushals Jewellery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Jewellery, Retail, E-Commerce, Shopify, and Fashion.
random_paper: 22
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kushalsjewellery/kushalsjewellery-2026-12-08T223630.png
security:
- kind: domain-security
  name: Kushals Jewellery Domain Security
  slug: kushalsjewellery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kushalsjewellery
tags:
- Jewellery
- Retail
- E-Commerce
- Shopify
- Fashion
website: https://www.kushals.com
---
