---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/plans/praatmetjeboekhouding-nl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/praatmetjeboekhouding-nl-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://praatmetjeboekhouding.nl/kwetsbaarheid-melden
- group: auth
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/authentication/praatmetjeboekhouding-nl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/praatmetjeboekhouding-nl-authentication.yml
- group: agent
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/llms/praatmetjeboekhouding-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praatmetjeboekhouding-nl-llms.txt
- group: auth
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/well-known/praatmetjeboekhouding-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/praatmetjeboekhouding-nl-security.txt
- group: agent
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/well-known/praatmetjeboekhouding-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/praatmetjeboekhouding-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/hosts/praatmetjeboekhouding-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/praatmetjeboekhouding-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/vendors/praatmetjeboekhouding-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/praatmetjeboekhouding-nl-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://praatmetjeboekhouding.nl/setup
- group: auth
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/security/praatmetjeboekhouding-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/praatmetjeboekhouding-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/praatmetjeboekhouding-nl/security/praatmetjeboekhouding-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praatmetjeboekhouding-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://praatmetjeboekhouding.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://praatmetjeboekhouding.nl/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://praatmetjeboekhouding.nl/pricing
- group: operate
  title: ''
  type: Support
  url: https://praatmetjeboekhouding.nl/support
- group: company
  title: ''
  type: Blog
  url: https://praatmetjeboekhouding.nl/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://praatmetjeboekhouding.nl/voorwaarden
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://praatmetjeboekhouding.nl/privacy
coverage:
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.praatmetjeboekhouding.nl/openapi.json
  - status: 404
    url: https://api.praatmetjeboekhouding.nl/openapi.yaml
  - status: 404
    url: https://api.praatmetjeboekhouding.nl/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Praat met je Boekhouding is a Dutch service that connects Exact Online accounting software with AI assistants such as ChatGPT, Claude, Copilot and other models. It enables users to ask natural‑language questions about their finances, retrieve invoices, forecasts, and even automate bookkeeping actions directly from the accounting system. The platform offers a free tier with limited queries and paid plans for higher usage, providing a conversational interface to streamline financial reporting and decision‑making.
image: https://praatmetjeboekhouding.nl/og-image.png
layout: provider
modified: '2026-11-21'
name: Praat met je Boekhouding
nav: Providers
network: true
overview: 'Praat met je Boekhouding is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Artificial Intelligence, Automation, and Dutch.


  Praat met je Boekhouding''s developer surface includes authentication, getting-started guide, documentation, pricing, support, engineering blog, and 12 more developer resources.'
plans:
- name: Praat met je Boekhouding Plans Pricing
  plan_count: 5
  slug: praatmetjeboekhouding-nl-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 25.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Praat met je Boekhouding Authentication
  slug: praatmetjeboekhouding-nl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Praat met je Boekhouding Domain Security
  slug: praatmetjeboekhouding-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Praat met je Boekhouding Vulnerability Disclosure
  slug: praatmetjeboekhouding-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: praatmetjeboekhouding-nl
tags:
- Company
- Accounting
- Artificial Intelligence
- Automation
- Dutch
website: https://praatmetjeboekhouding.nl/
---
