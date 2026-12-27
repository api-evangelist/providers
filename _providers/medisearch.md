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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MediSearch Agentic Access
  operation_count: 3
  slug: medisearch-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.backend.medisearch.io
  baseurl_source: declared
  description: The FastAPI API from MediSearch, for fastapi.
  name: MediSearch Fast API
  slug: medisearch-fastapi-api
- baseURL: https://api.backend.medisearch.io
  baseurl_source: declared
  description: The Healthz API from MediSearch, for healthz.
  name: MediSearch Healthz API
  slug: medisearch-healthz-api
- baseURL: https://api.backend.medisearch.io
  baseurl_source: declared
  description: The MediSearch API API from MediSearch, for medisearch api.
  name: MediSearch MediSearch API
  slug: medisearch-medisearch-api-api
- baseURL: https://api.backend.medisearch.io
  baseurl_source: declared
  description: The Sse API from MediSearch, for sse.
  name: MediSearch Sse API
  slug: medisearch-sse-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/medisearch/agentic-access/medisearch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medisearch-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/medisearch/plans/medisearch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medisearch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/medisearch/rules/medisearch-rules.yml
  title: ''
  type: Spectral
  url: rules/medisearch-rules.yml
- group: design
  href: https://artifacts.apis.io/medisearch/json-ld/medisearch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medisearch-context.jsonld
- group: design
  href: https://artifacts.apis.io/medisearch/vocabulary/medisearch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medisearch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/medisearch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/medisearch/data-model/medisearch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medisearch-data-model.yml
- group: design
  href: https://artifacts.apis.io/medisearch/conventions/medisearch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medisearch-conventions.yml
- group: auth
  href: https://artifacts.apis.io/medisearch/authentication/medisearch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medisearch-authentication.yml
- group: design
  href: https://artifacts.apis.io/medisearch/lifecycle/medisearch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medisearch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/medisearch/errors/medisearch-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/medisearch-error-codes.yml
- group: design
  href: https://artifacts.apis.io/medisearch/errors/medisearch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medisearch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medisearch/conformance/medisearch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medisearch-conformance.yml
- group: other
  href: https://artifacts.apis.io/medisearch/overlays/medisearch-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medisearch-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/medisearch/hosts/medisearch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medisearch-hosts.yml
- group: other
  href: https://artifacts.apis.io/medisearch/vendors/medisearch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medisearch-vendors.yml
- group: build
  href: https://artifacts.apis.io/medisearch/packages/medisearch-packages.yml
  title: ''
  type: Packages
  url: packages/medisearch-packages.yml
- group: company
  title: ''
  type: Website
  url: https://medisearch.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://medisearch.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://medisearch.io/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://medisearch.io/developers/docs
- group: build
  title: ''
  type: Examples
  url: https://medisearch.io/developers/examples
- group: commercial
  title: ''
  type: Pricing
  url: https://medisearch.io/developers/pricing
- group: start
  title: ''
  type: SignUp
  url: https://medisearch.io/developers/signup
- group: operate
  title: ''
  type: Support
  url: https://medisearch.io/contact
- group: company
  title: ''
  type: About
  url: https://medisearch.io/about
- group: company
  title: ''
  type: Blog
  url: https://medisearch.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.medisearch.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.medisearch.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medisearch.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medisearch.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MediSearch
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/medisearch-client/
- group: auth
  href: https://artifacts.apis.io/medisearch/security/medisearch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medisearch-domain-security.yml
created: '2026-12-09'
description: MediSearch is a Y Combinator-backed medical AI search engine that gives science-based answers to medical questions, citing peer-reviewed literature, clinical guidelines (FDA, CDC, WHO, USPSTF), drug databases and clinical trial registries in every answer. Its consumer app serves patients and clinicians, and the MediSearch API lets developers integrate the same evidence-backed medical question answering into their applications through a streaming Server-Sent Events endpoint, with filters by specialty, publication date and study type, for clinical decision support, consumer Q&A and medical LLM-as-a-judge use cases.
image: https://medisearch.io/opengraph-image.jpg
json_schemas:
- name: ApiChatContent
  property_count: 4
  slug: medisearch-api-chat-content
jsonld:
- class_count: 5
  name: Medisearch Context
  property_count: 20
  slug: medisearch-context
layout: provider
modified: '2026-12-09'
name: MediSearch
nav: Providers
network: true
overview: 'MediSearch publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Fast API, Healthz API, MediSearch API, and 1 more. Tagged areas include Company, Healthcare, Medical, Artificial Intelligence, and Search.


  The MediSearch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MediSearch''s developer surface includes authentication, documentation, API reference, code examples, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: MediSearch Plans Pricing
  plan_count: 3
  slug: medisearch-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: MediSearch Rate Limits
  slug: medisearch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: MediSearch API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: medisearch-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 12.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 63.6
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MediSearch Authentication
  slug: medisearch-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MediSearch Domain Security
  slug: medisearch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: ask-a-medical-question
  slug: medisearch-ask-a-medical-question
  url: https://artifacts.apis.io/medisearch/skills/medisearch-ask-a-medical-question.md
slug: medisearch
tags:
- Company
- Healthcare
- Medical
- Artificial Intelligence
- Search
- Server-Sent Events
- Clinical Decision Support
website: https://medisearch.io
---
