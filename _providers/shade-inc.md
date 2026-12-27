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
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Shade provides a RESTful API for its cloud storage and collaboration platform. Documentation is at the Shade Academy developer portal.
  name: Shade API
  slug: shade-api
- baseURL: https://api.shade.inc
  baseurl_source: declared
  description: 'Shade API as documented publicly: 68 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Shade API
  slug: shade-inc-api
artifact_total: 14
asyncapis:
- description: ''
  name: Shade Inc Webhooks
  slug: shade-inc-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/shade-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/shade-inc/plans/shade-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shade-inc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shade-inc/rules/shade-inc-rules.yml
  title: ''
  type: Spectral
  url: rules/shade-inc-rules.yml
- group: design
  href: https://artifacts.apis.io/shade-inc/json-ld/shade-inc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shade-inc-context.jsonld
- group: design
  href: https://artifacts.apis.io/shade-inc/vocabulary/shade-inc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shade-inc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shade-inc/asyncapi/shade-inc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shade-inc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shade-inc/data-model/shade-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shade-inc-data-model.yml
- group: design
  href: https://artifacts.apis.io/shade-inc/conventions/shade-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shade-inc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/shade-inc/authentication/shade-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shade-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/shade-inc/conformance/shade-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shade-inc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shade-inc/llms/shade-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shade-inc-llms.txt
- group: auth
  href: https://artifacts.apis.io/shade-inc/well-known/shade-inc-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shade-inc-support-security.txt
- group: agent
  href: https://artifacts.apis.io/shade-inc/well-known/shade-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shade-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/shade-inc/hosts/shade-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shade-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/shade-inc/vendors/shade-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shade-inc-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.shade.inc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shade.inc/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.shade.inc/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shade.inc/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://shade.inc/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.shade.inc/getting-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://academy.shade.inc/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://academy.shade.inc/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://shade.inc/changelog
- group: company
  title: ''
  type: Blog
  url: https://shade.inc/blog
- group: auth
  href: https://artifacts.apis.io/shade-inc/security/shade-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shade-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shade.inc/
created: '2026-11-24'
description: Shade provides an intelligent cloud NAS solution for video teams, combining storage, AI‑powered search, automated metadata, and collaborative review tools into a single platform. It replaces multiple separate services such as LucidLink, Frame.io, and Iconik, offering faster workflows, lower cost, and secure file access for remote creative teams.
image: https://framerusercontent.com/assets/CZwcsAEfOXKWR15ALE4FrcylYlA.png
json_schemas:
- name: GetAutomationsAutomationidResponse
  property_count: 10
  slug: shade-inc-get-automations-automationid-response
- name: GetAutomationsResponse
  property_count: 10
  slug: shade-inc-get-automations-response
- name: PatchAutomationsAutomationidVersionsVersionStatusResponse
  property_count: 10
  slug: shade-inc-patch-automations-automationid-versions-version-status-response
- name: PatchWorkspacesDrivesDriveidMetadataAssetsColumnsColumnidReq
  property_count: 12
  slug: shade-inc-patch-workspaces-drives-driveid-metadata-assets-columns-columnid-req
- name: PostWorkspacesDrivesDriveidMetadataResponse
  property_count: 12
  slug: shade-inc-post-workspaces-drives-driveid-metadata-response
- name: PutWorkspacesDrivesDriveidPublicFileSharesShareidRequest
  property_count: 8
  slug: shade-inc-put-workspaces-drives-driveid-public-file-shares-shareid-request
jsonld:
- class_count: 66
  name: Shade Inc Context
  property_count: 97
  slug: shade-inc-context
layout: provider
modified: '2026-11-24'
name: Shade
nav: Providers
network: true
overview: 'Shade is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Storage, Video Collaboration, AI Search, and Media Management.


  The Shade catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Shade''s developer surface includes authentication, support, pricing, getting-started guide, documentation, changelog, engineering blog, and 20 more developer resources.'
plans:
- name: Shade Plans Pricing
  plan_count: 2
  slug: shade-inc-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Shade API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: shade-inc-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 45.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.3
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 55.1
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Shade Authentication
  slug: shade-inc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Shade Domain Security
  slug: shade-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shade-inc
tags:
- Company
- Cloud Storage
- Video Collaboration
- AI Search
- Media Management
website: https://shade.inc/
---
