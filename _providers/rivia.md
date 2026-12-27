---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rivia/plans/rivia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rivia-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/rivia/security/rivia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rivia-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.rivia.com
- group: company
  title: ''
  type: About
  url: https://www.rivia.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rivia.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.rivia.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.rivia.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rivia.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rivia.com/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://www.rivia.com/trust
- group: auth
  href: https://artifacts.apis.io/rivia/security/rivia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivia-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rivia/terms/rivia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rivia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rivia/privacy/rivia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rivia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rivia/compliance/rivia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rivia-compliance.yml
- group: other
  href: https://artifacts.apis.io/rivia/eligibility/rivia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rivia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rivia/ai-preferences/rivia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rivia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rivia/data-license/rivia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rivia-data-license.yml
created: '2026-07-17'
description: Rivia is a clinical trial intelligence platform based in Zurich, Switzerland that unifies fragmented clinical trial data from any vendor into a single, structured foundation for biotech and pharmaceutical companies. Its products include Rivia Core (data harmonization), Rivia Detect (AI agents that continuously identify and resolve data quality issues), and Rivia Spark (visual analytics with a conversational AI assistant for exploring trial data through natural language). The platform supports medical and clinical science, safety monitoring, clinical operations, and executive oversight use cases, promising go-live in under 20 days. Rivia raised a $15M Series A and is backed by investors including Earlybird and Speedinvest. The company is a sales-led enterprise platform with no public developer portal or API surface as of this profile; onboarding is via demo request.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rivia.png
layout: provider
modified: '2026-07-21'
name: Rivia
nav: Providers
network: true
overview: 'Rivia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Healthcare, Life Sciences, and Data Intelligence.


  Rivia''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Rivia Plans Pricing
  plan_count: 3
  slug: rivia-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 22.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 22.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rivia/rivia-2026-10-11T125358.png
security:
- kind: domain-security
  name: Rivia Domain Security
  slug: rivia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rivia Trust Center
  slug: rivia-trust-center
  summary_line: ISO 27001:2013, ISO 9001:2015
slug: rivia
tags:
- Company
- Clinical Trials
- Healthcare
- Life Sciences
- Data Intelligence
- Pharmaceuticals
- Artificial Intelligence
- Clinical Data Management
website: https://www.rivia.com
---
