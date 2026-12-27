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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Emerging Tech Center, providing access to their services as documented.
  name: Emerging Tech Center API
  slug: emerging-tech-center-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/emergingtechcenter-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/emergingtechcenter-com/llms/emergingtechcenter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emergingtechcenter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/emergingtechcenter-com/mcp/emergingtechcenter-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emergingtechcenter-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/emergingtechcenter-com/hosts/emergingtechcenter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emergingtechcenter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emergingtechcenter-com/vendors/emergingtechcenter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emergingtechcenter-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emergingtechcenter-com/security/emergingtechcenter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emergingtechcenter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emergingtechcenter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.emergingtechcenter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://emergingtechcenter.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://emergingtechcenter.com/api
- group: company
  title: ''
  type: Blog
  url: https://emergingtechcenter.com/blog
- group: other
  title: ''
  type: Leadership
  url: https://emergingtechcenter.com/team
coverage:
  checked: '2026-11-06'
  detail: Documentation page https://emergingtechcenter.com/api returns HTML but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://emergingtechcenter.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Emerging Tech Center is Arizona's hub for emerging technology, fostering a working community anchored in Phoenix. It hosts weekly events, offers free education at three altitudes, engages in policy work that helped pass HB 2749 into law, and connects a network of independent ventures that partner with ETC and give back to the community. The organization supports blockchain, crypto, AI, and other frontier tech initiatives, providing resources, mentorship, and collaboration opportunities for innovators across the state.
image: https://emergingtechcenter.com/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at emergingtechcenter.com.
  name: Emerging Tech Center MCP Server
  slug: emergingtechcenter-com-mcp-yml
modified: '2026-11-06'
name: Emerging Tech Center
nav: Providers
network: true
overview: 'Emerging Tech Center is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Arizona, Emerging‑tech, Community, Event, and Education.


  Emerging Tech Center''s developer surface includes documentation, API reference, engineering blog, and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 8.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emerging Tech Center Domain Security
  slug: emergingtechcenter-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: emergingtechcenter-com
tags:
- Arizona
- Emerging‑tech
- Community
- Event
- Education
- Policy
website: https://emergingtechcenter.com/
---
