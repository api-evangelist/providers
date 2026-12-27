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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
    mcp_tool_quality: na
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
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ChessHelper.ai Agentic Access
  operation_count: 4
  slug: chesshelper-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://chesshelper.ai
  baseurl_source: declared
  description: Board diagrams as SVG or PNG.
  name: ChessHelper.ai Images API
  slug: chesshelper-ai-images-api
- baseURL: https://chesshelper.ai
  baseurl_source: declared
  description: Opening names from the lichess-org/chess-openings dataset (CC0).
  name: ChessHelper.ai Openings API
  slug: chesshelper-ai-openings-api
- baseURL: https://chesshelper.ai
  baseurl_source: declared
  description: FEN validation and position facts.
  name: ChessHelper.ai Positions API
  slug: chesshelper-ai-positions-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/chesshelper-ai/agentic-access/chesshelper-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chesshelper-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/chesshelper-ai/plans/chesshelper-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chesshelper-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chesshelper-ai/rules/chesshelper-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/chesshelper-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/chesshelper-ai/json-ld/chesshelper-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chesshelper-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/chesshelper-ai/vocabulary/chesshelper-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chesshelper-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chesshelper-ai/data-model/chesshelper-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chesshelper-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/chesshelper-ai/errors/chesshelper-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chesshelper-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chesshelper-ai/conformance/chesshelper-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chesshelper-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chesshelper-ai/llms/chesshelper-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chesshelper-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/chesshelper-ai/hosts/chesshelper-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chesshelper-ai-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://chesshelper.ai/pricing
- group: auth
  href: https://artifacts.apis.io/chesshelper-ai/security/chesshelper-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chesshelper-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chesshelper.ai
- group: docs
  title: ''
  type: Documentation
  url: https://chesshelper.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://chesshelper.ai/api/public/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://chesshelper.ai/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chesshelper.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chesshelper.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://chesshelper.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://chesshelper.ai/contact
created: '2026-12-22'
description: ChessHelper.ai provides a free, read‑only chess API that validates FEN strings, returns legal moves, offers opening information and generates board diagrams. The service is openly accessible without authentication or API keys, enabling developers to integrate chess analysis, move suggestions, and opening data into applications, games, or educational tools. It leverages Stockfish for AI‑powered insights and aims to support both beginner and advanced chess enthusiasts.
image: https://chesshelper.ai/og-image.jpg
json_schemas:
- name: FenFacts
  property_count: 19
  slug: chesshelper-ai-fen-facts
- name: FenInvalid
  property_count: 3
  slug: chesshelper-ai-fen-invalid
- name: OpeningResult
  property_count: 4
  slug: chesshelper-ai-opening-result
jsonld:
- class_count: 7
  name: Chesshelper Ai Context
  property_count: 38
  slug: chesshelper-ai-context
layout: provider
modified: '2026-12-22'
name: ChessHelper.ai
nav: Providers
network: true
overview: 'ChessHelper.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Images API, Openings API, and Positions API. Tagged areas include Company, Chess, Open Source, and Free.


  The ChessHelper.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ChessHelper.ai''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, support, and 14 more developer resources.'
plans:
- name: ChessHelper.ai Plans Pricing
  plan_count: 5
  slug: chesshelper-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: ChessHelper.ai API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: chesshelper-ai-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 44.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.85
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: ChessHelper.ai Domain Security
  slug: chesshelper-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chesshelper-ai
tags:
- Company
- Chess
- Open Source
- Free
website: https://chesshelper.ai
---
