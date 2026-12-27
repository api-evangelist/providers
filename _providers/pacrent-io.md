---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server (io.pacrent/landlord-law) answering US landlord-tenant money rules by state with statute citations — late-fee limits and grace days, security-deposit return deadlines
  name: PacRent Landlord-Law MCP Server
  slug: landlord-law-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pacrent-io/plans/pacrent-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pacrent-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pacrent-io/conventions/pacrent-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pacrent-io-conventions.yml
- group: other
  href: https://artifacts.apis.io/pacrent-io/hosts/pacrent-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pacrent-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pacrent-io/integrations/pacrent-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pacrent-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pacrent-io/vendors/pacrent-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pacrent-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pacrent-io/security/pacrent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacrent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pacrent.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pacrent.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://pacrent.io/api-docs
- group: company
  title: ''
  type: Blog
  url: https://pacrent.io/news
- group: commercial
  title: ''
  type: Pricing
  url: https://pacrent.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://pacrent.io/auth/signup
- group: start
  title: ''
  type: Login
  url: https://pacrent.io/auth/login
- group: operate
  title: ''
  type: Support
  url: https://pacrent.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pacrent.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pacrent.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pacific-rentals-pro
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pacrent.io/privacy
created: '2026-12-25'
description: 'Pacific Rentals Pro (PacRent, pacrent.io) is a US rental property analysis and management platform for real estate investors: long-term and short-term rental cash-flow analysis on rent and property data powered by RentCast, plus rent collection, lease e-signing, a tenant portal, tenant screening, expense tracking and Schedule E exports. For agents it runs a public remote MCP server, io.pacrent/landlord-law, that answers US landlord-tenant money rules by state (late-fee caps, grace periods, security-deposit return deadlines, rent-increase notice) with statute citations, and performs rental maths such as cash-flow analysis and rent proration. A REST Property Analysis API is announced as coming soon.'
image: https://pacrent.io/opengraph-image?268abce9644b2cba
layout: provider
mcp_servers:
- description: Remote MCP server at pacrent.io over streamable HTTP; 9 tools listed.
  name: Pacific Rentals Pro MCP Server
  slug: io-pacrent-landlord-law
modified: '2026-12-25'
name: Pacific Rentals Pro
nav: Providers
network: true
overview: 'Pacific Rentals Pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Property Management, Rental Property, Landlord-Tenant Law, and MCP.


  Pacific Rentals Pro''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, support, and 12 more developer resources.'
plans:
- name: Pacific Rentals Pro Plans Pricing
  plan_count: 3
  slug: pacrent-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Pacific Rentals Pro Rate Limits
  slug: pacrent-io-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 23.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pacific Rentals Pro Domain Security
  slug: pacrent-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pacrent-io
tags:
- Real Estate
- Property Management
- Rental Property
- Landlord-Tenant Law
- MCP
- Investment Analysis
- PropTech
website: https://pacrent.io/
---
