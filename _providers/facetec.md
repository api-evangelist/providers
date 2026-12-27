---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FaceTec provides 3D facial biometric technology via APIs for liveness detection, face matching, OCR, NFC and UR codes.
  name: FaceTec API
  slug: facetec-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/facetec/hosts/facetec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facetec-hosts.yml
- group: other
  href: https://artifacts.apis.io/facetec/vendors/facetec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facetec-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.facetec.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.facetec.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.facetec.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.facetec.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.facetec.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facetec
- group: auth
  href: https://artifacts.apis.io/facetec/security/facetec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facetec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facetec.com/
coverage:
  checked: '2026-10-28'
  detail: Developer portal at https://dev.facetec.com returns HTML but no machine‑readable spec.
  evidence:
  - status: 200
    url: https://dev.facetec.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: FaceTec provides 3D facial biometric technology for liveness detection, face matching, and identity verification. Their platform enables secure onboarding, fraud prevention, and user authentication across devices using video‑selfie capture, OCR, NFC and UR codes. Trusted by enterprises for billions of checks annually, FaceTec offers SDKs and APIs for developers to integrate biometric security into web, mobile and embedded applications.
layout: provider
modified: '2026-10-28'
name: FaceTec
nav: Providers
network: true
overview: 'FaceTec is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biometric, Identity Verification, Security, and SDK.


  FaceTec''s developer surface includes pricing, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 17.9
      score: 8.6
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/facetec/facetec-2026-11-03T131803.png
security:
- kind: domain-security
  name: FaceTec Domain Security
  slug: facetec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: facetec
tags:
- Biometric
- Identity Verification
- Security
- SDK
website: https://facetec.com/
---
