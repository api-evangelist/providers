---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Per Unacast's pricing page, its Location Data, Foot Traffic Data, Consumer Enrichment Data and Data Linkages products are delivered through APIs or batch data feeds, with access and prices given on re
  name: Unacast Data APIs
  slug: unacast-data-apis
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/unacast/integrations/unacast-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unacast-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/unacast/plans/unacast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unacast-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/unacast/llms/unacast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unacast-llms.txt
- group: other
  href: https://artifacts.apis.io/unacast/hosts/unacast-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unacast-hosts.yml
- group: other
  href: https://artifacts.apis.io/unacast/vendors/unacast-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unacast-vendors.yml
- group: build
  href: https://artifacts.apis.io/unacast/packages/unacast-packages.yml
  title: ''
  type: SDKs
  url: packages/unacast-packages.yml
- group: build
  href: https://artifacts.apis.io/unacast/packages/unacast-packages.yml
  title: ''
  type: Packages
  url: packages/unacast-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unacast.com/
- group: auth
  href: https://artifacts.apis.io/unacast/security/unacast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unacast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unacast.com/
- group: company
  title: ''
  type: About
  url: https://www.unacast.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unacast.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.unacast.com/blogs
- group: company
  title: ''
  type: Newsroom
  url: https://www.unacast.com/newsroom
- group: operate
  title: ''
  type: Contact
  url: https://www.unacast.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unacast.com/terms-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unacast.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unacast
- group: company
  title: ''
  type: Twitter
  url: https://x.com/unacast
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unacast/
created: '2026-12-24'
description: Unacast is a location intelligence and location data company founded in 2015 by Thomas Walle and Kjartan Slette. It turns human mobility data into foot traffic data, global location data, identity graphing and resolution, consumer data enrichment and data linkages (MAID to hashed email and IP). Customers include adtech/martech, real estate, retail, government and logistics organizations. Per its pricing page, data reaches customers through APIs, cloud solutions or batch data feeds, and prices are given on request. Unacast's documentation host (docs.unacast.com) now says the Aggregated Location Insights products it documented carry on as a new company, Pine59, and links to Pine59's docs and HTTP API reference.
image: https://cdn.prod.website-files.com/661d3eb71206816721de67f8/661d3eb71206816721de6820_unacast-logo-black-dot_orange-rgb.svg
layout: provider
modified: '2026-12-24'
name: Unacast
nav: Providers
network: true
overview: 'Unacast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Location Data, Location Intelligence, Foot Traffic, and Geospatial.


  Unacast''s developer surface includes documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Unacast Plans Pricing
  plan_count: 6
  slug: unacast-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Unacast Rate Limits
  slug: unacast-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 21.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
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
  name: Unacast Domain Security
  slug: unacast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unacast
tags:
- Company
- Location Data
- Location Intelligence
- Foot Traffic
- Geospatial
- Identity Resolution
- Data Enrichment
- Mobility Data
website: https://www.unacast.com/
---
