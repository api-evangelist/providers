---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Veriff Agentic Access
  operation_count: 13
  slug: veriff-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 15
apis:
- description: Uploads document images, selfies, and supporting media to a session and lists the media already attached. Used by custom flows that do not embed the Veriff SDK and capture media themselves.
  name: Veriff Media API
  slug: media
- description: Retrieves the final verification decision for a submitted session - status (approved, declined, resubmission, expired), reason, code, person data extracted from the document, and risk metadata. Availa
  name: Veriff Decisions API
  slug: decisions
- description: Lists individual attempts within a session - useful when a session results in resubmission. Each attempt carries its own captured media and reason metadata.
  name: Veriff Attempts API
  slug: attempts
- description: Retrieves the person record extracted from a session decision - structured fields (first name, last name, date of birth, document number, nationality) and document metadata used for downstream KYC and
  name: Veriff Persons API
  slug: persons
- description: Runs and retrieves PEP, sanctions, adverse-media, and ongoing-monitoring screening tied to a verification session or to a stand-alone identity payload.
  name: Veriff Watchlist Screening API
  slug: watchlist-screening
- description: Server-to-server delivery of decision and event notifications. Veriff signs each payload via the customer's shared secret using the X-HMAC-SIGNATURE header so receivers can verify authenticity. Custom
  name: Veriff Webhook Delivery
  slug: webhooks
- description: Browser-based capture experience that embeds verification inside the customer's site (InContext) or runs as a Veriff-hosted page. Requires a session token issued by the Sessions API.
  name: Veriff Web (InContext / Hosted) SDK
  slug: web-sdk
- description: Native iOS SDK that drives capture and streams media to Veriff. Initialised with a session URL.
  name: Veriff iOS SDK
  slug: ios-sdk
- description: Native Android SDK for capture and media upload. Initialised with a session URL from the Sessions API.
  name: Veriff Android SDK
  slug: android-sdk
- baseURL: https://stationapi.veriff.com/v1
  baseurl_source: declared
  description: The Attempts API from Veriff — 2 operation(s) for attempts.
  name: Veriff Attempts API
  phrasing_intents:
  - id: getSessionsBySessionIdAttempts
    intent: List attempt IDs for a session
    question: Which verification attempts were made on a session?
  - id: getAttemptsByAttemptIdMedia
    intent: Get media for a verification attempt
    question: What media did a candidate submit in a verification attempt?
  phrasing_ops: 2
  slug: veriff-attempts-api
- baseURL: https://stationapi.veriff.com/v1
  baseurl_source: declared
  description: The Decisions API from Veriff — 1 operation(s) for decisions.
  name: Veriff Decisions API
  phrasing_intents:
  - id: getSessionsBySessionIdDecision
    intent: Get a session's verification decision
    question: Did a specific identity verification session pass?
  phrasing_ops: 1
  slug: veriff-decisions-api
- baseURL: https://stationapi.veriff.com/v1
  baseurl_source: declared
  description: The Media API from Veriff — 2 operation(s) for media.
  name: Veriff Media API
  phrasing_intents:
  - id: postSessionsBySessionIdMedia
    intent: Submit documents and biometrics to a session
    question: How do I upload identity documents and a live photo to a verification session?
  - id: getSessionsBySessionIdMedia
    intent: List media attached to a session
    question: What documents and biometric media have been submitted to a session?
  - id: getMediaByMediaId
    intent: Download a media file
    question: How do I download a specific media file from a session?
  phrasing_ops: 3
  slug: veriff-media-api
- baseURL: https://stationapi.veriff.com/v1
  baseurl_source: declared
  description: The Persons API from Veriff — 1 operation(s) for persons.
  name: Veriff Persons API
  phrasing_intents:
  - id: getSessionsBySessionIdPerson
    intent: Get the person extracted from a session
    question: What name and ID number were extracted from a completed session?
  phrasing_ops: 1
  slug: veriff-persons-api
