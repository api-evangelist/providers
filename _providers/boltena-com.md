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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: 볼테나 Agentic Access
  operation_count: 8
  slug: boltena-com-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.boltena.com
  baseurl_source: declared
  description: 연동(CONN) 모듈만 있으면 사용
  name: 볼테나 기본 API
  slug: boltena-com-default-api
- baseURL: https://app.boltena.com
  baseurl_source: declared
  description: EQP 모듈 계약이 있어야 호출됩니다
  name: 볼테나 EQP 모듈 필요 API
  slug: boltena-com-eqp-api
- baseURL: https://app.boltena.com
  baseurl_source: declared
  description: HR 모듈 계약이 있어야 호출됩니다
  name: 볼테나 HR 모듈 필요 API
  slug: boltena-com-hr-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/boltena-com/capabilities/boltena-com-capability-edges.yml
  title: 볼테나 Business Capability Map
  type: CapabilityMap
  url: capabilities/boltena-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/boltena-com/agentic-access/boltena-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boltena-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/boltena-com/plans/boltena-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boltena-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boltena-com/rules/boltena-com-rules.yml
  title: ''
  type: Spectral
  url: rules/boltena-com-rules.yml
- group: design
  href: https://artifacts.apis.io/boltena-com/vocabulary/boltena-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boltena-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/boltena-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/boltena-com/errors/boltena-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boltena-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boltena-com/conformance/boltena-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boltena-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boltena-com/llms/boltena-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boltena-com-llms.txt
- group: other
  href: https://artifacts.apis.io/boltena-com/hosts/boltena-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boltena-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boltena.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boltena.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://boltena.com/pricing
- group: start
  title: ''
  type: Login
  url: https://boltena.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://boltena.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://boltena.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://boltena.com/developers
- group: auth
  href: https://artifacts.apis.io/boltena-com/authentication/boltena-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boltena-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/boltena-com/security/boltena-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boltena-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boltena.com/
- group: commercial
  href: https://artifacts.apis.io/boltena-com/terms/boltena-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boltena-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boltena-com/privacy/boltena-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boltena-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boltena-com/eligibility/boltena-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boltena-com-eligibility.yml
created: '2026-11-02'
description: 'boltena-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://boltena.com/assets/img/scene-bi.png
layout: provider
modified: '2026-11-02'
name: 볼테나
nav: Providers
network: true
overview: '볼테나 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: 기본 API, EQP 모듈 필요 API, and HR 모듈 필요 API. Tagged areas include ERP, Human Resources, MES, and Business Intelligence.


  The 볼테나 catalog on APIs.io includes 1 Spectral governance ruleset.


  볼테나''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 18 more developer resources.'
plans:
- name: 볼테나 Plans Pricing
  plan_count: 5
  slug: boltena-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: 볼테나 API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: boltena-com-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 18.8
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.82
  coverage:
    artifact_dirs: 24
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 32.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 볼테나 Authentication
  slug: boltena-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 볼테나 Domain Security
  slug: boltena-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: boltena-com-send-production-result
  slug: boltena-com-send-production-result
  url: https://artifacts.apis.io/boltena-com/skills/boltena-com-send-production-result.md
slug: boltena-com
tags:
- ERP
- Human Resources
- MES
- Business Intelligence
website: https://boltena.com/
---
