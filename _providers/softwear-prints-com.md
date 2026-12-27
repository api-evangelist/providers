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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Softwear Prints platform, documented at the developer portal.
  name: Softwear Prints API
  slug: softwear-prints-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/softwear-prints-com/llms/softwear-prints-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/softwear-prints-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/softwear-prints-com/mcp/softwear-prints-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/softwear-prints-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/softwear-prints-com/well-known/softwear-prints-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/softwear-prints-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/softwear-prints-com/hosts/softwear-prints-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/softwear-prints-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/softwear-prints-com/vendors/softwear-prints-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/softwear-prints-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/softwear-prints-com/security/softwear-prints-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/softwear-prints-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://softwear-prints.com/
- group: company
  title: ''
  type: Blog
  url: https://softwear-prints.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.softwear-prints.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.softwear-prints.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.softwear-prints.com/articles/getting-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.softwear-prints.com/datenschutz
- group: operate
  title: ''
  type: Support
  url: https://help.softwear-prints.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://softwear-prints.com/nutzungsbedingungen
created: '2026-11-24'
description: Softwear Prints Hannover offers a free online shop platform for custom printed textiles and embroidery, targeting businesses, clubs, and brands. Based in Hannover, Germany, they provide sustainable embroidery and textile printing services, with a focus on Made in Germany quality and eco‑friendly production.
image: https://static.softwear-prints.com/public/og-image-softwear-pritns-min%20(1).jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.softwear-prints.com.
  name: Softwear Prints Hannover MCP Server
  slug: softwear-prints-com-mcp-yml
modified: '2026-11-24'
name: Softwear Prints Hannover
nav: Providers
network: true
overview: 'Softwear Prints Hannover is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Printing, Embroidery, Sustainable, and Germany.


  Softwear Prints Hannover''s developer surface includes engineering blog, changelog, getting-started guide, support, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Softwear Prints Hannover Domain Security
  slug: softwear-prints-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: softwear-prints-com
tags:
- E-Commerce
- Printing
- Embroidery
- Sustainable
- Germany
website: https://softwear-prints.com/
---
