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
    agent_skills: false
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ProBB AI provides a REST API for managing candidates, jobs, reports and webhooks.
  name: ProBB AI API
  slug: probb-ai-api
- baseURL: https://app.probbai.com
  baseurl_source: declared
  description: 'ProbbAI Technologies Private Limited API as documented publicly: 70 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: ProbbAI Technologies Private Limited API
  slug: probbai-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Probbai Com Webhooks
  slug: probbai-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/probbai-com/capabilities/probbai-com-capability-edges.yml
  title: ProbbAI Technologies Private Limited Business Capability Map
  type: CapabilityMap
  url: capabilities/probbai-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/probbai-com/rules/probbai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/probbai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/probbai-com/json-ld/probbai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/probbai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/probbai-com/vocabulary/probbai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/probbai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/probbai-com/asyncapi/probbai-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/probbai-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/probbai-com/data-model/probbai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/probbai-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/probbai-com/authentication/probbai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/probbai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/probbai-com/conformance/probbai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/probbai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/probbai-com/llms/probbai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/probbai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/probbai-com/well-known/probbai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/probbai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/probbai-com/hosts/probbai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/probbai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/probbai-com/vendors/probbai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/probbai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://probbai.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://probbai.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.probbai.com/auth/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.probbai.com/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.probbai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.probbai.com/api-reference/
- group: auth
  href: https://artifacts.apis.io/probbai-com/security/probbai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probbai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://probbai.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.probbai.com/api/mcp
  - status: 200
    url: https://probbai.com/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: ProbbAI Technologies Private Limited provides AI-powered resume screening and voice interview solutions for technical recruiters. Their platform evaluates candidates against job requirements, generates evidence‑backed reports, and offers REST APIs and webhooks for integration. Built with GDPR, UK GDPR, and India DPDP compliance, the service includes a sandbox for testing and pay‑as‑you‑go pricing.
image: https://probbai.com/social/og.png
json_schemas:
- name: GetApiV1JobsResponse
  property_count: 4
  slug: probbai-com-get-api-v1-jobs-response
- name: GetApiV1OrganizationResponse
  property_count: 4
  slug: probbai-com-get-api-v1-organization-response
- name: GetApiV1SearchResponse
  property_count: 4
  slug: probbai-com-get-api-v1-search-response
- name: GetV1InterviewsIdResponse
  property_count: 3
  slug: probbai-com-get-v1-interviews-id-response
- name: PatchApiV1WebhookEndpointsIdRequest
  property_count: 4
  slug: probbai-com-patch-api-v1-webhook-endpoints-id-request
- name: PostApiV1CandidatesRequest
  property_count: 4
  slug: probbai-com-post-api-v1-candidates-request
jsonld:
- class_count: 49
  name: Probbai Com Context
  property_count: 56
  slug: probbai-com-context
layout: provider
modified: '2026-11-21'
name: ProbbAI Technologies Private Limited
nav: Providers
network: true
overview: 'ProbbAI Technologies Private Limited is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Recruiting, Resume Screening, Voice Interview, and GDPR.


  The ProbbAI Technologies Private Limited catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ProbbAI Technologies Private Limited''s developer surface includes authentication, getting-started guide, documentation, API reference, and 16 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ProbbAI Technologies Private Limited API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: probbai-com-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.2
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ProbbAI Technologies Private Limited Authentication
  slug: probbai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ProbbAI Technologies Private Limited Domain Security
  slug: probbai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: probbai-com
tags:
- Artificial Intelligence
- Recruiting
- Resume Screening
- Voice Interview
- GDPR
website: https://probbai.com/
---
