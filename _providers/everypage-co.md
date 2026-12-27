---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: EveryPage Agentic Access
  operation_count: 37
  slug: everypage-co-agentic-access
  summary_line: 37 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://everypage.co
  baseurl_source: declared
  conformant_ops: 1
  description: The Account API from EveryPage — 2 operation(s) for account.
  name: EveryPage Account API
  slug: everypage-co-account-api
- baseURL: https://everypage.co
  baseurl_source: declared
  description: The Embedding API from EveryPage — 1 operation(s) for embedding.
  name: EveryPage Embedding API
  slug: everypage-co-embedding-api
- baseURL: https://everypage.co
  baseurl_source: declared
  description: The Events API from EveryPage — 6 operation(s) for events.
  name: EveryPage Events API
  slug: everypage-co-events-api
- baseURL: https://everypage.co
  baseurl_source: declared
  description: The Files API from EveryPage — 14 operation(s) for files.
  name: EveryPage Files API
  slug: everypage-co-files-api
- baseURL: https://everypage.co
  baseurl_source: declared
  description: The OAuth API from EveryPage — 3 operation(s) for oauth.
  name: EveryPage OAuth API
  slug: everypage-co-oauth-api
- baseURL: https://everypage.co
  baseurl_source: declared
  description: The Variants API from EveryPage — 2 operation(s) for variants.
  name: EveryPage Variants API
  slug: everypage-co-variants-api
- baseURL: https://everypage.co
  baseurl_source: declared
  description: The Webhooks API from EveryPage — 3 operation(s) for webhooks.
  name: EveryPage Webhooks API
  slug: everypage-co-webhooks-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/everypage-co/agentic-access/everypage-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everypage-co-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/everypage-co/rate-limits/everypage-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everypage-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/everypage-co/plans/everypage-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everypage-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/everypage-co/rules/everypage-co-rules.yml
  title: ''
  type: Spectral
  url: rules/everypage-co-rules.yml
- group: design
  href: https://artifacts.apis.io/everypage-co/json-ld/everypage-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everypage-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/everypage-co/vocabulary/everypage-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everypage-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everypage-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/everypage-co/data-model/everypage-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everypage-co-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://everypage.co/security
- group: auth
  href: https://artifacts.apis.io/everypage-co/authentication/everypage-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everypage-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/everypage-co/lifecycle/everypage-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/everypage-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everypage-co/errors/everypage-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everypage-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everypage-co/conformance/everypage-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everypage-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/everypage-co/llms/everypage-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everypage-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/everypage-co/well-known/everypage-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/everypage-co-security.txt
- group: agent
  href: https://artifacts.apis.io/everypage-co/well-known/everypage-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everypage-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/everypage-co/hosts/everypage-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everypage-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/everypage-co/vendors/everypage-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everypage-co-vendors.yml
- group: build
  href: https://artifacts.apis.io/everypage-co/packages/everypage-co-packages.yml
  title: ''
  type: SDKs
  url: packages/everypage-co-packages.yml
- group: build
  href: https://artifacts.apis.io/everypage-co/packages/everypage-co-packages.yml
  title: ''
  type: Packages
  url: packages/everypage-co-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://everypage.co/status
- group: auth
  title: ''
  type: Security
  url: https://everypage.co/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://everypage.co/developers
- group: auth
  href: https://artifacts.apis.io/everypage-co/scopes/everypage-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/everypage-co-scopes.yml
- group: auth
  href: https://artifacts.apis.io/everypage-co/security/everypage-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/everypage-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/everypage-co/security/everypage-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/everypage-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/everypage-co/security/everypage-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everypage-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everypage.co/
- group: docs
  title: ''
  type: Documentation
  url: https://everypage.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://everypage.co/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://everypage.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://everypage.co/contact
- group: company
  title: ''
  type: Blog
  url: https://everypage.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EveryPageApp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everypage.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everypage.co/privacy
- group: start
  title: ''
  type: SignUp
  url: https://everypage.co/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://everypage.co/docs
