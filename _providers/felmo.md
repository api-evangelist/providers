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
  href: https://artifacts.apis.io/felmo/security/felmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/felmo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://felmo.de/
- group: company
  title: ''
  type: About
  url: https://felmo.de/ueber-uns
- group: other
  title: ''
  type: Services
  url: https://felmo.de/leistungen
- group: operate
  title: ''
  type: Support
  url: https://felmo.de/haeufige-fragen
- group: commercial
  title: ''
  type: TermsOfService
  url: https://felmo.de/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://felmo.de/dataprivacy
- group: other
  title: ''
  type: Imprint
  url: https://felmo.de/imprint
- group: company
  title: ''
  type: Careers
  url: https://felmo.de/jobs
- group: company
  title: ''
  type: LinkedIn
  url: https://de.linkedin.com/company/felmo-gmbh
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/felmo.de/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/felmogram/
- group: commercial
  href: https://artifacts.apis.io/felmo/terms/felmo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/felmo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/felmo/privacy/felmo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/felmo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/felmo/eligibility/felmo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/felmo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/felmo/data-license/felmo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/felmo-data-license.yml
created: '2026-07-17'
description: felmo (felmo GmbH) is a mobile veterinary practice (mobile Tierarztpraxis) headquartered in Berlin, Germany that brings licensed veterinarians directly to pet owners' homes for dogs and cats. Founded in 2019 by CEO Philip Trockels, felmo operates across Berlin, Hamburg, Munich, Cologne, Frankfurt, Stuttgart, Düsseldorf and 25+ additional German cities, and has treated 300,000+ animals with 8,000+ home visits per month via 140+ mobile vets. Services include preventive care and consultations, examinations and diagnostics, laboratory and imaging, surgical procedures (including a fully-equipped mobile operating vehicle / OP-Wagen), dental medicine and holistic pet care, billed per the German veterinary fee schedule (GOT). Customers book appointments, access medical records and lab results, receive reminders, and message support through the felmo iOS and Android app. felmo is backed by HV Capital and additional venture investors. No public developer API or documentation surface was
  found during enrichment; this profile captures the company's public identity and web properties.
image: https://felmo.de/asset/images/og.webp
layout: provider
modified: '2026-07-19'
name: Felmo
nav: Providers
network: true
overview: 'Felmo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Veterinary, Consumer, and Pet Care.


  Felmo''s developer surface includes support and 15 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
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
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/felmo/felmo-2026-07-25T214333.png
security:
- kind: domain-security
  name: Felmo Domain Security
  slug: felmo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: felmo
tags:
- Company
- Healthcare
- Veterinary
- Consumer
- Pet Care
- Mobile Health
- Germany
website: https://felmo.de/
---
