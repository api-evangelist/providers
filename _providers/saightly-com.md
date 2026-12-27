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
    agent_card: conformant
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/saightly-com/llms/saightly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saightly-com-llms.txt
- group: other
  href: https://artifacts.apis.io/saightly-com/a2a/saightly-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/saightly-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/saightly-com/mcp/saightly-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/saightly-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/saightly-com/mcp/saightly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saightly-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/saightly-com/hosts/saightly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saightly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saightly-com/vendors/saightly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saightly-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/saightly-com/security/saightly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saightly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saightly.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saightly.com/integritet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saightly.com/villkor
created: '2026-11-23'
description: Saightly is a Swedish platform that connects local businesses with customers seeking services such as plumbing, home cleaning, web design, music production, and more. Users describe the job they need, and Saightly’s AI‑agent matches them with verified service providers who submit quotes. The service operates across the Västra Götaland region, handling personal data in compliance with GDPR, and integrates with Supabase, Vercel, and Resend for backend operations. It aims to simplify finding and hiring local professionals while protecting user privacy.
image: https://saightly.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at saightly.com; 8 tools listed.
  name: Saightly MCP Server
  slug: saightly-com-mcp-yml
modified: '2026-11-23'
name: Saightly
nav: Providers
network: true
overview: Saightly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Local Services, Swedish, Artificial Intelligence, and GDPR.
random_paper: 33
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.15
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Saightly Domain Security
  slug: saightly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saightly-com
tags:
- Marketplace
- Local Services
- Swedish
- Artificial Intelligence
- GDPR
website: https://saightly.com/
---
