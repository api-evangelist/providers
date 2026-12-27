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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mailboxlayer Agentic Access
  operation_count: 3
  slug: mailboxlayer-agentic-access
  summary_line: 3 operations
api_count: 2
apis:
- description: 'REST/JSON API for real-time email validation: syntax check, typo suggestions, MX-record lookup, SMTP verification, catch-all/role/disposable/free detection, and quality score. Available via legacy api'
  name: Mailboxlayer Email Validation API
  slug: mailboxlayer-email-validation-api
- baseURL: https://apilayer.net/api
  baseurl_source: declared
  description: The Bulk Check API from Mailboxlayer — 1 operation(s) for bulk check.
  name: Mailboxlayer Bulk Check API
  phrasing_intents:
  - id: bulkCheckEmails
    intent: Validate a batch of email addresses at once
    question: Can I verify a whole list of email addresses in one request instead of one at a time?
  phrasing_ops: 1
  slug: mailboxlayer-bulk-check-api
- baseURL: https://apilayer.net/api
  baseurl_source: declared
  description: The Check API from Mailboxlayer — 1 operation(s) for check.
  name: Mailboxlayer Check API
  phrasing_intents:
  - id: checkEmail
    intent: Validate a single email address
    question: How do I check whether one email address is real before accepting a signup?
  phrasing_ops: 1
  slug: mailboxlayer-check-api
artifact_total: 56
collections:
- collection_type: postman
  name: mailboxlayer Verification API
  slug: postman-mailboxlayer-verification-api
- collection_type: open
  name: mailboxlayer Verification API
  slug: open-mailboxlayer-verification-api
- collection_type: open
  name: mailboxlayer API
  slug: open-mailboxlayer
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apilayer/mailboxlayer-API/issues
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mailboxlayer/overview
- group: agent
  href: https://artifacts.apis.io/mailboxlayer/agentic-access/mailboxlayer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailboxlayer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mailboxlayer/security/mailboxlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailboxlayer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mailboxlayer/authentication/mailboxlayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailboxlayer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mailboxlayer.com
- group: start
  title: ''
  type: Portal
  url: https://mailboxlayer.com/dashboard
- group: start
  title: ''
  type: Signup
  url: https://mailboxlayer.com/product
- group: commercial
  title: ''
  type: Pricing
  url: https://mailboxlayer.com/product
- group: start
  title: ''
  type: GettingStarted
  url: https://mailboxlayer.com/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailboxlayer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailboxlayer.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://apilayer.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://mailboxlayer.com/contact
- group: operate
  title: APILayer Discord
  type: Community
  url: https://discord.com/invite/hgjA78638n
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apilayer.com/mailboxlayer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apilayer.com/mailboxlayer/docs/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apilayer.com/mailboxlayer/docs/mailboxlayer-api-v-1-0-0
- group: company
  title: ''
  type: Blog
  url: https://blog.apilayer.com/
- group: operate
  title: ''
  type: FAQ
  url: https://mailboxlayer.com/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://mailboxlayer.com/api-status
- group: design
  href: https://artifacts.apis.io/mailboxlayer/lifecycle/mailboxlayer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailboxlayer-lifecycle.yml
- group: start
  title: APILayer Developers Playground
  type: Sandbox
  url: https://apilayer.com/playground/
- group: design
  href: https://artifacts.apis.io/mailboxlayer/conventions/mailboxlayer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailboxlayer-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailboxlayer/errors/mailboxlayer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailboxlayer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailboxlayer/data-model/mailboxlayer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailboxlayer-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailboxlayer/conformance/mailboxlayer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailboxlayer-conformance.yml
- group: build
  href: https://artifacts.apis.io/mailboxlayer/packages/mailboxlayer-packages.yml
  title: ''
  type: Packages
  url: packages/mailboxlayer-packages.yml
- group: agent
  href: https://artifacts.apis.io/mailboxlayer/llms/mailboxlayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailboxlayer-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailboxlayer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/mailboxlayer/overlays/mailboxlayer-verification-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailboxlayer-verification-api-overlay.yaml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apilayer
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apilayer/mailboxlayer-API
- group: build
  title: Laravel mailboxlayer
  type: SDKs
  url: https://github.com/ash-jc-allen/laravel-mailboxlayer
