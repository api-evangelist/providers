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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Bulk SMS Direct Agentic Access
  operation_count: 4
  slug: bulksmsdirect-co-za-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 2
apis:
- baseURL: https://rest.mymobileapi.com
  baseurl_source: declared
  description: The Authentication API from Bulk SMS Direct, for authentication.
  name: Bulk SMS Direct Authentication API
  slug: bulksmsdirect-co-za-authentication-api
- baseURL: https://rest.mymobileapi.com
  baseurl_source: declared
  description: The Balance API from Bulk SMS Direct, for balance.
  name: Bulk SMS Direct Balance API
  slug: bulksmsdirect-co-za-balance-api
- baseURL: https://rest.mymobileapi.com
  baseurl_source: declared
  description: The BulkMessages API from Bulk SMS Direct, for bulkmessages.
  name: Bulk SMS Direct Bulk Messages API
  slug: bulksmsdirect-co-za-bulkmessages-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/bulksmsdirect-co-za/agentic-access/bulksmsdirect-co-za-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bulksmsdirect-co-za-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bulksmsdirect-co-za/rate-limits/bulksmsdirect-co-za-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bulksmsdirect-co-za-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bulksmsdirect-co-za/plans/bulksmsdirect-co-za-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bulksmsdirect-co-za-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bulksmsdirect-co-za/rules/bulksmsdirect-co-za-rules.yml
  title: ''
  type: Spectral
  url: rules/bulksmsdirect-co-za-rules.yml
- group: design
  href: https://artifacts.apis.io/bulksmsdirect-co-za/json-ld/bulksmsdirect-co-za-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bulksmsdirect-co-za-context.jsonld
- group: design
  href: https://artifacts.apis.io/bulksmsdirect-co-za/vocabulary/bulksmsdirect-co-za-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bulksmsdirect-co-za-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bulksmsdirect-co-za/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bulksmsdirect-co-za/data-model/bulksmsdirect-co-za-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bulksmsdirect-co-za-data-model.yml
- group: design
  href: https://artifacts.apis.io/bulksmsdirect-co-za/conventions/bulksmsdirect-co-za-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bulksmsdirect-co-za-conventions.yml
- group: start
  href: https://artifacts.apis.io/bulksmsdirect-co-za/sandbox/bulksmsdirect-co-za-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bulksmsdirect-co-za-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/bulksmsdirect-co-za/authentication/bulksmsdirect-co-za-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bulksmsdirect-co-za-authentication.yml
- group: design
  href: https://artifacts.apis.io/bulksmsdirect-co-za/lifecycle/bulksmsdirect-co-za-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bulksmsdirect-co-za-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bulksmsdirect-co-za/errors/bulksmsdirect-co-za-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bulksmsdirect-co-za-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bulksmsdirect-co-za/conformance/bulksmsdirect-co-za-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bulksmsdirect-co-za-conformance.yml
- group: other
  href: https://artifacts.apis.io/bulksmsdirect-co-za/overlays/bulksmsdirect-co-za-sms-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bulksmsdirect-co-za-sms-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bulksmsdirect-co-za/hosts/bulksmsdirect-co-za-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bulksmsdirect-co-za-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bulksmsdirect-co-za/security/bulksmsdirect-co-za-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bulksmsdirect-co-za-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bulksmsdirect.co.za/
- group: docs
  title: ''
  type: Documentation
  url: https://bulksmsdirect.co.za/sms-api/
- group: docs
  title: ''
  type: Documentation
  url: https://bulksmsdirect.co.za/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://bulksmsdirect.co.za/bulk-sms-prices/
- group: start
  title: ''
  type: SignUp
  url: https://bulksmsdirect.co.za/register/
- group: start
  title: ''
  type: Login
  url: https://portal.bulksmsdirect.co.za/app/
- group: operate
  title: ''
  type: Support
  url: https://bulksmsdirect.co.za/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bulksmsdirect.co.za/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bulksmsdirect.co.za/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://bulksmsdirect.co.za/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bulksmsdirect.co.za/privacy-policy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://bulksmsdirect.co.za/privacy-policy/
created: '2026-12-24'
description: Bulk SMS Direct (Pty) Ltd is a Pretoria-based South African company selling prepaid bulk SMS that reaches Vodacom, MTN, Cell C and Telkom, for schools, churches, medical practices and small businesses. Customers send from a web portal or through a REST/JSON SMS API (Basic auth with a Client ID and API Secret, or a 24-hour token) with webhook delivery reports, a testMode flag for checking requests without sending, and the same prepaid credits as the portal.
image: https://bulksmsdirect.co.za/og-image.png
json_schemas:
- name: BalanceResponse
  property_count: 3
  slug: bulksmsdirect-co-za-balance-response
- name: Response
  property_count: 3
  slug: bulksmsdirect-co-za-response
- name: SendRequest
  property_count: 2
  slug: bulksmsdirect-co-za-send-request
- name: TokenDto
  property_count: 3
  slug: bulksmsdirect-co-za-token-dto
jsonld:
- class_count: 12
  name: Bulksmsdirect Co Za Context
  property_count: 47
  slug: bulksmsdirect-co-za-context
layout: provider
modified: '2026-12-24'
name: Bulk SMS Direct
nav: Providers
network: true
overview: 'Bulk SMS Direct publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Balance API, and Bulk Messages API. Tagged areas include Company, SMS, Messaging, Bulk SMS, and South Africa.


  The Bulk SMS Direct catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bulk SMS Direct''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: Bulk SMS Direct Plans Pricing
  plan_count: 5
  slug: bulksmsdirect-co-za-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Bulk SMS Direct Rate Limits
  slug: bulksmsdirect-co-za-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Bulk SMS Direct API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: bulksmsdirect-co-za-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 20.4
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 41.3
    discoverability: 66.1
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bulk SMS Direct Authentication
  slug: bulksmsdirect-co-za-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bulk SMS Direct Domain Security
  slug: bulksmsdirect-co-za-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: bulksmsdirect-co-za-send-sms
  slug: bulksmsdirect-co-za-send-sms
  url: https://artifacts.apis.io/bulksmsdirect-co-za/skills/bulksmsdirect-co-za-send-sms.md
slug: bulksmsdirect-co-za
tags:
- Company
- SMS
- Messaging
- Bulk SMS
- South Africa
- OTP
- Notification
- Telecommunications
website: https://bulksmsdirect.co.za/
---
