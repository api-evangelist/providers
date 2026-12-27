---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://eus-api.au10tixservices.com
  baseurl_source: declared
  description: Orchestrates identity verification workflows (the Back Office Server, "BOS"). Creates a verification session/workflow, accepts document and selfie media, and returns a unique session/document identifi
  name: AU10TIX Identity Verification API
  slug: au10tix-identity-verification-api
- baseURL: https://eus-api.au10tixservices.com
  baseurl_source: declared
  description: Authenticates government-issued ID documents (passports, driver's licenses, national ID cards) using document structure checks, data integrity validation, and digital forensic analysis, returning extr
  name: AU10TIX Document Authentication API
  slug: au10tix-document-authentication-api
- baseURL: https://eus-api.au10tixservices.com
  baseurl_source: declared
  description: Compares a captured selfie against the portrait on a verified ID document (1:1 face match) and performs passive/active liveness and deepfake detection to confirm a genuine, present person.
  name: AU10TIX Face Comparison & Liveness API
  slug: au10tix-face-liveness-api
- baseURL: https://eus-api.au10tixservices.com
  baseurl_source: declared
  description: Retrieves the structured result of a verification session by its session/document identifier (polling with retry/backoff), returning the verification status (e.g. VERIFIED, FAILED, REVIEW) and the con
  name: AU10TIX Results API
  slug: au10tix-results-api
- baseURL: https://eus-api.au10tixservices.com
  baseurl_source: declared
  description: Pushes verification decisions to a customer-registered callback URL the moment a workflow reaches a terminal state, removing the need to poll for status. Payload schemas are documented in AU10TIX's au
  name: AU10TIX Webhooks API
  slug: au10tix-webhooks-api
artifact_total: 11
collections:
- collection_type: open
  name: AU10TIX API
  slug: open-au10tix
common:
- group: auth
  href: https://artifacts.apis.io/au10tix/security/au10tix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/au10tix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/au10tix/authentication/au10tix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/au10tix-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/au10tix
- group: company
  title: ''
  type: Website
  url: https://www.au10tix.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.au10tix.com/products/platform/
- group: commercial
  href: https://artifacts.apis.io/au10tix/plans/au10tix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/au10tix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/au10tix/rate-limits/au10tix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/au10tix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/au10tix/finops/au10tix-finops.yml
  title: ''
  type: FinOps
  url: finops/au10tix-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.au10tix.com/blog/
created: '2026-06-25'
description: AU10TIX is an identity verification and document authentication provider delivering KYC, document analysis, biometric face comparison, liveness, and fraud detection through a single REST API (the Back Office Server, "BOS") and web/mobile SDKs. The platform orchestrates verification workflows/sessions, returns structured results, and notifies clients via webhooks.
finops:
- has_sources: true
  method: generated
  name: AU10TIX Finops
  primary_unit: ''
  service_category: Identity and Fraud
  slug: au10tix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/au10tix.png
layout: provider
modified: '2026-06-25'
name: AU10TIX
nav: Providers
network: true
overview: 'AU10TIX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Identity Verification API, Document Authentication API, Face Comparison & Liveness API, and 2 more. Tagged areas include Identity Verification, Document Authentication, KYC, Biometrics, and Fraud Prevention.


  AU10TIX''s developer surface includes authentication, documentation, engineering blog, and 6 more developer resources.'
plans:
- name: AU10TIX Plans Pricing
  plan_count: 1
  slug: au10tix-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: AU10TIX Rate Limits
  slug: au10tix-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 17.9
      score: 7.5
      weight: 0.15
    base: 23.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 39.3
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/au10tix/au10tix-2026-07-25T201647.png
security:
- kind: authentication
  name: AU10TIX Authentication
  slug: au10tix-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AU10TIX Domain Security
  slug: au10tix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: au10tix
tags:
- Identity Verification
- Document Authentication
- KYC
- Biometrics
- Fraud Prevention
website: https://www.au10tix.com
---
