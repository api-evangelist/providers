---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Managed PocketBase hosting service API documented at the PocketBase Cloud documentation site.
  name: PocketBase Cloud API
  slug: pocketbase-cloud-api
- description: 'PocketBase Cloud API as documented publicly: 36 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PocketBase Cloud API
  slug: pocketbasecloud-com-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/pocketbasecloud-com/plans/pocketbasecloud-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pocketbasecloud-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pocketbasecloud-com/rules/pocketbasecloud-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pocketbasecloud-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pocketbasecloud-com/json-ld/pocketbasecloud-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pocketbasecloud-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pocketbasecloud-com/vocabulary/pocketbasecloud-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pocketbasecloud-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pocketbasecloud-com/data-model/pocketbasecloud-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pocketbasecloud-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pocketbasecloud-com/authentication/pocketbasecloud-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pocketbasecloud-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pocketbasecloud-com/conformance/pocketbasecloud-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pocketbasecloud-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pocketbasecloud-com/llms/pocketbasecloud-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pocketbasecloud-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pocketbasecloud-com/hosts/pocketbasecloud-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pocketbasecloud-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pocketbasecloud-com/vendors/pocketbasecloud-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pocketbasecloud-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pocketbasecloud.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://pocketbasecloud.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pocketbasecloud.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://pocketbasecloud.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pocketbasecloud
- group: docs
  title: ''
  type: Documentation
  url: https://pocketbasecloud.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pocketbasecloud.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://pocketbasecloud.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://pocketbasecloud.com/docs/ci-cd/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://pocketbasecloud.com/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/pocketbasecloud-com/security/pocketbasecloud-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pocketbasecloud-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pocketbasecloud-com/security/pocketbasecloud-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pocketbasecloud-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pocketbasecloud-com/security/pocketbasecloud-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocketbasecloud-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pocketbasecloud.com/
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are large HTML shells rendered by JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://pocketbasecloud.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PocketBase Cloud is a managed PocketBase hosting service that provides production-ready PocketBase instances in seconds. It offers push‑to‑deploy, continuous backups, custom domains with SSL, monitoring, and a simple CLI, all for a flat monthly price. The platform aims to simplify full‑stack app hosting, covering database, authentication, API, front‑ends and back‑ends for developers.
image: https://pocketbasecloud.com/cover_og_image.png?v=2
json_schemas:
- name: PatchApiCollectionsCollectionidornameRecordsRecordidRequest
  property_count: 4
  slug: pocketbasecloud-com-patch-api-collections-collectionidorname-records-recordid-request
- name: PostApiCollectionsCollectionidornameAuthWithOauth2Request
  property_count: 5
  slug: pocketbasecloud-com-post-api-collections-collectionidorname-auth-with-oauth2-request
- name: PostApiCollectionsCollectionidornameAuthWithPasswordRequest
  property_count: 3
  slug: pocketbasecloud-com-post-api-collections-collectionidorname-auth-with-password-request
- name: PostApiCollectionsCollectionidornameConfirmPasswordResetRequ
  property_count: 3
  slug: pocketbasecloud-com-post-api-collections-collectionidorname-confirm-password-reset-requ
- name: PostApiCollectionsCollectionidornameRecordsRequest
  property_count: 4
  slug: pocketbasecloud-com-post-api-collections-collectionidorname-records-request
- name: PostApiSqlResponse
  property_count: 4
  slug: pocketbasecloud-com-post-api-sql-response
jsonld:
- class_count: 32
  name: Pocketbasecloud Com Context
  property_count: 37
  slug: pocketbasecloud-com-context
layout: provider
modified: '2026-11-21'
name: PocketBase Cloud
nav: Providers
network: true
overview: 'PocketBase Cloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, PocketBase, Cloud, and Managed Service.


  The PocketBase Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PocketBase Cloud''s developer surface includes authentication, pricing, documentation, changelog, engineering blog, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: PocketBase Cloud Plans Pricing
  plan_count: 3
  slug: pocketbasecloud-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: PocketBase Cloud API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 4
  slug: pocketbasecloud-com-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 38.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.88
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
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
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PocketBase Cloud Authentication
  slug: pocketbasecloud-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PocketBase Cloud Domain Security
  slug: pocketbasecloud-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: PocketBase Cloud Vulnerability Disclosure
  slug: pocketbasecloud-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PocketBase Cloud Trust Center
  slug: pocketbasecloud-com-trust-center
  summary_line: trust center published
slug: pocketbasecloud-com
tags:
- Hosting
- PocketBase
- Cloud
- Managed Service
website: https://pocketbasecloud.com/
---
