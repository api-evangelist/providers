---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tenovos API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Tenovos API
  slug: tenovos-api
artifact_total: 12
asyncapis:
- description: ''
  name: Tenovos Webhooks
  slug: tenovos-webhooks
common:
- group: design
  href: https://artifacts.apis.io/tenovos/rules/tenovos-rules.yml
  title: ''
  type: Spectral
  url: rules/tenovos-rules.yml
- group: design
  href: https://artifacts.apis.io/tenovos/json-ld/tenovos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenovos-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenovos/vocabulary/tenovos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenovos-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tenovos/asyncapi/tenovos-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tenovos-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tenovos/data-model/tenovos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenovos-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tenovos/authentication/tenovos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenovos-authentication.yml
- group: design
  href: https://artifacts.apis.io/tenovos/conformance/tenovos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenovos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tenovos/llms/tenovos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenovos-llms.txt
- group: agent
  href: https://artifacts.apis.io/tenovos/well-known/tenovos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenovos-well-known.yml
- group: other
  href: https://artifacts.apis.io/tenovos/hosts/tenovos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tenovos-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenovos/vendors/tenovos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tenovos-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tenovos.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenovos.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://tenovos.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenovos.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://tenovos.com/resources/press/
- group: company
  title: ''
  type: Blog
  url: https://tenovos.com/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tenovos.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.uat.tenovos.io/v1`
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tenovos
- group: auth
  href: https://artifacts.apis.io/tenovos/security/tenovos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenovos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenovos.com
coverage:
  checked: '2026-12-23'
  detail: Tenovos provides developer pages but no public OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://tenovos.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Tenovos provides an AI-native content intelligence platform that helps enterprises manage, curate, and optimize digital assets across the organization. Leveraging generative AI, Tenovos offers tools for content valuation, rights management, workflow automation, and personalized delivery. The platform serves industries such as CPG, financial services, media, and retail, enabling teams to track content usage, improve brand consistency, and accelerate time‑to‑market. Tenovos is recognized as a challenger in the 2026 Gartner Magic Quadrant for Digital Asset Management platforms.
json_schemas:
- name: PatchAssetIdLinkRequest
  property_count: 2
  slug: tenovos-patch-asset-id-link-request
- name: PostAssetContentPreviewRequest
  property_count: 2
  slug: tenovos-post-asset-content-preview-request
- name: PostAssetExposeRequest
  property_count: 2
  slug: tenovos-post-asset-expose-request
- name: PostAssetTransformRequest
  property_count: 3
  slug: tenovos-post-asset-transform-request
- name: PostAssetsAssetRequest
  property_count: 3
  slug: tenovos-post-assets-asset-request
- name: PostAssetsAssetResponse
  property_count: 3
  slug: tenovos-post-assets-asset-response
jsonld:
- class_count: 14
  name: Tenovos Context
  property_count: 24
  slug: tenovos-context
layout: provider
modified: '2026-12-23'
name: Tenovos
nav: Providers
network: true
overview: 'Tenovos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Content Intelligence, Digital Asset Management, and Enterprise.


  The Tenovos catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tenovos'' developer surface includes authentication, engineering blog, documentation, and 19 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Tenovos API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: tenovos-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 31.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tenovos Authentication
  slug: tenovos-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tenovos Domain Security
  slug: tenovos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tenovos
tags:
- Company
- Artificial Intelligence
- Content Intelligence
- Digital Asset Management
- Enterprise
website: https://tenovos.com
---
