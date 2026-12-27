---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/longbook-app/plans/longbook-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/longbook-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/longbook-app/changelog/longbook-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/longbook-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/longbook-app/security/longbook-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/longbook-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/longbook-app/llms/longbook-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/longbook-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/longbook-app/well-known/longbook-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/longbook-app-security.txt
- group: agent
  href: https://artifacts.apis.io/longbook-app/well-known/longbook-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/longbook-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/longbook-app/hosts/longbook-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/longbook-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/longbook-app/vendors/longbook-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/longbook-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/longbook-app/packages/longbook-app-packages.yml
  title: ''
  type: SDKs
  url: packages/longbook-app-packages.yml
- group: build
  href: https://artifacts.apis.io/longbook-app/packages/longbook-app-packages.yml
  title: ''
  type: Packages
  url: packages/longbook-app-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://longbook.app/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://longbook.app/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://longbook.app/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://longbook.app/help/getting-started-on-iphone-and-mac/
- group: auth
  href: https://artifacts.apis.io/longbook-app/security/longbook-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/longbook-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/longbook-app/security/longbook-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/longbook-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://longbook.app/
- group: company
  title: ''
  type: Blog
  url: https://longbook.app/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://longbook.app/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://longbook.app/terms/
- group: auth
  href: https://artifacts.apis.io/longbook-app/security/longbook-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/longbook-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/longbook-app/security/longbook-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/longbook-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://longbook.app/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://longbook.app/mcp
  - status: 200
    url: https://longbook.app/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: Longbook is a SaaS platform that transforms bank statements into a searchable financial memory. Users can import their banking data, automate expense tracking, and receive AI‑generated insights across macOS and iOS. The service offers features like subscription management, automated reporting, and integrations with Claude and ChatGPT, all backed by a 7‑day refund policy and secure iCloud storage.
image: https://longbook.app/og/home.jpg?v=8e7501903e
layout: provider
modified: '2026-11-17'
name: Longbook
nav: Providers
network: true
overview: 'Longbook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bank Statements, financial memory, Personal Finance, iPhone App, and macOS app.


  Longbook''s developer surface includes changelog, support, pricing, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: Longbook Plans Pricing
  plan_count: 4
  slug: longbook-app-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 25.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/longbook-app/longbook-app-2026-12-08T225252.png
security:
- kind: domain-security
  name: Longbook Domain Security
  slug: longbook-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Longbook Vulnerability Disclosure
  slug: longbook-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: longbook-app
tags:
- Bank Statements
- financial memory
- Personal Finance
- iPhone App
- macOS app
website: https://longbook.app/
---
