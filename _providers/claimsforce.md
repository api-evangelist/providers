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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/claimsforce/security/claimsforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claimsforce-domain-security.yml
- group: design
  href: https://artifacts.apis.io/claimsforce/conformance/claimsforce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/claimsforce-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.claimsforce.com/iso-iec-27001-zertifikat
- group: agent
  href: https://artifacts.apis.io/claimsforce/llms/claimsforce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/claimsforce-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.claimsforce.com/datenschutz
- group: start
  title: ''
  type: Login
  url: https://web.claimsforce.com/login
- group: company
  title: ''
  type: Website
  url: https://www.claimsforce.com
- group: other
  href: https://artifacts.apis.io/claimsforce/privacy/claimsforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/claimsforce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/claimsforce/compliance/claimsforce-compliance.yml
  title: ''
  type: Attestations
  url: compliance/claimsforce-compliance.yml
created: '2026-07-17'
description: claimsforce GmbH is a Hamburg-based insurtech building AI-powered software for property and casualty claims management and underwriting. Its platform helps insurers, loss-adjusting and expert organizations, and independent adjusters digitize the end-to-end claims process - automating report and calculation generation, enabling video-based remote case assessment, optimizing adjuster disposition and route planning to cut travel time, and surfacing real-time analytics for claims handling and risk management. Named customers include Zurich Gruppe Deutschland, HanseMerkur, Concordia, Crawford, Sedgwick and Die Regulierer. The product is a private, login-only SaaS with no public API or developer portal as of July 2026. The company is ISO/IEC 27001:2022 certified (TUV Rheinland) and backed by Point Nine.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/claimsforce.png
layout: provider
modified: '2026-07-18'
name: claimsforce
nav: Providers
network: true
overview: claimsforce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Claims Management, and Underwriting.
random_paper: 0
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 16.6
      score: 14.7
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 14.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/claimsforce/claimsforce-2026-07-25T205452.png
security:
- kind: domain-security
  name: claimsforce Domain Security
  slug: claimsforce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: claimsforce
tags:
- Company
- Insurance
- Insurtech
- Claims Management
- Underwriting
- Risk Management
- Software-as-a-Service
- Germany
website: https://www.claimsforce.com
---
