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
    agentic_commerce: false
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to Fibre Compare data as discovered at https://fibrecompare.com/graphql
  name: Fibre Compare GraphQL API
  slug: fibre-compare-graphql-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/fibrecompare-com/conformance/fibrecompare-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fibrecompare-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fibrecompare-com/mcp/fibrecompare-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fibrecompare-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/fibrecompare-com/hosts/fibrecompare-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fibrecompare-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fibrecompare-com/vendors/fibrecompare-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fibrecompare-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://fibrecompare.com/news/pricing-updates
- group: company
  title: ''
  type: Newsroom
  url: https://fibrecompare.com/news
- group: auth
  href: https://artifacts.apis.io/fibrecompare-com/security/fibrecompare-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fibrecompare-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fibrecompare.com/
- group: company
  title: ''
  type: About
  url: https://fibrecompare.com/about-us
- group: operate
  title: ''
  type: Help
  url: https://fibrecompare.com/guides
- group: company
  title: ''
  type: Blog
  url: https://fibrecompare.com/news/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fibrecompare.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fibrecompare.com/privacy-policy
- group: other
  title: ''
  type: CookiesPolicy
  url: https://fibrecompare.com/cookies-policy
created: '2026-11-07'
description: Comparison Systems Ltd operates the Fibre Compare platform, helping UK consumers compare broadband, TV and phone deals from major providers. The site offers a postcode‑based search to show the cheapest and fastest fibre broadband options, along with bundle deals and special offers. It provides guides, FAQs and contact information, and is run by Comparison Systems Ltd, a UK‑based company registered in Surrey.
image: https://fibrecompare.com/social-card/social-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at fibrecompare.com.
  name: Comparison Systems Ltd MCP Server
  slug: fibrecompare-com-mcp-yml
modified: '2026-11-07'
name: Comparison Systems Ltd
nav: Providers
network: true
overview: 'Comparison Systems Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Broadband, Comparison, United Kingdom, and Consumer.


  Comparison Systems Ltd''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 70.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Comparison Systems Ltd Domain Security
  slug: fibrecompare-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fibrecompare-com
tags:
- Company
- Broadband
- Comparison
- United Kingdom
- Consumer
website: https://fibrecompare.com/
---
