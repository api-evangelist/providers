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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/servicekuhn-ch/llms/servicekuhn-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servicekuhn-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/servicekuhn-ch/well-known/servicekuhn-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/servicekuhn-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/servicekuhn-ch/hosts/servicekuhn-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servicekuhn-ch-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://servicekuhn.ch/news/
- group: auth
  href: https://artifacts.apis.io/servicekuhn-ch/security/servicekuhn-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicekuhn-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servicekuhn.ch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://servicekuhn.ch/datenschutz/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.servicekuhn.ch/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Garage Kuhn AG is an independent Porsche specialist based in Thalwil, Switzerland. It offers comprehensive Porsche maintenance, repair, and customization services, including annual service, motor revision, brake and suspension work, climate service, PCCM installation, and more. The garage emphasizes transparent pricing, professional expertise, and a passion for Porsche vehicles, serving owners for over two decades with high customer satisfaction.
image: https://servicekuhn.ch/wp-content/uploads/2026/09/teilen-start-de.webp
layout: provider
modified: '2026-11-24'
name: Garage Kuhn AG
nav: Providers
network: true
overview: Garage Kuhn AG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Services, Porsche, Switzerland, and Garage.
random_paper: 39
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.04
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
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
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Garage Kuhn AG Domain Security
  slug: servicekuhn-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: servicekuhn-ch
tags:
- Automotive
- Services
- Porsche
- Switzerland
- Garage
website: https://servicekuhn.ch/
---
