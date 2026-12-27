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
  href: https://artifacts.apis.io/junomedical/security/junomedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/junomedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qunomedical.com
- group: company
  title: ''
  type: Blog
  url: https://www.qunomedical.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qunomedical.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qunomedical.com/en/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.qunomedical.com/en/contact
- group: company
  title: ''
  type: Careers
  url: https://careers.qunomedical.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/junomedical
- group: commercial
  href: https://artifacts.apis.io/junomedical/terms/junomedical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/junomedical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/junomedical/eligibility/junomedical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/junomedical-eligibility.yml
created: '2026-07-17'
description: Junomedical (now Qunomedical) is a Berlin-based digital health company founded in 2015 by Dr. Sophie Chung that connects patients with professionally-vetted doctors and clinics for high-quality medical treatments at home and abroad. The consumer platform (qunomedical.com) offers free assessments, price matching, 24/7 patient support, and personalized treatment matching across specialties including plastic surgery, hair transplants, dentistry, oncology, orthopedics, reproductive medicine, and weight-loss surgery, serving roughly 10,000 patients a month. The company also builds Qunosuite, a patient-relationship-management (PRM) SaaS for healthcare providers. This profile was surfaced as a 500 Global portfolio company and added to the API Evangelist network; the company operates a consumer marketplace and a provider SaaS but publishes no public developer API, OpenAPI specification, or SDKs at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/junomedical.png
layout: provider
modified: '2026-07-19'
name: Junomedical
nav: Providers
network: true
overview: 'Junomedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Medical Travel.


  Junomedical''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.9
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
screenshot: https://apis.io/screenshots/junomedical/junomedical-2026-07-25T223330.png
security:
- kind: domain-security
  name: Junomedical Domain Security
  slug: junomedical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: junomedical
tags:
- Company
- Health
- Healthcare
- Digital Health
- Medical Travel
- Telehealth
- Patient Relationship Management
- Software-as-a-Service
website: https://qunomedical.com
---
