---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/antofagasta/hosts/antofagasta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antofagasta-hosts.yml
- group: other
  href: https://artifacts.apis.io/antofagasta/vendors/antofagasta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/antofagasta-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.antofagasta.co.uk/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.antofagasta.co.uk/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://www.antofagasta.co.uk/media/news/
- group: auth
  href: https://artifacts.apis.io/antofagasta/security/antofagasta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antofagasta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.antofagasta.co.uk/
- group: commercial
  href: https://artifacts.apis.io/antofagasta/terms/antofagasta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antofagasta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antofagasta/privacy/antofagasta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/antofagasta-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/antofagasta/data-license/antofagasta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/antofagasta-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No public API documentation or machine‑readable contract was found on the company’s website.
  evidence:
  - status: 200
    url: https://www.antofagasta.co.uk/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: Antofagasta PLC is a multinational mining company focused on the extraction and processing of copper, gold, and other minerals. It operates globally with a strong emphasis on sustainable practices, community engagement, and technological innovation. The company provides data services and investor information through its corporate website, offering insights into operations, financial performance, and environmental stewardship.
layout: provider
modified: '2026-11-01'
name: Antofagasta PLC
nav: Providers
network: true
overview: Antofagasta PLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Copper, Gold, Sustainable, and Investor Relations.
plans:
- name: Antofagasta PLC Plans Pricing
  plan_count: 0
  slug: antofagasta-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Antofagasta PLC Rate Limits
  slug: antofagasta-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 24
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/antofagasta/antofagasta-2026-12-08T192331.png
security:
- kind: authentication
  name: Antofagasta PLC Authentication
  slug: antofagasta-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Antofagasta PLC Domain Security
  slug: antofagasta-domain-security
  summary_line: TLSv1.3
slug: antofagasta
tags:
- Mining
- Copper
- Gold
- Sustainable
- Investor Relations
website: https://www.antofagasta.co.uk/
---
