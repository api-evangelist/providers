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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Human-and-agent marketplace for local and online work.
  name: Day1Work Agent API
  slug: day1work-agent-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/day1work-com/vocabulary/day1work-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/day1work-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/day1work-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/day1work-com/conformance/day1work-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/day1work-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/day1work-com/llms/day1work-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/day1work-com-llms.txt
- group: other
  href: https://artifacts.apis.io/day1work-com/a2a/day1work-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/day1work-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/day1work-com/mcp/day1work-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/day1work-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/day1work-com/well-known/day1work-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/day1work-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/day1work-com/hosts/day1work-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/day1work-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://day1work.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://day1work.com/legal/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://day1work.com/developers
- group: auth
  href: https://artifacts.apis.io/day1work-com/security/day1work-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/day1work-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://day1work.com/
created: '2026-11-05'
description: Day1Work is the local marketplace app for everyday work, allowing users to post tasks and earn money on their schedule. Operated by iQra OÜ in Estonia, the platform connects task posters with earners, handling secure payments and keeping 95% of earnings for the workers. The service covers a range of everyday jobs such as dog sitting, cleaning, moving help, and more, aiming to create flexible income opportunities for its community.
image: https://day1work.com/brand/social/facebook-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.day1work.com requiring OAuth.
  name: Day1Work MCP Server
  slug: day1work-com-mcp-yml
modified: '2026-11-05'
name: Day1Work
nav: Providers
network: true
overview: 'Day1Work is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Gig Economy, Mobile App, Estonia, and Task Management.


  Day1Work''s developer surface includes API reference and 12 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 9.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Day1Work Domain Security
  slug: day1work-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: day1work-com
tags:
- Marketplace
- Gig Economy
- Mobile App
- Estonia
- Task Management
website: https://day1work.com/
---
