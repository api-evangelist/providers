---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.aiinsurance.io
  baseurl_source: declared
  description: AI Insurance API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: AI Insurance API
  slug: ai-insurance-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/ai-insurance/capabilities/ai-insurance-capability-edges.yml
  title: AI Insurance Business Capability Map
  type: CapabilityMap
  url: capabilities/ai-insurance-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ai-insurance/vendors/ai-insurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-insurance-vendors.yml
- group: design
  href: https://artifacts.apis.io/ai-insurance/rules/ai-insurance-rules.yml
  title: ''
  type: Spectral
  url: rules/ai-insurance-rules.yml
- group: design
  href: https://artifacts.apis.io/ai-insurance/json-ld/ai-insurance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ai-insurance-context.jsonld
- group: design
  href: https://artifacts.apis.io/ai-insurance/vocabulary/ai-insurance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ai-insurance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ai-insurance/data-model/ai-insurance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ai-insurance-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ai-insurance/changelog/ai-insurance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ai-insurance-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ai-insurance/authentication/ai-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ai-insurance-authentication.yml
- group: design
  href: https://artifacts.apis.io/ai-insurance/conformance/ai-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-insurance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ai-insurance/llms/ai-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-insurance-llms.txt
- group: other
  href: https://artifacts.apis.io/ai-insurance/a2a/ai-insurance-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ai-insurance-a2a.yml
- group: other
  href: https://artifacts.apis.io/ai-insurance/hosts/ai-insurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-insurance-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://aiinsurance.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiinsurance.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.aiinsurance.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aiinsurance.io/getting-started/intro-to-aiinsurance/what-is-aiinsurance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aiinsurance.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aiinsurance.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/ai-insurance/security/ai-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aiinsurance.io
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.aiinsurance.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.aiinsurance.io/.well-known/skills/index.json
created: '2026-12-06'
description: AI Insurance provides an all‑in‑one cloud platform for managing insurance programs. It streamlines and automates workflows across claims processing, financials, policy issuance, and customer interactions using AI‑driven tools. The service aims to reduce manual effort, improve accuracy, and accelerate decision‑making for insurers and brokers, offering a modern, integrated solution for the insurance industry.
image: https://aiinsurance.io/og-image.png
json_schemas:
- name: GetEventsEventidResponse
  property_count: 13
  slug: ai-insurance-get-events-eventid-response
- name: PostApiV1ExternalCompaniesYourcompanyidExposuresRequest
  property_count: 5
  slug: ai-insurance-post-api-v1-external-companies-yourcompanyid-exposures-request
- name: PostTransactionNewBusinessRequest
  property_count: 3
  slug: ai-insurance-post-transaction-new-business-request
- name: PostTransactionRenewRequest
  property_count: 4
  slug: ai-insurance-post-transaction-renew-request
- name: PostV1PoliciesTransactionNewBusinessRequest
  property_count: 19
  slug: ai-insurance-post-v1-policies-transaction-new-business-request
- name: PostV1PoliciesTransactionNewBusinessResponse
  property_count: 10
  slug: ai-insurance-post-v1-policies-transaction-new-business-response
jsonld:
- class_count: 18
  name: Ai Insurance Context
  property_count: 59
  slug: ai-insurance-context
layout: provider
modified: '2026-12-06'
name: AI Insurance
nav: Providers
network: true
overview: 'AI Insurance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Artificial Intelligence, Software-as-a-Service, and Platform.


  The AI Insurance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Insurance''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, API reference, and 16 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AI Insurance API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: ai-insurance-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.17
      facet: regulatory
      mean: 16.6
      score: 15.5
      weight: 0.15
    base: 32.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 32.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-insurance/ai-insurance-2026-12-08T092022.png
security:
- kind: authentication
  name: AI Insurance Authentication
  slug: ai-insurance-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AI Insurance Domain Security
  slug: ai-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ai-insurance
tags:
- Company
- Insurance
- Artificial Intelligence
- Software-as-a-Service
- Platform
website: https://www.aiinsurance.io
---