- group: commercial
  href: https://artifacts.apis.io/everypage-co/terms/everypage-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everypage-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everypage-co/privacy/everypage-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everypage-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everypage-co/compliance/everypage-co-compliance.yml
  title: ''
  type: Attestations
  url: compliance/everypage-co-compliance.yml
- group: other
  href: https://artifacts.apis.io/everypage-co/eligibility/everypage-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everypage-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everypage-co/ai-preferences/everypage-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everypage-co-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://everypage.co/openapi.json
  - status: 401
    url: https://everypage.co/mcp
  - status: 200
    url: https://everypage.co/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: EveryPage is a web service that lets users share PDF, Word, PowerPoint, or HTML files via secure, trackable links. The platform provides reader analytics showing who opened a document, how far they read, and who returned, without storing any reader IP addresses. Built and run by security veteran Nick Pears, EveryPage emphasizes privacy and simplicity, offering a free tier to start and paid plans for advanced features such as password protection, expiration dates, and integrations with other tools.
image: https://everypage.co/og-image.png
json_schemas:
- name: ApiIndex
  property_count: 10
  slug: everypage-co-api-index
- name: CanvaDesignStatus
  property_count: 11
  slug: everypage-co-canva-design-status
- name: File
  property_count: 44
  slug: everypage-co-file
- name: FileSettings
  property_count: 25
  slug: everypage-co-file-settings
- name: OEmbed
  property_count: 8
  slug: everypage-co-oembed
- name: ReadershipReport
  property_count: 4
  slug: everypage-co-readership-report
- name: User
  property_count: 9
  slug: everypage-co-user
- name: VariantCreate
  property_count: 2
  slug: everypage-co-variant-create
- name: Variant
  property_count: 8
  slug: everypage-co-variant
- name: VariantUpdate
  property_count: 3
  slug: everypage-co-variant-update
- name: WebhookCreate
  property_count: 4
  slug: everypage-co-webhook-create
- name: Webhook
  property_count: 8
  slug: everypage-co-webhook
jsonld:
- class_count: 25
  name: Everypage Co Context
  property_count: 121
  slug: everypage-co-context
layout: provider
modified: '2026-11-07'
name: EveryPage
nav: Providers
network: true
overview: 'EveryPage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Embedding API, Events API, and 4 more. Tagged areas include PDF, Document Sharing, Reader Analytics, Privacy, and Software-as-a-Service.


  The EveryPage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EveryPage''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, signup flow, and 36 more developer resources.'
plans:
- name: EveryPage Plans Pricing
  plan_count: 3
  slug: everypage-co-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: EveryPage Rate Limits
  slug: everypage-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: EveryPage API Rules
  rule_count: 71
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 13
  slug: everypage-co-rules
scopes:
- name: EveryPage Scopes
  scope_count: 5
  slug: everypage-co-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.9
  coverage:
    artifact_dirs: 36
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 35.6
    contract_quality: 72.4
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EveryPage Authentication
  slug: everypage-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EveryPage Domain Security
  slug: everypage-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EveryPage Vulnerability Disclosure
  slug: everypage-co-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: EveryPage Trust Center
  slug: everypage-co-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: create-webhook
  slug: everypage-co-create-webhook
  url: https://artifacts.apis.io/everypage-co/skills/everypage-co-create-webhook.md
- name: get-file
  slug: everypage-co-get-file
  url: https://artifacts.apis.io/everypage-co/skills/everypage-co-get-file.md
- name: list-files
  slug: everypage-co-list-files
  url: https://artifacts.apis.io/everypage-co/skills/everypage-co-list-files.md
- name: upload-file
  slug: everypage-co-upload-file
  url: https://artifacts.apis.io/everypage-co/skills/everypage-co-upload-file.md
slug: everypage-co
tags:
- PDF
- Document Sharing
- Reader Analytics
- Privacy
- Software-as-a-Service
website: https://everypage.co/
---
