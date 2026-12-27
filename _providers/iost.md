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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: IOST provides blockchain APIs documented at the developer portal. No machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  name: IOST API
  slug: iost-api-2
- baseURL: https://l2-mainnet.iost.io
  baseurl_source: declared
  description: IOST API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: IOST API
  slug: iost-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/iost/capabilities/iost-capability-edges.yml
  title: IOST Business Capability Map
  type: CapabilityMap
  url: capabilities/iost-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/iost/rules/iost-rules.yml
  title: ''
  type: Spectral
  url: rules/iost-rules.yml
- group: design
  href: https://artifacts.apis.io/iost/json-ld/iost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iost-context.jsonld
- group: design
  href: https://artifacts.apis.io/iost/vocabulary/iost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iost-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iost/data-model/iost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iost-data-model.yml
- group: design
  href: https://artifacts.apis.io/iost/conformance/iost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iost-conformance.yml
- group: other
  href: https://artifacts.apis.io/iost/hosts/iost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iost-hosts.yml
- group: other
  href: https://artifacts.apis.io/iost/vendors/iost-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iost-vendors.yml
- group: build
  href: https://artifacts.apis.io/iost/packages/iost-packages.yml
  title: ''
  type: SDKs
  url: packages/iost-packages.yml
- group: build
  href: https://artifacts.apis.io/iost/packages/iost-packages.yml
  title: ''
  type: Packages
  url: packages/iost-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.iost.io/zh-CN/docs/getting-started/Overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.iost.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/iost/security/iost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iost.io/en
coverage:
  checked: '2026-12-04'
  detail: Docs are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://docs.iost.io/getting-started/quick-start
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: IOST is a blockchain platform focused on tokenization and decentralized applications. It provides a high-performance, scalable infrastructure for building financial services, real‑world asset tokenization, and payment solutions. The site highlights its PayPIN hardware integration, Layer‑2 bridge solutions, and ecosystem tools such as iWalletPro and IOST Scan. IOST aims to enable robust, efficient, and flexible blockchain services for enterprises and developers.
image: https://iost.io/images/poster.jpg
json_schemas:
- name: GetGetblockbyhash4C9Ghygli6Huqb4D6Zgfcywycykucsmwsbgvhpe31Ga
  property_count: 2
  slug: iost-get-getblockbyhash4-c9-ghygli6-huqb4-d6-zgfcywycykucsmwsbgvhpe31-ga
- name: GetGetblockbynumber3FalseResponse
  property_count: 2
  slug: iost-get-getblockbynumber3-false-response
- name: GetGetchaininfoResponse
  property_count: 12
  slug: iost-get-getchaininfo-response
- name: GetGettxbyhash6Egkzoxpqtyxdh7Dbsxe2L1Ckucdj4Egrn4Fxts2AcnrRe
  property_count: 3
  slug: iost-get-gettxbyhash6-egkzoxpqtyxdh7-dbsxe2-l1-ckucdj4-egrn4-fxts2-acnr-re
- name: GetGettxreceiptbytxhash6Egkzoxpqtyxdh7Dbsxe2L1Ckucdj4Egrn4Fx
  property_count: 7
  slug: iost-get-gettxreceiptbytxhash6-egkzoxpqtyxdh7-dbsxe2-l1-ckucdj4-egrn4-fx
- name: PostSendtxRequest
  property_count: 12
  slug: iost-post-sendtx-request
jsonld:
- class_count: 28
  name: Iost Context
  property_count: 90
  slug: iost-context
layout: provider
modified: '2026-12-04'
name: IOST
nav: Providers
network: true
overview: 'IOST is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Tokenization, Payments, Decentralized Applications, and Infrastructure.


  The IOST catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IOST''s developer surface includes getting-started guide and 14 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: IOST API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: iost-rules
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.13
      facet: regulatory
      mean: 19.5
      score: 5.3
      weight: 0.15
    base: 22.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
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
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iost/iost-2026-12-08T221155.png
security:
- kind: domain-security
  name: IOST Domain Security
  slug: iost-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: iost
tags:
- Blockchain
- Tokenization
- Payments
- Decentralized Applications
- Infrastructure
website: https://iost.io/en
---
