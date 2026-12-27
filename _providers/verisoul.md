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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Verisoul Agentic Access
  operation_count: 22
  slug: verisoul-agentic-access
  summary_line: 22 operations · 14 acting
api_count: 8
apis:
- baseURL: https://api.prod.verisoul.ai
  baseurl_source: declared
  description: The Account API from Verisoul — 3 operation(s) for account.
  name: Verisoul Account API
  phrasing_intents:
  - id: getAccountByAccountId
    intent: Get an account by ID
    question: How do I look up a single account by its ID?
  - id: putAccountByAccountId
    intent: Update an account's details
    question: How do I change the email or phone on an account?
  - id: deleteAccountByAccountId
    intent: Delete an account
    question: How do I permanently delete an account?
  - id: getAccountByAccountIdSessions
    intent: List an account's sessions
    question: Which sessions have been recorded for this account?
  - id: getAccountByAccountIdAccountsLinked
    intent: List accounts linked to an account
    question: Which other accounts are linked to this one?
  phrasing_ops: 5
  slug: verisoul-account-api
- baseURL: https://api.prod.verisoul.ai
  baseurl_source: declared
  description: The Email API from Verisoul — 1 operation(s) for email.
  name: Verisoul Email API
  phrasing_intents:
  - id: postEmail
    intent: Submit a batch of emails for analysis
    question: How do I check a batch of email addresses for deliverability and identity risk?
  phrasing_ops: 1
  slug: verisoul-email-api
- baseURL: https://api.prod.verisoul.ai
  baseurl_source: declared
  description: The Enrollment API from Verisoul — 1 operation(s) for enrollment.
  name: Verisoul Enrollment API
  phrasing_intents:
  - id: enrollFaceMatch
    intent: Enroll an account in Face Match
    question: How do I enroll a user account in Face Match?
  phrasing_ops: 1
  slug: verisoul-enrollment-api
- baseURL: https://api.prod.verisoul.ai
  baseurl_source: declared
  description: The List API from Verisoul — 3 operation(s) for list.
  name: Verisoul List API
  phrasing_intents:
  - id: getList
    intent: List all verification lists
    question: Which lists of accounts are available to me?
  - id: getListByListName
    intent: Get the accounts in a list
    question: What accounts are in a particular list?
  - id: postListByListName
    intent: Create a verification list
    question: How do I create a new list to group accounts?
  - id: deleteListByListName
    intent: Delete a verification list
    question: Can I delete a list I no longer need?
  - id: postListByListNameAccountByAccountId
    intent: Add an account to a list
    question: How do I add an account to a list?
  - id: deleteListByListNameAccountByAccountId
    intent: Remove an account from a list
    question: How do I take an account off a list?
  phrasing_ops: 6
  slug: verisoul-list-api
- baseURL: https://api.prod.verisoul.ai
  baseurl_source: declared
  description: The Phone API from Verisoul — 1 operation(s) for phone.
  name: Verisoul Phone API
  phrasing_intents:
  - id: postPhone
    intent: Verify a phone number and carrier
    question: Can I check which carrier a phone number belongs to?
  phrasing_ops: 1
  slug: verisoul-phone-api
- baseURL: https://api.prod.verisoul.ai
  baseurl_source: declared
  description: The Public API from Verisoul — 1 operation(s) for public.
  name: Verisoul Public API
  phrasing_intents:
  - id: redirectToFaceMatch
    intent: Redirect to the Face Match verification
    question: How do I send a user to the Face Match liveness check?
  phrasing_ops: 1
  slug: verisoul-public-api
- baseURL: https://api.prod.verisoul.ai
  baseurl_source: declared
  description: The Session API from Verisoul — 4 operation(s) for session.
  name: Verisoul Session API
  phrasing_intents:
  - id: createFaceMatchSession
    intent: Start a Face Match session
    question: How do I begin a Face Match verification session?
  - id: getSessionBySessionId
    intent: Get a Face Match session
    question: What are the details of a Face Match session?
  - id: postSessionAuthenticate
    intent: Authenticate a Face Match session
    question: How do I authenticate a Face Match session with an account?
  - id: postSessionUnauthenticated
    intent: Evaluate a Face Match session without authentication
    question: Can I evaluate a Face Match session without logging in?
  phrasing_ops: 4
  slug: verisoul-session-api
