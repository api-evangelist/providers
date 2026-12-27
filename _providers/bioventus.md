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
  href: https://artifacts.apis.io/bioventus/hosts/bioventus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bioventus-hosts.yml
- group: other
  href: https://artifacts.apis.io/bioventus/vendors/bioventus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bioventus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bioventus.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bioventus.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bioventus.com/news/
- group: start
  title: ''
  type: Login
  url: https://test-portal.bioventus.com/en/accounts/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.bioventus.com/about-us/leadership/
- group: auth
  href: https://artifacts.apis.io/bioventus/security/bioventus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bioventus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bioventus.com/
- group: commercial
  href: https://artifacts.apis.io/bioventus/terms/bioventus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bioventus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bioventus/privacy/bioventus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bioventus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bioventus/eligibility/bioventus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bioventus-eligibility.yml
coverage:
  checked: '2026-09-28'
  detail: No public API documentation or machine‑readable contract was found for Bioventus.
  evidence:
  - status: no-response
    url: https://api.bioventus.com
  reason: no-developer-program
  state: none
created: '2026-09-28'
description: Bioventus is a global leader of innovations for active healing and surgical orthobiologics, offering a comprehensive portfolio of clinically efficacious and cost‑effective solutions for patients, physicians, and payers. The company focuses on pain treatments, platelet‑rich plasma, restorative therapies, and surgical solutions, aiming to improve active lifestyles worldwide.
image: http://www.bioventus.com/wp-content/uploads/2020/07/BIOV_FacebookShare_img_2x-min.jpg
layout: provider
modified: '2026-09-28'
name: Bioventus
nav: Providers
network: true
overview: Bioventus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Orthobiologics, Medical Devices, Healthcare, and Innovation.
random_paper: 31
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 12.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.47
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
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
screenshot: https://apis.io/screenshots/bioventus/bioventus-2026-10-11T102343.png
security:
- kind: domain-security
  name: Bioventus Domain Security
  slug: bioventus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bioventus
tags:
- Company
- Orthobiologics
- Medical Devices
- Healthcare
- Innovation
website: https://www.bioventus.com/
---
