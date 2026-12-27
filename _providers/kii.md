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
  href: https://artifacts.apis.io/kii/llms/kii-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kii-llms.txt
- group: other
  href: https://artifacts.apis.io/kii/hosts/kii-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kii-hosts.yml
- group: other
  href: https://artifacts.apis.io/kii/vendors/kii-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kii-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://en.kii.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kii.com/
- group: auth
  title: ''
  type: Security
  url: https://en.kii.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.kii.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://en.kii.com/contact/pricing/
- group: start
  href: https://artifacts.apis.io/kii/en/guides/cloudsdk/android/quickstart/install-sdk/activity-implementation-note/
  title: ''
  type: GettingStarted
  url: /en/guides/cloudsdk/android/quickstart/install-sdk/activity-implementation-note/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kii.com/
- group: auth
  href: https://artifacts.apis.io/kii/security/kii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kii-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.kii.com/
coverage:
  checked: '2026-12-05'
  detail: The Kii website provides product information but no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://en.kii.com
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Kii provides advanced tank management solutions for fuel wholesalers, offering near‑real‑time monitoring, compliance reporting, and analytics. Their platform tracks underground and above‑ground tanks, integrates GPS, manages alarms, and supports inventory reconciliation and fuel pricing insights, helping customers optimize operations and meet environmental regulations.
image: https://en.kii.com/images/hero-tanker_hu_59632be8bb63f73a.webp
layout: provider
modified: '2026-12-05'
name: Kii
nav: Providers
network: true
overview: 'Kii is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Fuel Management, Tank Monitoring, and Compliance.


  Kii''s developer surface includes pricing, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kii/kii-2026-12-08T222743.png
security:
- kind: domain-security
  name: Kii Domain Security
  slug: kii-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kii
tags:
- Company
- IoT
- Fuel Management
- Tank Monitoring
- Compliance
website: https://en.kii.com/
---
