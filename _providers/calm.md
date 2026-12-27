---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: negotiable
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Calm Agentic Access
  operation_count: 3
  slug: calm-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://auth.calm.com
  baseurl_source: declared
  description: Obtain a JWT access token via OAuth 2.0 client credentials.
  name: Calm Authentication API
  phrasing_intents:
  - id: authorize
    intent: Get a JWT for B2B partner calls
    question: How does a partner system get a JWT to call Calm's B2B endpoints?
  phrasing_ops: 1
  slug: calm-authentication-api
- baseURL: https://auth.calm.com
  baseurl_source: declared
  description: Link and cancel partner-user Calm subscriptions.
  name: Calm Subscriptions API
  phrasing_intents:
  - id: linkUser
    intent: Link a partner user to a Calm subscription
    question: How do I link a user in my HR system to a Calm subscription?
  - id: cancelUser
    intent: Cancel a partner user's subscription
    question: How do I stop a partner user's subscription from renewing?
  phrasing_ops: 2
  slug: calm-subscriptions-api
artifact_total: 35
collections:
- collection_type: open
  name: Calm Partner Authentication API
  slug: open-calm-authentication-api
- collection_type: open
  name: Calm Partner API
  slug: open-calm-partner-api
- collection_type: open
  name: Calm Partner Authentication Subscriptions API
  slug: open-calm-subscriptions-api
common:
- group: commercial
  href: https://artifacts.apis.io/calm/plans/calm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calm-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/calm/capabilities/calm-capability-edges.yml
  title: Calm Business Capability Map
  type: CapabilityMap
  url: capabilities/calm-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/calm/overlays/calm-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/calm-partner-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partner.calm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://partner.calm.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://partner.calm.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://partner.calm.com/docs/api
- group: operate
  title: ''
  type: Support
  url: https://support.calm.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.calm.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.calm.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://business.calm.com/
- group: docs
  href: https://artifacts.apis.io/calm/openapi/_original/calm-partner-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/calm-partner-api-openapi.yml
- group: auth
  href: https://artifacts.apis.io/calm/authentication/calm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/calm/scopes/calm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/calm-scopes.yml
- group: agent
  href: https://artifacts.apis.io/calm/agentic-access/calm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/calm/security/calm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calm-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/calm/well-known/calm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calm-well-known.yml
- group: design
  href: https://artifacts.apis.io/calm/conventions/calm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/calm-conventions.yml
- group: design
  href: https://artifacts.apis.io/calm/errors/calm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/calm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/calm/conformance/calm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calm-conformance.yml
- group: design
  href: https://artifacts.apis.io/calm/lifecycle/calm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/calm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/calm/data-model/calm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/calm-data-model.yml
- group: start
  href: https://artifacts.apis.io/calm/sandbox/calm-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/calm-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/calm/mcp/calm-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/calm-mcp.yml
- group: agent
  href: https://artifacts.apis.io/calm/llms/calm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calm-llms.txt
- group: agent
  href: https://artifacts.apis.io/calm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/calm/agentic-access/calm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/calm/security/calm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/calm/authentication/calm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calm-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.calm.com
- group: start
  title: ''
  type: Portal
  url: https://www.calm.com
- group: start
  title: ''
  type: Signup
  url: https://www.calm.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.calm.com/subscribe
- group: docs
  title: Partner SSO Integration
  type: Documentation
  url: https://partner.calm.com/docs/sso
- group: docs
  title: Partner SFTP Eligibility File Instructions
  type: Documentation
  url: https://partner.calm.com/docs/sftp-instructions
- group: other
  title: Calm Business
  type: Product
  url: https://business.calm.com
- group: other
  title: Calm Health
  type: Product
  url: https://health.calm.com
- group: other
  title: Calm Health App
  type: Product
  url: https://app.calmhealth.com
- group: operate
  title: ''
  type: Support
  url: https://support.calm.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.calm.com/terms
- group: company
  title: ''
  type: Blog
  url: https://blog.calm.com
- group: company
  title: ''
  type: Press
  url: https://www.calm.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.calm.com/jobs
- group: operate
  title: ''
  type: Contact
  url: https://support.calm.com/hc/en-us/requests/new
- group: other
  title: ''
  type: AppStoreApple
  url: https://apps.apple.com/us/app/calm/id571800810
- group: other
  title: ''
  type: AppStoreGoogle
  url: https://play.google.com/store/apps/details?id=com.calm.android
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/calm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/calm-com
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/calm
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/calm
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/calm.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/calm
- group: auth
  href: https://artifacts.apis.io/calm/security/calm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calm-domain-security.yml
- group: other
  title: ''
  type: CalmHealth
  url: https://health.calm.com
- group: commercial
  title: ''
  type: ForHealthPlans
  url: https://health.calm.com/health-plans
- group: other
  title: ''
  type: ForEmployers
  url: https://health.calm.com/employers
