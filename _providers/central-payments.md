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
  href: https://artifacts.apis.io/central-payments/hosts/central-payments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/central-payments-hosts.yml
- group: other
  href: https://artifacts.apis.io/central-payments/vendors/central-payments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/central-payments-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.central-payments.com/hc/en-us
- group: auth
  href: https://artifacts.apis.io/central-payments/security/central-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/central-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://central-payments.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://central-payments.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://central-payments.com/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://central-payments.com/insights
- group: operate
  title: ''
  type: Contact
  url: https://central-payments.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/central-payments/terms/central-payments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/central-payments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/central-payments/privacy/central-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/central-payments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/central-payments/eligibility/central-payments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/central-payments-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/central-payments/ai-preferences/central-payments-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/central-payments-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/central-payments/data-license/central-payments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/central-payments-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: The website provides only marketing pages with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://central-payments.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-20'
description: Central Payments provides embedded finance solutions, offering configurable card products, funds movement, and program management for brands and banks. Their platform simplifies integration with compliance, oversight, and settlement services, delivering a unified API for payments, regulatory adherence, and customizable financial products. With a focus on transparency and innovation, Central Payments aims to streamline financial services for businesses, ensuring secure, efficient, and scalable payment experiences.
image: http://static1.squarespace.com/static/66cc982cdb1dd02811d78158/t/688cc545a926fc7765d8a2ea/1771431163074/CP-Logo_Stacked_Black.jpg?format=1500w
layout: provider
modified: '2026-10-20'
name: Central Payments
nav: Providers
network: true
overview: 'Central Payments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, and Embedded Finance.


  Central Payments'' developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 15
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/central-payments/central-payments-2026-11-03T123647.png
security:
- kind: domain-security
  name: Central Payments Domain Security
  slug: central-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: central-payments
tags:
- Company
- Fintech
- Payments
- Embedded Finance
website: https://central-payments.com/
---
