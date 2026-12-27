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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.villagemd.com/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.villagemd.com/
- group: company
  title: ''
  type: About
  url: https://www.villagemd.com/who-we-are
- group: other
  title: ''
  type: Services
  url: https://www.villagemedical.com/our-services
- group: start
  title: ''
  type: PatientPortal
  url: https://www.villagemedical.com/patient-portal
- group: operate
  title: ''
  type: Contact
  url: https://www.villagemd.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.villagemd.com/careers
- group: company
  title: ''
  type: Blog
  url: https://www.villagemedical.com/journey-to-well
- group: company
  title: ''
  type: Press
  url: https://www.villagemd.com/press-releases
- group: company
  title: ''
  type: News
  url: https://www.villagemd.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VillageMD
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.villagemedical.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.villagemedical.com/privacy-policy
- group: commercial
  title: ''
  type: LegalAndPrivacy
  url: https://www.villagemd.com/legal-and-privacy
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.villagemd.com/code-of-conduct
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/villagemd
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/villagemd_stock/
- group: auth
  href: https://artifacts.apis.io/villagemd/security/villagemd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/villagemd-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/villagemd/llms/villagemd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/villagemd-llms.txt
- group: commercial
  href: https://artifacts.apis.io/villagemd/terms/villagemd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/villagemd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/villagemd/privacy/villagemd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/villagemd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/villagemd/eligibility/villagemd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/villagemd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/villagemd/data-license/villagemd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/villagemd-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: VillageMD is a clinic operator, not a software vendor — villagemd.com and villagemedical.com are HubSpot marketing sites whose sitemaps contain no developer, API, FHIR or interoperability page, no api/developer/docs/fhir subdomain resolves, and patient record access is delivered by its EHR vendor athenahealth, whose certified FHIR R4 API is athenahealth's to publish rather than VillageMD's.
  evidence:
  - status: 404
    url: https://www.villagemd.com/llms.txt
  - status: 404
    url: https://www.villagemd.com/.well-known/security.txt
  - status: 404
    url: https://www.villagemd.com/openapi.json
  - status: 200
    url: https://www.villagemedical.com/sitemap.xml
  - status: 200
    url: https://care.villagemedical.com/openapi.json
  - status: 200
    url: https://api.github.com/orgs/VillageMD
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'VillageMD is a Chicago-based, value-based primary care organization that operates and supports physician practices across the United States through its Village Medical, Village Medical at Home, Summit Health, CityMD and Starling Physicians operating companies, serving millions of patients across primary care, multispecialty and urgent care. It runs clinics — free-standing practices, in-Walgreens practices, home-based care and virtual visits — rather than selling software, and its clinical record and patient-facing digital surface run on athenahealth: patient portals are hosted at practice-specific athenahealth portal subdomains and the Village Medical mobile app is the athenaPatient experience. VillageMD publishes no developer portal, no API documentation, no machine-readable specification and no SDK; the only public machine-readable interfaces touching its patients are athenahealth''s certified FHIR R4 APIs, which are operated and documented by athenahealth, not by VillageMD.
  Since Sycamore Partners took Walgreens Boots Alliance private in August 2025, VillageMD has operated as a standalone company in that portfolio.'
image: https://www.villagemd.com/hs-fs/hubfs/villagemd-logo-1.png
layout: provider
modified: '2026-10-06'
name: VillageMD
nav: Providers
network: true
overview: 'VillageMD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Primary Care, Value-Based Care, and Medical Practices.


  VillageMD''s developer surface includes engineering blog, product news, and 21 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/villagemd/villagemd-2026-09-02T165909.png
security:
- kind: domain-security
  name: VillageMD Domain Security
  slug: villagemd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: villagemd
tags:
- Company
- Healthcare
- Primary Care
- Value-Based Care
- Medical Practices
- Urgent Care
- Telehealth
- Patient Care
- Clinics
website: https://www.villagemd.com/
---
