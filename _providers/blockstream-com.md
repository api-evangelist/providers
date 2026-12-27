---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    agentic_commerce: platform
    auth_clarity: negotiable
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
  score: 24.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for accessing Blockstream's blockchain data explorer
  name: Blockstream Explorer API
  slug: blockstream-explorer-api
- baseURL: https://assets.blockstream.info
  baseurl_source: declared
  description: Blockstream API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-11); not the provider's own document.
  name: Blockstream API
  slug: blockstream-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/blockstream-com/plans/blockstream-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blockstream-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blockstream-com/rules/blockstream-com-rules.yml
  title: ''
  type: Spectral
  url: rules/blockstream-com-rules.yml
- group: design
  href: https://artifacts.apis.io/blockstream-com/json-ld/blockstream-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blockstream-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/blockstream-com/vocabulary/blockstream-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blockstream-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blockstream-com/data-model/blockstream-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blockstream-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/blockstream-com/changelog/blockstream-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blockstream-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/blockstream-com/authentication/blockstream-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockstream-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/blockstream-com/conformance/blockstream-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockstream-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blockstream-com/llms/blockstream-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockstream-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/blockstream-com/well-known/blockstream-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockstream-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/blockstream-com/hosts/blockstream-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blockstream-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blockstream.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.blockstream.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blockstream.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blockstream.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.liquid.net/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/blockstream-com/scopes/blockstream-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blockstream-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/blockstream-com/security/blockstream-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockstream-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blockstream.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://blockstream.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://blockstream.com/developer
- group: docs
  title: ''
  type: APIReference
  url: https://blockstream.com/blockchain-data-explorer-api
- group: company
  title: ''
  type: Blog
  url: https://blog.blockstream.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BlockstreamResearch
created: '2026-12-10'
description: Blockstream is a blockchain technology company that provides full‑stack, Bitcoin‑focused solutions, including the Liquid sidechain, Blockstream Satellite, the Blockstream Green wallet, and the Blockstream Core node implementation. It empowers enterprises, developers, and individuals to adopt Bitcoin with confidence through infrastructure, hardware, and software products, fostering a more open and decentralized financial ecosystem.
image: https://storage.googleapis.com/dxp-production-assets/main/_1200x630_crop_center-center_82_none/blockstream-share-default.jpg?mtime=1794600322
json_schemas:
- name: GetV2AssetsResponse
  property_count: 14
  slug: blockstream-com-get-v2-assets-response
jsonld:
- class_count: 1
  name: Blockstream Com Context
  property_count: 14
  slug: blockstream-com-context
layout: provider
modified: '2026-12-10'
name: Blockstream
nav: Providers
network: true
overview: 'Blockstream is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Blockchain, Infrastructure, and Wallets.


  The Blockstream catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blockstream''s developer surface includes changelog, authentication, support, getting-started guide, documentation, API reference, engineering blog, and 17 more developer resources.'
plans:
- name: Blockstream Plans Pricing
  plan_count: 1
  slug: blockstream-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Blockstream API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: blockstream-com-rules
scopes:
- name: Blockstream Scopes
  scope_count: 1
  slug: blockstream-com-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 19.5
      score: 29.7
      weight: 0.15
    base: 37.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.74
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.2
    catalog_earned_first_party: 8.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 23.4
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 33.3
  previous_composite: 38.7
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
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Blockstream Authentication
  slug: blockstream-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Blockstream Domain Security
  slug: blockstream-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blockstream-com
tags:
- Company
- Bitcoin
- Blockchain
- Infrastructure
- Wallets
website: https://blockstream.com
---
