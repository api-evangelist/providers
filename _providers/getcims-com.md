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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CIMS Agentic Access
  operation_count: 7
  slug: getcims-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://data.getcims.com/functions/v1/mcp
  baseurl_source: declared
  description: The creators API from CIMS — 7 operation(s) for creators.
  name: CIMS Creators API
  slug: getcims-com-creators-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/getcims-com/agentic-access/getcims-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getcims-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getcims-com/plans/getcims-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcims-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getcims-com/rules/getcims-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getcims-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getcims-com/json-ld/getcims-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getcims-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getcims-com/vocabulary/getcims-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getcims-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getcims-com/data-model/getcims-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getcims-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getcims-com/errors/getcims-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getcims-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getcims-com/conformance/getcims-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcims-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getcims-com/llms/getcims-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcims-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getcims-com/well-known/getcims-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcims-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcims-com/hosts/getcims-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcims-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcims-com/vendors/getcims-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcims-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcims.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://getcims.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcims.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getcims.com/pricing
- group: auth
  href: https://artifacts.apis.io/getcims-com/security/getcims-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcims-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcims.com/
created: '2026-11-09'
description: CIMS (Customer Influencer Management System) helps brands discover, manage, and measure influencer campaigns. The platform offers tools for campaign planning, influencer outreach, performance analytics, and ROI measurement, enabling marketers to run smarter, data‑driven influencer strategies across multiple channels. CIMS aims to simplify influencer marketing for enterprises and agencies alike, providing a unified dashboard and robust reporting features.
image: https://framerusercontent.com/assets/Cs9w6L2tPJLrFgLbhVww4qv63M.png
jsonld:
- class_count: 1
  name: Getcims Com Context
  property_count: 4
  slug: getcims-com-context
layout: provider
modified: '2026-11-09'
name: CIMS
nav: Providers
network: true
overview: 'CIMS publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Creators API. Tagged areas include Influencer Marketing, Software-as-a-Service, Campaign Management, Analytics, and Marketing.


  The CIMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CIMS''s developer surface includes pricing and 17 more developer resources.'
plans:
- name: CIMS Plans Pricing
  plan_count: 3
  slug: getcims-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: CIMS API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: getcims-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.99
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/getcims-com/getcims-com-2026-12-08T212019.png
security:
- kind: domain-security
  name: CIMS Domain Security
  slug: getcims-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getcims-com
tags:
- Influencer Marketing
- Software-as-a-Service
- Campaign Management
- Analytics
- Marketing
website: https://getcims.com/
---
