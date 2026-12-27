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
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/labreador-com/llms/labreador-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labreador-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/labreador-com/mcp/labreador-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/labreador-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/labreador-com/hosts/labreador-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labreador-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/labreador-com/vendors/labreador-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/labreador-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/labreador-com/security/labreador-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labreador-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://labreador.com/
- group: company
  title: ''
  type: Blog
  url: https://labreador.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://labreador.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://labreador.com/terms
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://labreador.com/mcp
  - status: 200
    url: https://labreador.com/
  reason: no-developer-program
  state: none
created: '2026-11-14'
description: Labreador provides a free bioassay analysis platform offering ELISA, IC50, EC50, and ecotoxicology calculations. Users can perform quantitative immunoassay analysis, dose‑response curve fitting, and environmental risk assessments through an online interface with data export options. The service includes video manuals, method guides, and a blog covering scientific topics, aiming to support researchers and labs with accessible, open tools for chemical and biological analysis.
image: https://labreador.com/__l5e/assets-v1/33132f27-9ae9-45ba-b4e0-e1c5e16278d4/labreador-social.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at labreador.com.
  name: Labreador MCP Server
  slug: labreador-com-mcp-yml
modified: '2026-11-14'
name: Labreador
nav: Providers
network: true
overview: 'Labreador is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bioinformatics, Analytics, ELISA, and Environmental.


  Labreador''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 9.0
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
screenshot: https://apis.io/screenshots/labreador-com/labreador-com-2026-12-08T223807.png
security:
- kind: domain-security
  name: Labreador Domain Security
  slug: labreador-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: labreador-com
tags:
- Company
- Bioinformatics
- Analytics
- ELISA
- Environmental
website: https://labreador.com/
---
