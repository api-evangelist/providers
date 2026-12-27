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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Presentation API providing endpoints to create and manage AI‑generated presentations.
  name: Twistly API
  slug: twistly-api
- baseURL: https://api.appsdowonders.com
  baseurl_source: declared
  description: Twistly API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Twistly API
  slug: twistly-ai-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/twistly-ai/plans/twistly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twistly-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/twistly-ai/rules/twistly-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/twistly-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/twistly-ai/json-ld/twistly-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/twistly-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/twistly-ai/vocabulary/twistly-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twistly-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/twistly-ai/data-model/twistly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/twistly-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/twistly-ai/conformance/twistly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twistly-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/twistly-ai/llms/twistly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twistly-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/twistly-ai/well-known/twistly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/twistly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/twistly-ai/hosts/twistly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/twistly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/twistly-ai/vendors/twistly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/twistly-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://twistly.ai/tos-mcp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twistly.ai/privacy-policy-add-in/
- group: commercial
  title: ''
  type: Pricing
  url: https://twistly.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://twistly.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.twistly.ai/api-reference/presentations
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.twistly.ai/getting-started/install-and-open
- group: docs
  title: ''
  type: Documentation
  url: https://docs.twistly.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.twistly.ai\
- group: auth
  href: https://artifacts.apis.io/twistly-ai/security/twistly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twistly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twistly.ai/
coverage:
  checked: '2026-11-27'
  detail: Documentation is served as HTML with no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.twistly.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Twistly is an AI‑powered presentation‑making platform that lets users create editable PowerPoint decks from topics, documents, PDFs or Word files. The service runs in the browser and offers features such as custom brand templates, speaker‑note generation, AI‑image creation, and multilingual support. It serves over 3 million users worldwide, integrates with Microsoft Office apps, and provides free and paid plans with varying slide limits and language options.
image: https://twistly.ai/wp-content/uploads/2026/09/deck-marketing.webp
json_schemas:
- name: GetV1MeResponse
  property_count: 4
  slug: twistly-ai-get-v1-me-response
- name: GetV1PresentationsIdResponse
  property_count: 7
  slug: twistly-ai-get-v1-presentations-id-response
- name: PostV1PresentationsFileResponse
  property_count: 5
  slug: twistly-ai-post-v1-presentations-file-response
- name: PostV1PresentationsRequest
  property_count: 9
  slug: twistly-ai-post-v1-presentations-request
- name: PostV1PresentationsResponse
  property_count: 3
  slug: twistly-ai-post-v1-presentations-response
- name: PostV1PresentationsTextRequest
  property_count: 9
  slug: twistly-ai-post-v1-presentations-text-request
jsonld:
- class_count: 9
  name: Twistly Ai Context
  property_count: 27
  slug: twistly-ai-context
layout: provider
modified: '2026-11-27'
name: Twistly
nav: Providers
network: true
overview: 'Twistly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Presentation Generation, AI Tools, PowerPoint, Marketing, and Sales.


  The Twistly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Twistly''s developer surface includes pricing, engineering blog, API reference, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Twistly Plans Pricing
  plan_count: 6
  slug: twistly-ai-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Twistly API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: twistly-ai-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 33.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.2
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Twistly Domain Security
  slug: twistly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: twistly-ai
tags:
- Presentation Generation
- AI Tools
- PowerPoint
- Marketing
- Sales
website: https://twistly.ai/
---
