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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/westwinelements/llms/westwinelements-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/westwinelements-llms.txt
- group: agent
  href: https://artifacts.apis.io/westwinelements/mcp/westwinelements-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/westwinelements-mcp.yml
- group: agent
  href: https://artifacts.apis.io/westwinelements/well-known/westwinelements-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/westwinelements-well-known.yml
- group: other
  href: https://artifacts.apis.io/westwinelements/hosts/westwinelements-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/westwinelements-hosts.yml
- group: other
  href: https://artifacts.apis.io/westwinelements/vendors/westwinelements-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/westwinelements-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.westwinelements.com/leadership
- group: auth
  href: https://artifacts.apis.io/westwinelements/security/westwinelements-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westwinelements-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westwinelements.com
- group: company
  title: ''
  type: Blog
  url: https://www.westwinelements.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.westwinelements.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.westwinelements.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westwinelements.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westwinelements.com/terms-of-service
- group: other
  title: ''
  type: X
  url: https://x.com/WestwinElements
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@WestwinElements
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/westwinelements
coverage:
  checked: '2026-12-25'
  detail: Westwin Elements is a nickel refiner whose Wix-built site www.westwinelements.com links no developer portal, docs, API reference or GitHub org, and fixed-path spec probes (/openapi.json, /swagger.json) return 404; the only "api" strings in the page are Wix platform internals.
  evidence:
  - status: 200
    url: https://www.westwinelements.com
  - status: 404
    url: https://www.westwinelements.com/openapi.json
  - status: 404
    url: https://www.westwinelements.com/swagger.json
  reason: not-a-software-company
  state: none
created: '2026-12-25'
description: Westwin Elements is a US critical-minerals company scaling what it describes as America's only Class 1 nickel refinery. It operates a nickel carbonyl refining facility in Lawton, Oklahoma, and plans a commercial facility at the Belwood Industrial Site in Natchez, Mississippi, aiming to provide a domestic supply of high-purity nickel for the defense, energy and manufacturing industrial base and reduce reliance on foreign imports. The company was surfaced through the API Evangelist harvest backlog (secondary market, EquityZen) and does not publish a public developer API.
image: https://static.wixstatic.com/media/393c08_8afebe5515da442bb886d07bfa09e13f~mv2.png
layout: provider
mcp_servers:
- description: Site search, business details, and site actions such as browsing, booking, and starting a purchase (from the server card).
  name: Westwin Elements MCP Server
  slug: com-westwinelements-www-site-mcp
modified: '2026-12-25'
name: Westwin Elements
nav: Providers
network: true
overview: 'Westwin Elements is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Critical Minerals, Nickel, Refining, and Metals.


  Westwin Elements'' developer surface includes engineering blog, support, YouTube channel, and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 11.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.15
  coverage:
    artifact_dirs: 9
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
    discoverability: 70.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Westwin Elements Domain Security
  slug: westwinelements-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: westwinelements
tags:
- Company
- Critical Minerals
- Nickel
- Refining
- Metals
- Manufacturing
- Supply Chain
website: https://www.westwinelements.com
---
