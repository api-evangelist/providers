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
    agentic_access: derived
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SIMcloud Agentic Access
  operation_count: 14
  slug: simcloud-co-za-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The Airtime API from SIMcloud — 1 operation(s) for airtime.
  name: SIMcloud Airtime API
  slug: simcloud-co-za-airtime-api
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The Balance API from SIMcloud — 1 operation(s) for balance.
  name: SIMcloud Balance API
  slug: simcloud-co-za-balance-api
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The Data API from SIMcloud — 1 operation(s) for data.
  name: SIMcloud Data API
  slug: simcloud-co-za-data-api
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The Electricity API from SIMcloud — 1 operation(s) for electricity.
  name: SIMcloud Electricity API
  slug: simcloud-co-za-electricity-api
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The Network Lookup API from SIMcloud — 1 operation(s) for network lookup.
  name: SIMcloud Network Lookup API
  slug: simcloud-co-za-network-lookup-api
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The Registration API from SIMcloud — 1 operation(s) for registration.
  name: SIMcloud Registration API
  slug: simcloud-co-za-registration-api
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The SMS API from SIMcloud — 1 operation(s) for sms.
  name: SIMcloud SMS API
  slug: simcloud-co-za-sms-api
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The Transaction History API from SIMcloud — 1 operation(s) for transaction history.
  name: SIMcloud Transaction History API
  slug: simcloud-co-za-transaction-history-api
- baseURL: https://simcloud.co.za
  baseurl_source: declared
  description: The VAS API from SIMcloud — 1 operation(s) for vas.
  name: SIMcloud VAS API
  slug: simcloud-co-za-vas-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/simcloud-co-za/capabilities/simcloud-co-za-capability-edges.yml
  title: SIMcloud Business Capability Map
  type: CapabilityMap
  url: capabilities/simcloud-co-za-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simcloud-co-za/agentic-access/simcloud-co-za-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simcloud-co-za-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/simcloud-co-za/rules/simcloud-co-za-rules.yml
  title: ''
  type: Spectral
  url: rules/simcloud-co-za-rules.yml
- group: design
  href: https://artifacts.apis.io/simcloud-co-za/json-ld/simcloud-co-za-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simcloud-co-za-context.jsonld
- group: design
  href: https://artifacts.apis.io/simcloud-co-za/vocabulary/simcloud-co-za-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simcloud-co-za-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simcloud-co-za/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simcloud-co-za/data-model/simcloud-co-za-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simcloud-co-za-data-model.yml
- group: auth
  href: https://artifacts.apis.io/simcloud-co-za/authentication/simcloud-co-za-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simcloud-co-za-authentication.yml
- group: design
  href: https://artifacts.apis.io/simcloud-co-za/errors/simcloud-co-za-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simcloud-co-za-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simcloud-co-za/conformance/simcloud-co-za-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simcloud-co-za-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simcloud-co-za/llms/simcloud-co-za-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simcloud-co-za-llms.txt
- group: agent
  href: https://artifacts.apis.io/simcloud-co-za/well-known/simcloud-co-za-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simcloud-co-za-well-known.yml
- group: other
  href: https://artifacts.apis.io/simcloud-co-za/hosts/simcloud-co-za-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simcloud-co-za-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://simcloud.co.za/register.php
- group: start
  title: ''
  type: GettingStarted
  url: https://simcloud.co.za/mcp-reporting.php
- group: auth
  href: https://artifacts.apis.io/simcloud-co-za/security/simcloud-co-za-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simcloud-co-za-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simcloud.co.za/
- group: docs
  title: ''
  type: Documentation
  url: https://simcloud.co.za/api/index.html
- group: commercial
  title: ''
  type: Pricing
  url: https://simcloud.co.za/public_data_bundles.php
- group: company
  title: ''
  type: Blog
  url: https://simcloud.co.za/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simcloud.co.za/legal.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simcloud.co.za/chatgpt-reporting-privacy.php
created: '2026-11-24'
description: SIMcloud provides a bulk airtime, bulk data and SIM card recharge platform for South African businesses. It enables companies to manage fleets, track spend, and integrate recharge APIs, offering a comprehensive solution for bulk telecommunications services across South Africa.
image: https://simcloud.co.za/img/bulk-airtime-prepaid-recharge-portal.png
json_schemas:
- name: ElectricityAccepted
  property_count: 16
  slug: simcloud-co-za-electricity-accepted
- name: RechargeQueued
  property_count: 10
  slug: simcloud-co-za-recharge-queued
- name: RechargeStatus
  property_count: 14
  slug: simcloud-co-za-recharge-status
- name: TransactionHistory
  property_count: 6
  slug: simcloud-co-za-transaction-history
- name: VasQueued
  property_count: 14
  slug: simcloud-co-za-vas-queued
- name: VasStatus
  property_count: 20
  slug: simcloud-co-za-vas-status
jsonld:
- class_count: 32
  name: Simcloud Co Za Context
  property_count: 79
  slug: simcloud-co-za-context
layout: provider
modified: '2026-11-24'
name: SIMcloud
nav: Providers
network: true
overview: 'SIMcloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Airtime API, Balance API, Data API, and 6 more. Tagged areas include Telecommunications, South Africa, Bulk Recharge, and Payments.


  The SIMcloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SIMcloud''s developer surface includes authentication, signup flow, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: SIMcloud API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: simcloud-co-za-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.49
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SIMcloud Authentication
  slug: simcloud-co-za-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SIMcloud Domain Security
  slug: simcloud-co-za-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: simcloud-co-za-airtime-order
  slug: simcloud-co-za-airtime-order
  url: https://artifacts.apis.io/simcloud-co-za/skills/simcloud-co-za-airtime-order.md
- name: simcloud-co-za-data-order
  slug: simcloud-co-za-data-order
  url: https://artifacts.apis.io/simcloud-co-za/skills/simcloud-co-za-data-order.md
- name: simcloud-co-za-order-vas
  slug: simcloud-co-za-order-vas
  url: https://artifacts.apis.io/simcloud-co-za/skills/simcloud-co-za-order-vas.md
- name: simcloud-co-za-sms-send-and-status
  slug: simcloud-co-za-sms-send-and-status
  url: https://artifacts.apis.io/simcloud-co-za/skills/simcloud-co-za-sms-send-and-status.md
slug: simcloud-co-za
tags:
- Telecommunications
- South Africa
- Bulk Recharge
- Payments
website: https://simcloud.co.za/
---
