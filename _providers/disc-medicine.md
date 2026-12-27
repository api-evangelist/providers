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
  href: https://artifacts.apis.io/disc-medicine/hosts/disc-medicine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/disc-medicine-hosts.yml
- group: other
  href: https://artifacts.apis.io/disc-medicine/vendors/disc-medicine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/disc-medicine-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.discmedicine.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.discmedicine.com/privacy-notice
- group: other
  title: ''
  type: Leadership
  url: https://www.discmedicine.com/team
- group: auth
  href: https://artifacts.apis.io/disc-medicine/security/disc-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disc-medicine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.discmedicine.com
- group: commercial
  href: https://artifacts.apis.io/disc-medicine/terms/disc-medicine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/disc-medicine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/disc-medicine/eligibility/disc-medicine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/disc-medicine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/disc-medicine/ai-preferences/disc-medicine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/disc-medicine-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/disc-medicine/data-license/disc-medicine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/disc-medicine-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: The main site redirects via JavaScript to a landing page, providing no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://disc-medicine.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-23'
description: Disc Medicine is a biotechnology company focused on developing novel therapies for hematologic diseases. It advances drug candidates such as Bitopertin and DISC-0974 through clinical trials, offering detailed pipeline information, patient resources, and investor relations via its corporate website.
image: https://www.discmedicine.com/images/common/og-img.png
layout: provider
modified: '2026-10-23'
name: Disc Medicine
nav: Providers
network: true
overview: Disc Medicine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Hematology, Clinical Trials, Investor Relations, and Healthcare.
random_paper: 14
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/disc-medicine/disc-medicine-2026-11-03T130752.png
security:
- kind: domain-security
  name: Disc Medicine Domain Security
  slug: disc-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: disc-medicine
tags:
- Biotechnology
- Hematology
- Clinical Trials
- Investor Relations
- Healthcare
website: https://www.discmedicine.com
---
