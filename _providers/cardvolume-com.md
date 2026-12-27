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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
  score: 12.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CardVolume Agentic Access
  operation_count: 5
  slug: cardvolume-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Read‑only public data API for verified trading‑card sales.
  name: CardVolume API
  slug: cardvolume-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/cardvolume-com/agentic-access/cardvolume-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardvolume-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cardvolume-com/rules/cardvolume-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cardvolume-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cardvolume-com/errors/cardvolume-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardvolume-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cardvolume-com/conformance/cardvolume-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardvolume-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cardvolume-com/llms/cardvolume-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardvolume-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cardvolume-com/mcp/cardvolume-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cardvolume-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cardvolume-com/well-known/cardvolume-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardvolume-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cardvolume-com/hosts/cardvolume-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardvolume-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardvolume-com/vendors/cardvolume-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardvolume-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardvolume.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardvolume.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://cardvolume.com/learn/pricing/
- group: docs
  title: ''
  type: APIReference
  url: https://cardvolume.com/developers/
- group: auth
  href: https://artifacts.apis.io/cardvolume-com/security/cardvolume-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardvolume-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardvolume.com/
- group: commercial
  href: https://artifacts.apis.io/cardvolume-com/terms/cardvolume-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardvolume-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardvolume-com/privacy/cardvolume-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardvolume-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardvolume-com/eligibility/cardvolume-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardvolume-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardvolume-com/ai-preferences/cardvolume-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardvolume-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cardvolume-com/data-license/cardvolume-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cardvolume-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cardvolume.com/.well-known/agent-skills/index.json
created: '2026-11-03'
description: CardVolume provides documented sales, graded populations and plain‑language research for trading cards that collectors search for. It tracks every price to a sale, publishes market indexes and record sales for categories such as Pokémon, Magic, Yu‑Gi‑Oh! and sports cards, and shows sources and data timestamps. The service does not display asking prices or averages and marks data as “unknown” when evidence is thin.
layout: provider
mcp_servers:
- description: Remote MCP server at cardvolume.com.
  name: CardVolume MCP Server
  slug: cardvolume-com-mcp-yml
modified: '2026-11-03'
name: CardVolume
nav: Providers
network: true
overview: 'CardVolume is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Card Volume, Trading Cards, Collectibles, and Market Data.


  The CardVolume catalog on APIs.io includes 1 Spectral governance ruleset.


  CardVolume''s developer surface includes pricing, API reference, and 19 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: CardVolume API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: cardvolume-com-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 20.6
      score: 17.7
      weight: 0.15
    base: 20.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 73.3
    operational_transparency: 0.0
  previous_composite: 19.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CardVolume Domain Security
  slug: cardvolume-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cardvolume-com
tags:
- Card Volume
- Trading Cards
- Collectibles
- Market Data
website: https://cardvolume.com/
---
