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
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 12.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official remote Model Context Protocol server (com.1stdibs/1stDibs) for browsing and searching luxury design items on the 1stDibs marketplace. Streamable-HTTP transport, API-key authentication.
  name: 1stDibs MCP Server
  slug: 1stdibs-mcp-server
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.1stdibs.com
- group: agent
  href: https://artifacts.apis.io/1stdibs/mcp/1stdibs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1stdibs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/1stdibs/llms/1stdibs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1stdibs-llms.txt
- group: auth
  href: https://artifacts.apis.io/1stdibs/security/1stdibs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1stdibs-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1stdibs
- group: operate
  title: ''
  type: Support
  url: https://support.1stdibs.com/hc/en-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.1stdibs.com/about/user-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1stdibs.com/about/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://www.1stdibs.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.1stdibs.com/blogs/the-study
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pulsemcp.com/servers/1stdibs
- group: commercial
  href: https://artifacts.apis.io/1stdibs/terms/1stdibs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1stdibs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1stdibs/privacy/1stdibs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1stdibs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1stdibs/eligibility/1stdibs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1stdibs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/1stdibs/data-license/1stdibs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1stdibs-data-license.yml
created: '2026-07-17'
description: 1stDibs is an online marketplace for luxury antiques, vintage and modern furniture, fine art, jewelry, watches, and fashion. It connects a global network of vetted sellers and design dealers with buyers seeking curated, authenticated high-end goods, backed by purchase-protection and authenticity guarantees. 1stDibs does not operate a public REST/OpenAPI developer program; its documented machine-facing surface is an official Model Context Protocol (MCP) server, registered as com.1stdibs/1stDibs, that lets agents browse and search the marketplace.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/1stdibs.png
layout: provider
mcp_servers:
- description: MCP server for browsing and searching items on 1stDibs marketplace.
  name: 1stDibs
  slug: 1stdibs
modified: '2026-07-17'
name: 1stdibs
nav: Providers
network: true
overview: '1stdibs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Marketplace, Luxury Goods, and E-Commerce.


  1stdibs'' developer surface includes support, documentation, engineering blog, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 18.5
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/1stdibs/1stdibs-2026-08-07T160656.png
security:
- kind: domain-security
  name: 1stdibs Domain Security
  slug: 1stdibs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 1stdibs
tags:
- Company
- Retail
- Marketplace
- Luxury Goods
- E-Commerce
- Furniture
- Art
- Jewelry
- MCP
website: https://www.1stdibs.com
---
