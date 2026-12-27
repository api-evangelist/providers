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
- description: SmartCredit+ provides mortgage comparison and application APIs.
  name: SmartCredit+ API
  slug: smartcredit-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scplus-es/llms/scplus-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scplus-es-llms.txt
- group: other
  href: https://artifacts.apis.io/scplus-es/hosts/scplus-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scplus-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/scplus-es/vendors/scplus-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scplus-es-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.scplus.es/auth/sign-up
- group: auth
  href: https://artifacts.apis.io/scplus-es/security/scplus-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scplus-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scplus.es/
- group: docs
  title: ''
  type: Documentation
  url: https://www.scplus.es/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.scplus.es/
- group: company
  title: ''
  type: Blog
  url: https://www.scplus.es/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scplus.es/politica-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scplus.es/aviso-legal
- group: operate
  title: ''
  type: Contact
  url: mailto:hola@scplus.es
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on documented hosts.
  evidence:
  - status: 404
    url: https://www.scplus.es/openapi.json
  - status: 0
    url: https://api.scplus.es/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SmartCredit+ is a Spanish fintech platform that simplifies mortgage acquisition by combining artificial intelligence with expert human advisory. It offers free, transparent mortgage comparison across major Spanish banks, automates document handling, and provides end‑to‑end support from application to notary signing. The service is funded through agreements with partner banks, ensuring no cost to consumers while delivering faster, cost‑effective home financing solutions.
image: https://www.scplus.es/og-image.png?v=3
layout: provider
modified: '2026-11-23'
name: SmartCredit+
nav: Providers
network: true
overview: 'SmartCredit+ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Mortgage, Artificial Intelligence, Spain, and Consumer Finance.


  SmartCredit+''s developer surface includes signup flow, documentation, engineering blog, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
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
  previous_composite: 15.4
  provenance:
    mcp: derived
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
  name: SmartCredit+ Domain Security
  slug: scplus-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scplus-es
tags:
- Fintech
- Mortgage
- Artificial Intelligence
- Spain
- Consumer Finance
website: https://scplus.es/
---
