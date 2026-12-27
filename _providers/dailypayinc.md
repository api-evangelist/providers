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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Dailypayinc Agentic Access
  operation_count: 18
  slug: dailypayinc-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.dailypay.com
  baseurl_source: declared
  description: The _accounts_ endpoint provides comprehensive information about money accounts. You can retrieve account details, including the account's unique ID, a link to the account holder, type, subtype, verif
  name: Dailypayinc Accounts API
  slug: dailypayinc-accounts-api
- baseURL: https://api.dailypay.com
  baseurl_source: declared
  description: Securely tokenize personal cards for use in the accounts API.
  name: Dailypayinc Card Tokenization API
  slug: dailypayinc-card-tokenization-api
- baseURL: https://api.dailypay.com
  baseurl_source: declared
  description: The _health_ endpoint provides a simple health check for the API. **Functionality:** Check the status of the API to ensure it is functioning correctly.
  name: Dailypayinc Health API
  slug: dailypayinc-health-api
- baseURL: https://api.dailypay.com
  baseurl_source: declared
  description: The _jobs_ endpoint provides access to comprehensive information about a person's employment. It enables you to retrieve details about individual jobs, including information about the organization the
  name: Dailypayinc Jobs API
  slug: dailypayinc-jobs-api
- baseURL: https://api.dailypay.com
  baseurl_source: declared
  description: The _organizations_ endpoint provides details about a business entity, such as an employer, or a group of people, such as a division. The response includes the organization name and ID which can be us
  name: Dailypayinc Organizations API
  slug: dailypayinc-organizations-api
- baseURL: https://api.dailypay.com
  baseurl_source: declared
  description: The _paychecks_ endpoint provides detailed information about paychecks. You can retrieve individual paycheck details, including the person and job associated with the paycheck, its status, pay period,
  name: Dailypayinc Paychecks API
  slug: dailypayinc-paychecks-api
- baseURL: https://api.dailypay.com
  baseurl_source: declared
  description: The _people_ endpoint allows you to see information related to who owns resources such as jobs and accounts. **Functionality:** Retrieve limited details about a person, including their name, global st
  name: Dailypayinc People API
  slug: dailypayinc-people-api
- baseURL: https://api.dailypay.com
  baseurl_source: declared
  description: The _transfers_ endpoint allows you to initiate and track money movement. You can access transfer details, including the transfer's unique ID, amount, currency, status, schedule, submission and resolu
  name: Dailypayinc Transfers API
  slug: dailypayinc-transfers-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/dailypayinc/capabilities/dailypayinc-capability-edges.yml
  title: Dailypayinc Business Capability Map
  type: CapabilityMap
  url: capabilities/dailypayinc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dailypayinc/agentic-access/dailypayinc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dailypayinc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dailypayinc/rules/dailypayinc-rules.yml
  title: ''
  type: Spectral
  url: rules/dailypayinc-rules.yml
- group: design
  href: https://artifacts.apis.io/dailypayinc/json-ld/dailypayinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dailypayinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/dailypayinc/vocabulary/dailypayinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dailypayinc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dailypayinc/data-model/dailypayinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dailypayinc-data-model.yml
- group: design
  href: https://artifacts.apis.io/dailypayinc/conventions/dailypayinc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dailypayinc-conventions.yml
- group: design
  href: https://artifacts.apis.io/dailypayinc/conventions/dailypayinc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dailypayinc-conventions.yml
- group: design
  href: https://artifacts.apis.io/dailypayinc/errors/dailypayinc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dailypayinc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dailypayinc/conformance/dailypayinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dailypayinc-conformance.yml
- group: other
  href: https://artifacts.apis.io/dailypayinc/hosts/dailypayinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dailypayinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/dailypayinc/vendors/dailypayinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dailypayinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dailypayinc/security/dailypayinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dailypayinc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dailypayinc/scopes/dailypayinc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dailypayinc-scopes.yml
- group: auth
  href: https://artifacts.apis.io/dailypayinc/authentication/dailypayinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dailypayinc-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/dailypayinc
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dailypay.com
created: '2026-11-30'
description: 'Dailypayinc is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
jsonld:
- class_count: 71
  name: Dailypayinc Context
  property_count: 55
  slug: dailypayinc-context
layout: provider
modified: '2026-11-30'
name: Dailypayinc
nav: Providers
network: true
overview: 'Dailypayinc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Card Tokenization API, Health API, and 5 more. Tagged areas include Company.


  The Dailypayinc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dailypayinc''s developer surface includes authentication, documentation, and 15 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Dailypayinc API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 4
  slug: dailypayinc-rules
scopes:
- name: Dailypayinc Scopes
  scope_count: 5
  slug: dailypayinc-scopes
  summary_line: 5 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.11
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
    contract_quality: 70.2
    developer_ergonomics: 20.9
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dailypayinc Authentication
  slug: dailypayinc-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Dailypayinc Domain Security
  slug: dailypayinc-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: dailypayinc
tags:
- Company
website: https://equityzen.com/company/dailypayinc
---
