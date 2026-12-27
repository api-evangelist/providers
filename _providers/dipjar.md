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
- description: DipJar provides donation kiosk solutions integrated into Kind Kiosk, offering hardware and software for charitable giving.
  name: DipJar
  slug: dipjar
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/dipjar/changelog/dipjar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dipjar-changelog.yml
- group: agent
  href: https://artifacts.apis.io/dipjar/llms/dipjar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dipjar-llms.txt
- group: other
  href: https://artifacts.apis.io/dipjar/hosts/dipjar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dipjar-hosts.yml
- group: other
  href: https://artifacts.apis.io/dipjar/vendors/dipjar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dipjar-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.kindkiosk.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://kindkiosk.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kindkiosk
- group: auth
  href: https://artifacts.apis.io/dipjar/security/dipjar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dipjar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kindkiosk.com/dipjar
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kindkiosk.com
- group: docs
  title: ''
  type: Documentation
  url: https://guides.kindkiosk.com
- group: company
  title: ''
  type: Blog
  url: https://kindkiosk.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kindkiosk.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kindkiosk.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kindkiosk.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://kindkiosk.com/contact
coverage:
  checked: '2026-11-30'
  detail: The DipJar page provides product information but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://kindkiosk.com/dipjar
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DipJar provides donation kiosk solutions that enable charitable giving through tap-to-donate hardware and software. Originally a standalone company, DipJar’s technology and brand have been integrated into Kind Kiosk, which now offers full‑size, tabletop, handheld and event kiosks. Users can accept one‑time or recurring donations, track contributions via an online dashboard, and customize branding. Pricing starts at $299 for hardware with subscription plans from $49‑$54 per month. The platform supports integrations with popular fundraising tools and offers a donor‑managed fee option to ensure 100% of gifts reach nonprofits.
image: https://kindkiosk.com/_astro/default-og.DavDf3WI.png
layout: provider
modified: '2026-11-30'
name: DipJar
nav: Providers
network: true
overview: 'DipJar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Donation, Kiosk, Non-Profit, and Payments.


  DipJar''s developer surface includes changelog, documentation, engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 21.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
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
security:
- kind: domain-security
  name: DipJar Domain Security
  slug: dipjar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dipjar
tags:
- Company
- Donation
- Kiosk
- Non-Profit
- Payments
website: https://kindkiosk.com/dipjar
---
