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
  href: https://artifacts.apis.io/carebridge/security/carebridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carebridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carebridgehealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carebridgehealth.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.carebridgehealth.com/contact
- group: other
  href: https://artifacts.apis.io/carebridge/privacy/carebridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carebridge-privacy-policy.yml
created: '2026-07-17'
description: 'CareBridge is a home and community-based healthcare company that delivers 24/7 virtual and in-home care coordination to high-risk, largely Medicaid populations on behalf of health plans. Its interdisciplinary care teams address members'' physical, behavioral, and social health needs, and the company operates three core service lines: 24/7 member support, decision support (durable medical equipment and technology provisioning), and Electronic Visit Verification (EVV) technology used by state Medicaid programs and managed-care organizations. Headquartered in Nashville, Tennessee, CareBridge was surfaced as a portfolio company of GV. As of this enrichment pass the company publishes no public developer portal, API documentation, OpenAPI/AsyncAPI specification, SDKs, or /.well-known discovery surface; this profile therefore captures its public identity and domain-security posture only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carebridge.png
layout: provider
modified: '2026-07-18'
name: CareBridge *
nav: Providers
network: true
overview: 'CareBridge * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Home Care, and Care Coordination.


  CareBridge *''s developer surface includes support and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.5
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carebridge/carebridge-2026-07-25T204527.png
security:
- kind: domain-security
  name: CareBridge * Domain Security
  slug: carebridge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carebridge
tags:
- Company
- Life Sciences
- Healthcare
- Home Care
- Care Coordination
- Electronic Visit Verification
- Medicaid
- Managed Care
website: https://www.carebridgehealth.com
---
