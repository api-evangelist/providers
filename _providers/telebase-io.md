---
access_model:
  confidence: high
  label: Free sandbox, paid production
  onboarding: approval
  pricing: paid
  public: false
  source:
  - '{''url'': ''https://telebase.io/pricing'', ''status'': 200, ''note'': ''Sign up and you get sandbox access straight away (tb_test_ keys, free sandbox lookups); live access after Request production access is approved; prepaid per-lookup''}'
  trial: false
  try_now: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Telebase Agentic Access
  operation_count: 1
  slug: telebase-io-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://app.telebase.io/v1
  baseurl_source: declared
  description: Telebase provides a SIM swap detection API that returns SWAPPED, NO_SWAP, or UNKNOWN along with carrier, country, and number type information.
  name: SIM Swap API
  slug: sim-swap-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/telebase-io/capabilities/telebase-io-capability-edges.yml
  title: Telebase Business Capability Map
  type: CapabilityMap
  url: capabilities/telebase-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/telebase-io/agentic-access/telebase-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telebase-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/telebase-io/rules/telebase-io-rules.yml
  title: ''
  type: Spectral
  url: rules/telebase-io-rules.yml
- group: design
  href: https://artifacts.apis.io/telebase-io/json-ld/telebase-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/telebase-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/telebase-io/vocabulary/telebase-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/telebase-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/telebase-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/telebase-io/data-model/telebase-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telebase-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/telebase-io/conventions/telebase-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telebase-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/telebase-io/sandbox/telebase-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/telebase-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/telebase-io/errors/telebase-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telebase-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/telebase-io/well-known/telebase-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telebase-io-well-known.yml
- group: operate
  href: https://artifacts.apis.io/telebase-io/rate-limits/telebase-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telebase-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telebase-io/plans/telebase-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telebase-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/telebase-io/authentication/telebase-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telebase-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/telebase-io/conformance/telebase-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telebase-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/telebase-io/llms/telebase-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telebase-io-llms.txt
- group: other
  href: https://artifacts.apis.io/telebase-io/hosts/telebase-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telebase-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/telebase-io/vendors/telebase-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telebase-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/telebase-io/security/telebase-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telebase-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telebase.io
- group: docs
  title: ''
  type: Documentation
  url: https://telebase.io/sim-swap-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.telebase.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://telebase.io/sim-swap-api
- group: start
  title: ''
  type: GettingStarted
  url: https://telebase.io/quickstart-first-lookup
- group: commercial
  title: ''
  type: Pricing
  url: https://telebase.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.telebase.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://telebase.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://telebase.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://telebase.io/contact-us
- group: other
  title: ''
  type: APICatalog
  url: https://telebase.io/.well-known/api-catalog
created: '2026-11-26'
description: Telebase provides a SIM swap detection API that enables fraud teams, KYC platforms, neobanks, identity providers, and crypto exchanges to instantly check whether a phone number has been involved in a recent SIM swap. By calling a single endpoint, customers receive a clear answer—SWAPPED, NO_SWAP, or UNKNOWN—along with carrier, country, and number type information. The service is priced per lookup, with no subscription fees, and includes free sandbox access for every new account (tb_test_ keys) for testing, and a published OpenAPI 3.1 contract. Telebase aims to help businesses prevent account takeover attacks by surfacing SIM swap signals in real time, improving security and reducing fraud risk.
image: https://telebase.io/og-image-v3.png
json_schemas:
- name: LookupResult
  property_count: 11
  slug: telebase-io-lookup-result
jsonld:
- class_count: 2
  name: Telebase Io Context
  property_count: 17
  slug: telebase-io-context
layout: provider
modified: '2026-12-06'
name: Telebase
nav: Providers
network: true
overview: 'Telebase publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: SIM Swap API. Tagged areas include SIM Swap, Fraud Prevention, Identity Verification, KYC, and Neobanks.


  The Telebase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Telebase''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 23 more developer resources.'
plans:
- name: Telebase Plans Pricing
  plan_count: 2
  slug: telebase-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Telebase Rate Limits
  slug: telebase-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Telebase API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: telebase-io-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    base: 58.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.48
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.2
    catalog_earned_first_party: 16.0
    catalog_gap: 42.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 77.3
    developer_ergonomics: 62.2
    discoverability: 91.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Telebase Authentication
  slug: telebase-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Telebase Domain Security
  slug: telebase-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: check-sim-swap
  slug: telebase-io-check-sim-swap
  url: https://artifacts.apis.io/telebase-io/skills/telebase-io-check-sim-swap.md
slug: telebase-io
tags:
- SIM Swap
- Fraud Prevention
- Identity Verification
- KYC
- Neobanks
- Crypto Exchanges
website: https://telebase.io
---
