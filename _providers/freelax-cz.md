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
- description: API documentation for Freelax's self‑employed financial outlook services.
  name: Freelax API
  slug: freelax-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/freelax-cz/changelog/freelax-cz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freelax-cz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/freelax-cz/security/freelax-cz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/freelax-cz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freelax-cz/well-known/freelax-cz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freelax-cz-security.txt
- group: agent
  href: https://artifacts.apis.io/freelax-cz/well-known/freelax-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freelax-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/freelax-cz/hosts/freelax-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freelax-cz-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freelax.cz/terms
- group: operate
  title: ''
  type: Support
  url: https://freelax.cz/datovka-ds/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freelax.cz/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://freelax.cz/news
- group: docs
  title: ''
  type: Documentation
  url: https://freelax.cz/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://freelax.cz/datovka-ds/changelog
- group: auth
  href: https://artifacts.apis.io/freelax-cz/security/freelax-cz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freelax-cz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freelax-cz/security/freelax-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freelax-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freelax.cz/
coverage:
  checked: '2026-11-09'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.freelax.cz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Freelax provides a comprehensive Czech OSVČ (self‑employed) year outlook, covering tax, health and social insurance, DPH thresholds, and statutory actions, helping freelancers understand their financial obligations and plan ahead.
image: https://freelax.cz/opengraph-image
layout: provider
modified: '2026-11-08'
name: Freelax
nav: Providers
network: true
overview: 'Freelax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Tax, Freelance, Czech Republic, and OSVČ.


  Freelax''s developer surface includes changelog, support, documentation, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.09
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
    developer_ergonomics: 14.0
    discoverability: 69.6
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freelax-cz/freelax-cz-2026-12-08T210759.png
security:
- kind: domain-security
  name: Freelax Domain Security
  slug: freelax-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Freelax Vulnerability Disclosure
  slug: freelax-cz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: freelax-cz
tags:
- Finance
- Tax
- Freelance
- Czech Republic
- OSVČ
- Company
website: https://freelax.cz/
---
