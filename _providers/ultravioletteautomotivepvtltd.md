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
    agentic_commerce: platform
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ultravioletteautomotivepvtltd/llms/ultravioletteautomotivepvtltd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultravioletteautomotivepvtltd-llms.txt
- group: agent
  href: https://artifacts.apis.io/ultravioletteautomotivepvtltd/mcp/ultravioletteautomotivepvtltd-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ultravioletteautomotivepvtltd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ultravioletteautomotivepvtltd/well-known/ultravioletteautomotivepvtltd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ultravioletteautomotivepvtltd-well-known.yml
- group: other
  href: https://artifacts.apis.io/ultravioletteautomotivepvtltd/hosts/ultravioletteautomotivepvtltd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ultravioletteautomotivepvtltd-hosts.yml
- group: other
  href: https://artifacts.apis.io/ultravioletteautomotivepvtltd/vendors/ultravioletteautomotivepvtltd-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ultravioletteautomotivepvtltd-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ultravioletteautomotivepvtltd/security/ultravioletteautomotivepvtltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultravioletteautomotivepvtltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ultraviolette.com
- group: company
  title: ''
  type: Blog
  url: https://blog.ultraviolette.com/
- group: start
  title: ''
  type: Login
  url: https://www.ultraviolette.com/signin
- group: company
  title: ''
  type: Newsroom
  url: https://www.ultraviolette.com/press
- group: operate
  title: ''
  type: Support
  url: https://www.ultraviolette.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.ultraviolette.com/faq
- group: company
  title: ''
  type: About
  url: https://www.ultraviolette.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ultraviolette.com/privacy/privacy_notice.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.ultraviolette.com/homepage/pdf/WebsiteTermsofUse.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ultraviolette-automotive/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/UltravioletteEV
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCWWTQuQdiYZNW2HncFFbHrg/featured
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ultraviolette_automotive/
coverage:
  checked: '2026-12-25'
  detail: www.ultraviolette.com schema.org Organization block names legalName "Ultraviolette Automotive Private Limited"; no developer portal or API docs linked from the site.
  evidence:
  - status: 200
    url: https://www.ultraviolette.com
  - status: 200
    url: https://blog.ultraviolette.com/
  - status: 200
    url: https://www.ultraviolette.com/contact
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Ultraviolette (legal entity Ultraviolette Automotive Private Limited, founded 2016) is an Indian manufacturer of high-performance electric motorcycles such as the F77, X-47 and Shockwave, building its own battery technology and connected smart-tech platform. Its website offers model configuration, test-ride booking, retail locations, press and support. No public developer API or documentation was found on its site.
image: https://assets.ultraviolette.com/website/india/schema/uv-logo.svg
layout: provider
mcp_servers:
- description: 'Ultraviolette publishes no MCP server or developer API of its own. Its UV Airspace merchandise store (airspace.ultraviolette.com, a Shopify store) serves Shopify''s generic platform MCP endpoints: the '
  name: Ultraviolette MCP Server
  slug: universal-commerce
modified: '2026-12-25'
name: Ultraviolette
nav: Providers
network: true
overview: 'Ultraviolette is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Electric Motorcycles, Automotive, and Mobility.


  Ultraviolette''s developer surface includes engineering blog, support, FAQ, YouTube channel, and 15 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: platform-generated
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
  name: Ultraviolette Domain Security
  slug: ultravioletteautomotivepvtltd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ultravioletteautomotivepvtltd
tags:
- Company
- Electric Vehicles
- Electric Motorcycles
- Automotive
- Mobility
- India
website: https://www.ultraviolette.com
---
