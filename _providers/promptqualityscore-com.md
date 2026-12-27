---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Prompt Quality Score Agentic Access
  operation_count: 16
  slug: promptqualityscore-com-agentic-access
  summary_line: 16 operations · 16 acting
api_count: 1
apis:
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: Batch up to 10 prompts per call
  name: Prompt Quality Score Batch API
  slug: promptqualityscore-com-batch-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: Cross-model judgment tier
  name: Prompt Quality Score Compare API
  slug: promptqualityscore-com-compare-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: Prompt-injection detection + sanitization
  name: Prompt Quality Score Fix Injection API
  slug: promptqualityscore-com-fix-injection-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: Free, rate-limited endpoints
  name: Prompt Quality Score Free API
  slug: promptqualityscore-com-free-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: Full analysis tier with optimized prompt + outputs
  name: Prompt Quality Score Full API
  slug: promptqualityscore-com-full-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: 'Quick pre-flight grade: composite + framework sub-scores + verdict ($0.001 USDC)'
  name: Prompt Quality Score Grade API
  slug: promptqualityscore-com-grade-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: 'x402-paid endpoints (dual-mode: bearer API key also accepted)'
  name: Prompt Quality Score Paid API
  slug: promptqualityscore-com-paid-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: Combined prompt + endpoint trust check
  name: Prompt Quality Score Preflight API
  slug: promptqualityscore-com-preflight-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: Basic prompt score tier
  name: Prompt Quality Score Score API
  slug: promptqualityscore-com-score-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: Ranked prompt rewrites scored on the 8-dimension rubric
  name: Prompt Quality Score Variants API
  slug: promptqualityscore-com-variants-api
- baseURL: https://promptqualityscore.com
  baseurl_source: declared
  description: PQS preflight score bundled with a Venice.ai chat completion ($0.05 USDC)
  name: Prompt Quality Score Venice Proxy API
  slug: promptqualityscore-com-venice-proxy-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/promptqualityscore-com/agentic-access/promptqualityscore-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/promptqualityscore-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/promptqualityscore-com/plans/promptqualityscore-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptqualityscore-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/promptqualityscore-com/rules/promptqualityscore-com-rules.yml
  title: ''
  type: Spectral
  url: rules/promptqualityscore-com-rules.yml
- group: design
  href: https://artifacts.apis.io/promptqualityscore-com/vocabulary/promptqualityscore-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptqualityscore-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/promptqualityscore-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/promptqualityscore-com/errors/promptqualityscore-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptqualityscore-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/promptqualityscore-com/conformance/promptqualityscore-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptqualityscore-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptqualityscore-com/llms/promptqualityscore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptqualityscore-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/promptqualityscore-com/mcp/promptqualityscore-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptqualityscore-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/promptqualityscore-com/hosts/promptqualityscore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptqualityscore-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptqualityscore-com/vendors/promptqualityscore-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptqualityscore-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://promptqualityscore.com/blog
- group: auth
  href: https://artifacts.apis.io/promptqualityscore-com/authentication/promptqualityscore-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptqualityscore-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/promptqualityscore-com/security/promptqualityscore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptqualityscore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptqualityscore.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://promptqualityscore.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptqualityscore.com/terms
- group: auth
  title: ''
  type: GetAPIKey
  url: https://promptqualityscore.com/api-key
created: '2026-11-21'
description: Prompt Quality Score (PQS) provides a quality gate for AI prompts, scoring them across eight dimensions such as clarity, specificity, context, constraints, output format, role definition, examples, and chain‑of‑thought structure. Users can paste or edit prompts to receive a numeric score and detailed feedback, helping them improve prompt engineering before deploying to production. PQS offers a free tier for limited use and subscription plans starting at $19.99 per month for unlimited scoring, targeting developers, prompt engineers, and AI product teams seeking reliable prompt performance.
layout: provider
mcp_servers:
- description: Remote MCP server at promptqualityscore.com.
  name: Prompt Quality Score MCP Server
  slug: promptqualityscore-com-mcp-yml
modified: '2026-11-21'
name: Prompt Quality Score
nav: Providers
network: true
overview: 'Prompt Quality Score publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Batch API, Compare API, Fix Injection API, and 8 more. Tagged areas include Company, Artificial Intelligence, Prompt Engineering, Quality Scoring, and Software-as-a-Service.


  The Prompt Quality Score catalog on APIs.io includes 1 Spectral governance ruleset.


  Prompt Quality Score''s developer surface includes engineering blog, authentication, pricing, and 15 more developer resources.'
plans:
- name: Prompt Quality Score Plans Pricing
  plan_count: 5
  slug: promptqualityscore-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Prompt Quality Score API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: promptqualityscore-com-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.42
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 15.7
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Prompt Quality Score Authentication
  slug: promptqualityscore-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Prompt Quality Score Domain Security
  slug: promptqualityscore-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: promptqualityscore-com-compare-models
  slug: promptqualityscore-com-compare-models
  url: https://artifacts.apis.io/promptqualityscore-com/skills/promptqualityscore-com-compare-models.md
- name: promptqualityscore-com-preflight-check
  slug: promptqualityscore-com-preflight-check
  url: https://artifacts.apis.io/promptqualityscore-com/skills/promptqualityscore-com-preflight-check.md
- name: promptqualityscore-com-score-prompt
  slug: promptqualityscore-com-score-prompt
  url: https://artifacts.apis.io/promptqualityscore-com/skills/promptqualityscore-com-score-prompt.md
slug: promptqualityscore-com
tags:
- Company
- Artificial Intelligence
- Prompt Engineering
- Quality Scoring
- Software-as-a-Service
website: https://promptqualityscore.com/
---
