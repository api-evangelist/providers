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
- group: company
  title: ''
  type: Website
  url: https://medefer.com
- group: company
  title: ''
  type: Blog
  url: https://medefer.com/knowledge-hub/
- group: operate
  title: ''
  type: Support
  url: https://medefer.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medefer.com/patient-privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medefer.com/terms-conditions/
- group: auth
  href: https://artifacts.apis.io/medefer/security/medefer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medefer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/medefer/terms/medefer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medefer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medefer/privacy/medefer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medefer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medefer/eligibility/medefer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medefer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/medefer/data-license/medefer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medefer-data-license.yml
created: '2026-07-17'
description: Medefer is a UK digital-first managed clinical services company that connects patients directly with consultant specialists remotely and safely, working in partnership with the NHS. Its virtual, consultant-led model triages and manages patient referrals through remote review, coordinating in-person tests and treatment through a trusted local and national partner network only when they are needed. Backed by Seedcamp, Medefer brings hospital-level specialist expertise into patients' homes and communities, reducing waiting times for NHS and self-pay patients across a range of specialties. Medefer operates a patient/clinician application and a private internal application backend (api.medefer.com) rather than a public developer API program.
image: https://medefer.com/wp-content/uploads/2025/10/0.0_featured-image_1200x628-1.jpg
layout: provider
modified: '2026-07-20'
name: Medefer
nav: Providers
network: true
overview: 'Medefer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, NHS, and Telehealth.


  Medefer''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/medefer/medefer-2026-08-07T172322.png
security:
- kind: domain-security
  name: Medefer Domain Security
  slug: medefer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: medefer
tags:
- Company
- Healthcare
- Health
- NHS
- Telehealth
- Digital Health
- Clinical Services
- Specialist Care
- United Kingdom
website: https://medefer.com
---