- group: build
  title: actfong/mailboxlayer (Ruby)
  type: SDKs
  url: https://github.com/actfong/mailboxlayer
- group: build
  title: damienmarchandfr/mailboxlayer-node-client (Node/TypeScript)
  type: SDKs
  url: https://github.com/damienmarchandfr/mailboxlayer-node-client
- group: build
  title: mailboxlayerbundle (Symfony)
  type: SDKs
  url: https://github.com/ylly/mailboxlayerbundle
- group: build
  title: PostHog
  type: Integrations
  url: https://github.com/PostHog/mailboxlayer-plugin
- group: build
  title: Fortinet FortiSOAR
  type: Integrations
  url: https://github.com/fortinet-fortisoar/connector-mailboxlayer
- group: design
  href: https://artifacts.apis.io/mailboxlayer/rules/mailboxlayer-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mailboxlayer-rules.yml
- group: design
  href: https://artifacts.apis.io/mailboxlayer/vocabulary/mailboxlayer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailboxlayer-vocabulary.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/mailboxlayer/plans/mailboxlayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailboxlayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mailboxlayer/rate-limits/mailboxlayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailboxlayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailboxlayer/finops/mailboxlayer-finops.yml
  title: ''
  type: FinOps
  url: finops/mailboxlayer-finops.yml
- group: commercial
  href: https://artifacts.apis.io/mailboxlayer/terms/mailboxlayer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailboxlayer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailboxlayer/privacy/mailboxlayer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailboxlayer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailboxlayer/eligibility/mailboxlayer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailboxlayer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mailboxlayer/data-license/mailboxlayer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mailboxlayer-data-license.yml
created: '2026-05-28'
description: Real-time email validation and verification REST/JSON API operated by APILayer. Provides syntax checks, typo suggestions, MX-record lookup, SMTP verification, catch-all/role/disposable/free-provider detection, and a deliverability quality score.
examples:
- key_count: 2
  name: Mailboxlayer Check Disposable Example
  slug: mailboxlayer-check-disposable-example
- key_count: 2
  name: Mailboxlayer Check Error Example
  slug: mailboxlayer-check-error-example
- key_count: 12
  name: Mailboxlayer Check Result Example
  slug: mailboxlayer-check-result-example
- key_count: 12
  name: Mailboxlayer Check Result Free Example
  slug: mailboxlayer-check-result-free-example
- key_count: 2
  name: Mailboxlayer Check Success Example
  slug: mailboxlayer-check-success-example
- key_count: 2
  name: Mailboxlayer Check Typo Example
  slug: mailboxlayer-check-typo-example
features:
- description: Thorough RFC 5322 syntax validation with did-you-mean suggestions for likely typos.
  name: Syntax And Typo Check
- description: Each address is pinged via SMTP to confirm the mailbox actually accepts mail.
  name: Real-Time SMTP Verification
- description: Verifies that the email domain has functioning MX records.
  name: MX Record Lookup
- description: Determines whether the recipient domain accepts mail for any local part (paid plans only).
  name: Catch-All Detection
- description: Flags addresses associated with a function rather than a person (support@, admin@, etc.).
  name: Role Address Detection
- description: Identifies addresses on free webmail providers (Gmail, Yahoo, Outlook.com, etc.).
  name: Free Provider Detection
- description: Identifies addresses on throwaway / disposable providers (mailinator.com, etc.).
  name: Disposable Provider Detection
- description: A 0.0 to 1.0 numeric score expressing overall deliverability and quality.
  name: Quality Score
- description: 256-bit HTTPS transport on paid plans (Basic and above).
  name: HTTPS Encryption
- description: Submit 25 addresses (Pro Plus) or 100 addresses (Enterprise Plus) in a single request.
  name: Bulk Endpoint
- description: JSONP wrapper via the `callback` query parameter.
  name: JSONP Support
finops:
- has_sources: true
  method: derived
  name: Mailboxlayer Finops
  primary_unit: api requests
  service_category: ''
  slug: mailboxlayer-finops
  template: false
image: https://mailboxlayer.com/site_images/mailboxlayer_logo_white.svg
integrations:
- description: Plugin scoring incoming PostHog user emails via the mailboxlayer API.
  name: PostHog
- description: Connector for incorporating email verification into security orchestration playbooks.
  name: Fortinet FortiSOAR
