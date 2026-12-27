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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/getclair/hosts/getclair-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getclair-hosts.yml
- group: other
  href: https://artifacts.apis.io/getclair/vendors/getclair-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getclair-vendors.yml
- group: build
  href: https://artifacts.apis.io/getclair/packages/getclair-packages.yml
  title: ''
  type: SDKs
  url: packages/getclair-packages.yml
- group: build
  href: https://artifacts.apis.io/getclair/packages/getclair-packages.yml
  title: ''
  type: Packages
  url: packages/getclair-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.getclair.com/legal/terms-of-use.pdf
- group: operate
  title: ''
  type: Support
  url: https://getclair.com/employees/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getclair.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getclair.com/pdfs/privacy-policy.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://getclair.com/about/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getclair
- group: auth
  href: https://artifacts.apis.io/getclair/security/getclair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getclair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getclair.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract discovered despite probing known API hosts.
  evidence:
  - status: 403
    url: https://api.getclair.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Clair offers embedded on‑demand pay services that let employees access earned wages before payday. The platform integrates directly into payroll, workforce management, and other employee‑facing applications, so workers receive advances without a separate financial app. Clair handles lending, compliance, and repayment, allowing partner platforms to generate revenue while providing a compliant financial benefit to their workforce.
image: https://framerusercontent.com/images/CWcBA0ZvC0kbrxgqarzXHzwMaXU.png
layout: provider
modified: '2026-12-02'
name: Clair
nav: Providers
network: true
overview: 'Clair is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include On-Demand Pay, Earned Wage Access, Embedded Finance, Payroll Platforms, and Workforce Management.


  Clair''s developer surface includes support and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getclair/getclair-2026-12-08T212018.png
security:
- kind: domain-security
  name: Clair Domain Security
  slug: getclair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getclair
tags:
- On-Demand Pay
- Earned Wage Access
- Embedded Finance
- Payroll Platforms
- Workforce Management
- Financial Services
- AI Underwriting
website: https://getclair.com
---
