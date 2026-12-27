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
  href: https://artifacts.apis.io/silicondust/hosts/silicondust-hosts.yml
  title: ''
  type: Hosts
  url: hosts/silicondust-hosts.yml
- group: other
  href: https://artifacts.apis.io/silicondust/vendors/silicondust-vendors.yml
  title: ''
  type: Vendors
  url: vendors/silicondust-vendors.yml
- group: auth
  href: https://artifacts.apis.io/silicondust/security/silicondust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silicondust-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://silicondust.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.silicondust.com/support/downloads.html
- group: operate
  title: ''
  type: Support
  url: https://www.silicondust.com/contact-support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silicondust.com/privacy-information.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silicondust.com/terms-and-conditions.html
- group: other
  title: ''
  type: Image
  url: https://www.silicondust.com/favicon.ico
- group: commercial
  href: https://artifacts.apis.io/silicondust/terms/silicondust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silicondust-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silicondust/privacy/silicondust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silicondust-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/silicondust/eligibility/silicondust-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/silicondust-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/silicondust/ai-preferences/silicondust-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/silicondust-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/silicondust/data-license/silicondust-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/silicondust-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: SiliconDust does not provide a public developer program or API documentation.
  evidence:
  - status: 0
    url: https://api.silicondust.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: SiliconDust, the maker of HDHomeRun devices, provides networked TV tuners that enable users to stream over‑the‑air broadcast television to multiple screens and devices in their home. The company offers a range of products such as the HDHomeRun FLEX, FLEX DUO, FLEX QUATRO and FLEX 4K, supporting both ATSC 1.0 and ATSC 3.0 (NextGen TV) broadcasts. Customers can watch live TV, record shows to a USB drive, and access a free companion app for iOS, Android, Roku, Apple TV, Xbox and other platforms. SiliconDust also supplies commercial and MDU solutions for multi‑dwelling units, broadcasters and government education sectors.
layout: provider
modified: '2026-10-28'
name: SiliconDust (HDHomeRun)
nav: Providers
network: true
overview: 'SiliconDust (HDHomeRun) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Streaming, TV, and Consumer Electronics.


  SiliconDust (HDHomeRun)''s developer surface includes documentation, support, and 12 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/silicondust/silicondust-2026-11-03T143208.png
security:
- kind: domain-security
  name: SiliconDust (HDHomeRun) Domain Security
  slug: silicondust-domain-security
  summary_line: TLSv1.3 · DMARC
slug: silicondust
tags:
- Company
- Hardware
- Streaming
- TV
- Consumer Electronics
website: https://silicondust.com/
---
