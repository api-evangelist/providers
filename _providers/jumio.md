---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 14
apis:
- description: Initiates and retrieves ID verification transactions. Issues a token used to start the SDK or hosted web flow, accepts callback events when the verification is complete, and exposes endpoints to retri
  name: Jumio ID Verification API
  slug: id-verification
- description: Validates supporting documents beyond government ID - utility bills, bank statements, leases, and other proof-of-address artifacts. Returns extracted structured data and an authenticity decision.
  name: Jumio Document Verification API
  slug: document-verification
- description: Selfie-driven biometric reverification of returning customers. Compares a fresh selfie against the previously enrolled face graph for the same user and returns a match decision, used for high-risk eve
  name: Jumio Authentication API
  slug: authentication
- description: Frictionless reverification flow that recognizes returning trusted users with a single selfie - no need to rescan ID. Backed by the Jumio Identity Graph and reusable identity records.
  name: Jumio selfie.DONE API
  slug: selfie-done
- description: AI-powered AML, sanctions, PEP, and adverse-media screening. Supports one-off screening calls and ongoing monitoring of enrolled identities. Returns hits, categories, and risk-score metadata to feed c
  name: Jumio Screening API (AML / Watchlist)
  slug: screening
- description: Returns enriched risk-signal data on a user (device, behavioural, network, and identity-graph signals) for layered risk scoring without requiring a full verification round-trip.
  name: Jumio Risk Signals API
  slug: risk-signals
- description: Retrieves stored transaction details, scanned documents, similarity scores, and decision audit history for an existing transaction. Used by compliance teams for regulatory recordkeeping and dispute re
  name: Jumio Retrieval API
  slug: retrieval
- baseURL: customer-configured
  baseurl_source: declared
  description: Server-to-server callback delivering verification results. Jumio POSTs the final decision and metadata to a customer-configured URL once a transaction reaches a terminal state. Customers verify the so
  name: Jumio Callback / Webhook
  slug: callback
- description: Browser-based client SDK that hosts the verification UI, captures documents and selfies, and streams them to Jumio. Initialised with a token from the ID Verification API and configured per-customer fo
  name: Jumio Web SDK
  slug: web-sdk
- description: Native iOS SDK (Swift) that captures ID, supporting documents, and selfie biometrics, with on-device pre-checks before streaming to Jumio.
  name: Jumio Mobile SDK (iOS)
  slug: mobile-sdk-ios
- description: Native Android SDK (Java/Kotlin) that captures ID, supporting documents, and selfie biometrics, with on-device pre-checks before streaming to Jumio.
  name: Jumio Mobile SDK (Android)
  slug: mobile-sdk-android
- description: React Native plugin wrapping the iOS and Android SDKs for cross-platform mobile apps.
  name: Jumio React Native Plugin
  slug: mobile-react
- description: Flutter plugin wrapping the iOS and Android SDKs for Flutter applications. MIT-licensed.
  name: Jumio Flutter Plugin
  slug: mobile-flutter
- description: Apache Cordova plugin wrapping the iOS and Android SDKs for hybrid Cordova apps.
  name: Jumio Cordova Plugin
  slug: mobile-cordova
artifact_total: 21
asyncapis:
- description: Server-to-server callback delivered by the Jumio KYX Platform once a workflow execution reaches a terminal or notable state. Jumio POSTs a JSON document to a customer-configured callback URL (set eith
  name: Jumio KYX Workflow Callback
  slug: jumio-callback-asyncapi
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Jumio/web-sdk/issues
- group: auth
  href: https://artifacts.apis.io/jumio/security/jumio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jumio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jumio/security/jumio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jumio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jumio-corporation
- group: company
  title: ''
  type: Website
  url: https://www.jumio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.jumio.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Jumio
- group: commercial
  href: https://artifacts.apis.io/jumio/plans/jumio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jumio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jumio/rate-limits/jumio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jumio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jumio/finops/jumio-finops.yml
  title: ''
  type: FinOps
  url: finops/jumio-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.jumio.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.jumio.com/feed/
- group: other
  href: https://artifacts.apis.io/jumio/compliance/jumio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jumio-compliance.yml
created: '2026-05-08'
description: Jumio operates the KYX Platform, an end-to-end AI-driven identity verification, fraud prevention, and compliance suite. Backend APIs orchestrate ID verification, document verification, biometric authentication, AML and watchlist screening, risk signals, and reusable identity (selfie.DONE). Web client and native iOS / Android / React Native / Flutter / Cordova SDKs front the platform; backend Java and .NET SDKs wrap the REST API for server-side flows.
finops:
- has_sources: true
  method: generated
  name: Jumio Finops
  primary_unit: ''
  service_category: Identity Verification
  slug: jumio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jumio.png
layout: provider
modified: '2026-05-30'
name: Jumio
nav: Providers
network: true
overview: 'Jumio is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Callback / Webhook, and 13 more. Tagged areas include KYC, Identity Verification, Biometrics, AML, and Fraud Prevention.


  The Jumio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Jumio''s developer surface includes documentation, GitHub presence, engineering blog, and 10 more developer resources.'
plans:
- name: Jumio Plans Pricing
  plan_count: 1
  slug: jumio-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Jumio Rate Limits
  slug: jumio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Jumio — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: jumio-asyncapi-spectral-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 17.9
      score: 6.6
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.07
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 40.6
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jumio/jumio-2026-06-20T183827.png
security:
- kind: domain-security
  name: Jumio Domain Security
  slug: jumio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jumio Trust Center
  slug: jumio-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: jumio
tags:
- KYC
- Identity Verification
- Biometrics
- AML
- Fraud Prevention
- KYX
website: https://www.jumio.com/
---
