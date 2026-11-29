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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: Sonetel Agentic Access
  operation_count: 116
  slug: sonetel-agentic-access
  summary_line: 116 operations · 58 acting
api_count: 20
apis:
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Account API from Sonetel — 11 operation(s) for account.
  name: Sonetel Account API
  slug: sonetel-account-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Ai Integration API from Sonetel — 4 operation(s) for ai integration.
  name: Sonetel Ai Integration API
  slug: sonetel-ai-integration-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Ai Service API from Sonetel — 8 operation(s) for ai service.
  name: Sonetel Ai Service API
  slug: sonetel-ai-service-api
- baseURL: https://api.sonetel.com
  baseurl_source: contract
  description: The App View Settings API from Sonetel — 1 operation(s) for app view settings.
  name: Sonetel App View Settings API
  slug: sonetel-app-view-settings-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Business API from Sonetel — 2 operation(s) for business.
  name: Sonetel Business API
  slug: sonetel-business-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Call Recording API from Sonetel — 4 operation(s) for call recording.
  name: Sonetel Call Recording API
  slug: sonetel-call-recording-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  conformant_ops: 0
  description: The Country API from Sonetel — 1 operation(s) for country.
  name: Sonetel Country API
  slug: sonetel-country-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Filemgr API from Sonetel — 6 operation(s) for filemgr.
  name: Sonetel Filemgr API
  slug: sonetel-filemgr-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  conformant_ops: 0
  description: The Globaldata API from Sonetel — 3 operation(s) for globaldata.
  name: Sonetel Globaldata API
  slug: sonetel-globaldata-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Internal API from Sonetel — 2 operation(s) for internal.
  name: Sonetel Internal API
  slug: sonetel-internal-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Make Calls API from Sonetel — 1 operation(s) for make calls.
  name: Sonetel Make Calls API
  slug: sonetel-make-calls-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Numberstocksummary API from Sonetel — 2 operation(s) for numberstocksummary.
  name: Sonetel Numberstocksummary API
  slug: sonetel-numberstocksummary-api
- baseURL: https://api.sonetel.com/SonetelAuth/beta
  baseurl_source: declared
  description: The Oauth API from Sonetel — 1 operation(s) for oauth.
  name: Sonetel OAuth API
  slug: sonetel-oauth-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Prompt API from Sonetel — 5 operation(s) for prompt.
  name: Sonetel Prompt API
  slug: sonetel-prompt-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Textmgr API from Sonetel — 19 operation(s) for textmgr.
  name: Sonetel Textmgr API
  slug: sonetel-textmgr-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Transcription API from Sonetel — 2 operation(s) for transcription.
  name: Sonetel Transcription API
  slug: sonetel-transcription-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Tts API from Sonetel — 2 operation(s) for tts.
  name: Sonetel Tts API
  slug: sonetel-tts-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Usage API from Sonetel — 2 operation(s) for usage.
  name: Sonetel Usage API
  slug: sonetel-usage-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The User API from Sonetel — 1 operation(s) for user.
  name: Sonetel User API
  slug: sonetel-user-api
artifact_total: 55
common:
- group: other
  href: https://artifacts.apis.io/sonetel/capabilities/sonetel-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sonetel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sonetel/agentic-access/sonetel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sonetel-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sonetel/plans/sonetel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sonetel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sonetel/rules/sonetel-sonetel-api-docs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sonetel-sonetel-api-docs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sonetel/rules/sonetel-rules.yml
  title: ''
  type: Spectral
  url: rules/sonetel-rules.yml
- group: design
  href: https://artifacts.apis.io/sonetel/json-ld/sonetel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sonetel-context.jsonld
- group: design
  href: https://artifacts.apis.io/sonetel/vocabulary/sonetel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sonetel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sonetel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sonetel/data-model/sonetel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sonetel-data-model.yml
- group: design
  href: https://artifacts.apis.io/sonetel/conventions/sonetel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sonetel-conventions.yml
- group: start
  href: https://artifacts.apis.io/sonetel/sandbox/sonetel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sonetel-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sonetel/lifecycle/sonetel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sonetel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sonetel/errors/sonetel-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonetel-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sonetel/errors/sonetel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonetel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sonetel/conformance/sonetel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonetel-conformance.yml
- group: other
  href: https://artifacts.apis.io/sonetel/overlays/sonetel-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sonetel-account-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sonetel/llms/sonetel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonetel-llms.txt
- group: other
  href: https://artifacts.apis.io/sonetel/hosts/sonetel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sonetel-hosts.yml
- group: other
  href: https://artifacts.apis.io/sonetel/vendors/sonetel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sonetel-vendors.yml
- group: build
  href: https://artifacts.apis.io/sonetel/packages/sonetel-packages.yml
  title: ''
  type: SDKs
  url: packages/sonetel-packages.yml
- group: build
  href: https://artifacts.apis.io/sonetel/packages/sonetel-packages.yml
  title: ''
  type: Packages
  url: packages/sonetel-packages.yml
- group: auth
  href: https://artifacts.apis.io/sonetel/scopes/sonetel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sonetel-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sonetel/authentication/sonetel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonetel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sonetel/security/sonetel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonetel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sonetel.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/Sonetel/sonetel-api-docs/blob/fb88f324a5a3acaae635bc61020de53e634de9c0/reference/.spectral.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sonetel.com/
