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
    consent_identity: signal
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.newlight.com/
- group: other
  title: ''
  type: Company
  url: https://www.newlight.com/company
- group: operate
  title: ''
  type: Support
  url: https://www.newlight.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.newlight.com/faq
- group: company
  title: ''
  type: Careers
  url: https://www.newlight.com/careers-1
- group: company
  title: ''
  type: Press
  url: https://www.newlight.com/newlight-media
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aircarbon.com/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Newlight-Technologies
- group: agent
  href: https://artifacts.apis.io/newlight-technologies/llms/newlight-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newlight-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/newlight-technologies/mcp/newlight-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/newlight-technologies-mcp.yml
- group: auth
  href: https://artifacts.apis.io/newlight-technologies/security/newlight-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newlight-technologies-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/newlight-technologies/terms/newlight-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newlight-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newlight-technologies/eligibility/newlight-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newlight-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/newlight-technologies/data-license/newlight-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newlight-technologies-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Newlight Technologies manufactures AirCarbon biomaterial and sells resin and finished foodware/accessories — software is not the product, and there is no developer program to profile: api., developer., developers. and docs.newlight.com all return NXDOMAIN, the Wix marketing site and the Webflow aircarbon.com product site expose no reference or spec, and the company''s GitHub org holds only three unreleased Elixir Req plugins that consume OTHER vendors'' APIs (Acumatica, Amazon SP-API, Wix eCommerce) rather than publish one of its own.'
  evidence:
  - note: DNS NXDOMAIN
    status: 0
    url: https://api.newlight.com/
  - note: DNS NXDOMAIN
    status: 0
    url: https://developer.newlight.com/
  - status: 400
    url: https://www.newlight.com/openapi.json
  - status: 404
    url: https://aircarbon.com/openapi.json
  - status: 400
    url: https://www.newlight.com/.well-known/agent-card.json
  - status: 200
    url: https://www.newlight.com/llms.txt
  - note: anonymous POST tools/list returned 9 Wix platform Site MCP tools
    status: 200
    url: https://www.newlight.com/_api/mcp
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Newlight Technologies, Inc. is a Huntington Beach, California biotechnology company founded in 2003 and incorporated in Delaware that produces AirCarbon, a PHB biomaterial made by naturally-occurring ocean microorganisms that consume air and greenhouse gas. The company operates a commercial-scale biomanufacturing plant and sells AirCarbon as resin to industrial partners and as finished goods under the Restore foodware and Covalent fashion-accessory brands, positioning the material as a carbon-negative, home-compostable, ocean-degradable replacement for petroleum plastic. Newlight is a materials manufacturer, not a software vendor: it publishes no developer program, no API reference and no machine-readable contract. Its only agent-reachable surface is the Wix platform Site MCP endpoint that its marketing site advertises in its own llms.txt.'
image: https://static.wixstatic.com/media/218375_ff4ad9528ae44cdd8a47215d9b4fd1da%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/218375_ff4ad9528ae44cdd8a47215d9b4fd1da%7Emv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.newlight.com over HTTP; 10 tools listed.
  name: Newlight Technologies MCP Server
  slug: newlight-site-mcp
modified: '2026-08-26'
name: Newlight Technologies
nav: Providers
network: true
overview: 'Newlight Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biomaterials, Materials Science, and Sustainability.


  Newlight Technologies'' developer surface includes support, FAQ, and 12 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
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
    developer_ergonomics: 4.7
    discoverability: 60.0
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newlight-technologies/newlight-technologies-2026-09-02T150741.png
security:
- kind: domain-security
  name: Newlight Technologies Domain Security
  slug: newlight-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newlight-technologies
tags:
- Company
- Biotechnology
- Biomaterials
- Materials Science
- Sustainability
- Carbon Capture
- Manufacturing
- Bioplastics
- Climate Technology
- Consumer Products
website: https://www.newlight.com/
---
