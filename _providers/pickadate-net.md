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
    markdown_negotiation: true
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for scheduling events, dates and group activities as described on the website. No base URL is documented.
  name: Pickadate API
  slug: pickadate-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/pickadate-net/security/pickadate-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pickadate-net-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/pickadate-net/llms/pickadate-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pickadate-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/pickadate-net/well-known/pickadate-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pickadate-net-security.txt
- group: agent
  href: https://artifacts.apis.io/pickadate-net/well-known/pickadate-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pickadate-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/pickadate-net/hosts/pickadate-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pickadate-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/pickadate-net/vendors/pickadate-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pickadate-net-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://pickadate.net/organizers/login
- group: auth
  href: https://artifacts.apis.io/pickadate-net/security/pickadate-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pickadate-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pickadate-net/security/pickadate-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pickadate-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pickadate.net/
- group: docs
  title: ''
  type: Documentation
  url: https://pickadate.net/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pickadate.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pickadate.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://pickadate.net/about
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://pickadate.net/openapi.json
  - status: 0
    url: https://api.pickadate.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Pickadate.net is a small self‑funded project created by independent developer Miguel Marcos in Europe. It provides a free, open‑source Doodle‑alternative tool for scheduling events, dates and group activities. Users can create events without an account, which are automatically deleted after 30 days of inactivity. The service offers multiple language interfaces and focuses on privacy, with support contact at support@pickadate.net.
image: https://pickadate.net/static/img/og/pickadate-en-us.png?v=a1512a4ccac7
layout: provider
modified: '2026-11-20'
name: Pickadate.net
nav: Providers
network: true
overview: 'Pickadate.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Open Source, European, and Privacy.


  Pickadate.net''s developer surface includes documentation, support, and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 16.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pickadate.net Domain Security
  slug: pickadate-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pickadate.net Vulnerability Disclosure
  slug: pickadate-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pickadate-net
tags:
- Scheduling
- Open Source
- European
- Privacy
website: https://pickadate.net/
---
