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
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/zitli-ch/plans/zitli-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zitli-ch-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zitli-ch/llms/zitli-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zitli-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/zitli-ch/well-known/zitli-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zitli-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/zitli-ch/hosts/zitli-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zitli-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/zitli-ch/vendors/zitli-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zitli-ch-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://zitli.ch/de/security
- group: start
  title: ''
  type: Login
  url: https://app.zitli.ch/auth/login
- group: auth
  href: https://artifacts.apis.io/zitli-ch/security/zitli-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zitli-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zitli.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://zitli.ch/en
- group: commercial
  title: ''
  type: Pricing
  url: https://zitli.ch/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zitli.ch/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zitli.ch/en/privacy
- group: company
  title: ''
  type: About
  url: https://zitli.ch/en/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.zitli.ch/
coverage:
  checked: '2026-11-29'
  detail: The provider's documentation pages contain no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 404
    url: https://api.zitli.ch/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Zitli provides an online appointment booking tool tailored for the Swiss market. It supports multilingual interfaces (German, French, Italian, English), integrates with local payment methods like TWINT and QR‑bill, and automatically handles canton‑specific holidays. Users can create booking pages for practices, teams, or companies, sync calendars with Google, Outlook or Apple, and leverage AI assistants such as Claude and ChatGPT. Zitli emphasizes Swiss data residency, GDPR compliance, and transparent pricing with a free tier and paid plans in CHF.
image: https://zitli.ch/opengraph-image
layout: provider
modified: '2026-11-29'
name: Zitli
nav: Providers
network: true
overview: 'Zitli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Swiss, Appointment, Multilingual, and Payments.


  Zitli''s developer surface includes documentation, pricing, and 13 more developer resources.'
plans:
- name: Zitli Plans Pricing
  plan_count: 2
  slug: zitli-ch-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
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
  previous_composite: 21.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zitli Domain Security
  slug: zitli-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zitli-ch
tags:
- Scheduling
- Swiss
- Appointment
- Multilingual
- Payments
website: https://zitli.ch/
---
