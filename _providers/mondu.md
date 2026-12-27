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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Mondu Agentic Access
  operation_count: 40
  slug: mondu-agentic-access
  summary_line: 40 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.demo.mondu.ai
  baseurl_source: declared
  description: The Buyers API from Mondu, for buyers.
  name: Mondu Buyers API
  slug: mondu-buyers-api
- baseURL: https://api.demo.mondu.ai
  baseurl_source: declared
  description: The Factoring API from Mondu, for factoring.
  name: Mondu Factoring API
  slug: mondu-factoring-api
- baseURL: https://api.demo.mondu.ai
  baseurl_source: declared
  description: The Invoices API from Mondu, for invoices.
  name: Mondu Invoices API
  slug: mondu-invoices-api
- baseURL: https://api.demo.mondu.ai
  baseurl_source: declared
  description: The Orders API from Mondu, for orders.
  name: Mondu Orders API
  slug: mondu-orders-api
- baseURL: https://api.demo.mondu.ai
  baseurl_source: declared
  description: The Payouts API from Mondu, for payouts.
  name: Mondu Payouts API
  slug: mondu-payouts-api
- baseURL: https://api.demo.mondu.ai
  baseurl_source: declared
  description: The Sellers API from Mondu, for sellers.
  name: Mondu Sellers API
  slug: mondu-sellers-api
- baseURL: https://api.demo.mondu.ai
  baseurl_source: declared
  description: The Trade account API from Mondu, for trade account.
  name: Mondu Trade account API
  slug: mondu-trade-account-api
- baseURL: https://api.demo.mondu.ai
  baseurl_source: declared
  description: The Webhooks API from Mondu, for webhooks.
  name: Mondu Webhooks API
  slug: mondu-webhooks-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/mondu/vendors/mondu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mondu-vendors.yml
- group: agent
  href: https://artifacts.apis.io/mondu/agentic-access/mondu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mondu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mondu/rules/mondu-rules.yml
  title: ''
  type: Spectral
  url: rules/mondu-rules.yml
- group: design
  href: https://artifacts.apis.io/mondu/json-ld/mondu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mondu-context.jsonld
- group: design
  href: https://artifacts.apis.io/mondu/vocabulary/mondu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mondu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mondu/data-model/mondu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mondu-data-model.yml
- group: design
  href: https://artifacts.apis.io/mondu/errors/mondu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mondu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mondu/conformance/mondu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mondu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mondu/llms/mondu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mondu-llms.txt
- group: agent
  href: https://artifacts.apis.io/mondu/well-known/mondu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mondu-well-known.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mondu.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mondu.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mondu.ai/docs/marketplace-api-usage
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mondu.ai/
- group: auth
  href: https://artifacts.apis.io/mondu/authentication/mondu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mondu-authentication.yml
- group: other
  href: https://artifacts.apis.io/mondu/hosts/mondu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mondu-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mondu/security/mondu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mondu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mondu.ai
created: '2026-12-16'
description: 'Mondu is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
jsonld:
- class_count: 93
  name: Mondu Context
  property_count: 185
  slug: mondu-context
layout: provider
modified: '2026-12-16'
name: Mondu
nav: Providers
network: true
overview: 'Mondu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Buyers API, Factoring API, Invoices API, and 5 more. Tagged areas include Company.


  The Mondu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mondu''s developer surface includes changelog, API reference, getting-started guide, documentation, authentication, and 13 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Mondu API Rules
  rule_count: 41
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 8
  slug: mondu-rules
scopes:
- name: Mondu Scopes
  scope_count: 0
  slug: mondu-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 33.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.68
  coverage:
    artifact_dirs: 20
    catalog_earned: 36.8
    catalog_earned_first_party: 0.0
    catalog_gap: 78.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 32.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 39.5
    discoverability: 42.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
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
  trend: rising
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Mondu Authentication
  slug: mondu-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Mondu Domain Security
  slug: mondu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mondu
tags:
- Company
website: https://www.mondu.ai
---
