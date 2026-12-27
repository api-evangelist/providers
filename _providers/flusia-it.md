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
- description: Developer portal for Flusia CRM offering API reference and integration guides.
  name: Flusia API
  slug: flusia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/flusia-it/well-known/flusia-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flusia-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/flusia-it/hosts/flusia-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flusia-it-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flusia.it/
- group: start
  title: ''
  type: SignUp
  url: https://app.flusia.it/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flusia.it/it/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://flusia.it/it/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.flusia.it/
- group: auth
  href: https://artifacts.apis.io/flusia-it/security/flusia-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flusia-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flusia.it/
coverage:
  checked: '2026-11-08'
  detail: Developer portal at https://dev.flusia.it/ renders JavaScript and provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://dev.flusia.it/
  - status: 404
    url: https://api.flusia.it/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Flusia provides an all‑in‑one CRM platform for Italian businesses, integrating sales, projects, communication and invoicing into a single web‑based application. Users can manage clients, teams and processes, with features like WhatsApp integration, AI assistance, and a 30‑day free trial. The service targets SMEs seeking to streamline operations and reduce tool sprawl.
image: https://flusia.it/og-image.png
layout: provider
modified: '2026-11-08'
name: Flusia
nav: Providers
network: true
overview: 'Flusia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Software-as-a-Service, Italian, and Small Business.


  Flusia''s developer surface includes signup flow, engineering blog, documentation, and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flusia-it/flusia-it-2026-12-08T210138.png
security:
- kind: domain-security
  name: Flusia Domain Security
  slug: flusia-it-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flusia-it
tags:
- Company
- CRM
- Software-as-a-Service
- Italian
- Small Business
website: https://flusia.it/
---
