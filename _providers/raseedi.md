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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://raseediapp.com
- group: company
  title: ''
  type: Blog
  url: https://www.raseediapp.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raseediapp.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/raseedi/llms/raseedi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raseedi-llms.txt
- group: agent
  href: https://artifacts.apis.io/raseedi/mcp/raseedi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/raseedi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/raseedi/security/raseedi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raseedi-domain-security.yml
- group: other
  href: https://artifacts.apis.io/raseedi/privacy/raseedi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raseedi-privacy-policy.yml
created: '2026-07-17'
description: Raseedi is an Egyptian financial technology platform that helps underbanked users manage their spending and save money. Through its mobile app it offers free and discounted calls, mobile top-ups and bill payments, cash loans, and a smart dialer, building a community for financial control and savings. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network, Raseedi runs a Wix-hosted marketing site with no first-party developer API; its only machine-readable surface is a published llms.txt and the generic Wix Site MCP endpoint.
image: https://raseediapp.com/favicon.ico
layout: provider
mcp_servers:
- description: 'Raseedi''s marketing site (raseediapp.com) is hosted on Wix and exposes the generic Wix Site MCP endpoint. This is platform-provided infrastructure, NOT a first-party Raseedi product API. It answers a '
  name: Raseedi Site MCP
  slug: raseedi-site-mcp
modified: '2026-07-20'
name: Raseedi
nav: Providers
network: true
overview: 'Raseedi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Mobile Payments, and Egypt.


  Raseedi''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 20.4
      score: 5.1
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 6.2
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raseedi/raseedi-2026-09-02T152905.png
security:
- kind: domain-security
  name: Raseedi Domain Security
  slug: raseedi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raseedi
tags:
- Company
- Fintech
- Financial Services
- Mobile Payments
- Egypt
- Lending
- Telecommunications
- Financial Inclusion
website: https://raseediapp.com
---
