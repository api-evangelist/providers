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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ventiva/well-known/ventiva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ventiva-well-known.yml
- group: other
  href: https://artifacts.apis.io/ventiva/hosts/ventiva-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ventiva-hosts.yml
- group: other
  href: https://artifacts.apis.io/ventiva/vendors/ventiva-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ventiva-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ventiva/security/ventiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ventiva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ventiva.com/
- group: company
  title: ''
  type: Blog
  url: https://ventiva.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://ventiva.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ventiva.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ventiva.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ventiva-inc./
- group: company
  title: ''
  type: Newsroom
  url: https://ventiva.com/news/
- group: company
  title: ''
  type: Careers
  url: https://ventiva.com/careers/
coverage:
  checked: '2026-12-24'
  detail: Ventiva (ventiva.com) sells solid-state ionic cooling hardware to OEMs; its WordPress site links no developer, API, docs or SDK pages, and no OpenAPI, AsyncAPI, GraphQL or MCP contract was found on ventiva.com or api.ventiva.com.
  evidence:
  - status: 200
    url: https://ventiva.com/
  - status: 200
    url: https://ventiva.com/sitemap_index.xml
  - status: 404
    url: https://ventiva.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Ventiva Inc. is a Silicon Valley thermal-management company headquartered in Fremont, California, that builds solid-state ionic cooling solutions. Its modules use electrohydrodynamic (EHD) technology to move air with no moving parts, no vibration and no noise, and are integrated with fin stacks and vapor chambers or heat pipes into modular cooling platforms for thin and light AI-ready laptops, mini PCs, industrial vision systems and high-density server racks. The company works with OEMs, chip manufacturers and system partners. Ventiva does not publish a public developer API.
image: https://ventiva.com/wp-content/uploads/2026/04/ventiva-logo-black.svg
layout: provider
mcp_servers:
- description: 'ventiva.com, a WordPress site, advertises an OAuth-protected MCP endpoint in its /.well-known/oauth-protected-resource document. The WordPress REST index at /wp-json/mcp lists three routes: /mcp, /mcp'
  name: Ventiva MCP Server (WordPress site MCP endpoint)
  slug: ventiva-mcp-server-wordpress-site-mcp-endpoint
modified: '2026-12-24'
name: Ventiva
nav: Providers
network: true
overview: 'Ventiva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Thermal Management, Ionic Cooling, Hardware, and Semiconductors.


  Ventiva''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 10.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 8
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
    discoverability: 53.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ventiva Domain Security
  slug: ventiva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ventiva
tags:
- Company
- Thermal Management
- Ionic Cooling
- Hardware
- Semiconductors
- Electronics
- AI Infrastructure
website: https://ventiva.com/
---
