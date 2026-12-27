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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: pigi.finance Agentic Access
  operation_count: 13
  slug: pigi-finance-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- baseURL: https://pigi.finance/api/v1
  baseurl_source: declared
  description: The account API from pigi.finance — 1 operation(s) for account.
  name: pigi.finance Account API
  slug: pigi-finance-account-api
- baseURL: https://pigi.finance/api/v1
  baseurl_source: declared
  description: The auth API from pigi.finance — 1 operation(s) for auth.
  name: pigi.finance Auth API
  slug: pigi-finance-auth-api
- baseURL: https://pigi.finance/api/v1
  baseurl_source: declared
  description: The hacks API from pigi.finance — 1 operation(s) for hacks.
  name: pigi.finance Hacks API
  slug: pigi-finance-hacks-api
- baseURL: https://pigi.finance/api/v1
  baseurl_source: declared
  description: The meta API from pigi.finance — 1 operation(s) for meta.
  name: pigi.finance Meta API
  slug: pigi-finance-meta-api
- baseURL: https://pigi.finance/api/v1
  baseurl_source: declared
  description: The protocols API from pigi.finance — 2 operation(s) for protocols.
  name: pigi.finance Protocols API
  slug: pigi-finance-protocols-api
- baseURL: https://pigi.finance/api/v1
  baseurl_source: declared
  description: The rates API from pigi.finance — 1 operation(s) for rates.
  name: pigi.finance Rates API
  slug: pigi-finance-rates-api
- baseURL: https://pigi.finance/api/v1
  baseurl_source: declared
  description: The vaults API from pigi.finance — 6 operation(s) for vaults.
  name: pigi.finance Vaults API
  slug: pigi-finance-vaults-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/pigi-finance/capabilities/pigi-finance-capability-edges.yml
  title: pigi.finance Business Capability Map
  type: CapabilityMap
  url: capabilities/pigi-finance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pigi-finance/agentic-access/pigi-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pigi-finance-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pigi-finance/rules/pigi-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/pigi-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/pigi-finance/json-ld/pigi-finance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pigi-finance-context.jsonld
- group: design
  href: https://artifacts.apis.io/pigi-finance/vocabulary/pigi-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pigi-finance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pigi-finance/data-model/pigi-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pigi-finance-data-model.yml
- group: design
  href: https://artifacts.apis.io/pigi-finance/errors/pigi-finance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pigi-finance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pigi-finance/conformance/pigi-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pigi-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pigi-finance/llms/pigi-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pigi-finance-llms.txt
- group: other
  href: https://artifacts.apis.io/pigi-finance/hosts/pigi-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pigi-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/pigi-finance/vendors/pigi-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pigi-finance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.pigi.finance/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.pigi.finance/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://app.pigi.finance/defi-api-docs
- group: auth
  href: https://artifacts.apis.io/pigi-finance/authentication/pigi-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pigi-finance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pigi-finance/security/pigi-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pigi-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pigi.finance/
created: '2026-11-20'
description: pigi.finance is a DeFi vault intelligence platform that provides historical performance analytics, risk‑adjusted metrics, holder concentration data, and programmatic API access for yield strategies. It helps investors evaluate and monitor DeFi vaults with detailed insights and offers a free tier for developers to integrate vault data into their applications.
image: https://pigi.finance/og-landing.png
json_schemas:
- name: Concentration
  property_count: 14
  slug: pigi-finance-concentration
- name: HolderListMeta
  property_count: 6
  slug: pigi-finance-holder-list-meta
- name: PeriodStats
  property_count: 11
  slug: pigi-finance-period-stats
- name: ProtocolRating
  property_count: 14
  slug: pigi-finance-protocol-rating
- name: VaultRisk
  property_count: 15
  slug: pigi-finance-vault-risk
- name: Vault
  property_count: 22
  slug: pigi-finance-vault
jsonld:
- class_count: 19
  name: Pigi Finance Context
  property_count: 104
  slug: pigi-finance-context
layout: provider
modified: '2026-11-20'
name: pigi.finance
nav: Providers
network: true
overview: 'pigi.finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Auth API, Hacks API, and 4 more. Tagged areas include DeFi, Vault, Analytics, and Finance.


  The pigi.finance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pigi.finance''s developer surface includes API reference, authentication, and 15 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: pigi.finance API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pigi-finance-rules
score:
  band: thin
  composite: 28.2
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
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
  name: pigi.finance Authentication
  slug: pigi-finance-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: pigi.finance Domain Security
  slug: pigi-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pigi-finance
tags:
- DeFi
- Vault
- Analytics
- Finance
website: https://pigi.finance/
---
