---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides startup name generation and trademark checking via a public API reference.
  name: Startup Name Generator API
  slug: startup-name-generator-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/startupnamegenerator-com/plans/startupnamegenerator-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/startupnamegenerator-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/startupnamegenerator-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/startupnamegenerator-com/llms/startupnamegenerator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/startupnamegenerator-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/startupnamegenerator-com/mcp/startupnamegenerator-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/startupnamegenerator-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/startupnamegenerator-com/well-known/startupnamegenerator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/startupnamegenerator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/startupnamegenerator-com/hosts/startupnamegenerator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/startupnamegenerator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/startupnamegenerator-com/vendors/startupnamegenerator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/startupnamegenerator-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/startupnamegenerator
- group: auth
  href: https://artifacts.apis.io/startupnamegenerator-com/security/startupnamegenerator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/startupnamegenerator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://startupnamegenerator.com/
- group: docs
  title: ''
  type: APIReference
  url: https://startupnamegenerator.com/mcp
- group: operate
  title: ''
  type: Support
  url: https://startupnamegenerator.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://startupnamegenerator.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://startupnamegenerator.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://startupnamegenerator.com/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://startupnamegenerator.com/api/graphql
  - status: 401
    url: https://startupnamegenerator.com/api/mcp
  - status: 200
    url: https://startupnamegenerator.com/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Startup Name Generator provides a free online tool that helps entrepreneurs generate creative startup name ideas and instantly checks trademark availability. The service offers a searchable database, branding suggestions, and integrates with USPTO trademark data to ensure names are clear for use. It also links to related resources for domain checks and offers premium features for deeper analysis.
image: https://startupnamegenerator.com/opengraph-image?d68fde3ea32f1f24
layout: provider
mcp_servers:
- description: Remote MCP server at startupnamegenerator.com.
  name: Startup Name Generator MCP Server
  slug: startupnamegenerator-com-mcp-yml
modified: '2026-11-25'
name: Startup Name Generator
nav: Providers
network: true
overview: 'Startup Name Generator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Name Generation, Trademark Check, Domain Availability, and Startup Naming.


  Startup Name Generator''s developer surface includes API reference, support, pricing, and 12 more developer resources.'
plans:
- name: Startup Name Generator Plans Pricing
  plan_count: 4
  slug: startupnamegenerator-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Startup Name Generator Domain Security
  slug: startupnamegenerator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: startupnamegenerator-com
tags:
- Name Generation
- Trademark Check
- Domain Availability
- Startup Naming
website: https://startupnamegenerator.com/
---
