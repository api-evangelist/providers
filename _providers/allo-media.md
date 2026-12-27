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
  band: agent-ready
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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Read-only REST API over calls that have finished processing on the Allo-Media platform — transcription, redaction, analysis and tagging complete. Three operations: list calls with date/status filters '
  name: Allo-Media Activate API
  slug: allo-media-activate-api
- description: Real-time transcription of live human-to-human conversations over a WebSocket (Phoenix Channels). A client joins a conversation, streams binary audio chunks, and receives interim and final decoded seg
  name: Allo-Media Stream API for Humans
  slug: allo-media-stream-api-humans
- description: Real-time speech recognition for voicebots and IVR (human-to-bot), offered over either MRCP or WebSocket, with regex-based grammars constraining expected input. Documents its own input/output model, g
  name: Allo-Media Stream API for Voicebots
  slug: allo-media-stream-api-voicebots
- description: First-party browser JavaScript that performs dynamic number insertion so an inbound phone call can be attributed back to a web session — the mechanism behind the Vocal Cookie lead-attribution product.
  name: Allo-Media Hermes Call Tracking
  slug: allo-media-hermes
artifact_total: 12
asyncapis:
- description: ''
  name: Allo Media Events
  slug: allo-media-events
common:
- group: company
  title: ''
  type: Website
  url: https://uh.live/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.allo-media.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.allo-media.net/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.allo-media.net/activate-api/rest/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.allo-media.net/activate-api/rest/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://uh.live/en/contact/
- group: company
  title: ''
  type: Blog
  url: https://uh.live/en/articles/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allo-media
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/uhlive
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.allo-media.net/products-description/roadmap/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uh.live/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.allo-media.net/activate-api/rest/older-version/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uh.live/en/legal-notices/
- group: build
  title: ''
  type: Integrations
  url: https://docs.allo-media.net/integrations/
- group: auth
  href: https://artifacts.apis.io/allo-media/authentication/allo-media-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allo-media-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allo-media/scopes/allo-media-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allo-media-scopes.yml
- group: other
  href: https://artifacts.apis.io/allo-media/well-known/allo-media-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/allo-media-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/allo-media/conventions/allo-media-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allo-media-conventions.yml
- group: design
  href: https://artifacts.apis.io/allo-media/errors/allo-media-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/allo-media-error-codes.yml
- group: design
  href: https://artifacts.apis.io/allo-media/lifecycle/allo-media-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allo-media-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/allo-media/changelog/allo-media-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/allo-media-changelog.yml
- group: operate
  href: https://artifacts.apis.io/allo-media/rate-limits/allo-media-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/allo-media-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/allo-media/plans/allo-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allo-media-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allo-media/data-model/allo-media-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allo-media-data-model.yml
- group: design
  href: https://artifacts.apis.io/allo-media/components/allo-media-components.yml
  title: ''
  type: Components
  url: components/allo-media-components.yml
- group: design
  href: https://artifacts.apis.io/allo-media/conformance/allo-media-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allo-media-conformance.yml
- group: design
  href: https://artifacts.apis.io/allo-media/asyncapi/allo-media-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/allo-media-events.yml
- group: build
  href: https://artifacts.apis.io/allo-media/packages/allo-media-packages.yml
  title: ''
  type: Packages
  url: packages/allo-media-packages.yml
- group: build
  href: https://artifacts.apis.io/allo-media/packages/allo-media-packages.yml
  title: ''
  type: SDKs
  url: packages/allo-media-packages.yml
- group: agent
  href: https://artifacts.apis.io/allo-media/llms/allo-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allo-media-llms.txt
- group: agent
  href: https://artifacts.apis.io/allo-media/well-known/allo-media-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allo-media-well-known.yml
- group: auth
  title: ''
  type: SecurityTxt
  url: https://uh.live/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/allo-media/security/allo-media-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allo-media-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://uh.live/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/allo-media/security/allo-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allo-media-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/allo-media/terms/allo-media-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allo-media-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/allo-media/data-license/allo-media-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allo-media-data-license.yml
created: '2026-08-17'
description: 'Allo-Media, which now trades as uh!ive, is a French conversational-voice-AI company that transcribes and analyses telephone conversations in real time and in batch. Its platform pairs speech-to-text tuned for 8kHz telephony with named entity recognition and redaction, speech analytics (intent, emotion and compliance tagging) and call tracking, hosted in France. Developers integrate through four surfaces: a read-only Activate REST API over processed calls and their transcripts, a WebSocket Stream API for live human-to-human conversations, an MRCP/WebSocket Stream API for voicebots, and a browser call-tracking script (Hermes), plus SFTP batch ingestion (JUpload) and an HMAC-signed webhook. Authentication is OAuth 2.0 client_credentials against a Keycloak realm; credentials are issued by an account manager rather than self-service.'
finops:
- has_sources: true
  method: derived
  name: Allo-Media Finops
  primary_unit: ''
  service_category: ''
  slug: allo-media-finops
  template: true
image: https://avatars.githubusercontent.com/u/30897478?v=4
layout: provider
modified: '2026-08-17'
name: Allo-Media
nav: Providers
network: true
overview: 'Allo-Media is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Data, Speech Recognition, Speech-to-Text, and Conversation Intelligence.


  The Allo-Media catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Allo-Media''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 30 more developer resources.'
plans:
- name: Allo-Media Plans Pricing
  plan_count: 0
  slug: allo-media-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: Allo-Media Rate Limits
  slug: allo-media-rate-limits
scopes:
- name: Allo-Media Scopes
  scope_count: 19
  slug: allo-media-scopes
  summary_line: 19 scopes · clientCredentials/authorizationCode/deviceCode/password/refreshToken/tokenExchange/jwtBearer/uma/ciba
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.96
      facet: regulatory
      mean: 17.9
      score: 37.6
      weight: 0.15
    base: 47.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.5
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 89.3
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 50.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allo-media/allo-media-2026-09-02T144117.png
security:
- kind: authentication
  name: Allo-Media Authentication
  slug: allo-media-authentication
  summary_line: oauth2/openIdConnect/http · 5 schemes
- kind: domain-security
  name: Allo-Media Domain Security
  slug: allo-media-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Allo-Media Vulnerability Disclosure
  slug: allo-media-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: allo-media
tags:
- Company
- Ai Data
- Speech Recognition
- Speech-to-Text
- Conversation Intelligence
- Call Tracking
- Voice AI
- Natural Language Processing
- Call Analytics
- Contact Center
- Speech Analytics
- Transcription
- France
website: https://uh.live/en/
---
