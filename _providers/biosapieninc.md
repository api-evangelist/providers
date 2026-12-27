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
- group: agent
  href: https://artifacts.apis.io/biosapieninc/llms/biosapieninc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biosapieninc-llms.txt
- group: other
  href: https://artifacts.apis.io/biosapieninc/hosts/biosapieninc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biosapieninc-hosts.yml
- group: other
  href: https://artifacts.apis.io/biosapieninc/vendors/biosapieninc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biosapieninc-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.biosapien.com/news
- group: auth
  href: https://artifacts.apis.io/biosapieninc/security/biosapieninc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biosapieninc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biosapien.com
- group: operate
  title: ''
  type: Contact
  url: https://www.biosapien.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biosapien.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biosapien.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/biosapieninc/terms/biosapieninc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biosapieninc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biosapieninc/privacy/biosapieninc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biosapieninc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biosapieninc/eligibility/biosapieninc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biosapieninc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biosapieninc/ai-preferences/biosapieninc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biosapieninc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biosapieninc/data-license/biosapieninc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biosapieninc-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/biosapieninc
  reason: no-developer-program
  state: none
created: '2026-09-28'
description: BioSapien Inc. develops localized cancer therapy technologies, including the biodegradable MediChip™ implant that delivers sustained cytotoxic treatment directly at tumor sites. Based in San Diego with operations in Abu Dhabi, the company focuses on precision oncology, in‑house manufacturing, and partnerships to advance targeted cancer treatments.
image: https://cdn.prod.website-files.com/6a8690368ecef6c1c1b3bf22/6aa2a567cae80f43fa3e4e6e_Open%20Graph.png
layout: provider
modified: '2026-09-28'
name: Biosapieninc
nav: Providers
network: true
overview: Biosapieninc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Oncology, Healthcare, and Precision Medicine.
random_paper: 28
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/biosapieninc/biosapieninc-2026-10-11T102332.png
security:
- kind: domain-security
  name: Biosapieninc Domain Security
  slug: biosapieninc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: biosapieninc
tags:
- Company
- Biotechnology
- Oncology
- Healthcare
- Precision Medicine
website: https://www.biosapien.com
---