- group: other
  title: ''
  type: ForConsultants
  url: https://health.calm.com/consultants
- group: build
  title: ''
  type: ClinicalPrograms
  url: https://health.calm.com/clinical-programs
- group: other
  title: ''
  type: Gift
  url: https://www.calm.com/gift
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.calm.com
- group: company
  title: ''
  type: Blog
  url: https://www.calm.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.calm.com
- group: other
  title: ''
  type: Science
  url: https://www.calm.com/science
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.calm.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://health.calm.com/trust
- group: company
  title: ''
  type: Careers
  url: https://www.calm.com/careers
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/calm/id571800810
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.calm.android
- group: company
  title: ''
  type: Twitter
  url: https://x.com/calm
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/calm
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/calm/
- group: operate
  title: ''
  type: Contact
  url: https://health.calm.com/contact
- group: agent
  href: https://artifacts.apis.io/calm/agentic-access/calm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/calm/security/calm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/calm/authentication/calm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/calm/security/calm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calm-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/calm/terms/calm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calm/privacy/calm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calm/eligibility/calm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calm/ai-preferences/calm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calm/data-license/calm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calm-data-license.yml
created: '2026-07-17'
description: 'Calm is a leading consumer mental-wellness company whose app offers guided meditations, Sleep Stories, breathing programs, mindfulness masterclasses, and soundscapes. Beyond the direct-to-consumer app, Calm sells two B2B products: Calm Business, which delivers the Calm experience to employers as an employee wellness benefit, and Calm Health, a clinical mental-health offering for health plans and large self-insured employers. Both are powered by the Calm Partner API, an OAuth 2.0 client-credentials REST surface that partner HR and benefits systems use to provision, link, and cancel Calm subscriptions for their members, alongside SAML 2.0 IdP-initiated SSO and SFTP eligibility-file uploads. Calm is a portfolio company of Lightspeed Venture Partners.'
examples:
- key_count: 2
  name: Calm Authorize Example
  slug: calm-authorize-example
- key_count: 2
  name: Calm Cancel User Example
  slug: calm-cancel-user-example
- key_count: 2
  name: Calm Link User Example
  slug: calm-link-user-example
features:
- Guided meditations across stress, anxiety, focus, and self-care libraries
- Sleep Stories — long-form bedtime audio narrated by well-known voices
- Daily Calm — a fresh 10-minute guided meditation every day
- Breathing exercises and breathwork programs
- Mindfulness and emotional-skill courses
- Calm Music — curated music for focus, relaxation, and sleep
- Calm Kids content library for children
- Soundscapes and nature audio
- Calm Business — employer-paid Calm benefit for employee wellness
- Calm Health — clinical mental health programs for health plans and self-insured employers
- Partner API with OAuth 2.0 client_credentials for subscription provisioning
- Partner SAML 2.0 IdP-initiated SSO with unique SubjectNameId
- SFTP eligibility file ingestion (CSV) at sftp.ws.calm.com:/inbound/eligibility/
- Partner Portal for administration, reporting, and segmentation
- iOS and Android apps plus a web experience at calm.com
- Available on Apple Watch, Apple TV, and Amazon Alexa
finops:
- has_sources: true
  method: derived
  name: Calm Finops
  primary_unit: ''
  service_category: ''
  slug: calm-finops
  template: true
image: https://www.calm.com/favicon.ico
json_schemas:
- name: Calm Eligibility File Row
  property_count: 4
  slug: calm-eligibility-file
- name: Calm Partner User
  property_count: 9
  slug: calm-partner-user
jsonld:
- class_count: 16
  name: Calm Context
  property_count: 2
  slug: calm-context
layout: provider
modified: '2026-07-18'
name: Calm
nav: Providers
network: true
overview: 'Calm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authentication API and Subscriptions API. Tagged areas include Company, Mental Health, Wellness, Meditation, and Mindfulness.


  The Calm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Calm''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, sandbox, and 74 more developer resources.'
plans:
- name: Calm Plans Pricing
  plan_count: 0
  slug: calm-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Calm — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: calm-jsonschema-spectral-rules
scopes:
- name: Calm Scopes
  scope_count: 2
  slug: calm-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.13
  coverage:
    artifact_dirs: 39
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 14.4
    contract_quality: 69.3
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/calm/calm-2026-07-25T204251.png
security:
- kind: authentication
  name: Calm Authentication
  slug: calm-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Calm Domain Security
  slug: calm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Provision and cancel a Calm subscription for a partner user
  slug: calm-provision-and-cancel
  url: https://artifacts.apis.io/calm/skills/calm-provision-and-cancel.md
slug: calm
tags:
- Company
- Mental Health
- Wellness
- Meditation
- Mindfulness
- Sleep
- Employee Benefits
- Health
- B2B
- Subscription
website: https://www.calm.com
---
