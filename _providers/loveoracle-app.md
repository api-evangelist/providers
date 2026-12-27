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
    agent_skills: partial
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
  score: 11.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: loveoracle-app Agentic Access
  operation_count: 1
  slug: loveoracle-app-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read-only markdown access to the published tarot card and question corpus.
  name: Love Oracle Content API
  slug: love-oracle-content-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/loveoracle-app/agentic-access/loveoracle-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loveoracle-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/loveoracle-app/plans/loveoracle-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loveoracle-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loveoracle-app/rules/loveoracle-app-rules.yml
  title: ''
  type: Spectral
  url: rules/loveoracle-app-rules.yml
- group: agent
  href: https://artifacts.apis.io/loveoracle-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loveoracle-app/errors/loveoracle-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loveoracle-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loveoracle-app/conformance/loveoracle-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loveoracle-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loveoracle-app/llms/loveoracle-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loveoracle-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/loveoracle-app/mcp/loveoracle-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loveoracle-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loveoracle-app/well-known/loveoracle-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loveoracle-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/loveoracle-app/hosts/loveoracle-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loveoracle-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/loveoracle-app/vendors/loveoracle-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loveoracle-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loveoracle.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loveoracle.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loveoracle.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.loveoracle.app/blog
- group: auth
  href: https://artifacts.apis.io/loveoracle-app/security/loveoracle-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loveoracle-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loveoracle.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://loveoracle.app/.well-known/agent-skills/index.json
created: '2026-11-17'
description: 'loveoracle-app is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.loveoracle.app/api/og?title=Love%20Oracle%20%E2%80%94%20AI%20Love%20Tarot%20Reading%20Online%20(Free)
layout: provider
mcp_servers:
- description: Remote MCP server at www.loveoracle.app.
  name: loveoracle-app MCP Server
  slug: loveoracle-app-mcp-yml
modified: '2026-11-17'
name: loveoracle-app
nav: Providers
network: true
overview: 'loveoracle-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tarot, Artificial Intelligence, Astrology, and Online Reading.


  The loveoracle-app catalog on APIs.io includes 1 Spectral governance ruleset.


  loveoracle-app''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
plans:
- name: loveoracle-app Plans Pricing
  plan_count: 3
  slug: loveoracle-app-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: loveoracle-app API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: loveoracle-app-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 20.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.5
    catalog_earned_first_party: 12.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.1
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loveoracle-app/loveoracle-app-2026-12-08T225410.png
security:
- kind: domain-security
  name: loveoracle-app Domain Security
  slug: loveoracle-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-content
  slug: loveoracle-app-get-content
  url: https://artifacts.apis.io/loveoracle-app/skills/loveoracle-app-get-content.md
slug: loveoracle-app
tags:
- Tarot
- Artificial Intelligence
- Astrology
- Online Reading
website: https://loveoracle.app/
---
