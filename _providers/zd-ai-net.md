---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: zdai 零缺陷AI研究会 Agentic Access
  operation_count: 1
  slug: zd-ai-net-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: A2A v0.2-compatible JSON-RPC 2.0 agent endpoint (message/send) exposing read-only skills (book Q&A, site search, course info, member pricing, PONC guidance) and delegable task skills (PONC calculation
  name: zdai A2A Agent
  slug: a2a-agent
- description: Keyed REST contract layer for commercial use (book Q&A, multi-turn chat, quality diagnosis, course progress and multi-agent orchestration) authenticated with the X-ZDAT-Key header, with an idempotency
  name: zdai Agent API v1
  slug: agent-api-v1
- baseURL: https://zd-ai.net
  baseurl_source: declared
  description: The book-qa API from zdai 零缺陷AI研究会, for book-qa.
  name: zdai 零缺陷AI研究会 Book Qa API
  slug: zd-ai-net-book-qa-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/zd-ai-net/agentic-access/zd-ai-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zd-ai-net-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zd-ai-net/rate-limits/zd-ai-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zd-ai-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zd-ai-net/plans/zd-ai-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zd-ai-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/rules/zd-ai-net-rules.yml
  title: ''
  type: Spectral
  url: rules/zd-ai-net-rules.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/json-ld/zd-ai-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zd-ai-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/zd-ai-net/vocabulary/zd-ai-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zd-ai-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zd-ai-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/data-model/zd-ai-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zd-ai-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/zd-ai-net/changelog/zd-ai-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zd-ai-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/conventions/zd-ai-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zd-ai-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/conventions/zd-ai-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zd-ai-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zd-ai-net/authentication/zd-ai-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zd-ai-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/lifecycle/zd-ai-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zd-ai-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/errors/zd-ai-net-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zd-ai-net-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/errors/zd-ai-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zd-ai-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zd-ai-net/conformance/zd-ai-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zd-ai-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zd-ai-net/llms/zd-ai-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zd-ai-net-llms.txt
- group: other
  href: https://artifacts.apis.io/zd-ai-net/a2a/zd-ai-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zd-ai-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zd-ai-net/well-known/zd-ai-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zd-ai-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/zd-ai-net/hosts/zd-ai-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zd-ai-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zd-ai-net/security/zd-ai-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zd-ai-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zd-ai.net/
- group: docs
  title: ''
  type: Documentation
  url: https://zd-ai.net/mcp.html
- group: start
  title: ''
  type: GettingStarted
  url: https://zd-ai.net/examples/
- group: commercial
  title: ''
  type: Pricing
  url: https://zd-ai.net/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://zd-ai.net/faq.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zd-ai.net/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zd-ai.net/terms.html
- group: other
  title: ''
  type: DataResidency
  url: https://zd-ai.net/privacy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zd-ai.net/privacy.html
created: '2026-12-24'
description: 'zdai 零缺陷AI研究会 (zd-ai.net) is a Chinese quality-management education and consulting brand rooted in Philip Crosby''s zero-defects principles and the Quality Value Orientation (QVO) method, operated by 零缺陷（北京）国际文化发展有限公司 and run by the ZDAT team. Alongside online courses, audiobooks, certification and enterprise quality diagnosis, it publishes an agent surface: a public OpenAPI 3.1 book Q&A endpoint that answers quality-management questions with book/chapter/page citations, an A2A v0.2-compatible JSON-RPC agent (zdai 零缺陷智能体) with read-only skills and signed, verifiable tasks, and a keyed /api/v1 contract layer with per-call billing.'
image: https://zd-ai.net/og/zdai_share_1200x630.jpg?v=20261116
jsonld:
- class_count: 1
  name: Zd Ai Net Context
  property_count: 8
  slug: zd-ai-net-context
layout: provider
modified: '2026-12-24'
name: zdai 零缺陷AI研究会
nav: Providers
network: true
overview: 'zdai 零缺陷AI研究会 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Book Qa API, and 2 more. Tagged areas include Company, Quality Management, Zero Defects, Education, and Consulting.


  The zdai 零缺陷AI研究会 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  zdai 零缺陷AI研究会''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, and 24 more developer resources.'
plans:
- name: zdai 零缺陷AI研究会 Plans Pricing
  plan_count: 5
  slug: zd-ai-net-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: zdai 零缺陷AI研究会 Rate Limits
  slug: zd-ai-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: zdai 零缺陷AI研究会 API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: zd-ai-net-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 18.4
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.65
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: zdai 零缺陷AI研究会 Authentication
  slug: zd-ai-net-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: zdai 零缺陷AI研究会 Domain Security
  slug: zd-ai-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ask-quality-book
  slug: zd-ai-net-ask-quality-book
  url: https://artifacts.apis.io/zd-ai-net/skills/zd-ai-net-ask-quality-book.md
slug: zd-ai-net
tags:
- Company
- Quality Management
- Zero Defects
- Education
- Consulting
- AI Agents
- A2A
- Knowledge Base
- China
website: https://zd-ai.net/
---
