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
  href: https://artifacts.apis.io/ubq-materials/security/ubq-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubq-materials-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ubq-materials/llms/ubq-materials-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/ubq-materials-llms.txt
- group: company
  title: Website
  type: Website
  url: https://www.ubqmaterials.com
- group: company
  title: Blog
  type: Blog
  url: https://www.ubqmaterials.com/resources/
- group: company
  title: News and Events
  type: News
  url: https://www.ubqmaterials.com/news-events/
- group: other
  title: Case Studies
  type: CaseStudies
  url: https://www.ubqmaterials.com/case-studies/
- group: operate
  title: Contact
  type: Contact
  url: https://www.ubqmaterials.com/contact/
- group: company
  title: Careers
  type: Careers
  url: https://www.ubqmaterials.com/careers/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.ubqmaterials.com/privacy-policy/
- group: commercial
  title: Terms and Conditions
  type: TermsOfService
  url: https://www.ubqmaterials.com/terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/ubq-materials/terms/ubq-materials-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ubq-materials-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ubq-materials/privacy/ubq-materials-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubq-materials-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/ubq-materials/data-license/ubq-materials-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ubq-materials-data-license.yml
created: '2026-07-17'
description: UBQ Materials is a climate-tech company founded in 2012 that converts unsorted mixed household waste, including organics and hard-to-recycle plastics, into UBQ, a climate-positive thermoplastic material that substitutes for oil-based plastics in manufacturing. A Certified B Corporation backed by Battery Ventures, the company operates a full-scale production facility in Bergen op Zoom, Netherlands (opened 2024) with 80,000 tons of annual capacity, plus an R&D center in Tze'elim, Israel. UBQ Materials publishes no public API or developer surface.
image: https://www.ubqmaterials.com/wp-content/uploads/2022/11/Mask-Group-54.jpg
layout: provider
modified: '2026-07-21'
name: UBQ Materials
nav: Providers
network: true
overview: 'UBQ Materials is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, Circular Economy, Recycling, and Materials.


  UBQ Materials'' developer surface includes engineering blog, product news, and 11 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.89
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ubq-materials/ubq-materials-2026-09-02T164729.png
security:
- kind: domain-security
  name: UBQ Materials Domain Security
  slug: ubq-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ubq-materials
tags:
- Company
- Sustainability
- Circular Economy
- Recycling
- Materials
- Climate Tech
- Manufacturing
website: https://www.ubqmaterials.com
---