- baseURL: https://api.prod.verisoul.ai
  baseurl_source: declared
  description: The Verification API from Verisoul — 3 operation(s) for verification.
  name: Verisoul Verification API
  phrasing_intents:
  - id: verifyIdentityFaceMatch
    intent: Match a live face to an enrolled face
    question: How do I confirm a live selfie matches the face enrolled for an account?
  - id: verifyFace
    intent: Score a completed face match session
    question: What risk signals and decision does a completed face match session return?
  - id: verifyID
    intent: Verify an identity document
    question: How do I validate an identity document submitted in a face match session?
  phrasing_ops: 3
  slug: verisoul-verification-api
artifact_total: 28
asyncapis:
- description: Asynchronous results for the Verisoul Email Intelligence API are delivered to your configured endpoint as signed webhooks. When an email submitted via POST /email (or the batch endpoint) finishes anal
  name: Verisoul Email Intelligence Webhooks
  slug: verisoul-email-asyncapi
collections:
- collection_type: open
  name: Verisoul Account API
  slug: open-verisoul-account-api
- collection_type: open
  name: Verisoul Account Email API
  slug: open-verisoul-email-api
- collection_type: open
  name: Verisoul Account Enrollment API
  slug: open-verisoul-enrollment-api
- collection_type: open
  name: Verisoul Account List API
  slug: open-verisoul-list-api
- collection_type: open
  name: Verisoul Account Phone API
  slug: open-verisoul-phone-api
- collection_type: open
  name: Verisoul Account Public API
  slug: open-verisoul-public-api
- collection_type: open
  name: Verisoul Account Session API
  slug: open-verisoul-session-api
- collection_type: open
  name: Verisoul Account Verification API
  slug: open-verisoul-verification-api
common:
- group: other
  href: https://artifacts.apis.io/verisoul/capabilities/verisoul-capability-edges.yml
  title: Verisoul Business Capability Map
  type: CapabilityMap
  url: capabilities/verisoul-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/verisoul/overlays/verisoul-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/verisoul-account-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/verisoul/security/verisoul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verisoul-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verisoul.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.verisoul.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verisoul.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.verisoul.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verisoul.ai/integration/overview
- group: operate
  title: ''
  type: Support
  url: mailto:support@verisoul.ai
- group: company
  title: ''
  type: Blog
  url: https://www.verisoul.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verisoul
- group: commercial
  title: ''
  type: Pricing
  url: https://www.verisoul.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.verisoul.ai
- group: start
  title: ''
  type: Login
  url: https://dashboard.verisoul.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.verisoul.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.verisoul.ai/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.verisoul.ai/
- group: auth
  href: https://artifacts.apis.io/verisoul/authentication/verisoul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verisoul-authentication.yml
- group: design
  href: https://artifacts.apis.io/verisoul/conventions/verisoul-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verisoul-conventions.yml
- group: design
  href: https://artifacts.apis.io/verisoul/errors/verisoul-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verisoul-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/verisoul/rate-limits/verisoul-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verisoul-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/verisoul/lifecycle/verisoul-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/verisoul-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/verisoul/sandbox/verisoul-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/verisoul-sandbox.yml
- group: design
  href: https://artifacts.apis.io/verisoul/conformance/verisoul-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verisoul-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.verisoul.ai/
- group: auth
  href: https://artifacts.apis.io/verisoul/security/verisoul-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/verisoul-trust-center.yml
- group: design
  href: https://artifacts.apis.io/verisoul/data-model/verisoul-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verisoul-data-model.yml
- group: design
  href: https://artifacts.apis.io/verisoul/components/verisoul-components.yml
  title: ''
  type: Components
  url: components/verisoul-components.yml
- group: agent
  href: https://artifacts.apis.io/verisoul/mcp/verisoul-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/verisoul-mcp.yml
- group: agent
  href: https://artifacts.apis.io/verisoul/llms/verisoul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verisoul-llms.txt
