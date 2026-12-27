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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/polisen/security/polisen-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/polisen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polisen/well-known/polisen-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/polisen-security.txt
- group: agent
  href: https://artifacts.apis.io/polisen/well-known/polisen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polisen-well-known.yml
- group: other
  href: https://artifacts.apis.io/polisen/hosts/polisen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polisen-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polisen.se/en/laws-and-regulations/travel-to-and-stay-in-sweden/terms-of-stay-in-sweden/
- group: auth
  href: https://artifacts.apis.io/polisen/security/polisen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polisen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polisen/security/polisen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polisen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polisen.se/
- group: docs
  title: ''
  type: Documentation
  url: https://polisen.se/om-polisen/om-webbplatsen/oppna-data/api-over-polisens-handelser/
coverage:
  checked: '2026-10-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered on any owned host.
  evidence:
  - status: 0
    url: https://api.polisen.se/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Polisen is Sweden’s national police authority, responsible for law enforcement, public safety, and crime prevention across the country. The agency provides public information, services, and resources through its website, including crime statistics, reporting tools, and guidance for citizens. While primarily a governmental organization, its digital platforms expose various APIs for data access, service integration, and public engagement, making it a relevant entity for API profiling and integration efforts.
image: https://polisen.se/contentassets/8c8311b0de514a09b6ae2f84e5afab9d/polisen_twitter_image.png
layout: provider
modified: '2026-10-15'
name: Polisen
nav: Providers
network: true
overview: 'Polisen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Law Enforcement, Public Safety, and Sweden.


  Polisen''s developer surface includes documentation and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.06
      facet: regulatory
      mean: 13.3
      score: 20.4
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polisen/polisen-2026-11-03T141340.png
security:
- kind: domain-security
  name: Polisen Domain Security
  slug: polisen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Polisen Vulnerability Disclosure
  slug: polisen-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: polisen
tags:
- Company
- Government
- Law Enforcement
- Public Safety
- Sweden
website: https://polisen.se/
---
