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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.akidolabs.com/blog-feed.xml
- group: auth
  href: https://artifacts.apis.io/akido-labs/security/akido-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akido-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.akidolabs.com/
- group: other
  title: ''
  type: Company
  url: https://www.akidolabs.com/company
- group: other
  title: Scope AI
  type: Product
  url: https://www.akidolabs.com/scope-ai
- group: company
  title: News
  type: Blog
  url: https://www.akidolabs.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.akidolabs.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.akidolabs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.akidolabs.com/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akidolabs
- group: commercial
  href: https://artifacts.apis.io/akido-labs/terms/akido-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akido-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akido-labs/privacy/akido-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akido-labs-privacy-policy.yml
created: '2026-07-17'
description: Akido Labs is a Los Angeles-based healthcare technology company re-engineering care delivery with artificial intelligence. Its flagship system, Scope AI, is a clinical decision support platform trained on large volumes of healthcare data using reinforcement learning with human feedback (RLHF) to help physicians reach efficient diagnoses, order the right diagnostics, personalize treatment, and forecast health risks. Providers use Scope AI through the Akido Chart EMR to expand capacity for primary care and specialty visits. Akido also operates Akido Medical, a care network spanning dozens of locations and hundreds of providers serving hundreds of thousands of patients, with an emphasis on underserved and street-medicine populations. The company is venture-backed (including a Series B led by Oak HC/FT) and does not currently publish a public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akido-labs.png
layout: provider
modified: '2026-10-06'
name: Akido Labs
nav: Providers
network: true
overview: 'Akido Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical Decision Support, and Primary Care.


  Akido Labs'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akido-labs/akido-labs-2026-07-25T195509.png
security:
- kind: domain-security
  name: Akido Labs Domain Security
  slug: akido-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: akido-labs
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical Decision Support
- Primary Care
- Health Tech
- Machine Learning
- Medical
website: https://www.akidolabs.com/
---
