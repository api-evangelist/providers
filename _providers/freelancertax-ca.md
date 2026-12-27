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
- description: 'A self‑serve API for verified Canadian tax math: self‑employed tax, CPP, GST/HST, payroll — computed by an engine gated by 300,000+ automated checks. Join the waitlist.'
  name: Tax API
  slug: tax-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/freelancertax-ca/llms/freelancertax-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freelancertax-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/freelancertax-ca/mcp/freelancertax-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freelancertax-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/freelancertax-ca/hosts/freelancertax-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freelancertax-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/freelancertax-ca/vendors/freelancertax-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freelancertax-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/freelancertax-ca/security/freelancertax-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freelancertax-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freelancertax.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://freelancertax.ca/tax-api/
- group: company
  title: ''
  type: Blog
  url: https://freelancertax.ca/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freelancertax.ca/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freelancertax.ca/privacy.html
created: '2026-11-08'
description: FreelancerTax provides verified Canadian tax calculation tools for freelancers, offering free calculators, spreadsheets, and an upcoming API. The platform computes self‑employment income, CPP, GST/HST, and payroll figures using engines re‑verified by over 300,000 automated checks per release, ensuring compliance with CRA and Revenu Québec rules. It also offers open datasets and plans for metered REST endpoints for developers.
image: https://freelancertax.ca/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at freelancertax.ca.
  name: FreelancerTax MCP Server
  slug: freelancertax-ca-mcp-yml
modified: '2026-11-08'
name: FreelancerTax
nav: Providers
network: true
overview: 'FreelancerTax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Tax, Canada, and Freelancers.


  FreelancerTax''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freelancertax-ca/freelancertax-ca-2026-12-08T210754.png
security:
- kind: domain-security
  name: FreelancerTax Domain Security
  slug: freelancertax-ca-domain-security
  summary_line: TLSv1.3
slug: freelancertax-ca
tags:
- Finance
- Tax
- Canada
- Freelancers
website: https://freelancertax.ca/
---
