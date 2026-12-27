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
api_count: 1
apis:
- description: The Wix-provided Site MCP server for ohbibi.com, advertised in the site's llms.txt. It lets an AI agent read the site's business details and public content and search the Wix business-solution APIs in
  name: Oh BiBi Site MCP
  slug: site-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/oh-bibi/llms/oh-bibi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oh-bibi-llms.txt
- group: agent
  href: https://artifacts.apis.io/oh-bibi/mcp/oh-bibi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oh-bibi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oh-bibi/well-known/oh-bibi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oh-bibi-well-known.yml
- group: other
  href: https://artifacts.apis.io/oh-bibi/hosts/oh-bibi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oh-bibi-hosts.yml
- group: other
  href: https://artifacts.apis.io/oh-bibi/vendors/oh-bibi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oh-bibi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oh-bibi/security/oh-bibi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oh-bibi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ohbibi.com/
- group: operate
  title: ''
  type: Support
  url: https://www.ohbibi.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ohbibi.com/terms-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ohbibi.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ohbibi.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Oh BiBi is a mobile game studio with no developer program; the only machine-readable surface on ohbibi.com is the Wix platform's generic Site MCP (/_api/mcp) and Wix-generated llms.txt and well-known files, which Wix operates for every site it hosts.
  evidence:
  - status: 200
    url: https://www.ohbibi.com/llms.txt
  - status: 200
    url: https://www.ohbibi.com/_api/mcp
  - status: 403
    url: https://www.ohbibi.com/mcp
  reason: tenant-only
  state: none
created: '2026-12-23'
description: 'Oh BiBi is a Paris-based independent mobile game studio (Oh BiBi SAS, founded in 2012) that makes free-to-play games for iOS and Android, including BEAST, FRAG Pro Shooter, SUP Multiplayer Racing, Motor World: Car Factory and GO GO MAGNET!. It publishes no developer program or public API of its own; its Wix-hosted website advertises the platform-provided Wix Site MCP endpoint in its llms.txt, which exposes the site''s public content to AI agents. Backed by Atomico.'
image: https://static.wixstatic.com/media/a0fa23_b6693e68bd8b4fe9ae21f4ad7d95cb7f~mv2.png/v1/fill/w_2500,h_1754,al_c/a0fa23_b6693e68bd8b4fe9ae21f4ad7d95cb7f~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.ohbibi.com; 10 tools listed.
  name: Oh BiBi Site MCP (Wix Site Visitor Assistant)
  slug: site-visitor-assistant-for-site-oh-bibi-https-www-ohbibi-com-api-mcp
modified: '2026-12-23'
name: Oh BiBi
nav: Providers
network: true
overview: 'Oh BiBi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile Games, Gaming, Game Studio, and Entertainment.


  Oh BiBi''s developer surface includes support and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 12.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oh BiBi Domain Security
  slug: oh-bibi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oh-bibi
tags:
- Company
- Mobile Games
- Gaming
- Game Studio
- Entertainment
- France
website: https://www.ohbibi.com/
---
