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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/psdcitywide/security/psdcitywide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/psdcitywide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.psdcitywide.com/
- group: company
  title: ''
  type: About
  url: https://www.psdcitywide.com/home/about/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.psdcitywide.com/
- group: operate
  title: ''
  type: Support
  url: https://www.psdcitywide.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.psdcitywide.com/news/
- group: start
  title: ''
  type: SignUp
  url: https://www.psdcitywide.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.psdcitywide.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.psdcitywide.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/psdcitywide/terms/psdcitywide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/psdcitywide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/psdcitywide/privacy/psdcitywide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/psdcitywide-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/psdcitywide/data-license/psdcitywide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/psdcitywide-data-license.yml
created: '2026-07-17'
description: PSD Citywide is a SaaS provider of enterprise asset management (EAM) and public-sector software for North American municipalities and government organizations. Its integrated Citywide platform spans asset management, maintenance and work-order management, GIS integration (ESRI-powered mapping), permitting, planning and licensing with citizen portals, multi-year budgeting and forecasting, facility/space management (Spaces), and a field mobile app, alongside asset-management advisory and grant services. The homepage references a "robust API" for integration and customization, but no public developer portal, API reference, SDKs, or GitHub organization were found during enrichment; end-user product documentation is published in a HappyFox-powered help center. Added to the API Evangelist network via the norwest-venture-partners portfolio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/psdcitywide.png
layout: provider
modified: '2026-07-20'
name: PSD Citywide
nav: Providers
network: true
overview: 'PSD Citywide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, GovTech, Asset Management, and Enterprise Asset Management.


  PSD Citywide''s developer surface includes support, engineering blog, signup flow, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/psdcitywide/psdcitywide-2026-09-02T152300.png
security:
- kind: domain-security
  name: PSD Citywide Domain Security
  slug: psdcitywide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: psdcitywide
tags:
- Company
- Government
- GovTech
- Asset Management
- Enterprise Asset Management
- Municipal Software
- Public Sector
- Software-as-a-Service
- GIS
- Permitting
website: https://www.psdcitywide.com/
---
