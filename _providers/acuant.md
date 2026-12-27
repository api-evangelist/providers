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
  - '{''url'': ''https://www.acuant.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.gbg.com/en-us/ — a different registrable domain (acuant.com -> gbg.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Acuant Agentic Access
  operation_count: 21
  slug: acuant-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 4
apis:
- description: REST API for document identity verification. Supports creating document transactions, uploading multi-spectral images, extracting data fields, and retrieving authentication results for over 3,400 glob
  name: Acuant AssureID Connect API
  slug: assureid-connect
- description: 'Face recognition and matching API that compares two facial images and returns a match score. Used alongside document verification to confirm the person presenting an ID matches a live selfie capture. '
  name: Acuant FRM Face Recognition API
  slug: frm
- description: Liveness detection API that evaluates a selfie image for presentation attacks including printed photos, masks, deepfakes, and face-swap attacks. Returns LivenessAssessment (Live, NotLive, PoorQuality,
  name: Acuant Passive Liveness API
  slug: passive-liveness
- description: Acuant Cloud Authentication Service (ACAS) provides authentication token management for initializing and authorizing SDK and API sessions. Supports Basic Auth (Base64) credential exchange and bearer t
  name: Acuant ACAS (Cloud Authentication Service) API
  slug: acas
- description: Digital identity trust API derived from Acuant's acquisition of Ozone from Mount Airy Group. Provides additional identity intelligence and trust scoring layered on top of document and biometric verifi
  name: Acuant Ozone API
  slug: ozone
- baseURL: https://us.acas.acuant.net
  baseurl_source: contract
  description: Token issuance and validation
  name: Acuant Authentication API
  slug: acuant-authentication-api
- baseURL: https://services.assureid.net
  baseurl_source: declared
  description: Submit and retrieve contactless chip data
  name: Acuant Chip Data API
  slug: acuant-chip-data-api
- baseURL: https://services.assureid.net
  baseurl_source: declared
  description: Upload and retrieve extracted document data
  name: Acuant Document Data API
  slug: acuant-document-data-api
- baseURL: https://services.assureid.net
  baseurl_source: declared
  description: Create and manage document processing sessions
  name: Acuant Document Instances API
  slug: acuant-document-instances-api
- baseURL: https://services.assureid.net
  baseurl_source: declared
  description: Submit and retrieve document images
  name: Acuant Images API
  slug: acuant-images-api
- baseURL: https://us.passlive.acuant.net
  baseurl_source: contract
  description: Passive liveness detection operations
  name: Acuant Liveness API
  slug: acuant-liveness-api
- baseURL: https://services.assureid.net
  baseurl_source: declared
  description: Supported document types, subscriptions, logs
  name: Acuant Metadata API
  slug: acuant-metadata-api
- baseURL: https://services.assureid.net
  baseurl_source: declared
  description: The Operations for Checking the Status of the Service API from Acuant — 1 operation(s) for operations for checking the status of the service.
  name: Acuant Operations for Checking the Status of the Service API
  slug: acuant-operations-for-checking-the-status-of-the-service-api
- baseURL: https://services.assureid.net
  baseurl_source: declared
  description: The Operations for Facial Matching API from Acuant — 1 operation(s) for operations for facial matching.
  name: Acuant Operations for Facial Matching API
  slug: acuant-operations-for-facial-matching-api
- baseURL: https://services.assureid.net
  baseurl_source: declared
  description: The Health Check API from Acuant — 2 operation(s) for health check.
  name: Acuant Health Check API
  slug: acuant-health-check-api
artifact_total: 37
collections:
- collection_type: open
  name: Acuant ACAS (Cloud Service) Authentication API
  slug: open-acuant-authentication-api
- collection_type: open
  name: Acuant ACAS (Cloud Service) Authentication Chip Data API
  slug: open-acuant-chip-data-api
- collection_type: open
  name: Acuant ACAS (Cloud Service) Authentication Document Data API
  slug: open-acuant-document-data-api
- collection_type: open
  name: Acuant ACAS (Cloud Service) Authentication Document Instances API
  slug: open-acuant-document-instances-api
- collection_type: open
  name: Acuant ACAS (Cloud Service) Authentication Face Match API
  slug: open-acuant-face-match-api
- collection_type: open
  name: Acuant ACAS (Cloud Service) Authentication Images API
  slug: open-acuant-images-api
- collection_type: open
  name: Acuant ACAS (Cloud Service) Authentication Liveness API
  slug: open-acuant-liveness-api
- collection_type: open
  name: Acuant ACAS (Cloud Service) Authentication Metadata API
  slug: open-acuant-metadata-api
common:
- group: other
  href: https://artifacts.apis.io/acuant/capabilities/acuant-capability-edges.yml
  title: Acuant Business Capability Map
  type: CapabilityMap
  url: capabilities/acuant-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acuant/agentic-access/acuant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acuant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acuant/security/acuant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acuant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acuant/authentication/acuant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acuant-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.acuant.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.acuant.com/integrations/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Acuant
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acuant
- group: company
  title: ''
  type: Blog
  url: https://www.acuant.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://store.acuant.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.acuant.net/
- group: operate
  title: ''
  type: Support
  url: https://support.acuant.com
- group: other
  title: ''
  type: X
  url: https://x.com/acuantcorp
- group: commercial
  href: https://artifacts.apis.io/acuant/plans/acuant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acuant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acuant/rate-limits/acuant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acuant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acuant/finops/acuant-finops.yml
  title: ''
  type: FinOps
  url: finops/acuant-finops.yml
created: '2026-06-13'
description: Acuant is an identity verification and document authentication platform offering REST APIs and SDKs for ID capture, document authentication, biometric face matching, and passive liveness detection. Originally founded in 1999 as Card Scanning Solutions and acquired by GB Group plc (GBG) in 2021, Acuant's services support AML, KYC, and identity proofing workflows across financial services, healthcare, hospitality, and government sectors. Core APIs include AssureID Connect for document processing, FRM for facial recognition and face matching, Passive Liveness for presentation attack detection, ACAS for cloud authentication, and Ozone for digital identity trust. SDKs are available for iOS, Android, and JavaScript web applications.
examples:
- key_count: 4
  name: Acuant Create Document Instance Example
  slug: acuant-create-document-instance-example
- key_count: 4
  name: Acuant Face Match Example
  slug: acuant-face-match-example
- key_count: 4
  name: Acuant Passive Liveness Example
  slug: acuant-passive-liveness-example
finops:
- has_sources: false
  method: generated
  name: Acuant Finops
  primary_unit: ''
  service_category: ''
  slug: acuant-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acuant.png
json_schemas:
- name: Acuant Document
  property_count: 5
  slug: acuant-document
- name: Acuant Face Match Result
  property_count: 5
  slug: acuant-face-match-result
- name: Acuant Liveness Result
  property_count: 5
  slug: acuant-liveness-result
jsonld:
- class_count: 13
  name: Acuant Context
  property_count: 25
  slug: acuant-context
layout: provider
modified: '2026-06-13'
name: Acuant
nav: Providers
network: true
overview: 'Acuant publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Authentication API, Chip Data API, Document Data API, and 12 more. Tagged areas include Identity Verification, Document Authentication, Biometrics, Face Matching, and Liveness Detection.


  The Acuant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Acuant''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 11 more developer resources.'
plans:
- name: Acuant Plans Pricing
  plan_count: 5
  slug: acuant-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Acuant Rate Limits
  slug: acuant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Acuant — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: acuant-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.88
      facet: regulatory
      mean: 17.9
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.93
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 62.0
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 70.0
      derived: 0
      marker_coverage: 30.0
      total: 10
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acuant/acuant-2026-06-20T164341.png
security:
- kind: authentication
  name: Acuant Authentication
  slug: acuant-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Acuant Domain Security
  slug: acuant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acuant
tags:
- Identity Verification
- Document Authentication
- Biometrics
- Face Matching
- Liveness Detection
- KYC
- AML
- ID Capture
website: https://www.acuant.com
---
