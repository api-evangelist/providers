---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Zus Health Agentic Access
  operation_count: 15
  slug: zus-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.zusapi.com/fhir
  baseurl_source: declared
  description: OAuth2 token issuance and exchange.
  name: Zus Health Auth API
  slug: zus-auth-api
- baseURL: https://api.zusapi.com/fhir
  baseurl_source: declared
  description: DocumentReference and Binary resources.
  name: Zus Health Documents API
  slug: zus-documents-api
- baseURL: https://api.zusapi.com/fhir
  baseurl_source: declared
  description: General FHIR R4 resources.
  name: Zus Health FHIR API
  slug: zus-fhir-api
- baseURL: https://api.zusapi.com/fhir
  baseurl_source: declared
  description: FHIR R4 Patient resources.
  name: Zus Health Patient API
  slug: zus-patient-api
- baseURL: https://api.zusapi.com/fhir
  baseurl_source: declared
  description: Jobs that retrieve external data into the Zus Aggregated Profile.
  name: Zus Health Patient History API
  slug: zus-patient-history-api
- description: Zus FHIR R4 REST API plus Auth Service and Patient History APIs. Implements FHIR R4 (v4.0.1) across 128 resource types with instance-level CRUD, transaction Bundles, conditional create/update/delete b
  name: Zus FHIR & Platform API
  slug: zus-fhir-platform-api
- description: The Zus FHIR Query Service (FQS) is a read-only GraphQL API over the FHIR data model, exposed at a single endpoint. Supports UPID-scoped (one-human) and builder-scoped queries across resource types in
  name: Zus FHIR GraphQL API (FQS)
  slug: zus-fhir-graphql-api-fqs
artifact_total: 22
asyncapis:
- description: ''
  name: Zus Zushooks
  slug: zus-zushooks
collections:
- collection_type: open
  name: Zus Health Auth API
  slug: open-zus-auth-api
- collection_type: open
  name: Zus Health Auth Documents API
  slug: open-zus-documents-api
- collection_type: open
  name: Zus Health Auth FHIR API
  slug: open-zus-fhir-api
- collection_type: open
  name: Zus Health Auth Patient API
  slug: open-zus-patient-api
- collection_type: open
  name: Zus Health Auth Patient History API
  slug: open-zus-patient-history-api
- collection_type: open
  name: Zus Health API
  slug: open-zus
common:
- group: other
  href: https://artifacts.apis.io/zus/capabilities/zus-capability-edges.yml
  title: Zus Health Business Capability Map
  type: CapabilityMap
  url: capabilities/zus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zus/agentic-access/zus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zus/security/zus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zus/authentication/zus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zus-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zushealth
- group: company
  title: ''
  type: Website
  url: https://zushealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zushealth.com
- group: commercial
  href: https://artifacts.apis.io/zus/plans/zus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zus/rate-limits/zus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zus/finops/zus-finops.yml
  title: ''
  type: FinOps
  url: finops/zus-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://zushealth.com/feed/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zushealth.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zushealth.com/docs/intro-to-zus
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zushealth.com/reference/general
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zushealth.com/docs/getting-started-with-the-zap
- group: operate
  title: ''
  type: Support
  url: https://docs.zushealth.com/contact-support
- group: company
  title: ''
  type: Blog
  url: https://zushealth.com/team/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zushealth
- group: start
  title: ''
  type: SignUp
  url: https://docs.zushealth.com/page/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.zushealth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zushealth.com/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zushealth.com/website-privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zusapi.com/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/zus-health/workspace/zus-health-workspace
- group: auth
  title: ''
  type: Compliance
  url: https://zushealth.com/platform/
- group: agent
  href: https://artifacts.apis.io/zus/llms/zus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zus-llms.txt
- group: auth
  href: https://artifacts.apis.io/zus/authentication/zus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zus-authentication.yml
- group: design
  href: https://artifacts.apis.io/zus/conventions/zus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zus-conventions.yml
- group: design
  href: https://artifacts.apis.io/zus/conventions/zus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zus-conventions.yml
