---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Asynchronously add or update media and metadata for audio and text-based contacts in a CallMiner Eureka tenant. Hosted on the regional CallMiner API host and protected by OAuth 2.0 client credentials '
  name: CallMiner Eureka Ingestion API
  slug: callminer-eureka-ingestion-api
- description: Create and poll bulk export jobs that extract contact, transcript, score and metadata datasets out of a CallMiner Eureka tenant as downloadable archives. Protected by OAuth 2.0 client credentials agai
  name: CallMiner Eureka Bulk Export API
  slug: callminer-eureka-bulk-export-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/callminer/security/callminer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/callminer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/callminer/security/callminer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callminer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callminer.com/
- group: company
  title: ''
  type: Blog
  url: https://callminer.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://callminer.com/blog/feed
- group: operate
  title: ''
  type: Support
  url: https://callminer.com/contact
- group: operate
  title: ''
  type: Community
  url: https://community.callminer.com/
- group: operate
  title: ''
  type: FAQ
  url: https://callminer.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callminer.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callminer.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.callminer.net/
- group: auth
  title: ''
  type: Compliance
  url: https://callminer.com/our-company-security
- group: build
  title: ''
  type: Integrations
  url: https://callminer.com/products/integrations/integration-listings
- group: auth
  href: https://artifacts.apis.io/callminer/authentication/callminer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callminer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/callminer/scopes/callminer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/callminer-scopes.yml
- group: agent
  href: https://artifacts.apis.io/callminer/well-known/callminer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callminer-well-known.yml
- group: design
  href: https://artifacts.apis.io/callminer/conformance/callminer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callminer-conformance.yml
- group: design
  href: https://artifacts.apis.io/callminer/lifecycle/callminer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callminer-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/callminer/llms/callminer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callminer-llms.txt
- group: build
  href: https://artifacts.apis.io/callminer/packages/callminer-packages.yml
  title: ''
  type: Packages
  url: packages/callminer-packages.yml
- group: design
  href: https://artifacts.apis.io/callminer/conventions/callminer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callminer-conventions.yml
- group: design
  href: https://artifacts.apis.io/callminer/data-model/callminer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callminer-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/callminer/plans/callminer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callminer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/callminer/rate-limits/callminer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callminer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callminer/terms/callminer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callminer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callminer/privacy/callminer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callminer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callminer/compliance/callminer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/callminer-compliance.yml
- group: other
  href: https://artifacts.apis.io/callminer/eligibility/callminer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callminer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/callminer/ai-preferences/callminer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/callminer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/callminer/data-license/callminer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/callminer-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: CallMiner's own Swagger document is live at the .NET Swashbuckle default path on both API mounts — /swagger/v1/swagger.json and /bulkexport/swagger/v1/swagger.json — and each 302s to https://idp.callminer.net/connect/authorize, so the contract exists and is named v1 but requires an interactive CallMiner tenant login to read.
  evidence:
  - status: 302
    url: https://api.callminer.net/swagger/v1/swagger.json
  - status: 302
    url: https://api.callminer.net/bulkexport/swagger/v1/swagger.json
  - status: 404
    url: https://api.callminer.net/openapi.json
  - status: 200
    url: https://community.callminer.com/
  reason: customer-only-docs
  state: gated
created: '2026-08-09'
description: CallMiner is a Waltham, Massachusetts conversation intelligence and contact-center analytics company whose Eureka platform captures and analyzes omnichannel customer interactions — recorded and real-time audio, screen recordings, chat, email, surveys and video — to surface customer experience, quality management, risk and compliance, fraud and sales-effectiveness insight. The product family spans Capture (Record, Screen Record, Redact), Intelligence (Analyze, Visualize), Augmentation (Coach, RealTime) and Automation (Outreach, OmniAgent, LiveTranslate). CallMiner exposes an OAuth 2.0 protected developer API — a media/metadata Ingestion API and a Bulk Export API — hosted on regional api*.callminer.net endpoints and secured by its own IdentityServer-based identity provider at idp*.callminer.net. The API reference is published as Swagger UI on the API host itself but sits behind an interactive login, so no machine-readable contract is publicly retrievable.
image: https://images.ctfassets.net/xj0skx6m69u2/cFRNy2dkU6bRc2iRmk7tF/6f1fc904dea9217c746c0b5cfd9eaa32/Logo_CallMiner_Color.svg
layout: provider
modified: '2026-08-14'
name: CallMiner
nav: Providers
network: true
overview: 'CallMiner is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversation Intelligence, Speech Analytics, Contact Center, and Customer Experience.


  CallMiner''s developer surface includes engineering blog, support, FAQ, authentication, and 26 more developer resources.'
plans:
- name: CallMiner Plans Pricing
  plan_count: 0
  slug: callminer-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: CallMiner Rate Limits
  slug: callminer-rate-limits
scopes:
- name: CallMiner Scopes
  scope_count: 5
  slug: callminer-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 24.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 27.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callminer/callminer-2026-09-02T145006.png
security:
- kind: authentication
  name: CallMiner Authentication
  slug: callminer-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: CallMiner Domain Security
  slug: callminer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CallMiner Trust Center
  slug: callminer-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, HITRUST CSF, FISMA, PCI DSS, HIPAA
slug: callminer
tags:
- Company
- Conversation Intelligence
- Speech Analytics
- Contact Center
- Customer Experience
- Artificial Intelligence
- Analytics
- Transcription
- Quality Management
- Compliance
website: https://callminer.com/
---
