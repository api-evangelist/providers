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
  href: https://artifacts.apis.io/praxipal/security/praxipal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praxipal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://praxipal.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://praxipal.com/datenschutz
- group: operate
  title: ''
  type: Support
  url: https://praxipal.com/kontakt
- group: other
  href: https://artifacts.apis.io/praxipal/privacy/praxipal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/praxipal-privacy-policy.yml
created: '2026-07-17'
description: PraxiPal GmbH (Berlin, Germany) builds Luna, an AI voice receptionist for medical, dental, therapeutic, and veterinary practices. Luna answers incoming phone calls 24/7, handles patient questions, books and reschedules appointments, and processes prescription requests autonomously, integrating directly with 40+ German practice-management systems (PVS) such as CGM MEDISTAR, tomedo, charly by solutio, DAMPSOFT, and DENSoffice. It operates in a GDPR-compliant manner on European servers with medical-confidentiality safeguards under German law. PraxiPal is backed by HV Capital. No public API, developer portal, or SDK is currently published; this profile tracks the company as an API Evangelist network lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/praxipal.png
layout: provider
modified: '2026-07-20'
name: PraxiPal
nav: Providers
network: true
overview: 'PraxiPal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Voice AI, and Conversational AI.


  PraxiPal''s developer surface includes support and 4 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 12.1
      score: 7.0
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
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
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/praxipal/praxipal-2026-09-02T151900.png
security:
- kind: domain-security
  name: PraxiPal Domain Security
  slug: praxipal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: praxipal
tags:
- Company
- Healthcare
- Artificial Intelligence
- Voice AI
- Conversational AI
- Medical Practice Management
- Appointment Scheduling
- Germany
website: https://praxipal.com
---
