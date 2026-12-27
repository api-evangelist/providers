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
    agent_skills: documented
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
    idempotency: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.graunt.com
  baseurl_source: declared
  description: 'Graunt API as documented publicly: 74 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Graunt API
  slug: graunt-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/graunt-com/capabilities/graunt-com-capability-edges.yml
  title: Graunt Business Capability Map
  type: CapabilityMap
  url: capabilities/graunt-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/graunt-com/rules/graunt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/graunt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/graunt-com/json-ld/graunt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/graunt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/graunt-com/vocabulary/graunt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/graunt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/graunt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/graunt-com/data-model/graunt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/graunt-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/graunt-com/conventions/graunt-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/graunt-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/graunt-com/conventions/graunt-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/graunt-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/graunt-com/security/graunt-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/graunt-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/graunt-com/conformance/graunt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graunt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/graunt-com/llms/graunt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graunt-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/graunt-com/well-known/graunt-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/graunt-com-security.txt
- group: auth
  href: https://artifacts.apis.io/graunt-com/well-known/graunt-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/graunt-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/graunt-com/well-known/graunt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graunt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/graunt-com/hosts/graunt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graunt-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/graunt-com/packages/graunt-com-packages.yml
  title: ''
  type: SDKs
  url: packages/graunt-com-packages.yml
- group: build
  href: https://artifacts.apis.io/graunt-com/packages/graunt-com-packages.yml
  title: ''
  type: Packages
  url: packages/graunt-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graunt.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://graunt.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graunt.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://graunt.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://graunt.com/sell/guides
- group: auth
  href: https://artifacts.apis.io/graunt-com/security/graunt-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/graunt-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/graunt-com/security/graunt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graunt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graunt.com/
created: '2026-11-10'
description: Graunt operates an agent‑native marketplace that enables developers and organizations to buy and sell high‑quality data sets for training and running AI models. The platform provides tools for data discovery, licensing, secure transfer, and payment processing, positioning itself as a trusted hub for AI data commerce. By connecting data providers with AI practitioners, Graunt aims to accelerate model development while ensuring compliance with data usage policies and fostering a vibrant data economy.
image: https://graunt.com/brand/og-card-1200x630.png?v=51ec8a479844
json_schemas:
- name: GetV1AuthMeResponse
  property_count: 9
  slug: graunt-com-get-v1-auth-me-response
- name: PostV1AgentsListingsSubmitRequest
  property_count: 6
  slug: graunt-com-post-v1-agents-listings-submit-request
- name: PostV1AgentsSignupRequest
  property_count: 9
  slug: graunt-com-post-v1-agents-signup-request
- name: PostV1ListingsRequest
  property_count: 9
  slug: graunt-com-post-v1-listings-request
- name: PostV1PacketUploadSessionsSidAssetsRequest
  property_count: 6
  slug: graunt-com-post-v1-packet-upload-sessions-sid-assets-request
- name: PostV1RefineryUploadsPresignRequest
  property_count: 6
  slug: graunt-com-post-v1-refinery-uploads-presign-request
jsonld:
- class_count: 41
  name: Graunt Com Context
  property_count: 76
  slug: graunt-com-context
layout: provider
modified: '2026-11-10'
name: Graunt
nav: Providers
network: true
overview: 'Graunt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Marketplace, Marketplace, and Data.


  The Graunt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Graunt''s developer surface includes support, API reference, and 23 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Graunt API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: graunt-com-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 30.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 24.9
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 32.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graunt-com/graunt-com-2026-12-08T213140.png
security:
- kind: domain-security
  name: Graunt Domain Security
  slug: graunt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Graunt Vulnerability Disclosure
  slug: graunt-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: graunt-com
tags:
- Company
- Artificial Intelligence
- Data Marketplace
- Marketplace
- Data
website: https://graunt.com/
---
