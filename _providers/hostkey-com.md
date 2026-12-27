---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Hostkey services as listed on their documentation page.
  name: Hostkey API
  slug: hostkey-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hostkey-com/plans/hostkey-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hostkey-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hostkey-com/changelog/hostkey-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hostkey-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hostkey-com/authentication/hostkey-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hostkey-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hostkey-com/conformance/hostkey-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hostkey-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/hostkey-com/hosts/hostkey-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hostkey-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hostkey-com/vendors/hostkey-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hostkey-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hostkey.com/documentation/general/terms_of_service/
- group: operate
  title: ''
  type: StatusPage
  url: http://status.hostkey.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hostkey.com/about-us/legal/privacy-statement/
- group: commercial
  title: ''
  type: Pricing
  url: https://hostkey.com/apps/managed-apps/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://hostkey.com/news/
- group: start
  title: ''
  type: Login
  url: https://hostkey.com/login/
- group: docs
  title: ''
  type: Documentation
  url: https://hostkey.com/documentation
- group: company
  title: ''
  type: Blog
  url: https://hostkey.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://hostkey.com/documentation/apidocs/
- group: start
  title: ''
  type: GettingStarted
  url: https://hostkey.com/blog/193-jupyterlab-on-a-gpu-server-the-complete-setup-guide-for-teams-2026-edition/
- group: auth
  href: https://artifacts.apis.io/hostkey-com/security/hostkey-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostkey-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hostkey.com/
coverage:
  checked: '2026-11-11'
  detail: The provider's documentation page returns HTML but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://hostkey.com/documentation/apidocs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hostkey provides dedicated and bare‑metal servers, GPU‑enabled machines, and virtual private servers across data centres in Europe, Turkey and the USA. Their offering includes enterprise‑grade hardware, DDoS protection, fast provisioning, and 24/7 technical support for custom projects.
image: https://hostkey.com/storage/hostkey-dedicated-servers-1200x630_4a8ba3bb.jpg
layout: provider
modified: '2026-11-11'
name: Hostkey
nav: Providers
network: true
overview: 'Hostkey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dedicated Servers, GPU Servers, VPS, Object Storage, and Data Center Services.


  Hostkey''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, API reference, getting-started guide, and 11 more developer resources.'
plans:
- name: Hostkey Plans Pricing
  plan_count: 9
  slug: hostkey-com-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 32.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.55
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 58.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hostkey-com/hostkey-com-2026-12-08T215105.png
security:
- kind: authentication
  name: Hostkey Authentication
  slug: hostkey-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hostkey Domain Security
  slug: hostkey-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hostkey-com
tags:
- Dedicated Servers
- GPU Servers
- VPS
- Object Storage
- Data Center Services
- Managed Service
- Cloud Infrastructure
website: https://hostkey.com/
---
