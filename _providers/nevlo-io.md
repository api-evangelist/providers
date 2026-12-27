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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Banking data API for connected bank accounts.
  name: Nevlo API
  slug: nevlo-api
- baseURL: https://nevlo.io/api/v1
  baseurl_source: declared
  description: Banking data API for connected bank accounts. Provides access to accounts,
  name: Nevlo API API
  slug: nevlo-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/nevlo-io/rules/nevlo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nevlo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nevlo-io/json-ld/nevlo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nevlo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nevlo-io/vocabulary/nevlo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nevlo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nevlo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nevlo-io/data-model/nevlo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nevlo-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nevlo-io/authentication/nevlo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nevlo-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nevlo-io/errors/nevlo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nevlo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nevlo-io/conformance/nevlo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nevlo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nevlo-io/llms/nevlo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nevlo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nevlo-io/well-known/nevlo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nevlo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nevlo-io/hosts/nevlo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nevlo-io-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://nevlo.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nevlo.io/datenschutz
- group: start
  title: ''
  type: GettingStarted
  url: https://nevlo.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nevlo.io/en/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/nevlo-io/security/nevlo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevlo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nevlo.io/
created: '2026-11-19'
description: Nevlo provides a platform to connect bank accounts and access financial data via API and MCP, enabling developers to integrate banking information into apps, workflows, and AI assistants. The service emphasizes PSD2 compliance, EU hosting, and secure data handling, offering a free trial and comprehensive documentation.
json_schemas:
- name: Account
  property_count: 8
  slug: nevlo-io-account
- name: DetectedSubscription
  property_count: 6
  slug: nevlo-io-detected-subscription
- name: Invoice
  property_count: 17
  slug: nevlo-io-invoice
- name: SyncJobStatus
  property_count: 6
  slug: nevlo-io-sync-job-status
- name: TransactionDetail
  property_count: 22
  slug: nevlo-io-transaction-detail
- name: Transaction
  property_count: 13
  slug: nevlo-io-transaction
jsonld:
- class_count: 13
  name: Nevlo Io Context
  property_count: 52
  slug: nevlo-io-context
layout: provider
modified: '2026-11-19'
name: Nevlo
nav: Providers
network: true
overview: 'Nevlo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Fintech, Banking, Data Integration, and PSD2.


  The Nevlo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nevlo''s developer surface includes authentication, signup flow, getting-started guide, API reference, and 13 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Nevlo API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 4
  slug: nevlo-io-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 20.4
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.19
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 74.1
    developer_ergonomics: 36.5
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 38.2
  provenance:
    conformance: first-party
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nevlo Authentication
  slug: nevlo-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nevlo Domain Security
  slug: nevlo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nevlo-io
tags:
- Fintech
- Banking
- Data Integration
- PSD2
website: https://nevlo.io/
---
