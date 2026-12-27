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
- description: API for Launcholio services
  name: Launcholio API
  slug: launcholio-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/launcholio-com/plans/launcholio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launcholio-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/launcholio-com/llms/launcholio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launcholio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/launcholio-com/hosts/launcholio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/launcholio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/launcholio-com/vendors/launcholio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/launcholio-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://launcholio.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://launcholio.com/blog
- group: auth
  href: https://artifacts.apis.io/launcholio-com/security/launcholio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launcholio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launcholio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launcholio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launcholio.com/privacy
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API endpoints.
  evidence:
  - status: 404
    url: https://launcholio.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Launcholio provides practical website SEO audits, a directory of indie SaaS and AI tools, and badge management for indie founders. It helps founders launch with evidence‑backed checklists, submit products to a curated directory, and manage directory badges, all through an easy‑to‑use web platform.
image: https://launcholio.com/opengraph-image
layout: provider
modified: '2026-11-14'
name: Launcholio
nav: Providers
network: true
overview: 'Launcholio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Indie, Software-as-a-Service, Directory, and Badge Management.


  Launcholio''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Launcholio Plans Pricing
  plan_count: 7
  slug: launcholio-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launcholio-com/launcholio-com-2026-12-08T224019.png
security:
- kind: domain-security
  name: Launcholio Domain Security
  slug: launcholio-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: launcholio-com
tags:
- SEO
- Indie
- Software-as-a-Service
- Directory
- Badge Management
- Company
website: https://launcholio.com/
---
