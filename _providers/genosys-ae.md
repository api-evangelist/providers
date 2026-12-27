---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- description: GENOSYS MCP provides streaming HTTP tools for product search, checkout and order management.
  name: GENOSYS MCP
  slug: genosys-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/genosys-ae/security/genosys-ae-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/genosys-ae-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/genosys-ae/llms/genosys-ae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genosys-ae-llms.txt
- group: build
  href: https://artifacts.apis.io/genosys-ae/mcp/genosys-ae-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/genosys-ae-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/genosys-ae/mcp/genosys-ae-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genosys-ae-mcp.yml
- group: auth
  href: https://artifacts.apis.io/genosys-ae/well-known/genosys-ae-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genosys-ae-security.txt
- group: agent
  href: https://artifacts.apis.io/genosys-ae/well-known/genosys-ae-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genosys-ae-well-known.yml
- group: other
  href: https://artifacts.apis.io/genosys-ae/hosts/genosys-ae-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genosys-ae-hosts.yml
- group: other
  href: https://artifacts.apis.io/genosys-ae/vendors/genosys-ae-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genosys-ae-vendors.yml
- group: auth
  href: https://artifacts.apis.io/genosys-ae/security/genosys-ae-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/genosys-ae-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/genosys-ae/security/genosys-ae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genosys-ae-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genosys.ae/
- group: company
  title: ''
  type: About
  url: https://genosys.ae/about
- group: other
  title: ''
  type: Brand
  url: https://genosys.ae/brand
- group: docs
  title: ''
  type: Documentation
  url: https://genosys.ae/products
- group: company
  title: ''
  type: Blog
  url: https://genosys.ae/blog
- group: operate
  title: ''
  type: Contact
  url: https://genosys.ae/contact
- group: other
  title: ''
  type: Delivery
  url: https://genosys.ae/delivery
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genosys.ae/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genosys.ae/terms
created: '2026-11-09'
description: GENOSYS is the official Korean dermacosmetics distributor in the United Arab Emirates, operating since 2019. It offers a range of professional skin care products including serums, creams, microneedling solutions, and sun protection, with free shipping on orders over 1000 AED and secure checkout via Stripe. The company provides training, partner programs, and customer support through its Dubai-based office, serving both retail and professional markets across the UAE.
image: https://genosys.ae/images/genosys-share-2026-10.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at genosys.ae.
  name: GENOSYS MCP Server
  slug: genosys-ae-mcp-yml
modified: '2026-11-09'
name: GENOSYS
nav: Providers
network: true
overview: 'GENOSYS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cosmetics, Distributor, United Arab Emirates, Skincare, and Korean.


  GENOSYS''s developer surface includes documentation, engineering blog, and 17 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 14.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GENOSYS Domain Security
  slug: genosys-ae-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GENOSYS Vulnerability Disclosure
  slug: genosys-ae-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: genosys-ae
tags:
- Cosmetics
- Distributor
- United Arab Emirates
- Skincare
- Korean
website: https://genosys.ae/
---
