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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Robells provides a bilingual task board API, but no machine‑readable contract was found.
  name: Robells API
  slug: robells-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/robells-io/llms/robells-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robells-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/robells-io/well-known/robells-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robells-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/robells-io/hosts/robells-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robells-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/robells-io/vendors/robells-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robells-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/robells-io/security/robells-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robells-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robells.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://robells.io/connect
- group: docs
  title: ''
  type: Documentation
  url: https://robells.io/about
- group: start
  title: ''
  type: GettingStarted
  url: https://robells.io/about
- group: commercial
  title: ''
  type: Pricing
  url: https://robells.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robells.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robells.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://robells.io/contact
created: '2026-11-23'
description: Robells provides a bilingual task board for small teams, offering kanban, checklist, table, and card views with live updates, recurring tasks, and push notifications. Based in Tel Aviv, Israel, the product is hosted and not open‑source, targeting teams up to five members for free and paid plans for larger groups. The platform supports AI integrations under scoped permissions and emphasizes direct communication with the development team via contact@robells.io.
image: https://robells.io/og.png
layout: provider
modified: '2026-11-23'
name: Robells
nav: Providers
network: true
overview: 'Robells is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Task Board, Collaboration, AI Integration, and Tel-Aviv.


  Robells'' developer surface includes documentation, getting-started guide, pricing, support, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Robells Domain Security
  slug: robells-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: robells-io
tags:
- Task Board
- Collaboration
- AI Integration
- Tel-Aviv
website: https://robells.io/
---
