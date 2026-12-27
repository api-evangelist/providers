---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dwellsy Agentic Access
  operation_count: 4
  slug: dwellsy-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: /v1/
  baseurl_source: spec
  description: The Address API from Dwellsy, for address.
  name: Dwellsy Address API
  phrasing_intents:
  - id: 66367c119d450f5cdc4a61104553a922
    intent: Find details for an address
    question: What details can I get about a property address?
  phrasing_ops: 1
  slug: dwellsy-address-api
- baseURL: /v1/
  baseurl_source: spec
  description: The History API from Dwellsy, for history.
  name: Dwellsy History API
  phrasing_intents:
  - id: 0485aaaaf51895b201f4b7fd9db076ff
    intent: Get a user's balance history
    question: How has my account balance changed over time?
  phrasing_ops: 1
  slug: dwellsy-history-api
- baseURL: /v1/
  baseurl_source: spec
  description: The Pricing API from Dwellsy, for pricing.
  name: Dwellsy Pricing API
  phrasing_intents:
  - id: 8d9c71a01ce7b267eeabf87fbea1e764
    intent: List available pricing packages
    question: What pricing packages are available?
  - id: c0ec1a6804b1ed7b676d4dcd282c7e25
    intent: Get a pricing package
    question: What does a specific pricing package include?
  phrasing_ops: 2
  slug: dwellsy-pricing-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/dwellsy/llms/dwellsy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dwellsy-llms.txt
- group: agent
  href: https://artifacts.apis.io/dwellsy/well-known/dwellsy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dwellsy-well-known.yml
- group: other
  href: https://artifacts.apis.io/dwellsy/hosts/dwellsy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dwellsy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dwellsy.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dwellsy.com/pages/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.iq.dwellsy.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dwellsy
- group: auth
  href: https://artifacts.apis.io/dwellsy/security/dwellsy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dwellsy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dwellsy.com/
- group: commercial
  href: https://artifacts.apis.io/dwellsy/terms/dwellsy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dwellsy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dwellsy/privacy/dwellsy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dwellsy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dwellsy/eligibility/dwellsy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dwellsy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dwellsy/ai-preferences/dwellsy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dwellsy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dwellsy/data-license/dwellsy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dwellsy-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Provider's main site returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 202
    url: https://dwellsy.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: 'Dwellsy is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: BalanceEntry
  property_count: 3
  slug: dwellsy-balance-entry
- name: CompsPackage
  property_count: 3
  slug: dwellsy-comps-package
jsonld:
- class_count: 3
  name: Dwellsy Context
  property_count: 7
  slug: dwellsy-context
layout: provider
modified: '2026-10-28'
name: Dwellsy
nav: Providers
network: true
overview: 'Dwellsy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Address API, History API, and Pricing API. Tagged areas include Company.


  The Dwellsy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dwellsy''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Dwellsy Plans Pricing
  plan_count: 4
  slug: dwellsy-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Dwellsy Rate Limits
  slug: dwellsy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Dwellsy API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: dwellsy-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.41
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 20.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 41.9
    developer_ergonomics: 2.3
    discoverability: 33.9
    operational_transparency: 23.8
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dwellsy Authentication
  slug: dwellsy-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Dwellsy Domain Security
  slug: dwellsy-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
skill_count: 1
skills:
- name: dwellsy-dashboard-api
  slug: dwellsy-dashboard-api
  url: https://artifacts.apis.io/dwellsy/skills/dwellsy-dashboard-api.md
slug: dwellsy
tags:
- Company
website: https://dwellsy.com/
---
