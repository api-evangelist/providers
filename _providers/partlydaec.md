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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Partlydaec Agentic Access
  operation_count: 18
  slug: partlydaec-agentic-access
  summary_line: 18 operations · 18 acting
api_count: 1
apis:
- baseURL: https://integrations.partly.com/api/2026-09/
  baseurl_source: declared
  description: The Businesses API from Partlydaec, for businesses.
  name: Partlydaec Businesses API
  slug: partlydaec-businesses-api
- baseURL: https://integrations.partly.com/api/2026-09/
  baseurl_source: declared
  description: The Integrations API from Partlydaec, for integrations.
  name: Partlydaec Integrations API
  slug: partlydaec-integrations-api
- baseURL: https://integrations.partly.com/api/2026-09/
  baseurl_source: declared
  description: The Jobs API from Partlydaec, for jobs.
  name: Partlydaec Jobs API
  slug: partlydaec-jobs-api
- baseURL: https://integrations.partly.com/api/2026-09/
  baseurl_source: declared
  description: The Procurements API from Partlydaec, for procurements.
  name: Partlydaec Procurements API
  slug: partlydaec-procurements-api
- baseURL: https://integrations.partly.com/api/2026-09/
  baseurl_source: declared
  description: The Sellables API from Partlydaec, for sellables.
  name: Partlydaec Sellables API
  slug: partlydaec-sellables-api
- baseURL: https://integrations.partly.com/api/2026-09/
  baseurl_source: declared
  description: The Tier 1 API from Partlydaec, for tier 1.
  name: Partlydaec Tier 1 API
  slug: partlydaec-tier-1-api
- baseURL: https://integrations.partly.com/api/2026-09/
  baseurl_source: declared
  description: The Uploads API from Partlydaec, for uploads.
  name: Partlydaec Uploads API
  slug: partlydaec-uploads-api
- baseURL: https://integrations.partly.com/api/2026-09/
  baseurl_source: declared
  description: The Work Providers API from Partlydaec, for work providers.
  name: Partlydaec Work Providers API
  slug: partlydaec-work-providers-api
artifact_total: 20
asyncapis:
- description: ''
  name: Partlydaec Webhooks
  slug: partlydaec-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/partlydaec/agentic-access/partlydaec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/partlydaec-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/partlydaec/rules/partlydaec-rules.yml
  title: ''
  type: Spectral
  url: rules/partlydaec-rules.yml
- group: design
  href: https://artifacts.apis.io/partlydaec/json-ld/partlydaec-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/partlydaec-context.jsonld
- group: design
  href: https://artifacts.apis.io/partlydaec/vocabulary/partlydaec-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/partlydaec-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/partlydaec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/partlydaec/asyncapi/partlydaec-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/partlydaec-webhooks.yml
- group: design
  href: https://artifacts.apis.io/partlydaec/data-model/partlydaec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/partlydaec-data-model.yml
- group: auth
  href: https://artifacts.apis.io/partlydaec/authentication/partlydaec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/partlydaec-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.partly.com/docs/overview#versioning
- group: design
  href: https://artifacts.apis.io/partlydaec/lifecycle/partlydaec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/partlydaec-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/partlydaec/errors/partlydaec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/partlydaec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/partlydaec/conformance/partlydaec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/partlydaec-conformance.yml
- group: agent
  href: https://artifacts.apis.io/partlydaec/llms/partlydaec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partlydaec-llms.txt
- group: auth
  href: https://artifacts.apis.io/partlydaec/well-known/partlydaec-integrations-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partlydaec-integrations-security.txt
- group: auth
  href: https://artifacts.apis.io/partlydaec/well-known/partlydaec-guides-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partlydaec-guides-security.txt
- group: auth
  href: https://artifacts.apis.io/partlydaec/well-known/partlydaec-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partlydaec-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/partlydaec/well-known/partlydaec-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partlydaec-app-security.txt
- group: auth
  href: https://artifacts.apis.io/partlydaec/well-known/partlydaec-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partlydaec-api-security.txt
- group: agent
  href: https://artifacts.apis.io/partlydaec/well-known/partlydaec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/partlydaec-well-known.yml
- group: other
  href: https://artifacts.apis.io/partlydaec/hosts/partlydaec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/partlydaec-hosts.yml
- group: other
  href: https://artifacts.apis.io/partlydaec/vendors/partlydaec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/partlydaec-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.partly.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.partly.com/us/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.partly.com/us/articles/news
- group: other
  title: ''
  type: Leadership
  url: https://www.partly.com/us/articles/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.partly.com/docs/guide/getting_started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.partly.com/
- group: auth
  href: https://artifacts.apis.io/partlydaec/security/partlydaec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partlydaec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.partly.com
created: '2026-12-18'
description: Partly builds frontier AI for automotive repair, offering the Interpreter model that understands repair tasks, powering PartlyRepair AI and Partly Labs for repair businesses. The platform automates parts sourcing, ordering, and repair administration for collision and mechanical repair shops, while providing data infrastructure for enterprises. It serves the US, UK, and New Zealand markets, focusing on AI-driven efficiency in automotive parts procurement and repair workflows.
image: https://www.partly.com/og-image.jpg?src=%2Frepair%2Fdesign-v3%2Fshop-floor-hero.jpg&s=partly
json_schemas:
- name: procurements.v2.repairer.ProcurementsSearchRequest
  property_count: 6
  slug: partlydaec-procurements-v2-repairer-procurements-search-request
- name: procurements.v2.supplier.ProcurementConfirmRequest
  property_count: 8
  slug: partlydaec-procurements-v2-supplier-procurement-confirm-request
- name: procurements.v2.supplier.ProcurementOfferRequest
  property_count: 8
  slug: partlydaec-procurements-v2-supplier-procurement-offer-request
- name: repairer.v1.JobV1
  property_count: 8
  slug: partlydaec-repairer-v1-job-v1
- name: sellables.v1.SellablesSearchRequest
  property_count: 12
  slug: partlydaec-sellables-v1-sellables-search-request
- name: sellables.v1.SellablesSearchResponse
  property_count: 4
  slug: partlydaec-sellables-v1-sellables-search-response
jsonld:
- class_count: 96
  name: Partlydaec Context
  property_count: 172
  slug: partlydaec-context
layout: provider
modified: '2026-12-18'
name: Partlydaec
nav: Providers
network: true
overview: 'Partlydaec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Businesses API, Integrations API, Jobs API, and 5 more. Tagged areas include Artificial Intelligence, Automotive, Repair, Data Infrastructure, and Frontier AI.


  The Partlydaec catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Partlydaec''s developer surface includes authentication, getting-started guide, API reference, and 26 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Partlydaec API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: partlydaec-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 17.9
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.46
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 36.5
    discoverability: 87.5
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Partlydaec Authentication
  slug: partlydaec-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Partlydaec Domain Security
  slug: partlydaec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: partlydaec
tags:
- Artificial Intelligence
- Automotive
- Repair
- Data Infrastructure
- Frontier AI
website: https://www.partly.com
---
