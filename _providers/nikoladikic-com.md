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
  score: 13.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nikoladikic-com/llms/nikoladikic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nikoladikic-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nikoladikic-com/a2a/nikoladikic-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nikoladikic-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/nikoladikic-com/mcp/nikoladikic-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nikoladikic-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nikoladikic-com/well-known/nikoladikic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nikoladikic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nikoladikic-com/hosts/nikoladikic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nikoladikic-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nikoladikic-com/security/nikoladikic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nikoladikic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nikoladikic.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nikoladikic.com/privacy
coverage:
  checked: '2026-11-19'
  detail: The site offers developer services but provides no public API documentation or contracts.
  evidence:
  - status: 200
    url: https://nikoladikic.com/
  reason: tenant-only
  state: none
created: '2026-11-19'
description: Nikola Dikić is a remote full‑stack developer specializing in WooCommerce and ERP integration. With over sixteen years of experience, he has delivered more than a hundred projects ranging from small brochure sites to high‑traffic news portals and complex B2B/B2C e‑commerce solutions. He offers services in custom web application development, performance SEO, subscription billing, data migration, LMS integration, and site recovery, working worldwide for clients such as Foreign Policy, Harper’s Bazaar, and Arkansas Lighting.
layout: provider
mcp_servers:
- description: Remote MCP server at nikoladikic.com.
  name: Nikola Dikić MCP Server
  slug: nikoladikic-com-mcp-yml
modified: '2026-11-19'
name: Nikola Dikić
nav: Providers
network: true
overview: Nikola Dikić is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Developers, WooCommerce, ERP, Remote, and Full-Stack.
random_paper: 38
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nikola Dikić Domain Security
  slug: nikoladikic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nikoladikic-com
tags:
- Developers
- WooCommerce
- ERP
- Remote
- Full-Stack
website: https://nikoladikic.com/
---
