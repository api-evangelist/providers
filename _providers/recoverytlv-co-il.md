---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 43.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only public API exposing static clinical data, rehab resources and appointment availability.
  name: Recovery TLV Static Clinical Data API
  slug: recovery-tlv-static-clinical-data-api
- baseURL: https://recoverytlv.co.il/api/v1
  baseurl_source: declared
  description: Machine-readable static API specification for Recovery TLV (Private 1:1 Physiotherapy Clinic, Tel Aviv).
  name: Recovery TLV Static Clinical Data API API
  slug: recovery-tlv-static-clinical-data-api-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/recoverytlv-co-il/plans/recoverytlv-co-il-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recoverytlv-co-il-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recoverytlv-co-il/rules/recoverytlv-co-il-rules.yml
  title: ''
  type: Spectral
  url: rules/recoverytlv-co-il-rules.yml
- group: design
  href: https://artifacts.apis.io/recoverytlv-co-il/json-ld/recoverytlv-co-il-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recoverytlv-co-il-context.jsonld
- group: design
  href: https://artifacts.apis.io/recoverytlv-co-il/vocabulary/recoverytlv-co-il-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recoverytlv-co-il-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/recoverytlv-co-il/data-model/recoverytlv-co-il-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recoverytlv-co-il-data-model.yml
- group: operate
  href: https://artifacts.apis.io/recoverytlv-co-il/changelog/recoverytlv-co-il-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/recoverytlv-co-il-changelog.yml
- group: design
  href: https://artifacts.apis.io/recoverytlv-co-il/conventions/recoverytlv-co-il-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/recoverytlv-co-il-conventions.yml
- group: design
  href: https://artifacts.apis.io/recoverytlv-co-il/conventions/recoverytlv-co-il-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recoverytlv-co-il-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://recoverytlv.co.il/privacy/
- group: design
  href: https://artifacts.apis.io/recoverytlv-co-il/errors/recoverytlv-co-il-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recoverytlv-co-il-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recoverytlv-co-il/conformance/recoverytlv-co-il-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recoverytlv-co-il-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recoverytlv-co-il/llms/recoverytlv-co-il-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recoverytlv-co-il-llms.txt
- group: other
  href: https://artifacts.apis.io/recoverytlv-co-il/a2a/recoverytlv-co-il-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/recoverytlv-co-il-a2a.yml
- group: agent
  href: https://artifacts.apis.io/recoverytlv-co-il/mcp/recoverytlv-co-il-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recoverytlv-co-il-mcp.yml
- group: auth
  href: https://artifacts.apis.io/recoverytlv-co-il/well-known/recoverytlv-co-il-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recoverytlv-co-il-security.txt
- group: auth
  href: https://artifacts.apis.io/recoverytlv-co-il/well-known/recoverytlv-co-il-clinical-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recoverytlv-co-il-clinical-security.txt
- group: agent
  href: https://artifacts.apis.io/recoverytlv-co-il/well-known/recoverytlv-co-il-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recoverytlv-co-il-well-known.yml
- group: other
  href: https://artifacts.apis.io/recoverytlv-co-il/hosts/recoverytlv-co-il-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recoverytlv-co-il-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://recoverytlv.co.il/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recoverytlv.co.il/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recoverytlv.co.il/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://recoverytlv.co.il/pricing/
- group: auth
  href: https://artifacts.apis.io/recoverytlv-co-il/security/recoverytlv-co-il-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recoverytlv-co-il-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/recoverytlv-co-il/security/recoverytlv-co-il-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recoverytlv-co-il-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recoverytlv.co.il
- group: docs
  title: ''
  type: Documentation
  url: https://recoverytlv.co.il/developers/
- group: company
  title: ''
  type: Blog
  url: https://recoverytlv.co.il/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://recoverytlv.co.il/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://recoverytlv.co.il/booking/
created: '2026-12-07'
description: Recovery TLV is a private physiotherapy clinic in Tel Aviv offering one‑on‑one rehabilitation services without referral. The clinic provides personalized treatment plans for injuries, post‑surgery recovery, and sports‑related conditions, with online appointment scheduling and detailed clinical information available via a public read‑only API.
image: https://recoverytlv.co.il/images/og-home-1200.jpg
json_schemas:
- name: AiManifestResponse
  property_count: 9
  slug: recoverytlv-co-il-ai-manifest-response
- name: AuthKeyResponse
  property_count: 10
  slug: recoverytlv-co-il-auth-key-response
- name: ClinicPriceResponse
  property_count: 3
  slug: recoverytlv-co-il-clinic-price-response
- name: KupahReimbursementDatasetResponse
  property_count: 2
  slug: recoverytlv-co-il-kupah-reimbursement-dataset-response
- name: LlmChunkIndexResponse
  property_count: 5
  slug: recoverytlv-co-il-llm-chunk-index-response
- name: SemanticGraphResponse
  property_count: 13
  slug: recoverytlv-co-il-semantic-graph-response
jsonld:
- class_count: 16
  name: Recoverytlv Co Il Context
  property_count: 86
  slug: recoverytlv-co-il-context
layout: provider
mcp_servers:
- description: Remote MCP server at recoverytlv.co.il.
  name: Recovery TLV MCP Server
  slug: recoverytlv-co-il-mcp-yml
modified: '2026-12-07'
name: Recovery TLV
nav: Providers
network: true
overview: 'Recovery TLV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Static Clinical Data API API, and 1 more. Tagged areas include Health, Physiotherapy, Rehabilitation, and Tel-Aviv.


  The Recovery TLV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Recovery TLV''s developer surface includes changelog, pricing, documentation, engineering blog, API reference, getting-started guide, and 23 more developer resources.'
plans:
- name: Recovery TLV Plans Pricing
  plan_count: 1
  slug: recoverytlv-co-il-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Recovery TLV API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: recoverytlv-co-il-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 12.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.08
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 30.2
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Recovery TLV Domain Security
  slug: recoverytlv-co-il-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Recovery TLV Vulnerability Disclosure
  slug: recoverytlv-co-il-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: recoverytlv-co-il
tags:
- Health
- Physiotherapy
- Rehabilitation
- Tel-Aviv
website: https://recoverytlv.co.il
---
