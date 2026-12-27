---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Mnemo Protocol Agentic Access
  operation_count: 7
  slug: trymnemo-com-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.trymnemo.com
  baseurl_source: declared
  description: Accountless, short-lived namespaces authenticated by a capability (X-Mnemo-Capability), and optional human-assisted promotion to an account.
  name: Mnemo Protocol Namespace API
  slug: trymnemo-com-namespace-api
- baseURL: https://api.trymnemo.com
  baseurl_source: declared
  description: Embed (watermark and register) embedding vectors you supply, verify them against your own registered objects, and read their verified lineage.
  name: Mnemo Protocol Objects API
  slug: trymnemo-com-objects-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/trymnemo-com/agentic-access/trymnemo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trymnemo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trymnemo-com/plans/trymnemo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trymnemo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trymnemo-com/rules/trymnemo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trymnemo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trymnemo-com/json-ld/trymnemo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trymnemo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trymnemo-com/vocabulary/trymnemo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trymnemo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trymnemo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trymnemo-com/data-model/trymnemo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trymnemo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trymnemo-com/conventions/trymnemo-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trymnemo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trymnemo-com/conventions/trymnemo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trymnemo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trymnemo-com/authentication/trymnemo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trymnemo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trymnemo-com/errors/trymnemo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trymnemo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trymnemo-com/conformance/trymnemo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trymnemo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trymnemo-com/llms/trymnemo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trymnemo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trymnemo-com/hosts/trymnemo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trymnemo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trymnemo-com/vendors/trymnemo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trymnemo-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.trymnemo.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trymnemo.com/agents
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.trymnemo.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://www.trymnemo.com/docs
- group: auth
  href: https://artifacts.apis.io/trymnemo-com/security/trymnemo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trymnemo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trymnemo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.trymnemo.com/agent-protocol.md
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trymnemo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trymnemo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trymnemo.com/privacy
created: '2026-11-12'
description: Mnemo Protocol provides an embedding-vector provenance and verification API that lets developers embed watermarks into vectors and later verify their origin. It supports pay-per-verify payments via x402 on Base or MPP on Tempo, offers SDKs, and targets use cases like RAG, fraud detection, threat intelligence, and regulated AI. The service is hosted at api.trymnemo.com and documented with OpenAPI, SDKs, and detailed agent protocols.
image: https://www.trymnemo.com/opengraph-image?v=2026-10-14
json_schemas:
- name: EmbedRequest
  property_count: 6
  slug: trymnemo-com-embed-request
- name: EmbedResponse
  property_count: 9
  slug: trymnemo-com-embed-response
- name: LineageResponse
  property_count: 7
  slug: trymnemo-com-lineage-response
- name: NamespaceCreated
  property_count: 12
  slug: trymnemo-com-namespace-created
- name: NamespaceStatus
  property_count: 16
  slug: trymnemo-com-namespace-status
- name: VerifyResponse
  property_count: 6
  slug: trymnemo-com-verify-response
jsonld:
- class_count: 25
  name: Trymnemo Com Context
  property_count: 103
  slug: trymnemo-com-context
layout: provider
modified: '2026-11-12'
name: Mnemo Protocol
nav: Providers
network: true
overview: 'Mnemo Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Namespace API and Objects API. Tagged areas include Artificial Intelligence, Embeddings, Verification, Vector Provenance, and Payments.


  The Mnemo Protocol catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mnemo Protocol''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, and 20 more developer resources.'
plans:
- name: Mnemo Protocol Plans Pricing
  plan_count: 5
  slug: trymnemo-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Mnemo Protocol API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 5
  slug: trymnemo-com-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.77
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mnemo Protocol Authentication
  slug: trymnemo-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mnemo Protocol Domain Security
  slug: trymnemo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: trymnemo-com-create-namespace
  slug: trymnemo-com-create-namespace
  url: https://artifacts.apis.io/trymnemo-com/skills/trymnemo-com-create-namespace.md
- name: trymnemo-com-embed-and-verify
  slug: trymnemo-com-embed-and-verify
  url: https://artifacts.apis.io/trymnemo-com/skills/trymnemo-com-embed-and-verify.md
slug: trymnemo-com
tags:
- Artificial Intelligence
- Embeddings
- Verification
- Vector Provenance
- Payments
website: https://www.trymnemo.com/
---
