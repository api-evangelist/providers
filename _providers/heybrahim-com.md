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
- description: API services provided by HeyBrahim, as referenced by the MCP endpoint.
  name: HeyBrahim API
  slug: heybrahim-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/heybrahim-com/llms/heybrahim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heybrahim-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/heybrahim-com/mcp/heybrahim-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heybrahim-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heybrahim-com/well-known/heybrahim-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heybrahim-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/heybrahim-com/hosts/heybrahim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heybrahim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heybrahim-com/vendors/heybrahim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heybrahim-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heybrahim.com/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brbousnguar
- group: auth
  href: https://artifacts.apis.io/heybrahim-com/security/heybrahim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heybrahim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heybrahim.com/
- group: docs
  title: ''
  type: Documentation
  url: https://heybrahim.com/learn/
created: '2026-11-11'
description: Brahim Bousnguar is a senior e‑commerce integration consultant and tech lead based in Nantes, France. With over 9 years of experience on SAP Commerce Cloud, MuleSoft Anypoint, and Salesforce, he designs and implements API‑led integration architectures for enterprise commerce. His work includes leading SAP Commerce migrations, setting API standards for MuleSoft estates, and contributing open‑source tooling and an MCP server. He serves clients across 15+ countries, delivering robust, production‑ready integration solutions.
image: https://heybrahim.com/assets/img/og-card.png?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at api.heybrahim.com.
  name: Brahim Bousnguar MCP Server
  slug: heybrahim-com-mcp-yml
modified: '2026-11-11'
name: Brahim Bousnguar
nav: Providers
network: true
overview: 'Brahim Bousnguar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tech Lead, E-Commerce, SAP Commerce, MuleSoft, and Salesforce.


  Brahim Bousnguar''s developer surface includes documentation and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heybrahim-com/heybrahim-com-2026-12-08T214509.png
security:
- kind: domain-security
  name: Brahim Bousnguar Domain Security
  slug: heybrahim-com-domain-security
  summary_line: TLSv1.3
slug: heybrahim-com
tags:
- Tech Lead
- E-Commerce
- SAP Commerce
- MuleSoft
- Salesforce
website: https://heybrahim.com/
---
