---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTMLRadar API provides endpoints to create tracked links, manage access, and retrieve read analytics for shared documents.
  name: HTMLRadar API
  slug: htmlradar-api
- description: 'HTMLRadar API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HTMLRadar API
  slug: htmlradar-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/htmlradar-com/plans/htmlradar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/htmlradar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/htmlradar-com/rules/htmlradar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/htmlradar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/htmlradar-com/json-ld/htmlradar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/htmlradar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/htmlradar-com/vocabulary/htmlradar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/htmlradar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/htmlradar-com/data-model/htmlradar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/htmlradar-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/htmlradar-com/conformance/htmlradar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/htmlradar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/htmlradar-com/llms/htmlradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/htmlradar-com-llms.txt
- group: other
  href: https://artifacts.apis.io/htmlradar-com/hosts/htmlradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/htmlradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/htmlradar-com/vendors/htmlradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/htmlradar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://htmlradar.com/terms
- group: operate
  title: ''
  type: Support
  url: https://htmlradar.com/support
- group: auth
  title: ''
  type: Security
  url: https://htmlradar.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://htmlradar.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://htmlradar.com/pricing
- group: start
  title: ''
  type: Login
  url: https://htmlradar.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://htmlradar.com/guides
- group: company
  title: ''
  type: Blog
  url: https://htmlradar.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/htmlradar
- group: auth
  href: https://artifacts.apis.io/htmlradar-com/security/htmlradar-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/htmlradar-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/htmlradar-com/security/htmlradar-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/htmlradar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/htmlradar-com/security/htmlradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/htmlradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://htmlradar.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/htmlradar/htmlradar-mcp
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://htmlradar.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HTMLRadar provides a web‑page tracking service that lets users create shareable links to documents, control who can open them, and see detailed read analytics. Founded in May 2026, the platform offers free tracked links, a simple dashboard, and integrations via an API for developers to embed tracking into their apps. It emphasizes privacy, real‑time engagement metrics, and easy sharing for pitches, decks, and reports.
image: https://htmlradar.com/og-site-2026-10.jpg
json_schemas:
- name: GetApiV1DocumentsIdHtmlResponse
  property_count: 6
  slug: htmlradar-com-get-api-v1-documents-id-html-response
- name: GetApiV1MeResponse
  property_count: 12
  slug: htmlradar-com-get-api-v1-me-response
- name: PatchApiV1SharesIdRequest
  property_count: 18
  slug: htmlradar-com-patch-api-v1-shares-id-request
- name: PostApiV1DocumentsIdReplaceRequest
  property_count: 4
  slug: htmlradar-com-post-api-v1-documents-id-replace-request
- name: PostApiV1MeResponse
  property_count: 12
  slug: htmlradar-com-post-api-v1-me-response
- name: PostApiV1SharesRequest
  property_count: 16
  slug: htmlradar-com-post-api-v1-shares-request
jsonld:
- class_count: 20
  name: Htmlradar Com Context
  property_count: 61
  slug: htmlradar-com-context
layout: provider
modified: '2026-11-11'
name: HTMLRadar
nav: Providers
network: true
overview: 'HTMLRadar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Tracking, Analytics, Document Sharing, and Software-as-a-Service.


  The HTMLRadar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HTMLRadar''s developer surface includes support, pricing, documentation, engineering blog, and 19 more developer resources.'
plans:
- name: HTMLRadar Plans Pricing
  plan_count: 4
  slug: htmlradar-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: HTMLRadar API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: htmlradar-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 22.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 37.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/htmlradar-com/htmlradar-com-2026-12-08T215227.png
security:
- kind: domain-security
  name: HTMLRadar Domain Security
  slug: htmlradar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HTMLRadar Vulnerability Disclosure
  slug: htmlradar-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: HTMLRadar Trust Center
  slug: htmlradar-com-trust-center
  summary_line: trust center published
slug: htmlradar-com
tags:
- Tracking
- Analytics
- Document Sharing
- Software-as-a-Service
website: https://htmlradar.com/
---
