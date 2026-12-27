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
  band: human-only
  dimensions:
    agent_card: flavored
    agent_skills: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Via Rapida Services AI assistant connector and related services.
  name: Via Rapida Services API
  slug: via-rapida-services-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/viarapidaservices-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/viarapidaservices-com/llms/viarapidaservices-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viarapidaservices-com-llms.txt
- group: other
  href: https://artifacts.apis.io/viarapidaservices-com/a2a/viarapidaservices-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/viarapidaservices-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/viarapidaservices-com/mcp/viarapidaservices-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/viarapidaservices-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/viarapidaservices-com/hosts/viarapidaservices-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viarapidaservices-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/viarapidaservices-com/vendors/viarapidaservices-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viarapidaservices-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://viarapidaservices.com/blog/register-trailer-california.html
- group: auth
  href: https://artifacts.apis.io/viarapidaservices-com/security/viarapidaservices-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viarapidaservices-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viarapidaservices.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viarapidaservices.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://viarapidaservices.com/blog/
coverage:
  checked: '2026-11-28'
  detail: Provider documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known locations.
  evidence:
  - status: 200
    url: https://viarapidaservices.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Via Rapida Services is an independent insurance brokerage operating in California, offering bilingual (English and Spanish) home, renters, business, auto, life, and specialty insurance products. Since 2013 they serve customers in Stockton, San Jose, and San Rafael, comparing multiple carriers to find the best rates and providing same‑day SR‑22 filing and high‑risk coverage. The company emphasizes personalized service, transparent explanations, and a multi‑channel approach including phone, in‑person offices, and an AI assistant connector.
image: https://viarapidaservices.com/img/vrs-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at viarapidaservices.com.
  name: Via Rapida Services MCP Server
  slug: viarapidaservices-com-mcp-yml
modified: '2026-11-28'
name: Via Rapida Services
nav: Providers
network: true
overview: 'Via Rapida Services is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Brokerage, California, Homes, and Auto.


  Via Rapida Services'' developer surface includes signup flow, engineering blog, and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Via Rapida Services Domain Security
  slug: viarapidaservices-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viarapidaservices-com
tags:
- Insurance
- Brokerage
- California
- Homes
- Auto
website: https://viarapidaservices.com/
---
