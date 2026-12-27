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
  url: https://www.thinkbright.mx/
- group: company
  title: ''
  type: About
  url: https://www.thinkbright.mx/sobrenosotros
- group: operate
  title: ''
  type: Support
  url: https://www.thinkbright.mx/contacto
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thinkbright.mx/aviso-privacidad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bright-mexico/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/joinbright/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/joinbright/
- group: agent
  href: https://artifacts.apis.io/bright/llms/bright-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bright-llms.txt
- group: agent
  href: https://artifacts.apis.io/bright/mcp/bright-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bright-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bright/security/bright-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-domain-security.yml
- group: other
  href: https://artifacts.apis.io/bright/privacy/bright-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bright-privacy-policy.yml
created: '2026-07-17'
description: Bright is Mexico's leading residential and commercial solar energy provider, founded in 2014 (Y Combinator W15) by Jonah Greenberger. Often described as "Sunrun for the developing world," Bright combines financing and software to let homeowners and businesses adopt rooftop solar and battery energy storage (BESS) at no upfront cost. The company operates a marketplace connecting a network of local installers, distributors, and retail promoters with customers, and offers financing models such as solar PPAs and leasing schemes. Bright's public web presence is a Wix-hosted marketing site (thinkbright.mx) covering its industrial, commercial, and home solutions, success cases, and 24/7 energy monitoring technology. It exposes an agent-facing surface via an llms.txt and a hosted Wix Site MCP endpoint, but publishes no first-party developer/REST API.
image: https://static.wixstatic.com/media/248b1d_f91dfc1bc971452080cea17e73bcc327~mv2.png/v1/fill/w_2500,h_2500,al_c/248b1d_f91dfc1bc971452080cea17e73bcc327~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.thinkbright.mx over HTTP; 7 tools listed.
  name: Bright MCP Server
  slug: bright-wix-site-mcp
modified: '2026-07-18'
name: Bright
nav: Providers
network: true
overview: 'Bright is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar Energy, Renewable Energy, Energy Storage, and Fintech.


  Bright''s developer surface includes support and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 9.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 8.2
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bright/bright-2026-07-25T203828.png
security:
- kind: domain-security
  name: Bright Domain Security
  slug: bright-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bright
tags:
- Company
- Solar Energy
- Renewable Energy
- Energy Storage
- Fintech
- Climate
- Mexico
- Y Combinator
website: https://www.thinkbright.mx/
---
