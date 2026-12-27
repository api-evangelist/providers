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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://assets.blockstream.info
  baseurl_source: declared
  description: Liquid Network API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Liquid Network API
  slug: liquid-net-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/liquid-net/rules/liquid-net-rules.yml
  title: ''
  type: Spectral
  url: rules/liquid-net-rules.yml
- group: design
  href: https://artifacts.apis.io/liquid-net/json-ld/liquid-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liquid-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/liquid-net/vocabulary/liquid-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liquid-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/liquid-net/data-model/liquid-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liquid-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/liquid-net/changelog/liquid-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/liquid-net-changelog.yml
- group: auth
  href: https://artifacts.apis.io/liquid-net/authentication/liquid-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liquid-net-authentication.yml
- group: operate
  href: https://artifacts.apis.io/liquid-net/lifecycle/liquid-net-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/liquid-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liquid-net/lifecycle/liquid-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liquid-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liquid-net/conformance/liquid-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquid-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liquid-net/llms/liquid-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquid-net-llms.txt
- group: other
  href: https://artifacts.apis.io/liquid-net/hosts/liquid-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liquid-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/liquid-net/vendors/liquid-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liquid-net-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ElementsProject/elements/releases
- group: auth
  href: https://artifacts.apis.io/liquid-net/scopes/liquid-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liquid-net-scopes.yml
- group: auth
  href: https://artifacts.apis.io/liquid-net/security/liquid-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquid-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liquid.net
- group: start
  title: ''
  type: DeveloperPortal
  url: https://liquid.net/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liquid.net/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.liquid.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://liquid.net/bootcamp
- group: operate
  title: ''
  type: Support
  url: https://help.blockstream.com/liquid-network
- group: company
  title: ''
  type: Blog
  url: https://blog.liquid.net/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blockstream
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blockstream.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blockstream.com/privacy/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://liquid.net
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Liquid Network is a financial layer built on Bitcoin, offering a suite of services for digital asset issuance, settlement, and trading. Operated by Blockstream Corporation, it provides APIs for tokenization, confidential transactions, and market infrastructure. The platform targets institutions, exchanges, and developers seeking secure, fast settlement on a federated sidechain. Documentation, developer tools, and support resources are available through its website and associated developer portals.
image: https://liquid.net/liquid-net.png
json_schemas:
- name: GetV2AssetsResponse
  property_count: 14
  slug: liquid-net-get-v2-assets-response
- name: PostV2AdminAssetsAssetidActionsRequest
  property_count: 7
  slug: liquid-net-post-v2-admin-assets-assetid-actions-request
- name: PostV2AssetsAssetidActionsRequest
  property_count: 9
  slug: liquid-net-post-v2-assets-assetid-actions-request
- name: PostV2AssetsAssetidIconProposalsSearchRequest
  property_count: 9
  slug: liquid-net-post-v2-assets-assetid-icon-proposals-search-request
- name: PostV2AssetsResponse
  property_count: 14
  slug: liquid-net-post-v2-assets-response
- name: PutV2AdminAssetsAssetidAnnotationsRequest
  property_count: 7
  slug: liquid-net-put-v2-admin-assets-assetid-annotations-request
jsonld:
- class_count: 22
  name: Liquid Net Context
  property_count: 48
  slug: liquid-net-context
layout: provider
modified: '2026-12-14'
name: Liquid Network
nav: Providers
network: true
overview: 'Liquid Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Capital Markets, Infrastructure, Developers, and Merchants.


  The Liquid Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Liquid Network''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 18 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Liquid Network API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: liquid-net-rules
scopes:
- name: Liquid Network Scopes
  scope_count: 3
  slug: liquid-net-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    base: 35.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.4
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Liquid Network Authentication
  slug: liquid-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Liquid Network Domain Security
  slug: liquid-net-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: liquid-net
tags:
- Bitcoin
- Capital Markets
- Infrastructure
- Developers
- Merchants
website: https://liquid.net
---
