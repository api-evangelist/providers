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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/lanch/security/lanch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lanch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lanch.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lanch.com/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lanch.com/agb
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.lanch.com/impressum
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.lanch.com/auftragsverarbeitungsvertrag
- group: company
  title: ''
  type: Careers
  url: https://lanch.jobs.personio.de/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lanch/
- group: agent
  href: https://artifacts.apis.io/lanch/well-known/lanch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lanch-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lanch/llms/lanch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lanch-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lanch/terms/lanch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lanch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lanch/privacy/lanch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lanch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lanch/eligibility/lanch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lanch-eligibility.yml
created: '2026-07-17'
description: LANCH GmbH is a Berlin-based food-tech startup that builds creator-led virtual restaurant brands for the delivery market. Founded by Nono Konopka and Jonas Meynert and headquartered at Schoenhauser Allee 180 in Berlin, LANCH develops food brands together with German influencers, musicians and athletes, then scales them through franchise partners and ghost-kitchen partners operating out of existing restaurant kitchens. Its two flagship brands are Loco Chicken (halal-certified wings, filets, burgers and chicken-and-waffle creations) and Happy Slice (hand-pulled pinsa-dough pizza, dips and cookies), both distributed through delivery marketplaces including Wolt, Lieferando and Uber Eats. The company is backed by HV Capital and Felix Capital alongside founders of FlixBus, Gorillas, Flaschenpost, Glovo, Foodspring, Foodora, Honest Food and Finleap. LANCH publishes a marketing and partner-recruitment website only; as of this enrichment pass it exposes no public developer portal, API
  documentation, machine-readable API specification or SDK surface.
image: https://cdn.prod.website-files.com/65df5b96f5558ae052ff6d25/65e8c44ae66ecf909e52b509_Webclip.png
layout: provider
modified: '2026-07-19'
name: Lanch
nav: Providers
network: true
overview: Lanch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food, Food Tech, and Food Delivery.
random_paper: 38
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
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
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lanch/lanch-2026-07-25T224453.png
security:
- kind: domain-security
  name: Lanch Domain Security
  slug: lanch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lanch
tags:
- Company
- Consumer
- Food
- Food Tech
- Food Delivery
- Restaurant
- Franchise
- Ghost Kitchen
- Creator Economy
- Germany
website: https://www.lanch.com/
---
