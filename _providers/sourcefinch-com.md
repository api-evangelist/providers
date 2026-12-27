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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: SourceFinch Agentic Access
  operation_count: 36
  slug: sourcefinch-com-agentic-access
  summary_line: 36 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sourcefinch.com
  baseurl_source: declared
  description: SourceFinch Verified sources (the public source catalog)
  name: SourceFinch Catalog API
  slug: sourcefinch-com-catalog-api
- baseURL: https://sourcefinch.com
  baseurl_source: declared
  description: Destinations, signed webhooks and delivery receipts
  name: SourceFinch Delivery API
  slug: sourcefinch-com-delivery-api
- baseURL: https://sourcefinch.com
  baseurl_source: declared
  description: Claims and the retained, hashed captures they came from
  name: SourceFinch Evidence API
  slug: sourcefinch-com-evidence-api
- baseURL: https://sourcefinch.com
  baseurl_source: declared
  description: API information
  name: SourceFinch Meta API
  slug: sourcefinch-com-meta-api
- baseURL: https://sourcefinch.com
  baseurl_source: declared
  description: Current structured records
  name: SourceFinch Records API
  slug: sourcefinch-com-records-api
- baseURL: https://sourcefinch.com
  baseurl_source: declared
  description: Acquisition runs
  name: SourceFinch Runs API
  slug: sourcefinch-com-runs-api
- baseURL: https://sourcefinch.com
  baseurl_source: declared
  description: Sources and their recipe versions
  name: SourceFinch Sources API
  slug: sourcefinch-com-sources-api
- baseURL: https://sourcefinch.com
  baseurl_source: declared
  description: Plan, trial, limits and usage
  name: SourceFinch Workspace API
  slug: sourcefinch-com-workspace-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/sourcefinch-com/capabilities/sourcefinch-com-capability-edges.yml
  title: SourceFinch Business Capability Map
  type: CapabilityMap
  url: capabilities/sourcefinch-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sourcefinch-com/agentic-access/sourcefinch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sourcefinch-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sourcefinch-com/plans/sourcefinch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sourcefinch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sourcefinch-com/rules/sourcefinch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sourcefinch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sourcefinch-com/json-ld/sourcefinch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sourcefinch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sourcefinch-com/vocabulary/sourcefinch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sourcefinch-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sourcefinch-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sourcefinch-com/data-model/sourcefinch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sourcefinch-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sourcefinch-com/changelog/sourcefinch-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sourcefinch-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/sourcefinch-com/conventions/sourcefinch-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sourcefinch-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sourcefinch-com/conventions/sourcefinch-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sourcefinch-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sourcefinch-com/authentication/sourcefinch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sourcefinch-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sourcefinch-com/errors/sourcefinch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sourcefinch-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sourcefinch-com/conformance/sourcefinch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sourcefinch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sourcefinch-com/llms/sourcefinch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcefinch-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sourcefinch-com/well-known/sourcefinch-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sourcefinch-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sourcefinch-com/well-known/sourcefinch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sourcefinch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sourcefinch-com/hosts/sourcefinch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sourcefinch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sourcefinch-com/vendors/sourcefinch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sourcefinch-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcefinch.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://sourcefinch.com/status
- group: auth
  title: ''
  type: Security
  url: https://sourcefinch.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcefinch.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sourcefinch.com/pricing
- group: start
  title: ''
  type: Login
  url: https://sourcefinch.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://sourcefinch.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://sourcefinch.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://sourcefinch.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://sourcefinch.com/docs/api
- group: auth
  href: https://artifacts.apis.io/sourcefinch-com/security/sourcefinch-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sourcefinch-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sourcefinch-com/security/sourcefinch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcefinch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcefinch.com/
created: '2026-11-25'
description: SourceFinch turns public pages, feeds and APIs into rows you can use, keeps the proof of where each value came from, and tracks every change, field by field. It enables analysts to monitor data sources without needing logins, providing structured outputs in JSON, CSV, NDJSON, or Excel, and offers a hosted MCP server for easy integration.
image: https://sourcefinch.com/opengraph-image
json_schemas:
- name: CatalogSource
  property_count: 17
  slug: sourcefinch-com-catalog-source
- name: Delivery
  property_count: 15
  slug: sourcefinch-com-delivery
- name: RunManifest
  property_count: 6
  slug: sourcefinch-com-run-manifest
- name: Run
  property_count: 17
  slug: sourcefinch-com-run
- name: Usage
  property_count: 11
  slug: sourcefinch-com-usage
- name: Watch
  property_count: 8
  slug: sourcefinch-com-watch
jsonld:
- class_count: 43
  name: Sourcefinch Com Context
  property_count: 141
  slug: sourcefinch-com-context
layout: provider
modified: '2026-11-25'
name: SourceFinch
nav: Providers
network: true
overview: 'SourceFinch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Catalog API, Delivery API, Evidence API, and 5 more. Tagged areas include Data, Monitoring, Automation, and Company.


  The SourceFinch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SourceFinch''s developer surface includes changelog, authentication, pricing, documentation, getting-started guide, API reference, and 26 more developer resources.'
plans:
- name: SourceFinch Plans Pricing
  plan_count: 4
  slug: sourcefinch-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: SourceFinch API Rules
  rule_count: 71
  severity_counts:
    error: 59
    hint: 0
    info: 6
    warn: 6
  slug: sourcefinch-com-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.95
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SourceFinch Authentication
  slug: sourcefinch-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SourceFinch Domain Security
  slug: sourcefinch-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SourceFinch Vulnerability Disclosure
  slug: sourcefinch-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: sourcefinch-com-create-and-manage-source
  slug: sourcefinch-com-create-and-manage-source
  url: https://artifacts.apis.io/sourcefinch-com/skills/sourcefinch-com-create-and-manage-source.md
- name: sourcefinch-com-deliver-create-and-test
  slug: sourcefinch-com-deliver-create-and-test
  url: https://artifacts.apis.io/sourcefinch-com/skills/sourcefinch-com-deliver-create-and-test.md
- name: sourcefinch-com-queue-run
  slug: sourcefinch-com-queue-run
  url: https://artifacts.apis.io/sourcefinch-com/skills/sourcefinch-com-queue-run.md
slug: sourcefinch-com
tags:
- Data
- Monitoring
- Automation
- Company
website: https://sourcefinch.com/
---
