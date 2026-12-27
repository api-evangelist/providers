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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Email Verifier API Agentic Access
  operation_count: 2
  slug: email-verifier-api-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://emailverifierapi.com/v2/
  baseurl_source: declared
  description: Real-time email-address verification operations.
  name: Email Verifier API Verification API
  phrasing_intents:
  - id: verifyEmailGet
    intent: Verify an email address (GET)
    question: Is this email address deliverable according to the 16-point verification engine?
  - id: verifyEmailPost
    intent: Verify an email address (POST)
    question: How do I verify an email address in a production server-to-server call?
  phrasing_ops: 2
  slug: email-verifier-api-verification-api
artifact_total: 44
collections:
- collection_type: postman
  name: Email Verifier Verification API
  slug: postman-email-verifier-api-verification-api
- collection_type: open
  name: Email Verifier Verification API
  slug: open-email-verifier-api-verification-api
- collection_type: open
  name: Email Verifier API
  slug: open-email-verifier-api
common:
- group: commercial
  href: https://artifacts.apis.io/email-verifier-api/plans/email-verifier-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/email-verifier-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/email-verifier-api/rate-limits/email-verifier-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/email-verifier-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/email-verifier-api/finops/email-verifier-api-finops.yml
  title: ''
  type: FinOps
  url: finops/email-verifier-api-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.emailverifierapi.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/email-verifier-api/overview
- group: agent
  href: https://artifacts.apis.io/email-verifier-api/agentic-access/email-verifier-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/email-verifier-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/email-verifier-api/security/email-verifier-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/email-verifier-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/email-verifier-api/authentication/email-verifier-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/email-verifier-api-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://emailverifierapi.com/api-docs/
- group: start
  title: ''
  type: Signup
  url: https://emailverifierapi.com/register/
- group: start
  title: ''
  type: Login
  url: https://emailverifierapi.com/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://emailverifierapi.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://emailverifierapi.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emailverifierapi.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emailverifierapi.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://emailverifierapi.com/integrations/
- group: build
  title: ''
  type: FreeTool
  url: https://emailverifierapi.com/free-email-verifier/
- group: other
  title: ''
  type: Directory
  url: https://emailverifierapi.com/verify-company-emails/
- group: operate
  title: ''
  type: Support
  url: mailto:support@emailverifierapi.com
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: build
  title: ''
  type: SDKs
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://emailverifierapi.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://emailverifierapi.com/api-docs/
- group: agent
  href: https://artifacts.apis.io/email-verifier-api/llms/email-verifier-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/email-verifier-api-llms.txt
- group: build
  href: https://artifacts.apis.io/email-verifier-api/packages/email-verifier-api-packages.yml
  title: ''
  type: Packages
  url: packages/email-verifier-api-packages.yml
- group: design
  href: https://artifacts.apis.io/email-verifier-api/conventions/email-verifier-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/email-verifier-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/email-verifier-api/errors/email-verifier-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/email-verifier-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/email-verifier-api/data-model/email-verifier-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/email-verifier-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/email-verifier-api/lifecycle/email-verifier-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/email-verifier-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/email-verifier-api/conformance/email-verifier-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/email-verifier-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/email-verifier-api/overlays/email-verifier-api-verification-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/email-verifier-api-verification-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/email-verifier-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/email-verifier-api/well-known/email-verifier-api-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/email-verifier-api-well-known.yml
- group: agent
  href: https://artifacts.apis.io/email-verifier-api/mcp/email-verifier-api-mcp.yml
  title: ''
  type: MCPCandidate
  url: mcp/email-verifier-api-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/email-verifier-api/terms/email-verifier-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/email-verifier-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/email-verifier-api/privacy/email-verifier-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/email-verifier-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/email-verifier-api/eligibility/email-verifier-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/email-verifier-api-eligibility.yml
created: '2026-05-06'
description: Email Verifier API is a real-time email verification service offering a 16-point engine that validates deliverability through syntax checking, DNS / MX lookups, real-time SMTP handshakes, mailbox existence probing, catch-all and greylisting detection, disposable address detection, role-account flagging, spam-trap and complainer detection, gibberish and offensive-language scanning, B2B / B2C classification, typo correction, and SMTP provider identification. The service is delivered as a single REST endpoint that accepts GET or POST requests, returns JSON or XML, and meters usage against a credit-pack balance that never expires. The product targets growth teams, ESPs, and lead-generation operators that need to eliminate hard bounces and protect sender reputation before they send.
examples:
- key_count: 18
  name: Email Verifier API Disposable Example
  slug: email-verifier-api-disposable-example
- key_count: 18
  name: Email Verifier API Mailbox Does Not Exist Example
  slug: email-verifier-api-mailbox-does-not-exist-example
- key_count: 18
  name: Email Verifier API Mailbox Exists Example
  slug: email-verifier-api-mailbox-exists-example
- key_count: 18
  name: Email Verifier API Typo Suggest Example
  slug: email-verifier-api-typo-suggest-example