- group: design
  href: https://artifacts.apis.io/zus/lifecycle/zus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zus-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zus/lifecycle/zus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zus-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zus/changelog/zus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zus-changelog.yml
- group: design
  href: https://artifacts.apis.io/zus/asyncapi/zus-zushooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zus-zushooks.yml
- group: design
  href: https://artifacts.apis.io/zus/conformance/zus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zus-conformance.yml
- group: design
  href: https://artifacts.apis.io/zus/errors/zus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zus-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/zus/security/zus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zus/mcp/zus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zus-mcp.yml
- group: design
  href: https://artifacts.apis.io/zus/data-model/zus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zus-data-model.yml
- group: start
  href: https://artifacts.apis.io/zus/sandbox/zus-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zus-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zus/components/zus-components.yml
  title: ''
  type: Components
  url: components/zus-components.yml
- group: agent
  href: https://artifacts.apis.io/zus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zus/llms/zus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zus-llms.txt
- group: auth
  href: https://artifacts.apis.io/zus/authentication/zus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zus-authentication.yml
- group: design
  href: https://artifacts.apis.io/zus/conventions/zus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zus-conventions.yml
- group: design
  href: https://artifacts.apis.io/zus/conventions/zus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zus-conventions.yml
- group: design
  href: https://artifacts.apis.io/zus/lifecycle/zus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zus-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zus/lifecycle/zus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zus-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zus/changelog/zus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zus-changelog.yml
- group: design
  href: https://artifacts.apis.io/zus/asyncapi/zus-zushooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zus-zushooks.yml
- group: design
  href: https://artifacts.apis.io/zus/conformance/zus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zus-conformance.yml
- group: design
  href: https://artifacts.apis.io/zus/errors/zus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zus-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/zus/security/zus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zus/mcp/zus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zus-mcp.yml
- group: design
  href: https://artifacts.apis.io/zus/data-model/zus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zus-data-model.yml
- group: start
  href: https://artifacts.apis.io/zus/sandbox/zus-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zus-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zus/components/zus-components.yml
  title: ''
  type: Components
  url: components/zus-components.yml
- group: commercial
  href: https://artifacts.apis.io/zus/terms/zus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zus/privacy/zus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zus/compliance/zus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zus-compliance.yml
- group: other
  href: https://artifacts.apis.io/zus/eligibility/zus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zus-eligibility.yml
created: '2026-06-21'
description: Zus Health is a shared health-data platform that aggregates a patient's clinical history from external networks into the Zus Aggregated Profile (ZAP). It exposes a FHIR R4 (v4.0.1) REST API secured with OAuth2 Bearer tokens, Patient History APIs, document ingestion and retrieval, Zushooks webhooks, a GraphQL FHIR Query Service, and embeddable open-source React components.
finops:
- has_sources: true
  method: generated
  name: Zus Health Finops
  primary_unit: ''
  service_category: Healthcare
  slug: zus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zus.png
layout: provider
modified: '2026-06-21'
name: Zus Health
nav: Providers
network: true
overview: 'Zus Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Documents API, FHIR API, and 4 more. Tagged areas include Health, FHIR, Interoperability, Patient Data, and Healthcare.


  The Zus Health catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zus Health''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, signup flow, and 53 more developer resources.'
plans:
- name: Zus Health Plans Pricing
  plan_count: 2
  slug: zus-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Zus Health Rate Limits
  slug: zus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Zus Health API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: zus-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.3
  coverage:
    artifact_dirs: 37
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 62.1
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zus/zus-2026-08-17T083124.png
security:
- kind: authentication
  name: Zus Health Authentication
  slug: zus-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zus Health Domain Security
  slug: zus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Authenticate a backend service to the Zus API
  slug: zus-authenticate-m2m
  url: https://artifacts.apis.io/zus/skills/zus-authenticate-m2m.md
slug: zus
tags:
- Health
- FHIR
- Interoperability
- Patient Data
- Healthcare
website: https://zushealth.com
---
