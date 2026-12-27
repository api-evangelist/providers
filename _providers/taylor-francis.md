---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Taylor & Francis Content API provides programmatic access to eBook and chapter downloads from the taylorfrancis.com platform. Using DOI-based identifiers, institutional subscribers can retrieve PD
  name: Taylor & Francis Content API
  slug: taylor-francis-content-api
- description: The Taylor & Francis KBART Holdings API enables library management systems to automatically retrieve and synchronise institutional journal and eBook entitlements. Librarians generate a Customer Refere
  name: Taylor & Francis KBART Holdings API
  slug: taylor-francis-kbart-holdings-api
- description: Taylor & Francis Online supports automated harvesting of COUNTER Release 5 usage statistics via the SUSHI protocol. Institutional library administrators can retrieve Title, Database, Platform, and Ite
  name: Taylor & Francis SUSHI / COUNTER 5 API
  slug: taylor-francis-sushi-counter-api
- description: Taylor & Francis provides API-based text and data mining access to subscribed and open-access content for non-commercial research purposes. Institutions notify Taylor & Francis in advance of TDM proje
  name: Taylor & Francis Text and Data Mining API
  slug: taylor-francis-text-data-mining-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/taylor-francis/plans/taylor-francis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taylor-francis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taylor-francis/rate-limits/taylor-francis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taylor-francis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taylor-francis/finops/taylor-francis-finops.yml
  title: ''
  type: FinOps
  url: finops/taylor-francis-finops.yml
- group: auth
  href: https://artifacts.apis.io/taylor-francis/security/taylor-francis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taylor-francis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taylorandfrancis.com/
- group: start
  title: ''
  type: Portal
  url: https://www.tandfonline.com/
- group: other
  title: ''
  type: LibrarianResources
  url: https://librarianresources.taylorandfrancis.com/
- group: auth
  title: ''
  type: Authentication
  url: https://librarianresources.taylorandfrancis.com/services-support/authentication-and-remote-access/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.taylorfrancis.com/how-to-obtain-institutional-token
- group: operate
  title: ''
  type: Support
  url: https://help.tandfonline.com/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taylorandfrancis.com/our-policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taylorandfrancis.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taylor-&-francis-group
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tandfonline
- group: operate
  title: ''
  type: Contact
  url: https://taylorandfrancis.com/contact/
created: '2026-06-13'
description: Taylor & Francis Group is a British academic publisher offering REST APIs for searching and accessing journal articles, books, metadata, and bibliographic records from over 2,700 Taylor & Francis and Routledge publications. Their API surfaces include content download APIs for books and chapters, KBART holdings automation for library systems, COUNTER 5 SUSHI usage reporting, and text and data mining access for institutional subscribers across humanities, social sciences, science, technology, and medicine.
finops:
- has_sources: false
  method: generated
  name: Taylor & Francis Finops
  primary_unit: request
  service_category: API
  slug: taylor-francis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taylor-francis.png
layout: provider
modified: '2026-06-13'
name: Taylor & Francis
nav: Providers
network: true
overview: 'Taylor & Francis is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Academic, Books, Journals, Metadata, and Publishing.


  Taylor & Francis'' developer surface includes developer portal, authentication, getting-started guide, support, and 11 more developer resources.'
plans:
- name: Taylor & Francis Plans Pricing
  plan_count: 3
  slug: taylor-francis-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Taylor & Francis Rate Limits
  slug: taylor-francis-rate-limits
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 18.4
      score: 10.4
      weight: 0.15
    base: 19.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taylor-francis/taylor-francis-2026-06-20T194941.png
security:
- kind: domain-security
  name: Taylor & Francis Domain Security
  slug: taylor-francis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: taylor-francis
tags:
- Academic
- Books
- Journals
- Metadata
- Publishing
- Research
- Text Mining
- Scholarly Publishing
website: https://taylorandfrancis.com/
---
