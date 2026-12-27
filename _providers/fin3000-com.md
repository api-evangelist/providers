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
    agent_skills: partial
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol server exposing Fin3000.com's bookkeeping, e-invoicing (XRechnung/ZUGFeRD), ELSTER VAT and DATEV export workflows to AI assistants. The JSON-RPC endpoint at https://api.fin3000.
  name: Fin3000 MCP API
  slug: fin3000-mcp-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/fin3000-com/hosts/fin3000-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fin3000-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fin3000-com/security/fin3000-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fin3000-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fin3000.com/
- group: company
  title: ''
  type: Blog
  url: https://fin3000.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fin3000
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fin3000.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fin3000/fin3000-ai-plugins
created: '2026-11-07'
description: Fin3000.com is an accounting and invoicing SaaS built for German small businesses, offering compliant e-invoicing in XRechnung and ZUGFeRD formats, ELSTER VAT filing, DATEV export for tax advisors, and a Model Context Protocol (MCP) server that lets AI assistants interact with bookkeeping workflows.
image: https://fin3000.com/static/images/home.af9dbf366e07.png
layout: provider
mcp_servers:
- description: ''
  name: Fin3000.com MCP Server
  slug: mcp
modified: '2026-11-07'
name: Fin3000.com
nav: Providers
network: true
overview: 'Fin3000.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Invoicing, E-Invoicing, XRechnung, and ZUGFeRD.


  Fin3000.com''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fin3000.com Domain Security
  slug: fin3000-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fin3000-com
tags:
- Accounting
- Invoicing
- E-Invoicing
- XRechnung
- ZUGFeRD
- DATEV
- ELSTER
- Germany
- Software-as-a-Service
- MCP
website: https://fin3000.com/
---
