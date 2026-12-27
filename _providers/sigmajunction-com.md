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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 11.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: SigmaJunction Agentic Access
  operation_count: 3
  slug: sigmajunction-com-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Public API for SigmaJunction forms (contact, checklist, newsletter).
  name: SigmaJunction API
  slug: sigmajunction-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/sigmajunction-com/agentic-access/sigmajunction-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sigmajunction-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sigmajunction-com/rules/sigmajunction-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sigmajunction-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/sigmajunction-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sigmajunction-com/errors/sigmajunction-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigmajunction-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sigmajunction-com/conformance/sigmajunction-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigmajunction-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sigmajunction-com/llms/sigmajunction-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigmajunction-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sigmajunction-com/mcp/sigmajunction-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sigmajunction-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sigmajunction-com/well-known/sigmajunction-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sigmajunction-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sigmajunction-com/well-known/sigmajunction-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sigmajunction-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sigmajunction-com/hosts/sigmajunction-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigmajunction-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sigmajunction-com/vendors/sigmajunction-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sigmajunction-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sigmajunction.com/terms
- group: auth
  title: ''
  type: Security
  url: https://sigmajunction.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sigmajunction.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sigmajunction.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sigmajunction.com/blog
- group: auth
  href: https://artifacts.apis.io/sigmajunction-com/security/sigmajunction-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sigmajunction-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sigmajunction-com/security/sigmajunction-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigmajunction-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigmajunction.com/
created: '2026-11-24'
description: SigmaJunction is an engineering firm specializing in custom software development, applied AI solutions, and business automation. Founded in 2018 in Serbia, they offer senior teams, milestone billing, and innovative software-for-equity partnerships, serving clients across Europe and beyond.
image: https://sigmajunction.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at sigmajunction.com.
  name: SigmaJunction MCP Server
  slug: sigmajunction-com-mcp-yml
modified: '2026-11-24'
name: SigmaJunction
nav: Providers
network: true
overview: 'SigmaJunction is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Artificial Intelligence, Automation, Custom Software, and Serbia.


  The SigmaJunction catalog on APIs.io includes 1 Spectral governance ruleset.


  SigmaJunction''s developer surface includes pricing, engineering blog, and 17 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SigmaJunction API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: sigmajunction-com-rules
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.1
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - serbia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SigmaJunction Domain Security
  slug: sigmajunction-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SigmaJunction Vulnerability Disclosure
  slug: sigmajunction-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: sigmajunction-com-agent
  slug: sigmajunction-com-agent
  url: https://artifacts.apis.io/sigmajunction-com/skills/sigmajunction-com-agent.md
slug: sigmajunction-com
tags:
- Engineering
- Artificial Intelligence
- Automation
- Custom Software
- Serbia
website: https://sigmajunction.com/
---
