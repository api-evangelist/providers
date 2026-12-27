---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sitepro/plans/sitepro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitepro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sitepro/changelog/sitepro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sitepro-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sitepro/authentication/sitepro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sitepro-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sitepro/llms/sitepro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitepro-llms.txt
- group: other
  href: https://artifacts.apis.io/sitepro/hosts/sitepro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sitepro-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitepro/vendors/sitepro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sitepro-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sitepro.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sitepro.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sitepro.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sitepro.com/plans-pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.sitepro.com/news/employee-spotlight-greg-stout
- group: other
  title: ''
  type: Leadership
  url: https://www.sitepro.com/department/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sitepro.com/docs/guides/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.sitepro.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.sitepro.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sitepro.com/
- group: auth
  href: https://artifacts.apis.io/sitepro/security/sitepro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitepro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sitepro.com
coverage:
  checked: '2026-12-21'
  detail: SitePro lists API capabilities but provides no machine‑readable OpenAPI or other contract on its public pages.
  evidence:
  - status: 200
    url: https://www.sitepro.com/products/apis-integrations
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: SitePro provides industrial automation software for real‑time control and monitoring of critical infrastructure. Their platform offers remote access, code‑free configuration, regulatory reporting, and integration via APIs, serving sectors such as oil & gas, water, power generation, and data centers. The solution emphasizes rapid deployment, 24/7 support, and continuous innovation to improve operational efficiency and safety.
image: https://www.sitepro.com/wp-content/uploads/2026/01/SitePro-Facebook-LinkedIn.png
layout: provider
modified: '2026-12-21'
name: SitePro
nav: Providers
network: true
overview: 'SitePro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial Automation, Real-Time Control, Infrastructure Management, and Remote Operations.


  SitePro''s developer surface includes changelog, authentication, pricing, getting-started guide, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: SitePro Plans Pricing
  plan_count: 6
  slug: sitepro-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 50.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SitePro Authentication
  slug: sitepro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SitePro Domain Security
  slug: sitepro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sitepro
tags:
- Industrial Automation
- Real-Time Control
- Infrastructure Management
- Remote Operations
website: https://www.sitepro.com
---
