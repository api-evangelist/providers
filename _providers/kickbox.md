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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kickbox Agentic Access
  operation_count: 6
  slug: kickbox-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 2
apis:
- description: REST API for verifying the deliverability of email addresses in real time. Returns a result (deliverable, undeliverable, risky, unknown), a reason code, plus flags for role addresses, disposable domai
  name: Kickbox Email Verification API
  slug: verification-api
- baseURL: https://api.kickbox.com/v2
  baseurl_source: declared
  description: Account balance and metadata.
  name: Kickbox Account API
  phrasing_intents:
  - id: getBalance
    intent: Check my email verification balance
    question: How many email verifications do I have left on my account?
  phrasing_ops: 1
  slug: kickbox-account-api
- baseURL: https://api.kickbox.com/v2
  baseurl_source: declared
  description: Bulk CSV email verification.
  name: Kickbox Batch API
  phrasing_intents:
  - id: verifyBatch
    intent: Start a batch email verification job
    question: How do I verify a large list of email addresses for deliverability?
  - id: getBatchResults
    intent: Get the results of a batch verification job
    question: Did my batch email verification job finish?
  phrasing_ops: 2
  slug: kickbox-batch-api
- baseURL: https://api.kickbox.com
  baseurl_source: contract
  description: Free disposable-domain lookup (no auth).
  name: Kickbox Open API
  phrasing_intents:
  - id: isDisposable
    intent: Check if an email's domain is disposable
    question: Is the domain of this email address disposable?
  phrasing_ops: 1
  slug: kickbox-open-api
- baseURL: https://api.kickbox.com/v2
  baseurl_source: declared
  description: Real-time email verification.
  name: Kickbox Verification API
  phrasing_intents:
  - id: verifyEmail
    intent: Verify an email address for deliverability
    question: Is a given email address deliverable?
  phrasing_ops: 1
  slug: kickbox-verification-api
- baseURL: https://api.kickbox.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Disposable API from Kickbox — 1 operation(s) for disposable.
  name: Kickbox Disposable API
  phrasing_intents:
  - id: disposable-email-check
    intent: Check if an email is from a disposable domain
    question: Is this email address hosted by a known disposable email provider?
  phrasing_ops: 1
  slug: kickbox-disposable-api
artifact_total: 24
asyncapis:
- description: ''
  name: Kickbox Batch Webhooks
  slug: kickbox-batch-webhooks
collections:
- collection_type: open
  name: Kickbox Email Verification Account API
  slug: open-kickbox-account-api
- collection_type: open
  name: Kickbox Email Verification Account Batch API
  slug: open-kickbox-batch-api
- collection_type: open
  name: Kickbox Email Verification Account Open API
  slug: open-kickbox-open-api
- collection_type: open
  name: Kickbox Email Account Verification API
  slug: open-kickbox-verification-api
- collection_type: open
  name: Kickbox Email Verification API
  slug: open-kickbox
common:
- group: other
  href: https://artifacts.apis.io/kickbox/capabilities/kickbox-capability-edges.yml
  title: Kickbox Business Capability Map
  type: CapabilityMap
  url: capabilities/kickbox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kickbox/agentic-access/kickbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kickbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kickbox/security/kickbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kickbox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kickbox/authentication/kickbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kickbox-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kickbox
- group: company
  title: ''
  type: Website
  url: https://kickbox.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kickbox.com
- group: commercial
  title: ''
  type: Pricing
  url: https://kickbox.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.kickbox.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kickboxio
- group: operate
  title: ''
  type: Support
  url: https://articles.kickbox.com/en/collections/1840339-kickbox-help-articles
- group: operate
  title: ''
  type: HelpCenter
  url: https://articles.kickbox.com/en/collections/1840339-kickbox-help-articles
- group: operate
  title: ''
  type: Contact
  url: https://kickbox.com/contact/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.kickbox.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/kickbox/llms/kickbox-llms.txt
  title: llms.txt (harvested verbatim from docs.kickbox.com)
  type: LLMsTxt
  url: llms/kickbox-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.kickbox.com
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.kickbox.com/rss/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kickbox.com/kickbox-for-developers/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kickbox.com/docs/single-verification-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kickbox.com/docs/using-the-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.kickbox.com/docs/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.kickbox.com/docs/privacy-policy
- group: build
  href: https://artifacts.apis.io/kickbox/packages/kickbox-packages.yml
  title: ''
  type: Packages
  url: packages/kickbox-packages.yml