- group: agent
  href: https://artifacts.apis.io/verisoul/well-known/verisoul-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verisoul-well-known.yml
- group: build
  href: https://artifacts.apis.io/verisoul/packages/verisoul-packages.yml
  title: ''
  type: Packages
  url: packages/verisoul-packages.yml
- group: build
  href: https://artifacts.apis.io/verisoul/packages/verisoul-packages.yml
  title: ''
  type: SDKs
  url: packages/verisoul-packages.yml
- group: docs
  href: https://artifacts.apis.io/verisoul/asyncapi/verisoul-email-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/verisoul-email-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/verisoul/asyncapi/verisoul-email-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/verisoul-email-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/verisoul/agentic-access/verisoul-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verisoul-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/verisoul/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/verisoul/terms/verisoul-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/verisoul-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/verisoul/privacy/verisoul-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verisoul-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/verisoul/compliance/verisoul-compliance.yml
  title: ''
  type: Attestations
  url: compliance/verisoul-compliance.yml
- group: other
  href: https://artifacts.apis.io/verisoul/eligibility/verisoul-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/verisoul-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/verisoul/ai-preferences/verisoul-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/verisoul-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/verisoul/data-license/verisoul-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/verisoul-data-license.yml
created: '2026-07-17'
description: Verisoul is a fake-account and fraud detection platform that helps businesses stop bots, fake signups, and multi-accounting. It combines device fingerprinting, network and location signals, bot detection, email intelligence (risk, deliverability, breach, and identity signals), phone validation, and account linking with an automated rules engine and ML models. Verisoul also offers hosted identity verification products — Face Match (liveness/selfie dedup) and ID Check (government-ID document verification) — and manages biometric capture, consent, and retention on the customer's behalf. It exposes a REST API (Account, Session, Lists, Phone, Email Intelligence, Face Match, ID Check) authenticated with an x-api-key header, plus web and mobile SDKs and signed webhooks. Verisoul is backed by 500 Global.
image: https://cdn.prod.website-files.com/6627605478f226ce86d5c27f/6a5790e9790a84c9ea0498ca_verisoul-logo_og-meta-preview.png
layout: provider
modified: '2026-07-21'
name: Verisoul
nav: Providers
network: true
overview: 'Verisoul publishes 8 API contracts indexed on the [APIs.io](https://apis.io/) network, including Account API, Email API, Enrollment API, and 5 more. Tagged areas include Company, Fraud Prevention, Identity Verification, Fake Account Detection, and Device Fingerprinting.


  The Verisoul catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Verisoul''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 0
  name: Verisoul Rate Limits
  slug: verisoul-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Verisoul API Rules
  rule_count: 65
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 7
  slug: verisoul-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.32
  coverage:
    artifact_dirs: 39
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 63.5
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/verisoul/verisoul-2026-08-17T082730.png
security:
- kind: authentication
  name: Verisoul Authentication
  slug: verisoul-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Verisoul Domain Security
  slug: verisoul-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Verisoul Trust Center
  slug: verisoul-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: Submit an email for intelligence and process the webhook
  slug: verisoul-email-intelligence
  url: https://artifacts.apis.io/verisoul/skills/verisoul-email-intelligence.md
- name: Run a Face Match liveness verification
  slug: verisoul-face-match
  url: https://artifacts.apis.io/verisoul/skills/verisoul-face-match.md
- name: Run an ID Check document verification
  slug: verisoul-id-check
  url: https://artifacts.apis.io/verisoul/skills/verisoul-id-check.md
- name: Manage account lists for the rules engine
  slug: verisoul-manage-lists
  url: https://artifacts.apis.io/verisoul/skills/verisoul-manage-lists.md
- name: Verify a session and get an account risk decision
  slug: verisoul-verify-session-risk
  url: https://artifacts.apis.io/verisoul/skills/verisoul-verify-session-risk.md
slug: verisoul
tags:
- Company
- Fraud Prevention
- Identity Verification
- Fake Account Detection
- Device Fingerprinting
- Email Intelligence
- Bot Detection
- KYC
- Trust and Safety
- Risk Scoring
website: https://www.verisoul.ai
---
