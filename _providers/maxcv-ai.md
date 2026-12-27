---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: MaxCV Agentic Access
  operation_count: 10
  slug: maxcv-ai-agentic-access
  summary_line: 10 operations · 9 acting
api_count: 1
apis:
- baseURL: https://maxcv.ai
  baseurl_source: declared
  description: The Account API from MaxCV — 2 operation(s) for account.
  name: MaxCV Account API
  slug: maxcv-ai-account-api
- baseURL: https://maxcv.ai
  baseurl_source: declared
  description: The Cv API from MaxCV — 1 operation(s) for cv.
  name: MaxCV Cv API
  slug: maxcv-ai-cv-api
- baseURL: https://maxcv.ai
  baseurl_source: declared
  description: The Matches API from MaxCV — 1 operation(s) for matches.
  name: MaxCV Matches API
  slug: maxcv-ai-matches-api
- baseURL: https://maxcv.ai
  baseurl_source: declared
  description: The Render API from MaxCV — 2 operation(s) for render.
  name: MaxCV Render API
  slug: maxcv-ai-render-api
- baseURL: https://maxcv.ai
  baseurl_source: declared
  description: The Score API from MaxCV — 1 operation(s) for score.
  name: MaxCV Score API
  slug: maxcv-ai-score-api
- baseURL: https://maxcv.ai
  baseurl_source: declared
  description: The Tailor API from MaxCV — 1 operation(s) for tailor.
  name: MaxCV Tailor API
  slug: maxcv-ai-tailor-api
artifact_total: 16
common:
- group: docs
  title: ''
  type: APIReference
  url: https://maxcv.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/maxcv-ai/agentic-access/maxcv-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maxcv-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/maxcv-ai/plans/maxcv-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maxcv-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maxcv-ai/rules/maxcv-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/maxcv-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/maxcv-ai/json-ld/maxcv-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maxcv-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/maxcv-ai/vocabulary/maxcv-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maxcv-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/maxcv-ai/data-model/maxcv-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maxcv-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/maxcv-ai/security/maxcv-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/maxcv-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/maxcv-ai/errors/maxcv-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maxcv-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maxcv-ai/conformance/maxcv-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maxcv-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maxcv-ai/llms/maxcv-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxcv-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/maxcv-ai/well-known/maxcv-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maxcv-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/maxcv-ai/well-known/maxcv-ai-maxcv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maxcv-ai-maxcv-security.txt
- group: agent
  href: https://artifacts.apis.io/maxcv-ai/well-known/maxcv-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maxcv-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/maxcv-ai/hosts/maxcv-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxcv-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/maxcv-ai/vendors/maxcv-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maxcv-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://maxcv.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://maxcv.ai/resume-mcp
- group: auth
  href: https://artifacts.apis.io/maxcv-ai/authentication/maxcv-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maxcv-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/maxcv-ai/security/maxcv-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maxcv-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maxcv-ai/security/maxcv-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxcv-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maxcv.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://maxcv.ai/for-ai-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://maxcv.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maxcv.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maxcv.ai/privacy_policy
created: '2026-11-18'
description: MaxCV provides an AI-powered platform that tailors your resume to specific job listings. Users can obtain a free match score, rewrite their CV based on real experience, generate draft cover letters, and receive interview preparation tips, all without creating an account. The service aims to improve hiring outcomes by leveraging large language models to optimize resume content for applicant tracking systems and recruiters.
image: https://maxcv.ai/og-image.png
json_schemas:
- name: PhraseAssessment
  property_count: 10
  slug: maxcv-ai-phrase-assessment
- name: ProbabilityAssessment
  property_count: 6
  slug: maxcv-ai-probability-assessment
- name: ProbabilityRequirements
  property_count: 0
  slug: maxcv-ai-probability-requirements
jsonld:
- class_count: 2
  name: Maxcv Ai Context
  property_count: 15
  slug: maxcv-ai-context
layout: provider
modified: '2026-11-18'
name: MaxCV
nav: Providers
network: true
overview: 'MaxCV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Cv API, Matches API, and 3 more. Tagged areas include Artificial Intelligence, Resume, Job Search, Careers, and Automation.


  The MaxCV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MaxCV''s developer surface includes API reference, changelog, getting-started guide, authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: MaxCV Plans Pricing
  plan_count: 3
  slug: maxcv-ai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: MaxCV API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 3
  slug: maxcv-ai-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maxcv-ai/maxcv-ai-2026-12-08T230347.png
security:
- kind: authentication
  name: MaxCV Authentication
  slug: maxcv-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MaxCV Domain Security
  slug: maxcv-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MaxCV Vulnerability Disclosure
  slug: maxcv-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: maxcv-ai
tags:
- Artificial Intelligence
- Resume
- Job Search
- Careers
- Automation
- Company
website: https://maxcv.ai/
---
