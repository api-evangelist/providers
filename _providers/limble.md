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
api_count: 1
apis:
- description: Limble provides a cloud‑based CMMS platform with a public developer portal and documentation.
  name: Limble API
  slug: limble-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: design
  href: https://artifacts.apis.io/limble/conformance/limble-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limble-conformance.yml
- group: agent
  href: https://artifacts.apis.io/limble/llms/limble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limble-llms.txt
- group: auth
  href: https://artifacts.apis.io/limble/well-known/limble-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limble-help-security.txt
- group: agent
  href: https://artifacts.apis.io/limble/well-known/limble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limble-well-known.yml
- group: other
  href: https://artifacts.apis.io/limble/hosts/limble-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limble-hosts.yml
- group: other
  href: https://artifacts.apis.io/limble/vendors/limble-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limble-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://limble.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.limble.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://limble.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://limble.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://limble.com/news
- group: start
  title: ''
  type: Login
  url: https://community.limble.com/entry/signin
- group: other
  title: ''
  type: Leadership
  url: https://limble.com/learn/management
- group: operate
  title: ''
  type: ChangeLog
  url: https://limble.com/releases
- group: company
  title: ''
  type: Blog
  url: https://limble.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.limble.com/
- group: auth
  href: https://artifacts.apis.io/limble/security/limble-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limble-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limble/security/limble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limble.com
coverage:
  checked: '2026-12-06'
  detail: Documentation is served as JavaScript‑rendered pages with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://help.limble.com/en/collections/18285844-get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Limble provides cloud‑based Computerized Maintenance Management System (CMMS) software that helps organizations schedule work orders, track assets, manage inventories, and gain insights through analytics. Their platform supports preventive and predictive maintenance, resource planning, and mobile field technician apps, serving industries such as manufacturing, food & beverage, energy, hospitality, healthcare, education, and construction. Limble aims to empower the humans who keep the world’s assets running, offering a modern, AI‑enhanced solution to reduce downtime and improve operational efficiency.
image: https://cdn.prod.website-files.com/695d658507ace930b906b9eb/69bd61e53cda8e501c41378c_OG%20Image.png
layout: provider
modified: '2026-12-05'
name: Limble
nav: Providers
network: true
overview: 'Limble is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CMMS, Maintenance, Asset Management, and Software-as-a-Service.


  Limble''s developer surface includes support, pricing, changelog, engineering blog, documentation, and 15 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 23.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 78.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limble/limble-2026-12-08T224733.png
security:
- kind: domain-security
  name: Limble Domain Security
  slug: limble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Limble Vulnerability Disclosure
  slug: limble-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: limble
tags:
- Company
- CMMS
- Maintenance
- Asset Management
- Software-as-a-Service
website: https://limble.com
---
