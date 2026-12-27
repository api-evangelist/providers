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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/altair-semi-com/hosts/altair-semi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/altair-semi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/altair-semi-com/vendors/altair-semi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/altair-semi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.altairsemi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altairsemi.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.altairsemi.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.altairsemi.com/developer/
- group: company
  title: ''
  type: Blog
  url: https://www.altairsemi.com/blog/
- group: auth
  href: https://artifacts.apis.io/altair-semi-com/security/altair-semi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altair-semi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://altair-semi.com/
- group: commercial
  href: https://artifacts.apis.io/altair-semi-com/terms/altair-semi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altair-semi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altair-semi-com/privacy/altair-semi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altair-semi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altair-semi-com/eligibility/altair-semi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altair-semi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/altair-semi-com/ai-preferences/altair-semi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/altair-semi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/altair-semi-com/data-license/altair-semi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altair-semi-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://altair-semi.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Altair Semiconductor provides cellular IoT chipsets, including LTE‑M, NB‑IoT, LPWA and 5G‑ready modems and system‑on‑chip solutions. Its products integrate ultra‑low‑power connectivity, hardware security and carrier‑grade iSIM for industrial and consumer applications such as smart meters, wearables, trackers and vehicle telematics.
image: https://www.altairsemi.com/wp-content/uploads/2026/03/og_image_altair.png
layout: provider
modified: '2026-10-21'
name: Altair Semiconductor
nav: Providers
network: true
overview: 'Altair Semiconductor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cellular IoT, LTE-M, NB-IoT, LPWA, and Modems.


  Altair Semiconductor''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.88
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
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/altair-semi-com/altair-semi-com-2026-11-03T120726.png
security:
- kind: domain-security
  name: Altair Semiconductor Domain Security
  slug: altair-semi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: altair-semi-com
tags:
- Cellular IoT
- LTE-M
- NB-IoT
- LPWA
- Modems
- System on Chip
- IoT Chipsets
website: https://altair-semi.com/
---
