---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation and reference for Phano AI platform
  name: Phano API
  slug: phano-api
- description: 'Phano API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Phano API
  slug: phano-ai-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/phano-ai/plans/phano-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phano-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phano-ai/rules/phano-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/phano-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/phano-ai/json-ld/phano-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phano-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/phano-ai/vocabulary/phano-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phano-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/phano-ai/data-model/phano-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phano-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://phano.ai/security
- group: auth
  href: https://artifacts.apis.io/phano-ai/authentication/phano-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phano-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/phano-ai/conformance/phano-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phano-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phano-ai/well-known/phano-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phano-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/phano-ai/hosts/phano-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phano-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/phano-ai/vendors/phano-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phano-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://phano.ai/customer-success/onboarding-client-saas
- group: auth
  href: https://artifacts.apis.io/phano-ai/security/phano-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phano-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/phano-ai/security/phano-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phano-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phano.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://phano.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://phano.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://phano.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phano.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phano.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://phano.ai/security
- group: start
  title: ''
  type: SignUp
  url: https://phano.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://phano.ai/auth/login
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on api.phano.ai or phano.ai.
  evidence:
  - status: 0
    url: https://api.phano.ai/openapi.json
  - status: 404
    url: https://phano.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Phano provides an AI-powered composite platform for Customer Success and Account Management. It helps businesses protect accounts, accelerate revenue, and streamline daily operations with AI-driven diagnostics, meeting preparation, and integration with any CRM. The solution offers tools for churn prediction, account expansion, and health scoring, available via a 30‑day free trial without a credit card.
image: https://phano.ai/fr/opengraph-image/default?dd8cc934ae520ef3
json_schemas:
- name: PostYourEndpointRequest
  property_count: 14
  slug: phano-ai-post-your-endpoint-request
jsonld:
- class_count: 1
  name: Phano Ai Context
  property_count: 14
  slug: phano-ai-context
layout: provider
modified: '2026-11-20'
name: Phano
nav: Providers
network: true
overview: 'Phano is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Success, Software-as-a-Service, and CRM.


  The Phano catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Phano''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Phano Plans Pricing
  plan_count: 2
  slug: phano-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Phano API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: phano-ai-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 15.1
      score: 22.3
      weight: 0.15
    base: 29.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.79
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.2
    catalog_earned_first_party: 8.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 22.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Phano Authentication
  slug: phano-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Phano Domain Security
  slug: phano-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Phano Trust Center
  slug: phano-ai-trust-center
  summary_line: SOC 2, GDPR
slug: phano-ai
tags:
- Company
- Artificial Intelligence
- Customer Success
- Software-as-a-Service
- CRM
website: https://phano.ai/
---