- description: Multiple community Laravel packages wrap mailboxlayer for PHP web applications.
  name: Laravel
- description: Symfony bundle for mailboxlayer-backed email validation.
  name: Symfony
- description: Node and TypeScript client libraries for serverside email verification.
  name: Node.js / TypeScript
- description: Ruby client gem.
  name: Ruby
- description: Delphi sample demonstrating the API for desktop application validation.
  name: Delphi
json_schemas:
- name: mailboxlayer Email Check Result
  property_count: 12
  slug: mailboxlayer-check-result
- name: mailboxlayer Error Response
  property_count: 2
  slug: mailboxlayer-error
json_structures:
- name: Mailboxlayer Check Result Structure
  property_count: 12
  slug: mailboxlayer-check-result-structure
jsonld:
- class_count: 2
  name: Mailboxlayer Context
  property_count: 17
  slug: mailboxlayer-context
layout: provider
modified: '2026-08-14'
name: Mailboxlayer
nav: Providers
network: true
overview: 'Mailboxlayer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Bulk Check API, Check API, and 1 more. Tagged areas include Email, Email Verification, SMTP, MX Records, and Catch-All Detection.


  The Mailboxlayer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mailboxlayer''s developer surface includes authentication, developer portal, signup flow, pricing, getting-started guide, support, documentation, and 42 more developer resources.'
plans:
- name: Mailboxlayer Plans Pricing
  plan_count: 8
  slug: mailboxlayer-plans-pricing
- name: Mailboxlayer Price Estimates
  plan_count: 0
  slug: mailboxlayer-price-estimates
random_paper: 9
rate_limits:
- limit_count: 4
  name: Mailboxlayer Rate Limits
  slug: mailboxlayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mailboxlayer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mailboxlayer-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Mailboxlayer API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 4
  slug: mailboxlayer-rules
score:
  band: exemplar
  composite: 68.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 67.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.19
  coverage:
    artifact_dirs: 40
    catalog_earned: 81.0
    catalog_earned_first_party: 24.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 45.5
    contract_quality: 61.9
    developer_ergonomics: 82.0
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 68.2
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
screenshot: https://apis.io/screenshots/mailboxlayer/mailboxlayer-2026-08-17T124041.png
security:
- kind: authentication
  name: Mailboxlayer Authentication
  slug: mailboxlayer-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mailboxlayer Domain Security
  slug: mailboxlayer-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Clean an email list in bulk with mailboxlayer
  slug: mailboxlayer-bulk-list-hygiene
  url: https://artifacts.apis.io/mailboxlayer/skills/mailboxlayer-bulk-list-hygiene.md
- name: Verify a single email address with mailboxlayer
  slug: mailboxlayer-verify-single-address
  url: https://artifacts.apis.io/mailboxlayer/skills/mailboxlayer-verify-single-address.md
slug: mailboxlayer
solutions:
- description: 100 requests/month, HTTP only, no support, no catch-all detection.
  name: Free
- description: $14.99/mo for 5,000 requests; HTTPS, catch-all detection, standard support.
  name: Basic
- description: $74.99/mo for 50,000 requests; adds bulk endpoint (25 emails).
  name: Professional Plus
- description: $249.99/mo for 250,000 requests; adds bulk endpoint (100 emails) and richer SLAs.
  name: Enterprise Plus
- description: Contact sales for higher volumes and bespoke arrangements.
  name: Custom
tags:
- Email
- Email Verification
- SMTP
- MX Records
- Catch-All Detection
- Disposable Email
- Free Email Provider
- Role Address
- Quality Score
- APILayer
- Public APIs
- Data Quality
- Fraud Prevention
- Deliverability
- Communications
- Developer Tools
- Security
use_cases:
- description: Catch typos and disposable addresses at signup before they hit your user database.
  name: Signup Form Validation
- description: Clean existing email marketing lists to lift deliverability and sender reputation.
  name: List Hygiene
- description: Enrich CRM and lead-capture records with deliverability scores and role flags.
  name: Lead Enrichment
- description: Block disposable email providers commonly used for trial abuse and chargebacks.
  name: Fraud And Abuse Prevention
- description: Reduce hard-bounces from order receipts, password resets, and notifications.
  name: Transactional Email Hygiene
- description: Separate role addresses and free-provider addresses from individual corporate inboxes.
  name: B2B Sales Qualification
website: https://mailboxlayer.com
---
