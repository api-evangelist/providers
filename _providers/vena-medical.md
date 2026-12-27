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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Platform-provided Model Context Protocol server that Wix serves for the Vena Medical website. It lets an AI agent read public site content (business details, site search) and call Wix site APIs on a v
  name: Vena Medical Site MCP (Wix)
  slug: site-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/vena-medical/llms/vena-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vena-medical-llms.txt
- group: agent
  href: https://artifacts.apis.io/vena-medical/mcp/vena-medical-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vena-medical-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vena-medical/well-known/vena-medical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vena-medical-well-known.yml
- group: other
  href: https://artifacts.apis.io/vena-medical/hosts/vena-medical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vena-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/vena-medical/vendors/vena-medical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vena-medical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vena-medical/security/vena-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vena-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.venamed.ca/
- group: company
  title: ''
  type: About
  url: https://www.venamed.ca/canada-our-team
- group: company
  title: ''
  type: Newsroom
  url: https://www.venamed.ca/canada-news-updates
- group: operate
  title: ''
  type: Contact
  url: https://forms.zohopublic.com/venamedical/form/ContactVenaMedical/formperma/qWhlNGiPhp6sEROkE7I_qUBt-Ly8DPRrX8hQI4g56J4
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/venamedical
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vena_medical
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@venamedical
created: '2026-12-24'
description: Vena Medical is a Kitchener, Ontario medical technology company founded by University of Waterloo engineering graduates. It makes the Vena MicroAngioscope, a flexible sub-millimeter camera that gives physicians a forward-looking, full-color view inside veins and arteries, used in peripheral and coronary vessels in the United States and peripheral, coronary and neurovascular vessels in Canada. The company sells a physical medical device and publishes no developer API of its own; its Wix-built website serves a platform-provided site MCP server and llms.txt. Backed by Y Combinator.
image: https://static.wixstatic.com/media/9247f5_a785d91bb720459b9ca46cdf08fd7a95%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/9247f5_a785d91bb720459b9ca46cdf08fd7a95%7Emv2.jpg
layout: provider
mcp_servers:
- description: The Vena Medical website (www.venamed.ca) is built on Wix, and Wix serves a platform-provided "Site Visitor Assistant" MCP server for the site at https://www.venamed.ca/_api/mcp, advertised in the sit
  name: Site Visitor Assistant for site "Vena Medical" (https://www.venamed.ca/_api/mcp)
  slug: site-visitor-assistant-for-site-vena-medical-https-www-venamed-ca-api-mcp
modified: '2026-12-24'
name: Vena Medical
nav: Providers
network: true
overview: 'Vena Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Medical Technology, and Cardiovascular.


  Vena Medical''s developer surface includes YouTube channel and 12 more developer resources.'
plans:
- name: Vena Medical Plans Pricing
  plan_count: 0
  slug: vena-medical-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Vena Medical Rate Limits
  slug: vena-medical-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 86.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vena Medical Domain Security
  slug: vena-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vena-medical
tags:
- Company
- Medical Devices
- Healthcare
- Medical Technology
- Cardiovascular
- Imaging
- Canada
website: https://www.venamed.ca/
---
