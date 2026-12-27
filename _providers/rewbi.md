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
- description: The Wix-platform "Site Visitor Assistant" MCP server served on www.rewbi.com and advertised in its llms.txt. It needs no authentication and exposes site search, business details and Wix business-solut
  name: Rewbi Site MCP Server
  slug: site-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/rewbi/llms/rewbi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rewbi-llms.txt
- group: agent
  href: https://artifacts.apis.io/rewbi/mcp/rewbi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rewbi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rewbi/well-known/rewbi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rewbi-well-known.yml
- group: other
  href: https://artifacts.apis.io/rewbi/hosts/rewbi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rewbi-hosts.yml
- group: other
  href: https://artifacts.apis.io/rewbi/vendors/rewbi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rewbi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rewbi/security/rewbi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rewbi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rewbi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rewbi.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rewbi.com/blog-feed.xml
- group: operate
  title: ''
  type: Contact
  url: https://www.rewbi.com/contact
created: '2026-12-23'
description: Rewbi, Inc. (Y Combinator Summer 2024, San Francisco) builds distributed 1-10 MW data centers in existing industrial sites with surplus power, sourcing power, financing compute and deploying data-center-grade accelerators (NVIDIA B300s) for inference providers and AI labs. It offers Rewbi Compute (hardware rental on 1, 3 and 5 year terms), Rewbi Inference (pay by the token or reserved managed inference) and Rewbi Research. Rewbi publishes no developer API or documentation; its Wix-hosted site serves the platform's generic site MCP server and an llms.txt.
layout: provider
mcp_servers:
- description: Remote MCP server at www.rewbi.com; 10 tools listed.
  name: Rewbi site MCP server
  slug: site-visitor-assistant-for-site-rewbi-https-www-rewbi-com-api-mcp
modified: '2026-12-23'
name: Rewbi
nav: Providers
network: true
overview: 'Rewbi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, AI Infrastructure, GPU Compute, and Inference.


  Rewbi''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Rewbi Plans Pricing
  plan_count: 0
  slug: rewbi-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Rewbi Rate Limits
  slug: rewbi-rate-limits
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 13.2
      score: 5.3
      weight: 0.15
    base: 10.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 81.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rewbi Domain Security
  slug: rewbi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rewbi
tags:
- Company
- Data Center
- AI Infrastructure
- GPU Compute
- Inference
- Energy
- Y Combinator
website: https://www.rewbi.com/
---
