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
  href: https://artifacts.apis.io/getrewired-org/hosts/getrewired-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getrewired-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/getrewired-org/vendors/getrewired-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getrewired-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrewired.org/terms
- group: operate
  title: ''
  type: Support
  url: https://getrewired.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrewired.org/privacy
- group: company
  title: ''
  type: Blog
  url: https://getrewired.org/blog
- group: auth
  href: https://artifacts.apis.io/getrewired-org/security/getrewired-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrewired-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrewired.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://getrewired.org/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: LOCK IN is a screen‑time and social‑media detox app for iPhone. It enforces a 14‑day block via Apple Screen Time, then lets users allocate a 30‑minute daily budget across apps. The app offers weekly and yearly subscription plans ranging from $4.99 to $29.99. It aims to reduce digital addiction and improve focus through enforced usage limits.
image: https://getrewired.org/og-image.png
layout: provider
modified: '2026-11-10'
name: LOCK IN
nav: Providers
network: true
overview: 'LOCK IN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Productivity, iOS, and Wellness.


  LOCK IN''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getrewired-org/getrewired-org-2026-12-08T212153.png
security:
- kind: domain-security
  name: LOCK IN Domain Security
  slug: getrewired-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getrewired-org
tags:
- Company
- Health
- Productivity
- iOS
- Wellness
website: https://getrewired.org/
---