features:
- description: Composite engine combining syntax, DNS, MX, SMTP handshake, mailbox existence, catch-all, greylisting, disposable, role, spam-trap, gibberish, offensive, B2B, typo, complainer, and SMTP-provider checks.
  name: 16-Point Verification Engine
- description: Live RCPT TO probe against the destination MX to confirm mailbox existence in real time.
  name: Real-Time SMTP Verification
- description: Match against 50,000+ known disposable / burner email providers.
  name: Disposable Detection
- description: Flag departmental aliases such as info@, sales@, support@, marketing@.
  name: Role-Account Detection
- description: Identify domains whose MX accepts all addresses regardless of mailbox existence.
  name: Catch-All Detection
- description: Distinguish temporary SMTP defenses from outright rejections so they can be retried.
  name: Greylisting Handling
- description: Detect domain misspellings (gmial.com -> gmail.com) and return a corrected address.
  name: Typo Suggestion
- description: Identify honeypots and chronic spam-complainer addresses before they damage sender reputation.
  name: Spam-Trap and Complainer Detection
- description: Classify addresses as corporate (B2B) versus consumer (B2C) free-mailbox providers.
  name: B2B / B2C Classification
- description: Pay-as-you-go credit packs that never expire; only Paid (mailbox-level) events consume credits.
  name: Credit-Based Metering
- description: JSON by default; XML available with `xml=true`.
  name: JSON or XML Response
- description: Both GET and POST supported on the single endpoint for ad-hoc and server-to-server use.
  name: GET or POST
finops:
- has_sources: true
  method: derived
  name: Email Verifier API Finops
  primary_unit: 1,000 credits
  service_category: ''
  slug: email-verifier-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/email-verifier-api.png
integrations:
- description: Apex HTTP-callout integration for lead validation inside Salesforce.
  name: Salesforce
- description: Spreadsheet workflow for ad-hoc list verification.
  name: Google Sheets
- description: Spreadsheet workflow for ad-hoc list verification.
  name: Microsoft Excel
- description: Marketing-platform integration for list cleansing.
  name: HubSpot
- description: CRM integration for inbound lead validation.
  name: Pipedrive
json_schemas:
- name: VerificationResult
  property_count: 18
  slug: email-verifier-api-verification-result
json_structures:
- name: Email Verifier API Verification Result Structure
  property_count: 18
  slug: email-verifier-api-verification-result-structure
jsonld:
- class_count: 18
  name: Email Verifier Api Context
  property_count: 3
  slug: email-verifier-api-context
layout: provider
modified: '2026-08-13'
name: Email Verifier API
nav: Providers
network: true
overview: 'Email Verifier API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Verification API. Tagged areas include Email Verification, Deliverability, SMTP Check, Bounce Prevention, and Lead Validation.


  The Email Verifier API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Email Verifier API''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, support, API reference, and 28 more developer resources.'
plans:
- name: Email Verifier API Plans Pricing
  plan_count: 14
  slug: email-verifier-api-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Email Verifier API Rate Limits
  slug: email-verifier-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Email Verifier API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: email-verifier-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Email Verifier API API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 3
  slug: email-verifier-api-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.46
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.4
    catalog_earned_first_party: 12.0
    catalog_gap: 37.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 68.6
    developer_ergonomics: 44.8
    discoverability: 80.4
    operational_transparency: 7.1
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/email-verifier-api/email-verifier-api-2026-06-20T180621.png
security:
- kind: authentication
  name: Email Verifier API Authentication
  slug: email-verifier-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Email Verifier API Domain Security
  slug: email-verifier-api-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: Clean a marketing list before a send
  slug: email-verifier-api-clean-a-list
  url: https://artifacts.apis.io/email-verifier-api/skills/email-verifier-api-clean-a-list.md
- name: Gate a signup form with real-time verification
  slug: email-verifier-api-gate-signup
  url: https://artifacts.apis.io/email-verifier-api/skills/email-verifier-api-gate-signup.md
- name: Verify a single email address
  slug: email-verifier-api-verify-single-address
  url: https://artifacts.apis.io/email-verifier-api/skills/email-verifier-api-verify-single-address.md
slug: email-verifier-api
tags:
- Email Verification
- Deliverability
- SMTP Check
- Bounce Prevention
- Lead Validation
- Disposable Detection
- Spam Trap Detection
- Catch-All Detection
- Greylisting
- Role Account Detection
- Typo Suggestion
- B2B Lead Scoring
use_cases:
- description: Block disposable, role, and invalid addresses at registration to keep user lists clean.
  name: Signup Validation
- description: Run marketing lists through verification before a send to lower bounce rate and protect IP / domain reputation.
  name: Pre-Send List Cleaning
- description: Score inbound leads on B2B vs B2C, role-account, and disposable signals to prioritize sales follow-up.
  name: Lead Quality Scoring
- description: Reduce hard bounces on transactional and marketing sends to maintain ISP reputation.
  name: ESP Bounce Prevention
- description: Use `emailSuggested` to prompt users with the corrected address inline at signup.
  name: Typo Recovery at Form Submit
website: https://www.emailverifierapi.com/
---
