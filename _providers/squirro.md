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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Squirro provides an Enterprise AI Context Platform with searchable, enriched data and AI agents. Documentation is at the Squirro Documentation portal.
  name: Squirro API
  slug: squirro-api-2
- description: Squirro API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Squirro API
  slug: squirro-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/squirro/rules/squirro-rules.yml
  title: ''
  type: Spectral
  url: rules/squirro-rules.yml
- group: design
  href: https://artifacts.apis.io/squirro/json-ld/squirro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/squirro-context.jsonld
- group: design
  href: https://artifacts.apis.io/squirro/vocabulary/squirro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/squirro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/squirro/data-model/squirro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/squirro-data-model.yml
- group: build
  href: https://artifacts.apis.io/squirro/cli/squirro-cli.yml
  title: ''
  type: CLI
  url: cli/squirro-cli.yml
- group: operate
  href: https://artifacts.apis.io/squirro/changelog/squirro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/squirro-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.squirro.com/
- group: design
  href: https://artifacts.apis.io/squirro/conformance/squirro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/squirro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/squirro/llms/squirro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/squirro-llms.txt
- group: agent
  href: https://artifacts.apis.io/squirro/well-known/squirro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/squirro-well-known.yml
- group: other
  href: https://artifacts.apis.io/squirro/hosts/squirro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/squirro-hosts.yml
- group: other
  href: https://artifacts.apis.io/squirro/vendors/squirro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/squirro-vendors.yml
- group: build
  href: https://artifacts.apis.io/squirro/packages/squirro-packages.yml
  title: ''
  type: SDKs
  url: packages/squirro-packages.yml
- group: build
  href: https://artifacts.apis.io/squirro/packages/squirro-packages.yml
  title: ''
  type: Packages
  url: packages/squirro-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squirro.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://squirro.com/news-and-events/news/squirro-launches-allocators-insights-app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/squirro
- group: auth
  href: https://artifacts.apis.io/squirro/security/squirro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/squirro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/squirro/security/squirro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squirro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squirro.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.squirro.com/en/latest/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://docs.squirro.com/mcp
  - status: 403
    url: https://squirro.com/mcp
  - status: 200
    url: https://squirro.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Squirro provides an Enterprise AI Context Platform that enables organizations to ingest, enrich, and search large volumes of structured and unstructured data. The platform offers powerful search, conversational AI agents, and analytics tools for use cases such as risk insights, compliance, finance, HR, and industry-specific solutions. It includes a documentation portal, demo center, and various connectors to integrate with existing systems, delivering actionable intelligence at scale.
image: https://squirro.com/hubfs/Squirro-featured-image.webp
json_schemas:
- name: GetApiTopicV0TenantProjectsProjectidFacetsResponse
  property_count: 1
  slug: squirro-get-api-topic-v0-tenant-projects-projectid-facets-response
- name: PostApiTopicV0TenantProjectsProjectidItemsQueryRequest
  property_count: 9
  slug: squirro-post-api-topic-v0-tenant-projects-projectid-items-query-request
- name: PostApiTopicV0TenantProjectsProjectidItemsQueryResponse
  property_count: 14
  slug: squirro-post-api-topic-v0-tenant-projects-projectid-items-query-response
- name: PostApiUserOauth2TokenRequest
  property_count: 2
  slug: squirro-post-api-user-oauth2-token-request
- name: PostApiUserOauth2TokenResponse
  property_count: 8
  slug: squirro-post-api-user-oauth2-token-response
- name: PostV1TenantProjectsProjectidSourcesSourceidPushItemsRespons
  property_count: 2
  slug: squirro-post-v1-tenant-projects-projectid-sources-sourceid-push-items-respons
jsonld:
- class_count: 14
  name: Squirro Context
  property_count: 35
  slug: squirro-context
layout: provider
modified: '2026-12-22'
name: Squirro
nav: Providers
network: true
overview: 'Squirro is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Search, and Analytics.


  The Squirro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Squirro''s developer surface includes CLI, changelog, documentation, and 18 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Squirro API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 1
  slug: squirro-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.97
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 19.0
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Squirro Domain Security
  slug: squirro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Squirro Trust Center
  slug: squirro-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: squirro
tags:
- Company
- Artificial Intelligence
- Enterprise
- Search
- Analytics
website: https://squirro.com
---
