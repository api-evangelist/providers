---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 11
  name: Lathe Agentic Access
  operation_count: 101
  slug: lathe-live-agentic-access
  summary_line: 101 operations · 63 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The access API from Lathe — 4 operation(s) for access.
  name: Lathe Access API
  slug: lathe-live-access-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The account API from Lathe — 2 operation(s) for account.
  name: Lathe Account API
  slug: lathe-live-account-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The actions API from Lathe — 10 operation(s) for actions.
  name: Lathe Actions API
  slug: lathe-live-actions-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The analytics API from Lathe — 6 operation(s) for analytics.
  name: Lathe Analytics API
  slug: lathe-live-analytics-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The apps API from Lathe — 21 operation(s) for apps.
  name: Lathe Apps API
  slug: lathe-live-apps-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The catalogue API from Lathe — 2 operation(s) for catalogue.
  name: Lathe Catalogue API
  slug: lathe-live-catalogue-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The engines API from Lathe — 22 operation(s) for engines.
  name: Lathe Engines API
  slug: lathe-live-engines-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The instances API from Lathe — 10 operation(s) for instances.
  name: Lathe Instances API
  slug: lathe-live-instances-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The jobs API from Lathe — 1 operation(s) for jobs.
  name: Lathe Jobs API
  slug: lathe-live-jobs-api
- baseURL: https://app.lathe.live/api/v1
  baseurl_source: declared
  description: The webhooks API from Lathe — 4 operation(s) for webhooks.
  name: Lathe Webhooks API
  slug: lathe-live-webhooks-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/lathe-live/capabilities/lathe-live-capability-edges.yml
  title: Lathe Business Capability Map
  type: CapabilityMap
  url: capabilities/lathe-live-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lathe-live/agentic-access/lathe-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lathe-live-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lathe-live/plans/lathe-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lathe-live-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lathe-live/rules/lathe-live-rules.yml
  title: ''
  type: Spectral
  url: rules/lathe-live-rules.yml
- group: design
  href: https://artifacts.apis.io/lathe-live/json-ld/lathe-live-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lathe-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/lathe-live/vocabulary/lathe-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lathe-live-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lathe-live/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lathe-live/data-model/lathe-live-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lathe-live-data-model.yml
- group: design
  href: https://artifacts.apis.io/lathe-live/errors/lathe-live-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lathe-live-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lathe-live/conformance/lathe-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lathe-live-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lathe-live/llms/lathe-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lathe-live-llms.txt
- group: agent
  href: https://artifacts.apis.io/lathe-live/well-known/lathe-live-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lathe-live-well-known.yml
- group: other
  href: https://artifacts.apis.io/lathe-live/hosts/lathe-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lathe-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/lathe-live/vendors/lathe-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lathe-live-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lathe.live/terms
- group: operate
  title: ''
  type: Support
  url: https://lathe.live/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lathe.live/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lathe.live/pricing
- group: start
  title: ''
  type: Login
  url: https://app.lathe.live/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lathe.live/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lathe.live/api.md
- group: auth
  href: https://artifacts.apis.io/lathe-live/security/lathe-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lathe-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lathe.live/
created: '2026-11-14'
description: Lathe provides managed database and app hosting with dedicated machines, offering PostgreSQL, Redis, S3-compatible storage, CouchDB, and NATS queues. Plans start at $15/month with daily backups, and the platform includes a developer portal, API reference, and AI agent integration. The service emphasizes security, reliability, and easy scaling for developers and businesses.
image: https://lathe.live/static/og.png?v=798b3ecd06
json_schemas:
- name: Accepted
  property_count: 10
  slug: lathe-live-accepted
- name: AppIn
  property_count: 27
  slug: lathe-live-app-in
- name: AppPatch
  property_count: 27
  slug: lathe-live-app-patch
- name: GitHubBindingIn
  property_count: 13
  slug: lathe-live-git-hub-binding-in
- name: ImportIn
  property_count: 26
  slug: lathe-live-import-in
- name: InstanceCreate
  property_count: 6
  slug: lathe-live-instance-create
jsonld:
- class_count: 43
  name: Lathe Live Context
  property_count: 101
  slug: lathe-live-context
layout: provider
modified: '2026-11-14'
name: Lathe
nav: Providers
network: true
overview: 'Lathe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Access API, Account API, Actions API, and 7 more. Tagged areas include Authentication, PostgreSQL, Redis, NATS, and SeaweedFS.


  The Lathe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lathe''s developer surface includes support, pricing, documentation, API reference, and 19 more developer resources.'
plans:
- name: Lathe Plans Pricing
  plan_count: 4
  slug: lathe-live-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Lathe API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 5
  slug: lathe-live-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.62
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 22.7
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lathe-live/lathe-live-2026-12-08T224002.png
security:
- kind: domain-security
  name: Lathe Domain Security
  slug: lathe-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: lathe-live-create-postgres-database-with-extension
  slug: lathe-live-create-postgres-database-with-extension
  url: https://artifacts.apis.io/lathe-live/skills/lathe-live-create-postgres-database-with-extension.md
- name: lathe-live-webhook-management
  slug: lathe-live-webhook-management
  url: https://artifacts.apis.io/lathe-live/skills/lathe-live-webhook-management.md
slug: lathe-live
tags:
- Authentication
- PostgreSQL
- Redis
- NATS
- SeaweedFS
- Application
- Dedicated machine
- Flat-rate Pricing
website: https://lathe.live/
---
