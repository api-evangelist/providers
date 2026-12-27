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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Vixdeo Agentic Access
  operation_count: 17
  slug: vixdeo-com-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://vixdeo.com/v1
  baseurl_source: declared
  description: Discover and inspect channels in your organization, including the latest Radar analysis. Read-only on `/v1`; channel CRUD lives in the internal admin surface.
  name: Vixdeo Channels API
  slug: vixdeo-com-channels-api
- baseURL: https://vixdeo.com/v1
  baseurl_source: declared
  description: The mcp API from Vixdeo — 1 operation(s) for mcp.
  name: Vixdeo MCP API
  slug: vixdeo-com-mcp-api
- baseURL: https://vixdeo.com/v1
  baseurl_source: declared
  description: Submit a Video Blueprint for production and monitor its progress. The state-mutating endpoint (`POST /productions`) requires an `Idempotency-Key` header.
  name: Vixdeo Productions API
  slug: vixdeo-com-productions-api
- baseURL: https://vixdeo.com/v1
  baseurl_source: declared
  description: Current billing-period quota. Useful to surface remaining videos in your own dashboards before you trip a `402 payment-required`.
  name: Vixdeo Usage API
  slug: vixdeo-com-usage-api
- baseURL: https://vixdeo.com/v1
  baseurl_source: declared
  description: 'Subscribe to lifecycle events, replay failed deliveries, and rotate signing secrets. Deliveries follow a Stripe-compatible signature scheme (`X-Vixdeo-Signature: t=<unix_ts>,v1=<hex_hmac>`).'
  name: Vixdeo Webhooks API
  slug: vixdeo-com-webhooks-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/vixdeo-com/capabilities/vixdeo-com-capability-edges.yml
  title: Vixdeo Business Capability Map
  type: CapabilityMap
  url: capabilities/vixdeo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vixdeo-com/agentic-access/vixdeo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vixdeo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vixdeo-com/rules/vixdeo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vixdeo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vixdeo-com/json-ld/vixdeo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vixdeo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vixdeo-com/vocabulary/vixdeo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vixdeo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vixdeo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vixdeo-com/data-model/vixdeo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vixdeo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vixdeo-com/conventions/vixdeo-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vixdeo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vixdeo-com/conventions/vixdeo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vixdeo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vixdeo-com/security/vixdeo-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vixdeo-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vixdeo-com/errors/vixdeo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vixdeo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vixdeo-com/conformance/vixdeo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vixdeo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vixdeo-com/llms/vixdeo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vixdeo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vixdeo-com/well-known/vixdeo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vixdeo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/vixdeo-com/well-known/vixdeo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vixdeo-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/vixdeo-com/well-known/vixdeo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vixdeo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vixdeo-com/hosts/vixdeo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vixdeo-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vixdeo.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://vixdeo.com/support
- group: start
  title: ''
  type: SignUp
  url: https://vixdeo.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vixdeo.com/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://vixdeo.com/docs/zed
- group: docs
  title: ''
  type: APIReference
  url: https://vixdeo.com/developers/agents
- group: auth
  href: https://artifacts.apis.io/vixdeo-com/authentication/vixdeo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vixdeo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vixdeo-com/security/vixdeo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vixdeo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vixdeo-com/security/vixdeo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vixdeo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vixdeo.com/
created: '2026-11-28'
description: Vixdeo is an AI‑powered editorial video production platform that creates documentaries and explainer videos. It generates each piece from an idea, script or publication, tracks every claim’s source, and provides licensed, transparent content. Users can produce a one‑minute video for free, with tools for research, collaboration, and AI‑assisted editing.
image: https://vixdeo.com/og.png
json_schemas:
- name: ProductionCreateRequest
  property_count: 3
  slug: vixdeo-com-production-create-request
- name: ProductionDetail
  property_count: 11
  slug: vixdeo-com-production-detail
- name: RadarAnalysisOut
  property_count: 7
  slug: vixdeo-com-radar-analysis-out
- name: WebhookCreateRequest
  property_count: 4
  slug: vixdeo-com-webhook-create-request
- name: WebhookCreatedOut
  property_count: 9
  slug: vixdeo-com-webhook-created-out
- name: WebhookDeliveryOut
  property_count: 13
  slug: vixdeo-com-webhook-delivery-out
jsonld:
- class_count: 20
  name: Vixdeo Com Context
  property_count: 64
  slug: vixdeo-com-context
layout: provider
modified: '2026-11-28'
name: Vixdeo
nav: Providers
network: true
overview: 'Vixdeo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Channels API, MCP API, Productions API, and 2 more. Tagged areas include Company, Artificial Intelligence, Video, Editorial, and Platform.


  The Vixdeo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vixdeo''s developer surface includes support, signup flow, documentation, API reference, authentication, and 22 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Vixdeo API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 3
  slug: vixdeo-com-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 34.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vixdeo Authentication
  slug: vixdeo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vixdeo Domain Security
  slug: vixdeo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vixdeo Vulnerability Disclosure
  slug: vixdeo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: vixdeo-com-manage-production
  slug: vixdeo-com-manage-production
  url: https://artifacts.apis.io/vixdeo-com/skills/vixdeo-com-manage-production.md
- name: vixdeo-com-manage-webhook
  slug: vixdeo-com-manage-webhook
  url: https://artifacts.apis.io/vixdeo-com/skills/vixdeo-com-manage-webhook.md
slug: vixdeo-com
tags:
- Company
- Artificial Intelligence
- Video
- Editorial
- Platform
website: https://vixdeo.com/
---
