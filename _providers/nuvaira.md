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
  href: https://artifacts.apis.io/nuvaira/security/nuvaira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuvaira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuvaira.com/
- group: company
  title: ''
  type: Blog
  url: https://nuvaira.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://nuvaira.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuvaira.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuvaira.com/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/nuvaira/llms/nuvaira-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuvaira-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nuvaira/terms/nuvaira-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nuvaira-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nuvaira/privacy/nuvaira-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nuvaira-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nuvaira/eligibility/nuvaira-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nuvaira-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nuvaira/data-license/nuvaira-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nuvaira-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Nuvaira sells the dNerva Lung Denervation System, a catheter-based radiofrequency medical device implanted bronchoscopically, and nuvaira.com is a WordPress marketing site with no developer section — /openapi.json, /swagger.json, /api-docs, /docs, /graphql, /llms.txt and all eight /.well-known/ discovery paths return HTTP 404, api./docs./developer.nuvaira.com do not resolve, there is no github.com/nuvaira org, and npm/PyPI carry no Nuvaira package; the only machine-readable surface on the domain is the stock WordPress core REST API at /wp-json/, which is the CMS's contract rather than a Nuvaira product API.
  evidence:
  - status: 404
    url: https://nuvaira.com/openapi.json
  - status: 404
    url: https://nuvaira.com/.well-known/agent-card.json
  - status: 404
    url: https://nuvaira.com/llms.txt
  - status: 0
    url: https://api.nuvaira.com/
  - status: 404
    url: https://api.github.com/orgs/nuvaira
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Nuvaira, Inc. is a privately held medical device company headquartered in Minneapolis, Minnesota, founded in 2008 to treat overactive airway nerves in people living with chronic obstructive pulmonary disease (COPD). Its dNerva Lung Denervation System is a catheter-based, radiofrequency device used in a bronchoscopic procedure called Targeted Lung Denervation (TLD), which the FDA has designated a Breakthrough Device. The company holds more than 70 issued and pending patents worldwide, has treated over 500 patients across its AIRFLOW clinical program, and is currently running the pivotal AIRFLOW-3 trial. Nuvaira sells a regulated physical therapeutic device to hospitals and interventional pulmonologists; it publishes no developer program, public API, SDK, or machine-readable API contract.
image: https://nuvaira.com/wp-content/themes/nuvaira-theme/assets/images/nuvaira-logo.svg
layout: provider
modified: '2026-08-26'
name: Nuvaira
nav: Providers
network: true
overview: 'Nuvaira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Health, Healthcare, and Respiratory.


  Nuvaira''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.4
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
screenshot: https://apis.io/screenshots/nuvaira/nuvaira-2026-09-02T150818.png
security:
- kind: domain-security
  name: Nuvaira Domain Security
  slug: nuvaira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuvaira
tags:
- Company
- Medical Devices
- Health
- Healthcare
- Respiratory
- COPD
- Pulmonology
- Clinical Trials
- Medical Technology
website: https://nuvaira.com/
---
