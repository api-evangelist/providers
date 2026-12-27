---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CheckThatPhone Agentic Access
  operation_count: 2
  slug: checkthatphone-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.checkthatphone.com/v2
  baseurl_source: declared
  description: 'Version 2 of the CheckThatPhone API: live carrier-dip phone lookups for US and Canada numbers with optional compliance checks, plus free number info parsing.'
  name: CheckThatPhone API
  slug: checkthatphone-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/checkthatphone-com/agentic-access/checkthatphone-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkthatphone-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/checkthatphone-com/rate-limits/checkthatphone-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkthatphone-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkthatphone-com/plans/checkthatphone-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkthatphone-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/checkthatphone-com/rules/checkthatphone-com-rules.yml
  title: ''
  type: Spectral
  url: rules/checkthatphone-com-rules.yml
- group: design
  href: https://artifacts.apis.io/checkthatphone-com/json-ld/checkthatphone-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkthatphone-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/checkthatphone-com/vocabulary/checkthatphone-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/checkthatphone-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/checkthatphone-com/data-model/checkthatphone-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkthatphone-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/checkthatphone-com/conventions/checkthatphone-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkthatphone-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/checkthatphone-com/sandbox/checkthatphone-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/checkthatphone-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/checkthatphone-com/errors/checkthatphone-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkthatphone-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/checkthatphone-com/conformance/checkthatphone-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkthatphone-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/checkthatphone-com/llms/checkthatphone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkthatphone-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/checkthatphone-com/well-known/checkthatphone-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkthatphone-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/checkthatphone-com/hosts/checkthatphone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkthatphone-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/checkthatphone-com/vendors/checkthatphone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/checkthatphone-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/checkthatphone-com/packages/checkthatphone-com-packages.yml
  title: ''
  type: SDKs
  url: packages/checkthatphone-com-packages.yml
- group: build
  href: https://artifacts.apis.io/checkthatphone-com/packages/checkthatphone-com-packages.yml
  title: ''
  type: Packages
  url: packages/checkthatphone-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/checkthatphone-com/authentication/checkthatphone-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkthatphone-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/checkthatphone-com/security/checkthatphone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkthatphone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://checkthatphone.com
- group: docs
  title: ''
  type: Documentation
  url: https://checkthatphone.com/docs
- group: company
  title: ''
  type: Blog
  url: https://checkthatphone.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://checkthatphone.com/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CheckThatPhone
- group: start
  title: ''
  type: Login
  url: https://checkthatphone.com/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://checkthatphone.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkthatphone.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkthatphone.com/terms
- group: agent
  title: ''
  type: LLMsTxt
  url: https://checkthatphone.com/llms.txt
created: '2026-12-16'
description: CheckThatPhone is a real-time phone number validation API for US and Canadian numbers. One lookup returns the current carrier and line type from a live carrier dip, porting and recent deactivation status, SMS capability, original carrier and issuing location, with optional TCPA litigator, text-enabled landline, state do-not-call and complainer checks. A free number-info endpoint parses numbers without a carrier lookup. Official Node.js and Python clients.
image: https://checkthatphone.com/favicon.ico
json_schemas:
- name: LookupRequest
  property_count: 3
  slug: checkthatphone-com-lookup-request
- name: Lookup
  property_count: 7
  slug: checkthatphone-com-lookup
- name: NumberInfo
  property_count: 4
  slug: checkthatphone-com-number-info
jsonld:
- class_count: 4
  name: Checkthatphone Com Context
  property_count: 17
  slug: checkthatphone-com-context
layout: provider
modified: '2026-12-16'
name: CheckThatPhone
nav: Providers
network: true
overview: 'CheckThatPhone publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Phone Validation, Carrier Lookup, Line Type, Telecommunications, and TCPA Compliance.


  The CheckThatPhone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CheckThatPhone''s developer surface includes sandbox, authentication, documentation, engineering blog, getting-started guide, pricing, and 23 more developer resources.'
plans:
- name: CheckThatPhone Plans Pricing
  plan_count: 5
  slug: checkthatphone-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: CheckThatPhone Rate Limits
  slug: checkthatphone-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: CheckThatPhone API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: checkthatphone-com-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 20.4
      score: 18.7
      weight: 0.15
    base: 56.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.97
  coverage:
    artifact_dirs: 23
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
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
  name: CheckThatPhone Authentication
  slug: checkthatphone-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CheckThatPhone Domain Security
  slug: checkthatphone-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: checkthatphone-com
tags:
- Phone Validation
- Carrier Lookup
- Line Type
- Telecommunications
- TCPA Compliance
- Do Not Call
website: https://checkthatphone.com
---
