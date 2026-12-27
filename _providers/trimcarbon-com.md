---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: TrimCarbon Agentic Access
  operation_count: 6
  slug: trimcarbon-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://trimcarbon.com/api/v1
  baseurl_source: declared
  description: Balance and totals.
  name: TrimCarbon Account API
  slug: trimcarbon-com-account-api
- baseURL: https://trimcarbon.com/api/v1
  baseurl_source: declared
  description: Buy offsets and follow their orders.
  name: TrimCarbon Offsets API
  slug: trimcarbon-com-offsets-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/trimcarbon-com/capabilities/trimcarbon-com-capability-edges.yml
  title: TrimCarbon Business Capability Map
  type: CapabilityMap
  url: capabilities/trimcarbon-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trimcarbon-com/agentic-access/trimcarbon-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trimcarbon-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trimcarbon-com/plans/trimcarbon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trimcarbon-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trimcarbon-com/rules/trimcarbon-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trimcarbon-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trimcarbon-com/json-ld/trimcarbon-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trimcarbon-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trimcarbon-com/vocabulary/trimcarbon-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trimcarbon-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trimcarbon-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trimcarbon-com/data-model/trimcarbon-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trimcarbon-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trimcarbon-com/conventions/trimcarbon-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trimcarbon-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trimcarbon-com/conventions/trimcarbon-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trimcarbon-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trimcarbon-com/authentication/trimcarbon-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trimcarbon-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trimcarbon-com/errors/trimcarbon-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trimcarbon-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trimcarbon-com/conformance/trimcarbon-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trimcarbon-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trimcarbon-com/llms/trimcarbon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trimcarbon-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trimcarbon-com/well-known/trimcarbon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trimcarbon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trimcarbon-com/hosts/trimcarbon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trimcarbon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trimcarbon-com/vendors/trimcarbon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trimcarbon-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://trimcarbon.com/contact/support
- group: start
  title: ''
  type: Login
  url: https://trimcarbon.com/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://trimcarbon.com/docs/reference
- group: auth
  href: https://artifacts.apis.io/trimcarbon-com/security/trimcarbon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trimcarbon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trimcarbon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://trimcarbon.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trimcarbon.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://trimcarbon.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trimcarbon.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trimcarbon.com/legal/privacy-policy
created: '2026-11-26'
description: TrimCarbon provides carbon offset solutions tailored for pilots and aviation operators. By calculating emissions per flight hour, the service offers per‑kilogram pricing and lets users offset emissions through an API or web calculator. It serves individual pilots, flight schools, clubs, and businesses seeking to neutralize their carbon footprint with verified credits.
image: https://trimcarbon.com/og?title=Carbon+offsets+for+pilots%2C+per+flight+hour
json_schemas:
- name: Balance
  property_count: 5
  slug: trimcarbon-com-balance
- name: Impact
  property_count: 5
  slug: trimcarbon-com-impact
- name: OffsetList
  property_count: 3
  slug: trimcarbon-com-offset-list
- name: OffsetRequest
  property_count: 0
  slug: trimcarbon-com-offset-request
- name: Offset
  property_count: 13
  slug: trimcarbon-com-offset
- name: Quote
  property_count: 9
  slug: trimcarbon-com-quote
jsonld:
- class_count: 6
  name: Trimcarbon Com Context
  property_count: 22
  slug: trimcarbon-com-context
layout: provider
modified: '2026-11-26'
name: TrimCarbon
nav: Providers
network: true
overview: 'TrimCarbon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Offsets API. Tagged areas include Company, Aviation, Carbon Offset, and Pilot Tools.


  The TrimCarbon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TrimCarbon''s developer surface includes authentication, support, API reference, documentation, pricing, and 22 more developer resources.'
plans:
- name: TrimCarbon Plans Pricing
  plan_count: 4
  slug: trimcarbon-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: TrimCarbon API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 1
  slug: trimcarbon-com-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.5
    developer_ergonomics: 43.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TrimCarbon Authentication
  slug: trimcarbon-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TrimCarbon Domain Security
  slug: trimcarbon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: trimcarbon-com-buy-offset
  slug: trimcarbon-com-buy-offset
  url: https://artifacts.apis.io/trimcarbon-com/skills/trimcarbon-com-buy-offset.md
slug: trimcarbon-com
tags:
- Company
- Aviation
- Carbon Offset
- Pilot Tools
website: https://trimcarbon.com/
---
