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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Sortance Agentic Access
  operation_count: 33
  slug: sortance-agentic-access
  summary_line: 33 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.sortance.com
  baseurl_source: declared
  description: Key identity and usage.
  name: Sortance Account API
  slug: sortance-account-api
- baseURL: https://api.sortance.com
  baseurl_source: declared
  description: Your account's own single-address blocklist and allowlist.
  name: Sortance Address rules API
  slug: sortance-address-rules-api
- baseURL: https://api.sortance.com
  baseurl_source: declared
  description: Verify a CSV list.
  name: Sortance Bulk API
  slug: sortance-bulk-api
- baseURL: https://api.sortance.com
  baseurl_source: declared
  description: Your account's own domain blocklist and allowlist.
  name: Sortance Domain rules API
  slug: sortance-domain-rules-api
- baseURL: https://api.sortance.com
  baseurl_source: declared
  description: Outcomes and traces.
  name: Sortance Feedback API
  slug: sortance-feedback-api
- baseURL: https://api.sortance.com
  baseurl_source: declared
  description: The Health API from Sortance — 1 operation(s) for health.
  name: Sortance Health API
  slug: sortance-health-api
- baseURL: https://api.sortance.com
  baseurl_source: declared
  description: Decide with your policy; enrichment where configured.
  name: Sortance Identity router API
  slug: sortance-identity-router-api
- baseURL: https://api.sortance.com
  baseurl_source: declared
  description: Verify, check and screen single addresses.
  name: Sortance Verification API
  slug: sortance-verification-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/sortance/agentic-access/sortance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sortance-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sortance/rate-limits/sortance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sortance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sortance/plans/sortance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sortance-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sortance/rules/sortance-rules.yml
  title: ''
  type: Spectral
  url: rules/sortance-rules.yml
- group: design
  href: https://artifacts.apis.io/sortance/json-ld/sortance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sortance-context.jsonld
- group: design
  href: https://artifacts.apis.io/sortance/vocabulary/sortance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sortance-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sortance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sortance/data-model/sortance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sortance-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sortance/security/sortance-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sortance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sortance/authentication/sortance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sortance-authentication.yml
- group: design
  href: https://artifacts.apis.io/sortance/errors/sortance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sortance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sortance/conformance/sortance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sortance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sortance/llms/sortance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sortance-llms.txt
- group: auth
  href: https://artifacts.apis.io/sortance/well-known/sortance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sortance-security.txt
- group: agent
  href: https://artifacts.apis.io/sortance/well-known/sortance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sortance-well-known.yml
- group: other
  href: https://artifacts.apis.io/sortance/hosts/sortance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sortance-hosts.yml
- group: other
  href: https://artifacts.apis.io/sortance/vendors/sortance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sortance-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://sortance.com/trust
- group: start
  title: ''
  type: Login
  url: https://sortance.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://sortance.com/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sortance.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://sortance.com/docs/api
- group: auth
  href: https://artifacts.apis.io/sortance/security/sortance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sortance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sortance/security/sortance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sortance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sortance.com
- group: docs
  title: ''
  type: Documentation
  url: https://sortance.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sortance.com/pricing
created: '2026-11-25'
description: Sortance provides an email verification and identity routing API that aggregates checks from multiple providers, caches results, and returns a single decision with detailed receipts and calibrated bounce probabilities. It offers pricing per thousand protected sends, webhook outcome integration, and a rule‑based policy engine for custom routing. The service does not run its own SMTP probes or store enrichment data, instead buying checks from upstream providers and exposing them via a unified API.
image: https://sortance.com/opengraph-image?83ff5e1bf2cf3e90
json_schemas:
- name: CheckResponse
  property_count: 14
  slug: sortance-check-response
- name: DecideRequest
  property_count: 2
  slug: sortance-decide-request
- name: DecideResponse
  property_count: 16
  slug: sortance-decide-response
- name: ScreenResponse
  property_count: 6
  slug: sortance-screen-response
- name: VerifyRequest
  property_count: 2
  slug: sortance-verify-request
- name: VerifyResponse
  property_count: 29
  slug: sortance-verify-response
jsonld:
- class_count: 16
  name: Sortance Context
  property_count: 82
  slug: sortance-context
layout: provider
modified: '2026-11-25'
name: Sortance
nav: Providers
network: true
overview: 'Sortance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Address rules API, Bulk API, and 5 more. Tagged areas include Email Verification, Routing, Data Enrichment, and Software-as-a-Service.


  The Sortance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sortance''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, and 22 more developer resources.'
plans:
- name: Sortance Plans Pricing
  plan_count: 9
  slug: sortance-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Sortance Rate Limits
  slug: sortance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Sortance API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 10
  slug: sortance-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.6
  coverage:
    artifact_dirs: 23
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sortance Authentication
  slug: sortance-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sortance Domain Security
  slug: sortance-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Sortance Vulnerability Disclosure
  slug: sortance-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: sortance-manage-domain-blocklist
  slug: sortance-manage-domain-blocklist
  url: https://artifacts.apis.io/sortance/skills/sortance-manage-domain-blocklist.md
- name: sortance-report-outcome
  slug: sortance-report-outcome
  url: https://artifacts.apis.io/sortance/skills/sortance-report-outcome.md
slug: sortance
tags:
- Email Verification
- Routing
- Data Enrichment
- Software-as-a-Service
website: https://sortance.com
---
