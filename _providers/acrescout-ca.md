---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/acrescout-ca/plans/acrescout-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acrescout-ca-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/acrescout-ca/llms/acrescout-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acrescout-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/acrescout-ca/mcp/acrescout-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acrescout-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/acrescout-ca/hosts/acrescout-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acrescout-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/acrescout-ca/vendors/acrescout-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acrescout-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/acrescout-ca/security/acrescout-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acrescout-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acrescout.ca/
- group: company
  title: ''
  type: About
  url: https://acrescout.ca/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acrescout.ca/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acrescout.ca/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://acrescout.ca/plans
- group: commercial
  href: https://artifacts.apis.io/acrescout-ca/terms/acrescout-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acrescout-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acrescout-ca/privacy/acrescout-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acrescout-ca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acrescout-ca/eligibility/acrescout-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acrescout-ca-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acrescout-ca/ai-preferences/acrescout-ca-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acrescout-ca-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acrescout-ca/data-license/acrescout-ca-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acrescout-ca-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No public API documentation or machine‑readable contract was found on the provider's site.
  evidence:
  - status: 404
    url: https://acrescout.ca/api
  reason: no-developer-program
  state: none
created: '2026-10-31'
description: AcreScout is a Canadian land‑for‑sale platform that aggregates rural property listings across Canada, ranking them by price per acre, water frontage and value. Operated by Buretto Technologies Inc., the service provides data from public sources such as Kijiji, CREA, Centris and Zillow, and offers tools for filtering by region, size, price and amenities. It includes detailed information on taxes, approvals and ownership limits for Canadian citizens and residents, and supplies open‑data credits and licensing information.
image: https://acrescout.ca/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at acrescout.ca.
  name: AcreScout MCP Server
  slug: acrescout-ca-mcp-yml
modified: '2026-10-31'
name: AcreScout
nav: Providers
network: true
overview: 'AcreScout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Canada, Land Listings, Data Aggregation, and Open Data.


  AcreScout''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: AcreScout Plans Pricing
  plan_count: 3
  slug: acrescout-ca-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.48
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acrescout-ca/acrescout-ca-2026-12-08T090924.png
security:
- kind: domain-security
  name: AcreScout Domain Security
  slug: acrescout-ca-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acrescout-ca
tags:
- Real Estate
- Canada
- Land Listings
- Data Aggregation
- Open Data
website: https://acrescout.ca/
---
