---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agent_skills: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: isBusinessEmail Agentic Access
  operation_count: 6
  slug: isbusinessemail-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.isbusinessemail.com
  baseurl_source: declared
  description: The Check API from isBusinessEmail — 2 operation(s) for check.
  name: isBusinessEmail Check API
  phrasing_intents:
  - id: getV1Check
    intent: Check an email address or domain
    question: Is this email address a work email?
  - id: postV1Check
    intent: Check if an email, domain or URL is business
    question: Is the person who signed up with this address using a company mailbox or a personal one?
  - id: postV1CheckBatch
    intent: Check many email addresses or domains
    question: Can I validate a batch of email addresses at once?
  phrasing_ops: 3
  slug: isbusinessemail-check-api
- baseURL: https://api.isbusinessemail.com
  baseurl_source: declared
  description: The Feedback API from isBusinessEmail — 1 operation(s) for feedback.
  name: isBusinessEmail Feedback API
  phrasing_intents:
  - id: postV1Feedback
    intent: Report a wrong verdict on an email
    question: I got a wrong business email verdict, how do I report it?
  phrasing_ops: 1
  slug: isbusinessemail-feedback-api
- baseURL: https://api.isbusinessemail.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from isBusinessEmail — 1 operation(s) for health.
  name: isBusinessEmail Health API
  phrasing_intents:
  - id: getV1Health
    intent: Check the API health
    question: Is the isBusinessEmail API up and responding?
  phrasing_ops: 1
  slug: isbusinessemail-health-api
- baseURL: https://api.isbusinessemail.com
  baseurl_source: declared
  description: The Usage API from isBusinessEmail — 1 operation(s) for usage.
  name: isBusinessEmail Usage API
  phrasing_intents:
  - id: getV1Usage
    intent: Check my email verification quota and usage
    question: How many email verification credits have I used this month?
  phrasing_ops: 1
  slug: isbusinessemail-usage-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/isbusinessemail/agentic-access/isbusinessemail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/isbusinessemail-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/isbusinessemail/rate-limits/isbusinessemail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/isbusinessemail-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/isbusinessemail/rules/isbusinessemail-rules.yml
  title: ''
  type: Spectral
  url: rules/isbusinessemail-rules.yml
- group: design
  href: https://artifacts.apis.io/isbusinessemail/json-ld/isbusinessemail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/isbusinessemail-context.jsonld
- group: design
  href: https://artifacts.apis.io/isbusinessemail/vocabulary/isbusinessemail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/isbusinessemail-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/isbusinessemail/data-model/isbusinessemail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/isbusinessemail-data-model.yml
- group: operate
  href: https://artifacts.apis.io/isbusinessemail/lifecycle/isbusinessemail-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/isbusinessemail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/isbusinessemail/lifecycle/isbusinessemail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/isbusinessemail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/isbusinessemail/errors/isbusinessemail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/isbusinessemail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/isbusinessemail/conformance/isbusinessemail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isbusinessemail-conformance.yml
- group: agent
  href: https://artifacts.apis.io/isbusinessemail/llms/isbusinessemail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isbusinessemail-llms.txt
- group: auth
  href: https://artifacts.apis.io/isbusinessemail/well-known/isbusinessemail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/isbusinessemail-security.txt
- group: agent
  href: https://artifacts.apis.io/isbusinessemail/well-known/isbusinessemail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/isbusinessemail-well-known.yml
- group: other
  href: https://artifacts.apis.io/isbusinessemail/hosts/isbusinessemail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isbusinessemail-hosts.yml
- group: other
  href: https://artifacts.apis.io/isbusinessemail/vendors/isbusinessemail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isbusinessemail-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.isbusinessemail.com
- group: auth
  title: ''
  type: Security
  url: https://isbusinessemail.com/security
- group: start
  title: ''
  type: Login
  url: https://isbusinessemail.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://isbusinessemail.com/changelog
- group: auth
  href: https://artifacts.apis.io/isbusinessemail/authentication/isbusinessemail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/isbusinessemail-authentication.yml
- group: auth
  href: https://artifacts.apis.io/isbusinessemail/security/isbusinessemail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isbusinessemail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/isbusinessemail/security/isbusinessemail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isbusinessemail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isbusinessemail.com
- group: docs
  title: ''
  type: Documentation
  url: https://isbusinessemail.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://isbusinessemail.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://isbusinessemail.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://isbusinessemail.com/contact
- group: company
  title: ''
  type: Blog
  url: https://isbusinessemail.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://isbusinessemail.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://isbusinessemail.com/privacy
- group: commercial
  href: https://artifacts.apis.io/isbusinessemail/terms/isbusinessemail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/isbusinessemail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/isbusinessemail/privacy/isbusinessemail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/isbusinessemail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/isbusinessemail/eligibility/isbusinessemail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/isbusinessemail-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/isbusinessemail/ai-preferences/isbusinessemail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/isbusinessemail-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/isbusinessemail/data-license/isbusinessemail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/isbusinessemail-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.isbusinessemail.com/openapi.json
  - status: 401
    url: https://api.isbusinessemail.com/mcp
  - status: 200
    url: https://isbusinessemail.com
  reason: partner-login
  state: gated
created: '2026-10-05'
description: isBusinessEmail provides a free API to determine whether an email address or domain belongs to a business, detecting Google Workspace and Microsoft 365 usage. The service offers up to 100 free checks per day, stores no email data, and is EU‑hosted, making it suitable for privacy‑focused applications. Users can obtain an API key instantly without a credit card, and the platform includes tools, lists, and integrations for developers.
image: https://isbusinessemail.com/og/default.png
json_schemas:
- name: CheckResult
  property_count: 29
  slug: isbusinessemail-check-result
jsonld:
- class_count: 2
  name: Isbusinessemail Context
  property_count: 35
  slug: isbusinessemail-context
layout: provider
modified: '2026-10-05'
name: isBusinessEmail
nav: Providers
network: true
overview: 'isBusinessEmail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Check API, Feedback API, Health API, and 1 more. Tagged areas include Company, Email Verification, Business Tools, and EU-hosted.


  The isBusinessEmail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  isBusinessEmail''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 28 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 2
  name: isBusinessEmail Rate Limits
  slug: isbusinessemail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: isBusinessEmail API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 1
  slug: isbusinessemail-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.92
  coverage:
    artifact_dirs: 32
    catalog_earned: 59.2
    catalog_earned_first_party: 8.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/isbusinessemail/isbusinessemail-2026-11-03T134042.png
security:
- kind: authentication
  name: isBusinessEmail Authentication
  slug: isbusinessemail-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: isBusinessEmail Domain Security
  slug: isbusinessemail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: isBusinessEmail Vulnerability Disclosure
  slug: isbusinessemail-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: isbusinessemail
tags:
- Company
- Email Verification
- Business Tools
- EU-hosted
website: https://isbusinessemail.com
---
