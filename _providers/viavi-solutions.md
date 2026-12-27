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
- description: Developer portal for VIAVI Solutions providing API documentation and resources.
  name: VIAVI Developer Portal
  slug: viavi-developer-portal
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/viavi-solutions/hosts/viavi-solutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viavi-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/viavi-solutions/vendors/viavi-solutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/viavi-solutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viavisolutions.com/en-us/corporate/legal/terms-use
- group: operate
  title: ''
  type: Support
  url: https://www.viavisolutions.com/en-us/support/customer-support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.viavisolutions.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viavisolutions.com/en-us/corporate/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.viavisolutions.com/en-us/corporate/news-and-events/news
- group: other
  title: ''
  type: Leadership
  url: https://www.viavisolutions.com/en-us/corporate/about-us/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.viavisolutions.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.viavisolutions.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.viavisolutions.com/
- group: auth
  href: https://artifacts.apis.io/viavi-solutions/security/viavi-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viavi-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.viavisolutions.com/en-us
coverage:
  checked: '2026-12-25'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://portal.viavisolutions.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: VIAVI Solutions provides network test, monitoring, and assurance solutions for telecom, enterprise, and cloud service providers. The company offers a broad portfolio of hardware and software products, including network testers, emulators, AI‑driven analytics, and cloud‑based test‑as‑a‑service platforms. It serves customers in over 120 countries across multiple market segments, delivering visibility and performance validation for 5G, Wi‑Fi, optical, and data‑center networks.
image: https://www.viavisolutions.com/themes/custom/viavi/viavi-og-image.jpg
layout: provider
modified: '2026-12-25'
name: VIAVI Solutions
nav: Providers
network: true
overview: 'VIAVI Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Network Testing, Monitoring, Assurance, Telecommunications, and Cloud.


  VIAVI Solutions'' developer surface includes support, engineering blog, documentation, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 16.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.63
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VIAVI Solutions Domain Security
  slug: viavi-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: viavi-solutions
tags:
- Network Testing
- Monitoring
- Assurance
- Telecommunications
- Cloud
website: https://www.viavisolutions.com/en-us
---
