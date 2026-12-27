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
  href: https://artifacts.apis.io/augmedix/security/augmedix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augmedix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.augmedix.com
- group: other
  title: ''
  type: Products
  url: https://www.augmedix.com/product-overview
- group: company
  title: ''
  type: About
  url: https://www.augmedix.com/about-us
- group: other
  title: ''
  type: Resources
  url: https://www.augmedix.com/resources
- group: company
  title: ''
  type: Careers
  url: https://www.augmedix.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.augmedix.com/contact-us
- group: start
  title: ''
  type: Portal
  url: https://ee-portal.augmedix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.augmedix.com/general-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.augmedix.com/privacy-policy
- group: other
  title: ''
  type: ParentCompany
  url: https://www.commure.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Augmedix
- group: company
  title: ''
  type: Blog
  url: https://www.augmedix.com/resources
created: '2026-05-24'
description: Augmedix is a San Francisco-based health technology company providing ambient AI medical documentation (AI scribe) services that capture patient-clinician conversations and generate clinical notes so that physicians can focus on patient care instead of EHR data entry. Founded in 2012, the company went public on Nasdaq in 2021 (AUGX) and was acquired by Commure in October 2024, becoming part of Commure's clinician-workflow platform alongside HCA Healthcare-aligned tooling. Augmedix's product line spans three service tiers — Augmedix Go (self-service AI scribe), Augmedix Assist (AI drafting with human editing, coding, and referral-letter support, notes ready within an hour), and Augmedix Live (full-service dedicated medical documentation specialist before, during, and after the visit) — plus specialty variants for Emergency Medicine, oncology, and other specialties. The platform integrates with major EHRs including Epic, Oracle Cerner, athenahealth, Meditech, eClinicalWorks, NextGen,
  and iKnowMed, and is HIPAA-compliant and HITRUST-certified. Augmedix's GitHub presence consists of internal QA, scribe-app base, and ambient API automation repositories; there is no public developer API, SDK, or OpenAPI specification — integration with Augmedix is handled through enterprise EHR partnerships and the Commure clinician platform rather than a self-service developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/augmedix.png
layout: provider
modified: '2026-05-24'
name: Augmedix
nav: Providers
network: true
overview: 'Augmedix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Documentation, AI Scribe, Ambient AI, and Clinical Notes.


  Augmedix''s developer surface includes developer portal, engineering blog, and 11 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.52
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/augmedix/augmedix-2026-06-20T172551.png
security:
- kind: domain-security
  name: Augmedix Domain Security
  slug: augmedix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: augmedix
tags:
- Healthcare
- Medical Documentation
- AI Scribe
- Ambient AI
- Clinical Notes
- EHR Integration
- Epic
- Cerner
- Athenahealth
- HIPAA
- HITRUST
- Commure
- Health Tech
website: https://www.augmedix.com
---
