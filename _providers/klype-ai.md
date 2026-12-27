---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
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
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API reference for Klype AI, providing endpoints for drafts, checks and approvals.
  name: Klype API
  slug: api
- baseURL: https://api.klype.ai
  baseurl_source: declared
  description: 'Klype AI API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Klype AI API
  slug: klype-ai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/klype-ai/capabilities/klype-ai-capability-edges.yml
  title: Klype AI Business Capability Map
  type: CapabilityMap
  url: capabilities/klype-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/klype-ai/rules/klype-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/klype-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/klype-ai/json-ld/klype-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/klype-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/klype-ai/vocabulary/klype-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klype-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/klype-ai/data-model/klype-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klype-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/klype-ai/conformance/klype-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klype-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klype-ai/llms/klype-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klype-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/klype-ai/well-known/klype-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klype-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/klype-ai/hosts/klype-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klype-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/klype-ai/vendors/klype-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klype-ai-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://klype.ai/features/team/
- group: auth
  href: https://artifacts.apis.io/klype-ai/security/klype-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klype-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klype.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://klype.ai/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://klype.ai/start/
- group: company
  title: ''
  type: Blog
  url: https://klype.ai/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.klype.ai/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klype.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klype.ai/privacy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/klype-ai/workspace
coverage:
  checked: '2026-11-14'
  detail: API spec endpoints return 404 and documentation requires login to access full API details.
  evidence:
  - status: 404
    url: https://api.klype.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-13'
description: Klype AI (also written Klyp) is a go‑to‑market and content intelligence platform for B2B founders. It helps users create a free GTM plan, generates LinkedIn, Reddit and distribution actions, and offers free tools like AI‑visibility checks, LinkedIn post generator, writing‑voice analyzer, and YouTube‑shorts conversion. The platform provides a free plan with no credit‑card required, targeting founders without a marketing team.
image: https://klype.ai/assets/product/dashboard.png
json_schemas:
- name: GetPlatformApprovalsResponse
  property_count: 14
  slug: klype-ai-get-platform-approvals-response
- name: GetPlatformInsightsResponse
  property_count: 10
  slug: klype-ai-get-platform-insights-response
- name: PostPlatformDraftsRequest
  property_count: 5
  slug: klype-ai-post-platform-drafts-request
- name: PostPlatformReviewRequest
  property_count: 4
  slug: klype-ai-post-platform-review-request
- name: PostPlatformReviewResponse
  property_count: 13
  slug: klype-ai-post-platform-review-response
- name: PostPlatformReviewReviewidFixResponse
  property_count: 13
  slug: klype-ai-post-platform-review-reviewid-fix-response
jsonld:
- class_count: 16
  name: Klype Ai Context
  property_count: 54
  slug: klype-ai-context
layout: provider
modified: '2026-11-13'
name: Klype AI
nav: Providers
network: true
overview: 'Klype AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, B2B, Go-To-Market, and Content.


  The Klype AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Klype AI''s developer surface includes API reference, getting-started guide, engineering blog, signup flow, and 16 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Klype AI API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: klype-ai-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 28.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/klype-ai/klype-ai-2026-12-08T223057.png
security:
- kind: domain-security
  name: Klype AI Domain Security
  slug: klype-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klype-ai
tags:
- Artificial Intelligence
- Marketing
- B2B
- Go-To-Market
- Content
website: https://klype.ai/
---
