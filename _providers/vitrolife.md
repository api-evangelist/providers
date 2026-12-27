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
- group: other
  href: https://artifacts.apis.io/vitrolife/hosts/vitrolife-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vitrolife-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vitrolife.com/customer-service/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitrolife.com/customer-service/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.vitrolife.com/customer/login/
- group: auth
  href: https://artifacts.apis.io/vitrolife/security/vitrolife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitrolife-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitrolife.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vitrolife.com/globalassets/support-documents/emr-integration/api-welcome-package-v1.3b-.zip
- group: company
  title: ''
  type: Blog
  url: https://blog.vitrolife.com
- group: operate
  title: ''
  type: Support
  url: https://www.vitrolife.com/support/
- group: commercial
  href: https://artifacts.apis.io/vitrolife/terms/vitrolife-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vitrolife-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vitrolife/privacy/vitrolife-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vitrolife-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vitrolife/eligibility/vitrolife-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vitrolife-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vitrolife/data-license/vitrolife-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vitrolife-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: No machine-readable API spec was found; documentation appears only as a missing zip file and API host returns no OpenAPI.
  evidence:
  - status: 0
    url: https://api.vitrolife.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-12'
description: Vitrolife is a Swedish healthcare company specializing in assisted reproductive technologies. It provides a comprehensive portfolio of IVF solutions, including laboratory equipment, media, consumables, and digital tools for embryology labs. The company supports clinics worldwide with products for sperm processing, embryo culture, time‑lapse imaging, and cryopreservation, aiming to improve success rates and patient outcomes. Vitrolife also offers training, technical support, and a knowledge academy for IVF professionals.
layout: provider
modified: '2026-10-12'
name: Vitrolife
nav: Providers
network: true
overview: 'Vitrolife is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, IVF, Reproductive Technology, and Medical Devices.


  Vitrolife''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 15.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.97
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vitrolife Domain Security
  slug: vitrolife-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vitrolife
tags:
- Company
- Healthcare
- IVF
- Reproductive Technology
- Medical Devices
website: https://www.vitrolife.com/
---
