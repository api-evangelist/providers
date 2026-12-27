---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ball Ranks Agentic Access
  operation_count: 4
  slug: ballranks-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://ballranks.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Read-only fantasy basketball and football rankings and projections: four GET operations (weekly, season and player rankings, player projections).'
  name: Ball Ranks API
  phrasing_intents:
  - id: getWeeklyRankings
    intent: Get weekly fantasy football rankings
    question: How do I get weekly fantasy football rankings for one position?
  - id: getSeasonRankings
    intent: Get a season fantasy rankings board
    question: How do I get the full season fantasy rankings board?
  - id: getPlayerRankings
    intent: Get one player's season fantasy ranking
    question: What is a specific player's season fantasy ranking?
  - id: getPlayerProjections
    intent: Get a player's season or weekly projection
    question: How do I get a player's projected points for the season?
  phrasing_ops: 4
  slug: ballranks-rankings-and-projections-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/ballranks/capabilities/ballranks-capability-edges.yml
  title: Ball Ranks Business Capability Map
  type: CapabilityMap
  url: capabilities/ballranks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ballranks/well-known/ballranks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ballranks-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ballranks/agentic-access/ballranks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ballranks-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ballranks/rules/ballranks-rules.yml
  title: ''
  type: Spectral
  url: rules/ballranks-rules.yml
- group: design
  href: https://artifacts.apis.io/ballranks/errors/ballranks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ballranks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ballranks/conformance/ballranks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ballranks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ballranks/llms/ballranks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ballranks-llms.txt
- group: other
  href: https://artifacts.apis.io/ballranks/hosts/ballranks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ballranks-hosts.yml
- group: other
  href: https://artifacts.apis.io/ballranks/vendors/ballranks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ballranks-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ballranks/authentication/ballranks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ballranks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ballranks/security/ballranks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ballranks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ballranks.com
- group: docs
  title: ''
  type: Documentation
  url: https://ballranks.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://ballranks.com/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://ballranks.com/support
- group: company
  title: ''
  type: Blog
  url: https://ballranks.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ballranks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ballranks.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://ballranks.com/auth/sign-up?next=%2Faccount
- group: start
  title: ''
  type: GettingStarted
  url: https://ballranks.com/developers#quick-start
- group: operate
  title: ''
  type: ChangeLog
  url: https://ballranks.com/developers#changelog
- group: commercial
  href: https://artifacts.apis.io/ballranks/plans/ballranks-access.json
  title: ''
  type: Plans
  url: plans/ballranks-access.json
- group: operate
  title: ''
  type: RateLimits
  url: https://ballranks.com/developers#rate-limits
- group: commercial
  title: ''
  type: Pricing
  url: https://ballranks.com/premium
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://ballranks.com/developers#security
- group: auth
  href: https://artifacts.apis.io/ballranks/well-known/ballranks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ballranks-security.txt
- group: other
  href: https://artifacts.apis.io/ballranks/well-known/ballranks-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/ballranks-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/ballranks/mcp/ballranks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ballranks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ballranks/skills/ball-ranks/SKILL.md
  title: ''
  type: AgentSkill
  url: skills/ball-ranks/SKILL.md
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Ollynov/ball-ranks-skills
- group: commercial
  href: https://artifacts.apis.io/ballranks/terms/ballranks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ballranks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ballranks/privacy/ballranks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ballranks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ballranks/eligibility/ballranks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ballranks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ballranks/ai-preferences/ballranks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ballranks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ballranks/data-license/ballranks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ballranks-data-license.yml
created: '2026-10-08'
description: Ball Ranks provides AI‑driven fantasy sports rankings and projections for football and basketball. The 2026 platform offers free basic rankings and a Premium tier with deeper models, player histories, and a BallChat AI assistant. It serves data via a versioned REST API and a read‑only MCP server, supporting API keys for higher limits. The service is aimed at adult fantasy sports participants and explicitly excludes wagering.
image: https://ballranks.com/football/ranks/opengraph-image
layout: provider
mcp_servers:
- description: Ball Ranks serves a read-only remote Model Context Protocol server (Streamable HTTP) on its own host. A GET answers 405 by design; an anonymous POST initialize and tools/list answer 200 with four tool
  name: Ball Ranks MCP Server
  slug: ballranks-mcp-yml
modified: '2026-10-12'
name: Ball Ranks
nav: Providers
network: true
overview: 'Ball Ranks publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fantasy Sports, Artificial Intelligence, Rankings, and Projections.


  The Ball Ranks catalog on APIs.io includes 1 Spectral governance ruleset.


  Ball Ranks'' developer surface includes authentication, documentation, API reference, support, engineering blog, signup flow, getting-started guide, and 28 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Ball Ranks API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: ballranks-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 52.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.64
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 67.4
    developer_ergonomics: 54.0
    discoverability: 85.0
    operational_transparency: 28.6
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ballranks/ballranks-2026-11-03T121526.png
security:
- kind: authentication
  name: Ball Ranks Authentication
  slug: ballranks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ball Ranks Domain Security
  slug: ballranks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: ball-ranks
  slug: ball-ranks
slug: ballranks
tags:
- Company
- Fantasy Sports
- Artificial Intelligence
- Rankings
- Projections
website: https://ballranks.com
---
