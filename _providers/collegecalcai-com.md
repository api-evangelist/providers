---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CollegeCalcAI Agentic Access
  operation_count: 7
  slug: collegecalcai-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://collegecalcai.com
  baseurl_source: declared
  description: Admission chance estimates
  name: CollegeCalcAI Chances API
  slug: collegecalcai-com-chances-api
- baseURL: https://collegecalcai.com
  baseurl_source: declared
  conformant_ops: 1
  description: College search and admissions data
  name: CollegeCalcAI Colleges API
  slug: collegecalcai-com-colleges-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/collegecalcai-com/agentic-access/collegecalcai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/collegecalcai-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/collegecalcai-com/rate-limits/collegecalcai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/collegecalcai-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/collegecalcai-com/plans/collegecalcai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/collegecalcai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/collegecalcai-com/rules/collegecalcai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/collegecalcai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/collegecalcai-com/json-ld/collegecalcai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/collegecalcai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/collegecalcai-com/vocabulary/collegecalcai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/collegecalcai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/collegecalcai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/collegecalcai-com/data-model/collegecalcai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/collegecalcai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/collegecalcai-com/conventions/collegecalcai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collegecalcai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/collegecalcai-com/lifecycle/collegecalcai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/collegecalcai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collegecalcai-com/errors/collegecalcai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/collegecalcai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/collegecalcai-com/conformance/collegecalcai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collegecalcai-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/collegecalcai-com/overlays/collegecalcai-com-college-admissions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/collegecalcai-com-college-admissions-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/collegecalcai-com/llms/collegecalcai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collegecalcai-com-llms.txt
- group: build
  href: https://artifacts.apis.io/collegecalcai-com/mcp/collegecalcai-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/collegecalcai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/collegecalcai-com/mcp/collegecalcai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/collegecalcai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/collegecalcai-com/well-known/collegecalcai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collegecalcai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/collegecalcai-com/hosts/collegecalcai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collegecalcai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/collegecalcai-com/vendors/collegecalcai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collegecalcai-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://collegecalcai.com/guides
- group: auth
  href: https://artifacts.apis.io/collegecalcai-com/security/collegecalcai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collegecalcai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collegecalcai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://collegecalcai.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://collegecalcai.com/upgrade
- group: operate
  title: ''
  type: Support
  url: https://collegecalcai.com/contact
- group: company
  title: ''
  type: About
  url: https://collegecalcai.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://collegecalcai.com/press
- group: start
  title: ''
  type: Login
  url: https://collegecalcai.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collegecalcai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collegecalcai.com/privacy
- group: commercial
  href: https://artifacts.apis.io/collegecalcai-com/terms/collegecalcai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collegecalcai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collegecalcai-com/privacy/collegecalcai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collegecalcai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collegecalcai-com/eligibility/collegecalcai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collegecalcai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collegecalcai-com/ai-preferences/collegecalcai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collegecalcai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/collegecalcai-com/data-license/collegecalcai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collegecalcai-com-data-license.yml
created: '2026-11-04'
description: CollegeCalcAI (collegecalcai.com) is a free, AI-powered college acceptance calculator covering 1,100+ U.S. colleges. Students enter GPA, SAT/ACT scores and activities to get a personalized admission-chance estimate built from federal data, a Profile Strength Score, a balanced college list and school-specific essay feedback. For developers and AI assistants it publishes a free, keyless REST API (OpenAPI 3.1, /api/v1 endpoints for chances, college lists, score ranges and college data) and a remote MCP server for ChatGPT, Claude, Gemini and Cursor.
image: https://collegecalcai.com/icon-512.png
json_schemas:
- name: CollegeList
  property_count: 8
  slug: collegecalcai-com-college-list
- name: College
  property_count: 6
  slug: collegecalcai-com-college
- name: CollegeSearch
  property_count: 3
  slug: collegecalcai-com-college-search
- name: Estimate
  property_count: 10
  slug: collegecalcai-com-estimate
- name: ScoreRange
  property_count: 7
  slug: collegecalcai-com-score-range
jsonld:
- class_count: 8
  name: Collegecalcai Com Context
  property_count: 47
  slug: collegecalcai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at collegecalcai.com; 5 tools listed.
  name: CollegeCalcAI MCP Server
  slug: collegecalcai-mcp-server
modified: '2026-11-04'
name: CollegeCalcAI
nav: Providers
network: true
overview: 'CollegeCalcAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Chances API and Colleges API. Tagged areas include Company, Education, College Admissions, Higher Education, and Students.


  The CollegeCalcAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CollegeCalcAI''s developer surface includes documentation, pricing, support, and 32 more developer resources.'
plans:
- name: CollegeCalcAI Plans Pricing
  plan_count: 4
  slug: collegecalcai-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: CollegeCalcAI Rate Limits
  slug: collegecalcai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: CollegeCalcAI API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 2
  slug: collegecalcai-com-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 18.4
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.45
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 25.0
    discoverability: 86.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CollegeCalcAI Authentication
  slug: collegecalcai-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CollegeCalcAI Domain Security
  slug: collegecalcai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: estimate-admission-chances
  slug: collegecalcai-com-estimate-admission-chances
  url: https://artifacts.apis.io/collegecalcai-com/skills/collegecalcai-com-estimate-admission-chances.md
- name: find-colleges-for-a-score
  slug: collegecalcai-com-find-colleges-for-a-score
  url: https://artifacts.apis.io/collegecalcai-com/skills/collegecalcai-com-find-colleges-for-a-score.md
- name: score-a-college-list
  slug: collegecalcai-com-score-a-college-list
  url: https://artifacts.apis.io/collegecalcai-com/skills/collegecalcai-com-score-a-college-list.md
slug: collegecalcai-com
tags:
- Company
- Education
- College Admissions
- Higher Education
- Students
- Calculators
- MCP
- Artificial Intelligence
website: https://collegecalcai.com/
---
