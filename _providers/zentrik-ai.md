---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://zentrik.ai
  baseurl_source: declared
  description: Zentrik API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zentrik API
  slug: zentrik-ai-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/zentrik-ai/capabilities/zentrik-ai-capability-edges.yml
  title: Zentrik Business Capability Map
  type: CapabilityMap
  url: capabilities/zentrik-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/zentrik-ai/plans/zentrik-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zentrik-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zentrik-ai/rules/zentrik-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zentrik-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zentrik-ai/json-ld/zentrik-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zentrik-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zentrik-ai/vocabulary/zentrik-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zentrik-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zentrik-ai/data-model/zentrik-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zentrik-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://zentrik.ai/security
- group: auth
  href: https://artifacts.apis.io/zentrik-ai/authentication/zentrik-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zentrik-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/zentrik-ai/conformance/zentrik-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zentrik-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zentrik-ai/llms/zentrik-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zentrik-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/zentrik-ai/well-known/zentrik-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zentrik-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zentrik-ai/hosts/zentrik-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zentrik-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zentrik.ai/terms
- group: company
  title: ''
  type: Newsroom
  url: https://zentrik.ai/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://zentrik.ai/releases
- group: auth
  href: https://artifacts.apis.io/zentrik-ai/security/zentrik-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zentrik-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zentrik-ai/security/zentrik-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zentrik-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zentrik-ai/security/zentrik-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zentrik-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zentrik.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://zentrik.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://zentrik.ai/docs/product/getting-started
- group: company
  title: ''
  type: Blog
  url: https://zentrik.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zentrik.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zentrik.ai/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://zentrik.ai/features/roadmap
- group: auth
  title: ''
  type: Security
  url: https://zentrik.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://zentrik.ai/status
- group: operate
  title: ''
  type: Support
  url: https://zentrik.ai/contact
coverage:
  checked: '2026-11-29'
  detail: Documentation pages return a 404 with a JavaScript rendered not‑found page, providing no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://zentrik.ai/docs/product/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zentrik provides AI‑powered product management software for B2B teams, helping them capture customer evidence, prioritize features by revenue impact, and keep product intent aligned across development, sales, and support. The platform integrates with tools like Zendesk, Jira, and Pendo, offering a unified view of product signals to drive smarter roadmap decisions.
image: https://zentrik.ai/images/og/zentrik-share-home.gif
json_schemas:
- name: GetApiExternalV1OkrsResponse
  property_count: 8
  slug: zentrik-ai-get-api-external-v1-okrs-response
- name: PatchApiExternalV1IdeasIdea42Request
  property_count: 8
  slug: zentrik-ai-patch-api-external-v1-ideas-idea42-request
- name: PatchExternalV1IdeasIdRequest
  property_count: 7
  slug: zentrik-ai-patch-external-v1-ideas-id-request
- name: PostExternalV1IdeasRequest
  property_count: 11
  slug: zentrik-ai-post-external-v1-ideas-request
- name: PostExternalV1WorkspacesRequest
  property_count: 5
  slug: zentrik-ai-post-external-v1-workspaces-request
- name: PostExternalV1WorkspacesResponse
  property_count: 6
  slug: zentrik-ai-post-external-v1-workspaces-response
jsonld:
- class_count: 54
  name: Zentrik Ai Context
  property_count: 63
  slug: zentrik-ai-context
layout: provider
modified: '2026-11-29'
name: Zentrik
nav: Providers
network: true
overview: 'Zentrik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Product Management, Artificial Intelligence, B2B, Backlog Prioritization, and Customer Evidence.


  The Zentrik catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zentrik''s developer surface includes authentication, changelog, documentation, getting-started guide, engineering blog, pricing, support, and 21 more developer resources.'
plans:
- name: Zentrik Plans Pricing
  plan_count: 4
  slug: zentrik-ai-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Zentrik API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: zentrik-ai-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 45.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zentrik Authentication
  slug: zentrik-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zentrik Domain Security
  slug: zentrik-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zentrik Vulnerability Disclosure
  slug: zentrik-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Zentrik Trust Center
  slug: zentrik-ai-trust-center
  summary_line: SOC 2, HIPAA
slug: zentrik-ai
tags:
- Product Management
- Artificial Intelligence
- B2B
- Backlog Prioritization
- Customer Evidence
website: https://zentrik.ai/
---
