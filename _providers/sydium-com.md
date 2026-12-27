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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    operation_distinctiveness: false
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
  score: 28.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Sydium social media management platform
  name: Sydium API
  slug: sydium-api
- baseURL: https://api.sydium.com
  baseurl_source: declared
  description: Sydium API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Sydium API
  slug: sydium-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/sydium-com/capabilities/sydium-com-capability-edges.yml
  title: Sydium Business Capability Map
  type: CapabilityMap
  url: capabilities/sydium-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sydium-com/plans/sydium-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sydium-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sydium-com/rules/sydium-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sydium-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sydium-com/json-ld/sydium-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sydium-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sydium-com/vocabulary/sydium-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sydium-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sydium-com/data-model/sydium-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sydium-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/sydium-com/cli/sydium-com-cli.yml
  title: ''
  type: CLI
  url: cli/sydium-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/sydium-com/authentication/sydium-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sydium-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sydium-com/conformance/sydium-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sydium-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sydium-com/llms/sydium-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sydium-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sydium-com/a2a/sydium-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sydium-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sydium-com/well-known/sydium-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sydium-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sydium-com/well-known/sydium-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sydium-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sydium-com/hosts/sydium-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sydium-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sydium-com/vendors/sydium-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sydium-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sydium.com/terms
- group: operate
  title: ''
  type: Support
  url: https://sydium.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sydium.com/privacy
- group: start
  title: ''
  type: Login
  url: https://sydium.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Parhelion-Software
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sydium.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sydium.com/quickstart#content-area
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sydium.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sydium.com/api-reference/list-the-agency-clients-under-the-keys-team
- group: auth
  href: https://artifacts.apis.io/sydium-com/security/sydium-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sydium-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sydium.com/
- group: company
  title: ''
  type: Blog
  url: https://sydium.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sydium.com/pricing
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.sydium.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Sydium provides AI‑driven social media management that learns your writing style, drafts weekly posts across eleven platforms, and publishes them with your approval. It offers a 14‑day free trial with no credit card required, targeting marketers and brands seeking a personalized, automated content workflow.
image: https://sydium.com/en/opengraph-image?f77dfe7a0aac350d
json_schemas:
- name: GetV1GenerateResponse
  property_count: 3
  slug: sydium-com-get-v1-generate-response
- name: GetV1MediaFromUrlResponse
  property_count: 3
  slug: sydium-com-get-v1-media-from-url-response
- name: GetV1MediaUploadUrlResponse
  property_count: 3
  slug: sydium-com-get-v1-media-upload-url-response
- name: GetV1PostsResponse
  property_count: 4
  slug: sydium-com-get-v1-posts-response
- name: PatchV1PostsIdResponse
  property_count: 4
  slug: sydium-com-patch-v1-posts-id-response
- name: PostV1MediaFromUrlResponse
  property_count: 3
  slug: sydium-com-post-v1-media-from-url-response
- name: PostV1MediaUploadUrlResponse
  property_count: 3
  slug: sydium-com-post-v1-media-upload-url-response
jsonld:
- class_count: 21
  name: Sydium Com Context
  property_count: 11
  slug: sydium-com-context
layout: provider
modified: '2026-11-26'
name: Sydium
nav: Providers
network: true
overview: 'Sydium is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Artificial Intelligence, Marketing, Automation, and Software-as-a-Service.


  The Sydium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sydium''s developer surface includes CLI, authentication, support, getting-started guide, documentation, API reference, engineering blog, and 21 more developer resources.'
plans:
- name: Sydium Plans Pricing
  plan_count: 3
  slug: sydium-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Sydium API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: sydium-com-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 43.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.64
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 65.1
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 44.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sydium Authentication
  slug: sydium-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sydium Domain Security
  slug: sydium-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sydium-com
tags:
- Social Media
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
website: https://sydium.com/
---