- group: build
  href: https://artifacts.apis.io/kickbox/packages/kickbox-packages.yml
  title: Official Kickbox client libraries (Node.js, PHP, Python, Ruby)
  type: SDKs
  url: packages/kickbox-packages.yml
- group: agent
  href: https://artifacts.apis.io/kickbox/mcp/kickbox-mcp.yml
  title: Kickbox documentation MCP server (auth-gated)
  type: MCPServer
  url: mcp/kickbox-mcp.yml
- group: build
  href: https://artifacts.apis.io/kickbox/mcp/kickbox-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kickbox-tool-crosswalk.yml
- group: start
  href: https://artifacts.apis.io/kickbox/sandbox/kickbox-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kickbox-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kickbox/conventions/kickbox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kickbox-conventions.yml
- group: design
  href: https://artifacts.apis.io/kickbox/errors/kickbox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kickbox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kickbox/lifecycle/kickbox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kickbox-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kickbox.com/
- group: design
  href: https://artifacts.apis.io/kickbox/data-model/kickbox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kickbox-data-model.yml
- group: design
  href: https://artifacts.apis.io/kickbox/conformance/kickbox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kickbox-conformance.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kickbox.com/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.kickbox.com/docs/security-and-compliance
- group: design
  href: https://artifacts.apis.io/kickbox/asyncapi/kickbox-batch-webhooks.yml
  title: Batch verification completion callback
  type: Webhooks
  url: asyncapi/kickbox-batch-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kickbox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/kickbox/plans/kickbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kickbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kickbox/rate-limits/kickbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kickbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kickbox/terms/kickbox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kickbox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kickbox/privacy/kickbox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kickbox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kickbox/compliance/kickbox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kickbox-compliance.yml
- group: other
  href: https://artifacts.apis.io/kickbox/eligibility/kickbox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kickbox-eligibility.yml
created: '2026-05-11'
description: Kickbox is an email verification and list cleaning service that helps senders improve deliverability by detecting invalid, disposable, role-based, and risky email addresses before they enter mailing lists. The platform offers real-time single verification, bulk batch verification, and a deliverability monitoring suite. Kickbox provides a simple HTTPS REST API authenticated by API key returning structured verification results with reason codes.
finops:
- has_sources: true
  method: derived
  name: Kickbox Finops
  primary_unit: 500 verifications
  service_category: ''
  slug: kickbox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kickbox.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.kickbox.com over HTTP.
  name: Kickbox documentation MCP server (auth-gated)
  slug: kickbox-docs
modified: '2026-08-13'
name: Kickbox
nav: Providers
network: true
overview: 'Kickbox publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Batch API, Open API, and 3 more. Tagged areas include Email Verification, Deliverability, Data Quality, and Email.


  The Kickbox catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kickbox''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, API reference, and 36 more developer resources.'
plans:
- name: Kickbox Plans Pricing
  plan_count: 14
  slug: kickbox-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Kickbox Rate Limits
  slug: kickbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Kickbox API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 9
    warn: 1
  slug: kickbox-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.81
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 76.2
    discoverability: 66.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kickbox/kickbox-2026-06-20T184032.png
security:
- kind: authentication
  name: Kickbox Authentication
  slug: kickbox-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Kickbox Domain Security
  slug: kickbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kickbox Trust Center
  slug: kickbox-trust-center
  summary_line: SOC 2, GDPR, CCPA
skill_count: 3
skills:
- name: Screen a signup form with Kickbox
  slug: kickbox-screen-signup-form
  url: https://artifacts.apis.io/kickbox/skills/kickbox-screen-signup-form.md
- name: Verify an email list with the Kickbox batch API
  slug: kickbox-verify-list-in-batch
  url: https://artifacts.apis.io/kickbox/skills/kickbox-verify-list-in-batch.md
- name: Verify a single email address with Kickbox
  slug: kickbox-verify-single-address
  url: https://artifacts.apis.io/kickbox/skills/kickbox-verify-single-address.md
slug: kickbox
tags:
- Email Verification
- Deliverability
- Data Quality
- Email
website: https://kickbox.com
---
