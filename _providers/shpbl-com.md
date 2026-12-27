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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides a governed repository audit API with various tool handlers as described on the API page.
  name: SHPBL HTTP API
  slug: shpbl-http-api
- description: 'SHPBL API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: SHPBL API
  slug: shpbl-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/shpbl-com/capabilities/shpbl-com-capability-edges.yml
  title: SHPBL Business Capability Map
  type: CapabilityMap
  url: capabilities/shpbl-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/shpbl-com/plans/shpbl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shpbl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shpbl-com/rules/shpbl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shpbl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shpbl-com/json-ld/shpbl-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shpbl-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shpbl-com/vocabulary/shpbl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shpbl-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shpbl-com/data-model/shpbl-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shpbl-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/shpbl-com/changelog/shpbl-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shpbl-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://shpbl.com/license
- group: design
  href: https://artifacts.apis.io/shpbl-com/conformance/shpbl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shpbl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shpbl-com/llms/shpbl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shpbl-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/shpbl-com/well-known/shpbl-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shpbl-com-security.txt
- group: agent
  href: https://artifacts.apis.io/shpbl-com/well-known/shpbl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shpbl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shpbl-com/hosts/shpbl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shpbl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shpbl-com/vendors/shpbl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shpbl-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/shpbl-com/packages/shpbl-com-packages.yml
  title: ''
  type: Packages
  url: packages/shpbl-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://shpbl.com/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://shpbl.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SweetKenneth
- group: operate
  title: ''
  type: ChangeLog
  url: https://shpbl.com/releases
- group: company
  title: ''
  type: Blog
  url: https://shpbl.com/blog
- group: auth
  href: https://artifacts.apis.io/shpbl-com/security/shpbl-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shpbl-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shpbl-com/security/shpbl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shpbl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shpbl.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shpbl.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://shpbl.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shpbl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shpbl.com/privacy
coverage:
  checked: '2026-11-24'
  detail: The provider's API page https://shpbl.com/api-access offers documentation but no published OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://shpbl.com/api-access
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SHPBL provides a strategic master library platform that enables governed software reuse. It offers a repository of capability units, audit tools, and licensing options ranging from free evaluation to a $499 ownership model. Founded by Kenneth E. Sweet Jr., SHPBL focuses on preserving source evidence, facilitating capability extraction, and delivering structured, auditable software components for developers and enterprises.
image: https://shpbl.com/og-image-v2.png
json_schemas:
- name: GetApiPublicV1Response
  property_count: 4
  slug: shpbl-com-get-api-public-v1-response
- name: GetApiPublicV1ToolsResponse
  property_count: 1
  slug: shpbl-com-get-api-public-v1-tools-response
- name: PostApiPublicV1ToolsRequest
  property_count: 1
  slug: shpbl-com-post-api-public-v1-tools-request
- name: PostApiPublicV1ToolsToolRequest
  property_count: 2
  slug: shpbl-com-post-api-public-v1-tools-tool-request
- name: PostApiPublicV1ToolsToolResponse
  property_count: 4
  slug: shpbl-com-post-api-public-v1-tools-tool-response
jsonld:
- class_count: 5
  name: Shpbl Com Context
  property_count: 11
  slug: shpbl-com-context
layout: provider
modified: '2026-11-24'
name: SHPBL
nav: Providers
network: true
overview: 'SHPBL is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Governance, Reuse, Library, and Platform.


  The SHPBL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SHPBL''s developer surface includes changelog, engineering blog, documentation, pricing, and 23 more developer resources.'
plans:
- name: SHPBL Plans Pricing
  plan_count: 3
  slug: shpbl-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SHPBL API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: shpbl-com-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    base: 34.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 18.6
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SHPBL Domain Security
  slug: shpbl-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SHPBL Vulnerability Disclosure
  slug: shpbl-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shpbl-com
tags:
- Software
- Governance
- Reuse
- Library
- Platform
website: https://shpbl.com/
---
