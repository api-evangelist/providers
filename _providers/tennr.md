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
  type: Blog
  url: https://www.tennr.com/press
- group: company
  title: ''
  type: Website
  url: https://www.tennr.com
- group: company
  title: ''
  type: About
  url: https://www.tennr.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tennr.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.tennr.com/careers
- group: start
  title: ''
  type: Login
  url: https://app.tennr.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.tennr.com/
- group: design
  href: https://artifacts.apis.io/tennr/conformance/tennr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tennr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tennr/security/tennr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tennr-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tennr/privacy/tennr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tennr-privacy-policy.yml
created: '2026-07-17'
description: Tennr is a New York City-based healthcare technology company (founded 2021) building agentic patient-orchestration software that automates referral-based care operations for providers and health systems. Its proprietary vision-language model, RaeLM, is trained on over 100 million anonymized medical documents to read faxes, referrals, and unstructured records, then automates document classification, data extraction, patient qualification, insurance eligibility verification, and prior-authorization submission by integrating directly with existing EHR systems. Tennr processes over 10 million documents monthly and is HIPAA and SOC 2 compliant. It raised a $101M Series C at a $605M valuation led by IVP, with a16z, Lightspeed, GV, ICONIQ, and Foundation Capital participating. Tennr does not currently publish a public API, developer portal, or specification; integrations are delivered through EHR connections and professional services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tennr.png
layout: provider
modified: '2026-10-06'
name: Tennr
nav: Providers
network: true
overview: 'Tennr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Machine Learning, and Document Processing.


  Tennr''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 12.1
      score: 13.2
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tennr/tennr-2026-09-02T163103.png
security:
- kind: domain-security
  name: Tennr Domain Security
  slug: tennr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tennr
tags:
- Company
- Healthcare
- Artificial Intelligence
- Machine Learning
- Document Processing
- Prior Authorization
- Patient Referral
- EHR Integration
- Insurance Eligibility
- Healthcare Automation
website: https://www.tennr.com
---
