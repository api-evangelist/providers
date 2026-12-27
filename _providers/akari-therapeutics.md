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
api_count: 1
apis:
- description: API reference not publicly documented; no machine‑readable contract discovered.
  name: Akari Therapeutics API
  slug: akari-therapeutics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/akari-therapeutics/hosts/akari-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akari-therapeutics-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://akaritx.com/management/
- group: auth
  href: https://artifacts.apis.io/akari-therapeutics/security/akari-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akari-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.akaritx.com
- group: docs
  title: ''
  type: Documentation
  url: https://akaritx.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://akaritx.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://akaritx.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://akaritx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akaritx.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/akari-therapeutics/terms/akari-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akari-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akari-therapeutics/privacy/akari-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akari-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/akari-therapeutics/eligibility/akari-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/akari-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/akari-therapeutics/data-license/akari-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/akari-therapeutics-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: No public API documentation or machine‑readable spec was found on the provider's sites.
  evidence:
  - status: 6
    url: https://api.akaritx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-25'
description: Akari Therapeutics is an innovative targeted oncology company developing next‑generation antibody‑drug conjugates (ADCs) and a novel discovery engine. The firm focuses on advancing ADC payloads with novel immuno‑oncology payloads, expanding its intellectual property portfolio, and presenting corporate information through its investor and corporate sites.
layout: provider
modified: '2026-10-25'
name: Akari Therapeutics
nav: Providers
network: true
overview: 'Akari Therapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Oncology, ADC, Biotechnology, and Therapeutics.


  Akari Therapeutics'' developer surface includes documentation, getting-started guide, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 18.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 17.7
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
screenshot: https://apis.io/screenshots/akari-therapeutics/akari-therapeutics-2026-11-03T120600.png
security:
- kind: domain-security
  name: Akari Therapeutics Domain Security
  slug: akari-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: akari-therapeutics
tags:
- Company
- Oncology
- ADC
- Biotechnology
- Therapeutics
- Clinical Development
website: https://www.akaritx.com
---
