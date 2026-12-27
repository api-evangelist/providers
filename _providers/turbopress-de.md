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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: turbopress Hosting API providing management of hosting accounts, sites and backups.
  name: turbopress-hosting
  slug: turbopress-hosting
artifact_total: 3
asyncapis:
- description: ''
  name: Turbopress De Webhooks
  slug: turbopress-de-webhooks
common:
- group: design
  href: https://artifacts.apis.io/turbopress-de/asyncapi/turbopress-de-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/turbopress-de-webhooks.yml
- group: build
  href: https://artifacts.apis.io/turbopress-de/cli/turbopress-de-cli.yml
  title: ''
  type: CLI
  url: cli/turbopress-de-cli.yml
- group: agent
  href: https://artifacts.apis.io/turbopress-de/llms/turbopress-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turbopress-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/turbopress-de/well-known/turbopress-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turbopress-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/turbopress-de/hosts/turbopress-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turbopress-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/turbopress-de/vendors/turbopress-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turbopress-de-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turbopress.de/datenschutz/
- group: start
  title: ''
  type: Login
  url: https://panel.turbopress.de/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://turbopress.de/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://panel.turbopress.de/api/reference/
- group: auth
  href: https://artifacts.apis.io/turbopress-de/security/turbopress-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turbopress-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turbopress.de/
- group: docs
  title: ''
  type: Documentation
  url: https://turbopress.de/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://turbopress.de/wordpress-hosting/#pakete
- group: company
  title: ''
  type: About
  url: https://turbopress.de/ueber-uns/
- group: operate
  title: ''
  type: Contact
  url: https://turbopress.de/kontakt/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.turbopress.de/
created: '2026-11-27'
description: Turbopress provides managed WordPress hosting services based in Dresden, Germany. Founded in 2023 by Robert Klikics and Katharina Porepp, the company offers a range of hosting plans, AI‑assisted website building tools, free site migrations, and a 30‑day money‑back guarantee. It targets agencies, developers, and small businesses seeking scalable, secure WordPress solutions with integrated AI features and German‑based data protection compliance.
image: https://turbopress.de/wp-content/uploads/2026/02/wordpress_hosting-e1777046750122.png
layout: provider
modified: '2026-11-27'
name: turbopress
nav: Providers
network: true
overview: 'turbopress is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, WordPress, Artificial Intelligence, Germany, and Software-as-a-Service.


  The turbopress catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  turbopress'' developer surface includes CLI, changelog, API reference, documentation, pricing, and 12 more developer resources.'
random_paper: 39
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 31.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: turbopress Domain Security
  slug: turbopress-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turbopress-de
tags:
- Hosting
- WordPress
- Artificial Intelligence
- Germany
- Software-as-a-Service
website: https://turbopress.de/
---
