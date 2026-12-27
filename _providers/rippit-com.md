---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Rippit Agentic Access
  operation_count: 12
  slug: rippit-com-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 1
apis:
- baseURL: https://integrations.rippit.com/api/v2
  baseurl_source: declared
  description: The bulk API from Rippit — 1 operation(s) for bulk.
  name: Rippit Bulk API
  slug: rippit-com-bulk-api
- baseURL: https://integrations.rippit.com/api/v2
  baseurl_source: declared
  description: The bulk_export API from Rippit — 1 operation(s) for bulk_export.
  name: Rippit Bulk Export API
  slug: rippit-com-bulk-export-api
- baseURL: https://integrations.rippit.com/api/v2
  baseurl_source: declared
  description: The bulk_ingest API from Rippit — 7 operation(s) for bulk_ingest.
  name: Rippit Bulk Ingest API
  slug: rippit-com-bulk-ingest-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/rippit-com/agentic-access/rippit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rippit-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rippit-com/rate-limits/rippit-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rippit-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rippit-com/plans/rippit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rippit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rippit-com/rules/rippit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rippit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rippit-com/json-ld/rippit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rippit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rippit-com/vocabulary/rippit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rippit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rippit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rippit-com/data-model/rippit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rippit-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/rippit-com/cli/rippit-com-cli.yml
  title: ''
  type: CLI
  url: cli/rippit-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/rippit-com/changelog/rippit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rippit-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rippit.com/
- group: auth
  href: https://artifacts.apis.io/rippit-com/authentication/rippit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rippit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rippit-com/errors/rippit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rippit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rippit-com/conformance/rippit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rippit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rippit-com/llms/rippit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rippit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rippit-com/a2a/rippit-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rippit-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rippit-com/well-known/rippit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rippit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rippit-com/hosts/rippit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rippit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rippit-com/vendors/rippit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rippit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rippit.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://app.rippit.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rippit.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rippit.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.rippit.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rippit.com/clients/claude/admin
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rippit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rippit.com/api-reference/connect/bulk/overview
- group: auth
  href: https://artifacts.apis.io/rippit-com/security/rippit-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rippit-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rippit-com/security/rippit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rippit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rippit.com/
created: '2026-11-23'
description: Rippit provides a Growth Data Platform that consolidates scattered growth data sources, applies AI to uncover hidden patterns, and enables teams to build AI agents for automation. The platform offers pipelines, integrations with data warehouses, and tools for analytics, allowing both technical and non‑technical users to act on structured and unstructured data, accelerate insights, and improve decision‑making across marketing, product, sales, and support.
image: https://www.rippit.com/images/v2/brand/rippit-share-1200x630.jpg
json_schemas:
- name: BulkJob
  property_count: 8
  slug: rippit-com-bulk-job
- name: DatasetEdit
  property_count: 4
  slug: rippit-com-dataset-edit
- name: DatasetInfo
  property_count: 9
  slug: rippit-com-dataset-info
- name: DatasetInit
  property_count: 7
  slug: rippit-com-dataset-init
- name: ExportQuery
  property_count: 6
  slug: rippit-com-export-query
- name: Upload
  property_count: 5
  slug: rippit-com-upload
jsonld:
- class_count: 19
  name: Rippit Com Context
  property_count: 46
  slug: rippit-com-context
layout: provider
modified: '2026-11-23'
name: Rippit
nav: Providers
network: true
overview: 'Rippit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bulk API, Bulk Export API, and Bulk Ingest API. Tagged areas include Company, Data Platform, Artificial Intelligence, Growth Data, and Integration.


  The Rippit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rippit''s developer surface includes CLI, changelog, authentication, signup flow, pricing, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: Rippit Plans Pricing
  plan_count: 3
  slug: rippit-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 8
  name: Rippit Rate Limits
  slug: rippit-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Rippit API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: rippit-com-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.15
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 68.8
    developer_ergonomics: 50.6
    discoverability: 85.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rippit Authentication
  slug: rippit-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rippit Domain Security
  slug: rippit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rippit Trust Center
  slug: rippit-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 1
skills:
- name: rippit-com-bulk-ingest-create-dataset
  slug: rippit-com-bulk-ingest-create-dataset
  url: https://artifacts.apis.io/rippit-com/skills/rippit-com-bulk-ingest-create-dataset.md
slug: rippit-com
tags:
- Company
- Data Platform
- Artificial Intelligence
- Growth Data
- Integration
- Analytics
website: https://rippit.com/
---
