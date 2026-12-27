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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: tenpace-com Agentic Access
  operation_count: 10
  slug: tenpace-com-agentic-access
  summary_line: 10 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.tenpace.com
  baseurl_source: declared
  description: Plan, authorize, apply, and verify a Review Router connection without exposing provider credentials to the calling agent.
  name: tenpace-com Review Router setup API
  slug: tenpace-com-review-router-setup-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/tenpace-com/mcp/tenpace-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/tenpace-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tenpace-com/agentic-access/tenpace-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenpace-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tenpace-com/plans/tenpace-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tenpace-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tenpace-com/rules/tenpace-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tenpace-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tenpace-com/json-ld/tenpace-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenpace-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenpace-com/vocabulary/tenpace-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenpace-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tenpace-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tenpace-com/data-model/tenpace-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenpace-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tenpace-com/conventions/tenpace-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tenpace-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tenpace-com/conventions/tenpace-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tenpace-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tenpace-com/authentication/tenpace-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenpace-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tenpace-com/errors/tenpace-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tenpace-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tenpace-com/conformance/tenpace-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenpace-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tenpace-com/llms/tenpace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenpace-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tenpace-com/hosts/tenpace-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenpace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenpace-com/vendors/tenpace-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenpace-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tenpace-com/security/tenpace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenpace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenpace.com/
- group: docs
  title: ''
  type: APIReference
  url: https://tenpace.com/api/
- group: operate
  title: ''
  type: Support
  url: https://tenpace.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://tenpace.com/products
- group: start
  title: ''
  type: SignUp
  url: https://tenpace.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenpace.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenpace.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/tenpace-com/terms/tenpace-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tenpace-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tenpace-com/privacy/tenpace-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tenpace-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tenpace-com/eligibility/tenpace-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tenpace-com-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://tenpace.com/openapi.json
  - status: null
    url: https://review-router.tenpace.com/openapi.json
  - status: null
    url: https://api.tenpace.com/openapi.json
  - status: 401
    url: https://tenpace.com/mcp
  - status: 401
    url: https://api.tenpace.com/mcp
  - status: 401
    url: https://tenpace.com/api/graphql
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Tenpace provides a suite of web‑based tools focused on health tracking and workflow automation. Tenpace Health offers training, nutrition, shared recipes, measurements and progress tracking in a daily system, with free and paid plans. Review Router automates software team processes by sending GitHub pull requests to the appropriate Slack channels and reviewers, available in free and team tiers. The platform emphasizes private, consent‑based accountability and contributes 1 % of revenue to carbon removal. All services are delivered via secure web applications hosted on tenpace.com and its subdomains.
finops:
- has_sources: true
  method: derived
  name: tenpace-com Finops
  primary_unit: seat
  service_category: ''
  slug: tenpace-com-finops
  template: false
image: https://tenpace.com/tenpace-og-follow-through.png
json_schemas:
- name: ConnectionUrl
  property_count: 1
  slug: tenpace-com-connection-url
- name: CreatedSetupSession
  property_count: 19
  slug: tenpace-com-created-setup-session
- name: SetupIntent
  property_count: 5
  slug: tenpace-com-setup-intent
- name: SetupSession
  property_count: 18
  slug: tenpace-com-setup-session
- name: SetupSource
  property_count: 0
  slug: tenpace-com-setup-source
jsonld:
- class_count: 5
  name: Tenpace Com Context
  property_count: 26
  slug: tenpace-com-context
layout: provider
modified: '2026-10-30'
name: tenpace-com
nav: Providers
network: true
overview: 'tenpace-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Review Router setup API. Tagged areas include Health, Software-as-a-Service, Productivity, Workflows, and Integration.


  The tenpace-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tenpace-com''s developer surface includes authentication, API reference, support, pricing, signup flow, and 22 more developer resources.'
plans:
- name: tenpace-com Plans Pricing
  plan_count: 7
  slug: tenpace-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: tenpace-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: tenpace-com-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.95
  coverage:
    artifact_dirs: 31
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 21.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tenpace-com/tenpace-com-2026-11-03T144439.png
security:
- kind: authentication
  name: tenpace-com Authentication
  slug: tenpace-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tenpace-com Domain Security
  slug: tenpace-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: review-router-setup
  slug: tenpace-com-review-router-setup
  url: https://artifacts.apis.io/tenpace-com/skills/tenpace-com-review-router-setup.md
slug: tenpace-com
tags:
- Health
- Software-as-a-Service
- Productivity
- Workflows
- Integration
- Company
website: https://tenpace.com/
---