- group: start
  title: ''
  type: Login
  url: https://portal.sonetel.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://sonetel.com/en/get-started/
- group: operate
  title: ''
  type: Support
  url: https://sonetel.com/en/help/
- group: company
  title: ''
  type: Blog
  url: https://sonetel.com/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sonetel
- group: commercial
  title: ''
  type: Pricing
  url: https://sonetel.com/en/prices/
- group: start
  title: ''
  type: SignUp
  url: https://sonetel.com/en/sign-up/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sonetel.com/en/help/help-topics/terms-conditions/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sonetel.com/en/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sonetel.com/
- group: other
  title: ''
  type: Leadership
  url: https://sonetel.com/en/investor-relations/leadership/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonetel
- group: commercial
  href: https://artifacts.apis.io/sonetel/terms/sonetel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sonetel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sonetel/privacy/sonetel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonetel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sonetel/eligibility/sonetel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sonetel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sonetel/ai-preferences/sonetel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sonetel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sonetel/data-license/sonetel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sonetel-data-license.yml
created: '2026-10-09'
description: Sonetel provides business phone numbers and communication services for entrepreneurs and small businesses, offering local phone numbers in 78 countries that ring in the Sonetel app for iPhone and Android or forward to any phone worldwide, with SMS on some number types, call recording, AI call summaries, call scoring and suggested follow-up emails. Sonetel publishes a developer API documented at docs.sonetel.com (Stoplight-hosted), with its API docs source maintained in the Sonetel GitHub organization.
finops:
- has_sources: true
  method: derived
  name: Sonetel Finops
  primary_unit: subscription
  service_category: ''
  slug: sonetel-finops
  template: false
image: https://sonetel.com/images/help/home-page-featured-image.png
json_schemas:
- name: Account-context
  property_count: 3
  slug: sonetel-account-context
- name: AccountDataMgrCallRecSettings
  property_count: 2
  slug: sonetel-account-data-mgr-call-rec-settings
- name: Account-GET
  property_count: 3
  slug: sonetel-account-get
- name: Account-PUT
  property_count: 4
  slug: sonetel-account-put
- name: Call-recording-list
  property_count: 3
  slug: sonetel-call-recording-list
- name: Call-recording
  property_count: 3
  slug: sonetel-call-recording
- name: Create-Prompt
  property_count: 1
  slug: sonetel-create-prompt
- name: File-input
  property_count: 0
  slug: sonetel-file-input
- name: file
  property_count: 0
  slug: sonetel-file
- name: FileWithID
  property_count: 22
  slug: sonetel-file-with-id
- name: List my phone number subscriptions
  property_count: 4
  slug: sonetel-list-phnum-subscriptions
- name: requested_by
  property_count: 5
  slug: sonetel-requested-by
- name: Phone number subscription
  property_count: 3
  slug: sonetel-single-phone-number-subscription
- name: User-Call-Settings
  property_count: 2
  slug: sonetel-user-call-settings
- name: User-GET
  property_count: 3
  slug: sonetel-user-get
- name: User-Update
  property_count: 11
  slug: sonetel-user-update
- name: view_settings
  property_count: 3
  slug: sonetel-view-settings
- name: Voiceapp
  property_count: 13
  slug: sonetel-voiceapp
- name: write_to
  property_count: 0
  slug: sonetel-write-to
jsonld:
- class_count: 57
  name: Sonetel Context
  property_count: 160
  slug: sonetel-context
layout: provider
modified: '2026-10-09'
name: Sonetel
nav: Providers
network: true
overview: 'Sonetel publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Ai Integration API, Ai Service API, and 16 more. Tagged areas include Company, Telephony, Phone Numbers, VoIP, and Communications.


  The Sonetel catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sonetel''s developer surface includes sandbox, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Sonetel Plans Pricing
  plan_count: 3
  slug: sonetel-plans-pricing
- name: Sonetel Price Estimates
  plan_count: 0
  slug: sonetel-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: Sonetel Rate Limits
  slug: sonetel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Sonetel API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 3
  slug: sonetel-rules
- authorship: provider
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Sonetel — sonetel api docs rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 0
    warning: 5
  slug: sonetel-sonetel-api-docs-spectral-rules
scopes:
- name: Sonetel Scopes
  scope_count: 2
  slug: sonetel-scopes
  summary_line: 2 scopes · password
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 20.4
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.77
  coverage:
    artifact_dirs: 42
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 69.4
    developer_ergonomics: 56.5
    discoverability: 80.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sonetel/sonetel-2026-10-11T130115.png
security:
- kind: authentication
  name: Sonetel Authentication
  slug: sonetel-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sonetel Domain Security
  slug: sonetel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: sonetel-buy-a-phone-number
  slug: sonetel-buy-a-phone-number
- name: sonetel-create-an-ivr-voice-app
  slug: sonetel-create-an-ivr-voice-app
- name: sonetel-get-an-access-token
  slug: sonetel-get-an-access-token
- name: sonetel-make-a-callback-call
  slug: sonetel-make-a-callback-call
- name: sonetel-manage-call-recordings
  slug: sonetel-manage-call-recordings
- name: sonetel-transcribe-an-audio-file
  slug: sonetel-transcribe-an-audio-file
slug: sonetel
tags:
- Company
- Telephony
- Phone Numbers
- VoIP
- Communications
- SMS
- Call Recording
- Small Business
website: https://sonetel.com/
---