- baseURL: https://stationapi.veriff.com/v1
  baseurl_source: declared
  description: The Sessions API from Veriff — 4 operation(s) for sessions.
  name: Veriff Sessions API
  phrasing_intents:
  - id: postSessions
    intent: Start a verification session
    question: How do I start a new identity verification session?
  - id: patchSessionsBySessionId
    intent: Update a verification session's status
    question: How do I mark a verification session as submitted?
  - id: deleteSessionsBySessionId
    intent: Delete a test verification session
    question: Can I delete a verification session I created for testing?
  - id: postSessionsBySessionIdCollectedData
    intent: Upload supplementary data for a session
    question: How do I upload extra documents a user collected during verification?
  - id: postSessionsValidateRegistry
    intent: Create a session and validate registry data
    question: Can I create a session and check national ID registry data at the same time?
  phrasing_ops: 5
  slug: veriff-sessions-api
- baseURL: https://stationapi.veriff.com/v1
  baseurl_source: declared
  description: The Watchlist API from Veriff — 1 operation(s) for watchlist.
  name: Veriff Watchlist API
  phrasing_intents:
  - id: getSessionsBySessionIdWatchlistScreening
    intent: Get PEP and sanctions screening results for a session
    question: Did the person on a session match any PEP or sanctions list?
  phrasing_ops: 1
  slug: veriff-watchlist-api
artifact_total: 30
collections:
- collection_type: open
  name: Veriff Public Attempts API
  slug: open-veriff-attempts-api
- collection_type: open
  name: Veriff Public Attempts Decisions API
  slug: open-veriff-decisions-api
- collection_type: open
  name: Veriff Public Attempts Media API
  slug: open-veriff-media-api
- collection_type: open
  name: Veriff Public Attempts Persons API
  slug: open-veriff-persons-api
- collection_type: open
  name: Veriff Public Attempts Sessions API
  slug: open-veriff-sessions-api
- collection_type: open
  name: Veriff Public Attempts Watchlist API
  slug: open-veriff-watchlist-api
- collection_type: open
  name: Veriff Public API
  slug: open-veriff
common:
- group: other
  href: https://artifacts.apis.io/veriff/capabilities/veriff-capability-edges.yml
  title: Veriff Business Capability Map
  type: CapabilityMap
  url: capabilities/veriff-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.veriff.com/press
- group: agent
  href: https://artifacts.apis.io/veriff/agentic-access/veriff-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veriff-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/veriff/security/veriff-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veriff-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veriff/security/veriff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veriff-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/veriff/authentication/veriff-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veriff-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veriff
- group: company
  title: ''
  type: Website
  url: https://www.veriff.com/
- group: docs
  title: ''
  type: Documentation
  url: https://devdocs.veriff.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Veriff
- group: commercial
  href: https://artifacts.apis.io/veriff/plans/veriff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veriff-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/veriff/rate-limits/veriff-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veriff-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veriff/finops/veriff-finops.yml
  title: ''
  type: FinOps
  url: finops/veriff-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.veriff.com/feed
created: '2026-05-08'
description: Veriff is an AI-driven identity verification platform offering document, biometric, age, and proof-of-address verification, plus PEP/sanctions screening, ongoing monitoring, and Identity Fraud Protection. The Veriff Public API exposes session creation, media upload, decisions, attempts, watchlist screening, persons, and webhook delivery, with web and mobile SDKs hosting the capture experience.
finops:
- has_sources: true
  method: generated
  name: Veriff Finops
  primary_unit: ''
  service_category: Identity Verification
  slug: veriff-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/veriff.png
layout: provider
modified: '2026-10-06'
name: Veriff
nav: Providers
network: true
overview: 'Veriff is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including Attempts API, Decisions API, Media API, and 12 more. Tagged areas include KYC, Identity Verification, Biometrics, Fraud Prevention, and AML.


  The Veriff catalog on APIs.io includes 1 Spectral governance ruleset.


  Veriff''s developer surface includes engineering blog, authentication, documentation, GitHub presence, and 10 more developer resources.'
plans:
- name: Veriff Plans Pricing
  plan_count: 6
  slug: veriff-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Veriff Rate Limits
  slug: veriff-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Veriff API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: veriff-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 17.9
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/veriff/veriff-2026-06-20T200925.png
security:
- kind: authentication
  name: Veriff Authentication
  slug: veriff-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Veriff Domain Security
  slug: veriff-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Veriff Vulnerability Disclosure
  slug: veriff-vulnerability-disclosure
  summary_line: no policy recorded
slug: veriff
tags:
- KYC
- Identity Verification
- Biometrics
- Fraud Prevention
- AML
- Software-as-a-Service
website: https://www.veriff.com/
---
