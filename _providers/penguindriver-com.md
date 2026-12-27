---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: penguindriver-com Agentic Access
  operation_count: 8
  slug: penguindriver-com-agentic-access
  summary_line: 8 operations
api_count: 4
apis:
- description: Main API for penguindriver.com providing data aggregation services.
  name: PenguinDriver Main API
  slug: penguindriver-main-api
- description: Creator site API for influencer campaign tools.
  name: Creator API
  slug: creator-api
- description: Cryptocurrency data API.
  name: Crypto API
  slug: crypto-api
- description: Data site API for cryptocurrency data aggregation.
  name: Data API
  slug: data-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/penguindriver-com/agentic-access/penguindriver-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/penguindriver-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/penguindriver-com/rules/penguindriver-com-rules.yml
  title: ''
  type: Spectral
  url: rules/penguindriver-com-rules.yml
- group: design
  href: https://artifacts.apis.io/penguindriver-com/vocabulary/penguindriver-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/penguindriver-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/penguindriver-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/penguindriver-com/errors/penguindriver-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/penguindriver-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/penguindriver-com/conformance/penguindriver-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/penguindriver-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/penguindriver-com/llms/penguindriver-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penguindriver-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/penguindriver-com/mcp/penguindriver-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/penguindriver-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/penguindriver-com/well-known/penguindriver-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penguindriver-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/penguindriver-com/hosts/penguindriver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/penguindriver-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/penguindriver-com/vendors/penguindriver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/penguindriver-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/penguindriver-com/security/penguindriver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penguindriver-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://penguindriver.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://penguindriver.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://penguindriver.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://penguindriver.com/api
- group: commercial
  href: https://artifacts.apis.io/penguindriver-com/terms/penguindriver-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/penguindriver-com-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/penguindriver-com/ai-preferences/penguindriver-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/penguindriver-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/penguindriver-com/data-license/penguindriver-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/penguindriver-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://penguindriver.com/.well-known/agent-skills/index.json
created: '2026-10-29'
description: PenguinDriver (企鵝司機) is a Taiwanese AI‑agent portal that aggregates 21 free public websites into a single entry point, offering price comparison, movie showtimes, daily meals, fuel receipts, holiday calendars, sports scores, game releases, US‑Taiwan stock topics and health information. The service provides a searchable interface and APIs that let developers query these data sources programmatically.
image: https://penguindriver.com/brand/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at penguindriver.com.
  name: penguindriver-com MCP Server
  slug: penguindriver-com-mcp-yml
modified: '2026-10-29'
name: penguindriver-com
nav: Providers
network: true
overview: 'penguindriver-com is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Taiwan, Aggregator, and Data.


  The penguindriver-com catalog on APIs.io includes 1 Spectral governance ruleset.


  penguindriver-com''s developer surface includes documentation, API reference, and 18 more developer resources.'
plans:
- name: penguindriver-com Plans Pricing
  plan_count: 0
  slug: penguindriver-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: penguindriver-com Rate Limits
  slug: penguindriver-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: penguindriver-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: penguindriver-com-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 29
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 80.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/penguindriver-com/penguindriver-com-2026-11-03T141101.png
security:
- kind: authentication
  name: penguindriver-com Authentication
  slug: penguindriver-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: penguindriver-com Domain Security
  slug: penguindriver-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: export
  slug: penguindriver-com-export-skill
  url: https://artifacts.apis.io/penguindriver-com/skills/penguindriver-com-export-skill.md
- name: pack
  slug: penguindriver-com-pack-skill
  url: https://artifacts.apis.io/penguindriver-com/skills/penguindriver-com-pack-skill.md
- name: plan
  slug: penguindriver-com-plan-skill
  url: https://artifacts.apis.io/penguindriver-com/skills/penguindriver-com-plan-skill.md
- name: scam-check
  slug: penguindriver-com-scam-check-skill
  url: https://artifacts.apis.io/penguindriver-com/skills/penguindriver-com-scam-check-skill.md
slug: penguindriver-com
tags:
- Company
- Artificial Intelligence
- Taiwan
- Aggregator
- Data
website: https://penguindriver.com/
---
