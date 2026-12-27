---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Business Days API (Tachles Tools) Agentic Access
  operation_count: 8
  slug: tachlestools-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.tachlestools.com
  baseurl_source: declared
  description: Your key and this API.
  name: Business Days API (Tachles Tools) Account API
  slug: tachlestools-com-account-api
- baseURL: https://api.tachlestools.com
  baseurl_source: declared
  description: Calendars and their public holidays.
  name: Business Days API (Tachles Tools) Holidays API
  slug: tachlestools-com-holidays-api
- baseURL: https://api.tachlestools.com
  baseurl_source: declared
  description: Date arithmetic with public holidays.
  name: Business Days API (Tachles Tools) Working days API
  slug: tachlestools-com-working-days-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/tachlestools-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/tachlestools-com/rate-limits/tachlestools-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tachlestools-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tachlestools-com/plans/tachlestools-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tachlestools-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tachlestools-com/conventions/tachlestools-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tachlestools-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/tachlestools-com/llms/tachlestools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tachlestools-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tachlestools-com/capabilities/tachlestools-com-capability-edges.yml
  title: Business Days API (Tachles Tools) Business Capability Map
  type: CapabilityMap
  url: capabilities/tachlestools-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tachlestools-com/agentic-access/tachlestools-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tachlestools-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tachlestools-com/rules/tachlestools-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tachlestools-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tachlestools-com/json-ld/tachlestools-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tachlestools-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tachlestools-com/vocabulary/tachlestools-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tachlestools-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tachlestools-com/data-model/tachlestools-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tachlestools-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tachlestools-com/errors/tachlestools-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tachlestools-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tachlestools-com/conformance/tachlestools-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tachlestools-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/tachlestools-com/hosts/tachlestools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tachlestools-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tachlestools-com/vendors/tachlestools-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tachlestools-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tachlestools-com/authentication/tachlestools-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tachlestools-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tachlestools-com/security/tachlestools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tachlestools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tachlestools.com/en/business-days-api/
- group: docs
  title: ''
  type: Documentation
  url: https://tachlestools.com/en/business-days-api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tachlestools.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://tachlestools.com/business-days-api/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://tachlestools.com/en/business-days-api/free/
- group: start
  title: ''
  type: SignUp
  url: https://tachlestools.com/en/business-days-api/free/
- group: operate
  title: ''
  type: Support
  url: https://tachlestools.com/en/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://tachlestools.com/en/business-days-api/buy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tachlestools.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tachlestools.com/en/privacy/
created: '2026-11-21'
description: Business Days API, offered by Tachles Tools, provides a simple RESTful service to calculate business days, network days, and public holidays across 115 calendars in 24 countries. It supports adding or subtracting business days, counting working days between dates, and listing public holidays, with clear JSON responses. The API is designed for developers integrating date calculations into applications, spreadsheets, and automation workflows. Access is public and self-serve; authentication is an API key sent in the X-Api-Key header (or the key query parameter), not a bearer token. A free plan needs no credit card and shows the key on screen; paid plans are billed yearly.
json_schemas:
- name: About
  property_count: 7
  slug: tachlestools-com-about
- name: Calendars
  property_count: 3
  slug: tachlestools-com-calendars
- name: Holidays
  property_count: 4
  slug: tachlestools-com-holidays
- name: IsWorkday
  property_count: 6
  slug: tachlestools-com-is-workday
- name: Networkdays
  property_count: 7
  slug: tachlestools-com-networkdays
- name: Usage
  property_count: 6
  slug: tachlestools-com-usage
jsonld:
- class_count: 12
  name: Tachlestools Com Context
  property_count: 38
  slug: tachlestools-com-context
layout: provider
modified: '2026-12-06'
name: Business Days API (Tachles Tools)
nav: Providers
network: true
overview: 'Business Days API (Tachles Tools) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Holidays API, and Working days API. Tagged areas include Business Days, Holiday Calendar, Developer Tools, Date Calculation, and Working Days.


  The Business Days API (Tachles Tools) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Business Days API (Tachles Tools)''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, pricing, and 20 more developer resources.'
plans:
- name: Business Days API (Tachles Tools) Plans Pricing
  plan_count: 3
  slug: tachlestools-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Business Days API (Tachles Tools) Rate Limits
  slug: tachlestools-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Business Days API (Tachles Tools) API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: tachlestools-com-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 56.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.53
  coverage:
    artifact_dirs: 25
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 59.8
    discoverability: 69.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Business Days API (Tachles Tools) Authentication
  slug: tachlestools-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Business Days API (Tachles Tools) Domain Security
  slug: tachlestools-com-domain-security
  summary_line: TLSv1.3
slug: tachlestools-com
tags:
- Business Days
- Holiday Calendar
- Developer Tools
- Date Calculation
- Working Days
website: https://tachlestools.com/en/business-days-api/
---
