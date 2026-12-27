---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/zag-bio/security/zag-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zag-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zagbio.com/
- group: company
  title: ''
  type: Blog
  url: https://zagbio.com/news-resources/
- group: operate
  title: ''
  type: Support
  url: https://zagbio.com/contact/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zagbio.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zagbio.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/zag-bio/terms/zag-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zag-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zag-bio/privacy/zag-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zag-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zag-bio/eligibility/zag-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zag-bio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zag-bio/ai-preferences/zag-bio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zag-bio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zag-bio/data-license/zag-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zag-bio-data-license.yml
created: '2026-07-17'
description: Zag Bio is a clinical-stage biotechnology company developing thymus-targeted therapies for autoimmune diseases. The company engineers bifunctional antibodies that deliver self-antigens to antigen-presenting cells in the thymus, harnessing the body's natural process of central immune tolerance so developing immune cells learn to recognize, tolerate, and protect the body's own tissues. Its pipeline includes ZAG-101, a candidate for Type 1 Diabetes. Founded and incubated by Polaris Partners, Zag Bio launched publicly in October 2025 with an $80M Series A. It is tracked in the API Evangelist network as a Lightspeed Venture Partners portfolio company; as a therapeutics developer it publishes no public API or developer platform at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zag-bio.png
layout: provider
modified: '2026-07-21'
name: Zag Bio
nav: Providers
network: true
overview: 'Zag Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Autoimmune, and Immunology.


  Zag Bio''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zag-bio/zag-bio-2026-09-02T171427.png
security:
- kind: domain-security
  name: Zag Bio Domain Security
  slug: zag-bio-domain-security
  summary_line: TLSv1.3
slug: zag-bio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Autoimmune
- Immunology
- Therapeutics
- Drug Development
- Healthcare
website: https://zagbio.com/
---
