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
  url: https://www.medmutual.com/About-Medical-Mutual/Newsroom
- group: auth
  href: https://artifacts.apis.io/medical-mutual-of-ohio/security/medical-mutual-of-ohio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medical-mutual-of-ohio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/medical-mutual
- group: company
  title: ''
  type: Website
  url: https://www.medmutual.com
- group: other
  title: ''
  type: Providers
  url: https://www.medmutual.com/for-providers
created: '2025-03-01'
description: Medical Mutual of Ohio is the oldest and one of the largest health insurance companies based in Ohio, providing health insurance plans to individuals, families, and employer groups. No public developer portal or API specifications are currently documented; CMS-mandated Patient Access and Provider Directory FHIR endpoints, where they exist, are typically reached via member or provider account workflows rather than an open developer site.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medical-mutual-of-ohio.png
layout: provider
modified: '2026-10-06'
name: Medical Mutual of Ohio
nav: Providers
network: true
overview: 'Medical Mutual of Ohio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Insurance, Healthcare, Insurance, and Ohio.


  Medical Mutual of Ohio''s developer surface includes engineering blog and 4 more developer resources.'
press:
- date: ''
  title: 'Data breach: Medical Mutual employee sends private ...'
  url: https://www.cleveland19.com/story/36412619/data-breach-medical-mutual-employee-sends-private-information-for-thousands-to-wrong-email/
- date: ''
  title: AI Principles
  url: https://www.medmutual.com/About-Medical-Mutual/AI-Principles
- date: ''
  title: Cohere Health, Medical Mutual, and Rhyme Partner on ...
  url: https://www.prnewswire.com/news-releases/cohere-health-medical-mutual-and-rhyme-partner-on-utilization-management-transformation-302162495.html
- date: ''
  title: Medical Mutual of Ohio
  url: https://www.medmutual.com/-/media/MedMutual/Files/Employers/FINAL-2021-Plan-Brochure-SW-OH-73-899---X10151-GHP-73-899-114252-R9_20-10-8-2020.pdf
- date: ''
  title: Working Together To Preserve Patient Control
  url: https://americashealthcarefuture.org/what-we-are-for-working-together-to-preserve-patient-control/
random_paper: 2
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medical-mutual-of-ohio/medical-mutual-of-ohio-2026-06-20T185117.png
security:
- kind: domain-security
  name: Medical Mutual of Ohio Domain Security
  slug: medical-mutual-of-ohio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medical-mutual-of-ohio
tags:
- Health Insurance
- Healthcare
- Insurance
- Ohio
website: https://www.medmutual.com
---
