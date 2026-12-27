---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for LucidNest productivity platform
  name: LucidNest API
  slug: lucidnest-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lucidnest-io/plans/lucidnest-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucidnest-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lucidnest-io/llms/lucidnest-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucidnest-io-llms.txt
- group: other
  href: https://artifacts.apis.io/lucidnest-io/hosts/lucidnest-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lucidnest-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lucidnest-io/vendors/lucidnest-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lucidnest-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://lucidnest.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://lucidnest.io/changelog
- group: auth
  href: https://artifacts.apis.io/lucidnest-io/security/lucidnest-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucidnest-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lucidnest.io/
- group: docs
  title: ''
  type: Documentation
  url: https://lucidnest.io/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://lucidnest.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://lucidnest.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lucidnest.io/conditions-generales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lucidnest.io/politique-de-confidentialite
- group: operate
  title: ''
  type: StatusPage
  url: https://lucidnest.io/status
- group: operate
  title: ''
  type: Roadmap
  url: https://lucidnest.io/roadmap
coverage:
  checked: '2026-11-17'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://lucidnest.io/guide
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LucidNest is a Quebec‑based productivity platform that helps users capture, structure, and act on ideas using a unified workspace. It combines note‑taking, task management, project planning, and AI assistance in one app, aiming to reduce mental overload and support non‑linear thinking. The service offers integrations with popular tools, GDPR‑compliant data handling, and a focus on personal data ownership.
image: https://lucidnest.io/images/og-home.jpg
layout: provider
modified: '2026-11-17'
name: LucidNest
nav: Providers
network: true
overview: 'LucidNest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, Note Taking, Task Management, Artificial Intelligence, and Quebec.


  LucidNest''s developer surface includes changelog, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: LucidNest Plans Pricing
  plan_count: 3
  slug: lucidnest-io-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucidnest-io/lucidnest-io-2026-12-08T225503.png
security:
- kind: domain-security
  name: LucidNest Domain Security
  slug: lucidnest-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lucidnest-io
tags:
- Productivity
- Note Taking
- Task Management
- Artificial Intelligence
- Quebec
website: https://lucidnest.io/
---
