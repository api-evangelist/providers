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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/underground-cellar/llms/underground-cellar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/underground-cellar-llms.txt
- group: agent
  href: https://artifacts.apis.io/underground-cellar/well-known/underground-cellar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/underground-cellar-well-known.yml
- group: other
  href: https://artifacts.apis.io/underground-cellar/hosts/underground-cellar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/underground-cellar-hosts.yml
- group: other
  href: https://artifacts.apis.io/underground-cellar/vendors/underground-cellar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/underground-cellar-vendors.yml
- group: auth
  href: https://artifacts.apis.io/underground-cellar/security/underground-cellar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/underground-cellar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://undergroundcellar.com/
- group: company
  title: ''
  type: Blog
  url: https://undergroundcellar.com/blogs/the-cellar-door
- group: company
  title: ''
  type: About
  url: https://undergroundcellar.com/blogs/the-cellar-door/about-underground-cellar
- group: operate
  title: ''
  type: Support
  url: https://undergroundcellar.com/pages/contact
- group: operate
  title: ''
  type: FAQ
  url: https://undergroundcellar.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://undergroundcellar.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://undergroundcellar.com/policies/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/ucellar
- group: company
  title: ''
  type: Facebook
  url: https://facebook.com/ucellar
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/undergroundcellar
coverage:
  checked: '2026-12-24'
  detail: Underground Cellar runs a consumer Shopify wine storefront at undergroundcellar.com with no developer docs, API reference or developer host linked from its site; contract discovery on undergroundcellar.com and api.undergroundcellar.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface, and api./developers. subdomains do not resolve.
  evidence:
  - status: 200
    url: https://undergroundcellar.com/
  - status: 200
    url: https://undergroundcellar.com/policies/terms-of-service
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Underground Cellar is a US online wine retailer that sells curated daily wine collections (featuring wineries from Napa Valley, France, Italy and beyond) at a single fixed price, with surprise upgrades to higher-value and rare cult bottles mixed into orders at no extra cost. Its storefront at undergroundcellar.com runs on Shopify and it publishes The Cellar Door blog. It publishes no public developer API or developer documentation.
image: https://undergroundcellar.com/cdn/shop/files/UC-Logo_orange-white_e721f612-1857-4a1a-a47c-630b4924502c.jpg?height=630&pad_color=211c2b&v=1731438207&width=630
layout: provider
modified: '2026-12-24'
name: Underground Cellar
nav: Providers
network: true
overview: 'Underground Cellar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wine, E-Commerce, Retail, and Beverages.


  Underground Cellar''s developer surface includes engineering blog, support, FAQ, and 12 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Underground Cellar Domain Security
  slug: underground-cellar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: underground-cellar
tags:
- Company
- Wine
- E-Commerce
- Retail
- Beverages
- Consumer
website: https://undergroundcellar.com/
---
