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
- description: API for Olia platform offering practice management and invoicing features. Documentation is at the Olia docs site.
  name: Olia API
  slug: olia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/olia-app-fr/llms/olia-app-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olia-app-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/olia-app-fr/well-known/olia-app-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/olia-app-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/olia-app-fr/hosts/olia-app-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/olia-app-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/olia-app-fr/vendors/olia-app-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/olia-app-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/olia-app-fr/security/olia-app-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olia-app-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://olia-app.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.olia-app.fr/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.olia-app.fr/
- group: start
  title: ''
  type: GettingStarted
  url: https://olia-app.fr/fonctionnalites
- group: operate
  title: ''
  type: Support
  url: https://espace.olia-app.fr/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.olia-app.fr/aspects-legaux/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.olia-app.fr/aspects-legaux/cgu
coverage:
  checked: '2026-11-19'
  detail: Documentation is publicly available but no machine‑readable OpenAPI, GraphQL or AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://docs.olia-app.fr/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Olia is a French SaaS platform offering AI‑enhanced practice management and electronic invoicing for law firms. It integrates with Claude and ChatGPT to let lawyers record time, manage dossiers, generate fee agreements and issue Factur‑X compliant invoices directly from conversational interfaces. The service provides a web‑based dashboard, client and team collaboration tools, and connects to common office suites. Olia aims to streamline legal workflows with AI assistance while ensuring compliance with French legal standards.
image: https://olia-app.fr/opengraph-image
layout: provider
modified: '2026-11-19'
name: Olia
nav: Providers
network: true
overview: 'Olia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Software-as-a-Service, Artificial Intelligence, Practice Management, and France.


  Olia''s developer surface includes documentation, API reference, getting-started guide, support, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Olia Domain Security
  slug: olia-app-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: olia-app-fr
tags:
- Legal Tech
- Software-as-a-Service
- Artificial Intelligence
- Practice Management
- France
website: https://olia-app.fr/
---
