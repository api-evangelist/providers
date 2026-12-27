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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: All AI LLC Data API Agentic Access
  operation_count: 37
  slug: allaihq-workers-dev-agentic-access
  summary_line: 37 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://allai-api.allaihq.workers.dev
  baseurl_source: declared
  description: The calculators API from All AI LLC Data API, for calculators.
  name: All AI LLC Data API Calculators API
  slug: allaihq-workers-dev-calculators-api
- baseURL: https://allai-api.allaihq.workers.dev
  baseurl_source: declared
  description: The documents API from All AI LLC Data API, for documents.
  name: All AI LLC Data API Documents API
  slug: allaihq-workers-dev-documents-api
- baseURL: https://allai-api.allaihq.workers.dev
  baseurl_source: declared
  description: The Keys API from All AI LLC Data API, for keys.
  name: All AI LLC Data API Keys API
  slug: allaihq-workers-dev-keys-api
- baseURL: https://allai-api.allaihq.workers.dev
  baseurl_source: declared
  description: The Pricing API from All AI LLC Data API, for pricing.
  name: All AI LLC Data API Pricing API
  slug: allaihq-workers-dev-pricing-api
- baseURL: https://allai-api.allaihq.workers.dev
  baseurl_source: declared
  description: The Tools API from All AI LLC Data API, for tools.
  name: All AI LLC Data API Tools API
  slug: allaihq-workers-dev-tools-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/allaihq-workers-dev/agentic-access/allaihq-workers-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allaihq-workers-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/allaihq-workers-dev/rules/allaihq-workers-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/allaihq-workers-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/allaihq-workers-dev/json-ld/allaihq-workers-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allaihq-workers-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/allaihq-workers-dev/vocabulary/allaihq-workers-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allaihq-workers-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/allaihq-workers-dev/data-model/allaihq-workers-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allaihq-workers-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/allaihq-workers-dev/conventions/allaihq-workers-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/allaihq-workers-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/allaihq-workers-dev/conventions/allaihq-workers-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allaihq-workers-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/allaihq-workers-dev/errors/allaihq-workers-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allaihq-workers-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allaihq-workers-dev/conformance/allaihq-workers-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allaihq-workers-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/allaihq-workers-dev/hosts/allaihq-workers-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allaihq-workers-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/allaihq-workers-dev/vendors/allaihq-workers-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allaihq-workers-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/allaihq-workers-dev/security/allaihq-workers-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allaihq-workers-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/allaihq-workers-dev/authentication/allaihq-workers-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allaihq-workers-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://allai-api.allaihq.workers.dev
- group: docs
  title: ''
  type: Documentation
  url: https://allai-api.allaihq.workers.dev/openapi-lite.json
created: '2026-12-09'
description: All AI LLC provides a Data API that lets agents and developers generate draft PDF and Word documents, invoices, quotes, and calculator results from supplied data. The service is sold via prepaid, one‑time credit packs with no subscription, offering three free preview calls per day. Credits are consumed per successful call and do not expire.
jsonld:
- class_count: 7
  name: Allaihq Workers Dev Context
  property_count: 28
  slug: allaihq-workers-dev-context
layout: provider
modified: '2026-12-09'
name: All AI LLC Data API
nav: Providers
network: true
overview: 'All AI LLC Data API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Calculators API, Documents API, Keys API, and 2 more. Tagged areas include Data API, Developer Tools, and Agent Tools.


  The All AI LLC Data API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  All AI LLC Data API''s developer surface includes authentication, documentation, and 13 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: All AI LLC Data API API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 14
  slug: allaihq-workers-dev-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.84
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.8
    catalog_earned_first_party: 0.0
    catalog_gap: 73.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 20.9
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 25.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: All AI LLC Data API Authentication
  slug: allaihq-workers-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: All AI LLC Data API Domain Security
  slug: allaihq-workers-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: allaihq-workers-dev
tags:
- Data API
- Developer Tools
- Agent Tools
website: https://allai-api.allaihq.workers.dev
---
