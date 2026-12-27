---
access_model:
  confidence: low
  label: Enterprise (free trial)
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Flagship REST API for end-to-end document AI — OCR, classification, extraction, conversion (JSON/XML/PDF/CSV/XLSX/UBL), verification, fraud detection, anonymization. API-key auth.
  name: Klippa DocHorizon (Doxis AI.dp) API
  slug: dochorizon
- description: REST API specifically for parsing receipts, invoices and bank statements. Returns structured JSON with line items, taxes, totals.
  name: Klippa Financial Document API (Receipts / Invoices)
  slug: financial
- description: REST API and SDKs for ID document verification, passport verification, face match and liveness detection.
  name: Klippa Identity Verification (KIV) API
  slug: identity
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/klippa/security/klippa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/klippa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/klippa/security/klippa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klippa-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/klippa-ai
- group: company
  title: ''
  type: Website
  url: https://www.klippa.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.klippa.com/en/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/klippa-app
- group: commercial
  href: https://artifacts.apis.io/klippa/plans/klippa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klippa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/klippa/rate-limits/klippa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/klippa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/klippa/finops/klippa-finops.yml
  title: ''
  type: FinOps
  url: finops/klippa-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.klippa.com/en/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.klippa.com/en/blog/
created: '2026-05-08'
description: Klippa is a document AI platform whose flagship product, DocHorizon (rebranded as Doxis AI.dp following the SER acquisition), provides OCR, document classification, conversion, verification, fraud detection and anonymization for 50+ document types. Klippa also publishes dedicated APIs for receipts, invoices, IDs/passports and expense management. EU-hosted, GDPR / ISO 27001 certified.
finops:
- has_sources: true
  method: generated
  name: Klippa Finops
  primary_unit: document / verification
  service_category: Document AI
  slug: klippa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/klippa.png
layout: provider
modified: '2026-05-08'
name: Klippa
nav: Providers
network: true
overview: 'Klippa is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Document AI, Intelligent Document Processing, OCR, and Verification.


  Klippa''s developer surface includes pricing, GitHub presence, engineering blog, and 8 more developer resources.'
plans:
- name: Klippa Plans Pricing
  plan_count: 5
  slug: klippa-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Klippa Rate Limits
  slug: klippa-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 14.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klippa/klippa-2026-06-20T184105.png
security:
- kind: domain-security
  name: Klippa Domain Security
  slug: klippa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Klippa Vulnerability Disclosure
  slug: klippa-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: klippa
tags:
- Artificial Intelligence
- Document AI
- Intelligent Document Processing
- OCR
- Verification
- GDPR
- EU
website: https://www.klippa.com/
---
