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
  href: https://artifacts.apis.io/abiomed/security/abiomed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abiomed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heartrecovery.com/en-us
- group: operate
  title: ''
  type: Support
  url: https://www.heartrecovery.com/en-us/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heartrecovery.com/en-us/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heartrecovery.com/en-us/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.impellaconnect.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/abiomed_stock/
- group: commercial
  href: https://artifacts.apis.io/abiomed/terms/abiomed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abiomed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abiomed/privacy/abiomed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abiomed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abiomed/eligibility/abiomed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abiomed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abiomed/ai-preferences/abiomed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abiomed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/abiomed/data-license/abiomed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abiomed-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: 'Abiomed sells regulated cardiac hardware — the Impella heart-pump family and its Automated Impella Controller console — and its only software is two end-user products with no developer surface: the customer-only Impella Connect clinician portal, whose Angular SPA catch-all answers HTTP 200 with the same HTML shell for /openapi.json, /swagger.json, /llms.txt and every /.well-known/* path, and the Impella App; abiomed.com 301s to www.heartrecovery.com, whose 375-URL sitemap contains no developer, API or integration page at all, api.impellaconnect.com is a private portal backend that answers every path with an nginx 502, and there is no SDK on npm or PyPI and no Abiomed-named GitHub organisation with a single public first-party repo.'
  evidence:
  - status: 200
    url: https://www.heartrecovery.com/en-us
  - status: 200
    url: https://www.heartrecovery.com/en-us/sitemap.xml
  - status: 404
    url: https://www.heartrecovery.com/openapi.json
  - status: 404
    url: https://www.heartrecovery.com/.well-known/api-catalog
  - status: 200
    url: https://www.impellaconnect.com/openapi.json
  - status: 502
    url: https://api.impellaconnect.com/openapi.json
  - status: 404
    url: https://api.impellaconnect.com/api-docs
  - status: 200
    url: https://api.github.com/orgs/Abiomed/repos
  reason: no-developer-program
  state: none
created: '2026-09-06'
description: 'Abiomed is a Danvers, Massachusetts medical device manufacturer and, since December 22 2022, a standalone business inside Johnson & Johnson MedTech, which acquired it for approximately $16.6 billion. The company designs, manufactures and supports the Impella family of percutaneous micro-axial heart pumps — Impella CP, 5.5, RP Flex and the SmartAssist sensor line — used for temporary mechanical circulatory support during high-risk percutaneous coronary intervention and in cardiogenic shock, alongside the Automated Impella Controller console, the Breethe OXY-1 ECMO system and the Impella Connect remote case-review service. Its product is regulated hardware sold to hospitals and cath labs, supported by a 24/7 clinical support centre, not software sold to developers. Abiomed''s digital surface is limited to two end-user products: Impella Connect, a customer-only clinician portal that receives one-way RTMPS video of the console screen over port 443, and the Impella App for clinical
  reference. Abiomed publishes no developer portal, no API reference, no OpenAPI or other machine-readable specification, no SDK on npm, PyPI or any other registry, and maintains no public source-code organisation; the corporate site abiomed.com now redirects to the brand site at heartrecovery.com.'
image: https://www.heartrecovery.com/themes/heartrecovery_theme/heartrecovery/logo-jjmt-main.svg
layout: provider
modified: '2026-09-06'
name: Abiomed
nav: Providers
network: true
overview: 'Abiomed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and Mechanical Circulatory Support.


  Abiomed''s developer surface includes support and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/abiomed/abiomed-2026-10-11T092422.png
security:
- kind: domain-security
  name: Abiomed Domain Security
  slug: abiomed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abiomed
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- Mechanical Circulatory Support
- Heart Pumps
- Medical Technology
- Hospitals
- Clinical Support
- Life Sciences
website: https://www.heartrecovery.com/en-us
---
