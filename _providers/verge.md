---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for VergeOS platform automation
  name: VergeOS API
  slug: vergeos-api
- description: VergeIO API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: VergeIO API
  slug: verge-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/verge/rules/verge-rules.yml
  title: ''
  type: Spectral
  url: rules/verge-rules.yml
- group: design
  href: https://artifacts.apis.io/verge/json-ld/verge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verge-context.jsonld
- group: design
  href: https://artifacts.apis.io/verge/vocabulary/verge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/verge/data-model/verge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verge-data-model.yml
- group: auth
  href: https://artifacts.apis.io/verge/authentication/verge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verge-authentication.yml
- group: design
  href: https://artifacts.apis.io/verge/conformance/verge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verge/llms/verge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verge-llms.txt
- group: agent
  href: https://artifacts.apis.io/verge/well-known/verge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verge-well-known.yml
- group: other
  href: https://artifacts.apis.io/verge/hosts/verge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/verge-hosts.yml
- group: other
  href: https://artifacts.apis.io/verge/vendors/verge-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/verge-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verge.io/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.verge.io/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verge.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.verge.io/category/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.verge.io/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.verge.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verge.io/knowledge-base/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verge.io/
- group: auth
  href: https://artifacts.apis.io/verge/security/verge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verge.io
created: '2026-12-25'
description: VergeIO provides a private cloud operating system that unifies virtualization, storage, networking, AI, backup and disaster recovery into a single data center solution. The platform enables infrastructure-wide deduplication, high‑availability, zero‑downtime migrations from VMware, and integrated AI‑driven management, targeting enterprises seeking hyper‑converged alternatives and modernized data center operations.
image: https://www.verge.io/wp-content/uploads/2026/02/Light_GUI_for_Home_Page-scaled.webp
json_schemas:
- name: GetApiV4VmsResponse
  property_count: 17
  slug: verge-get-api-v4-vms-response
- name: GetApiV4VnetsResponse
  property_count: 13
  slug: verge-get-api-v4-vnets-response
- name: GetV4VmsResponse
  property_count: 10
  slug: verge-get-v4-vms-response
- name: GetV4VnetsResponse
  property_count: 12
  slug: verge-get-v4-vnets-response
- name: PostV4VmsRequest
  property_count: 11
  slug: verge-post-v4-vms-request
- name: PostV4VnetsRequest
  property_count: 12
  slug: verge-post-v4-vnets-request
jsonld:
- class_count: 21
  name: Verge Context
  property_count: 47
  slug: verge-context
layout: provider
modified: '2026-12-25'
name: VergeIO
nav: Providers
network: true
overview: 'VergeIO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Private Cloud, Hyperconverged, Infrastructure, Virtualization, and Storage.


  The VergeIO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VergeIO''s developer surface includes authentication, support, changelog, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: VergeIO API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 3
  slug: verge-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.96
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 14.3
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VergeIO Authentication
  slug: verge-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VergeIO Domain Security
  slug: verge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: verge
tags:
- Private Cloud
- Hyperconverged
- Infrastructure
- Virtualization
- Storage
- Networking
website: https://www.verge.io
---
