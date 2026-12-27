---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
- group: agent
  href: https://artifacts.apis.io/naturstrom/llms/naturstrom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naturstrom-llms.txt
- group: other
  href: https://artifacts.apis.io/naturstrom/hosts/naturstrom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naturstrom-hosts.yml
- group: auth
  href: https://artifacts.apis.io/naturstrom/security/naturstrom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naturstrom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naturstrom.de/
- group: company
  title: ''
  type: Blog
  url: https://www.naturstrom.de/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.naturstrom.de/service/kontakt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naturstrom.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.naturstrom.de/agb
- group: other
  href: https://artifacts.apis.io/naturstrom/privacy/naturstrom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/naturstrom-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: Attempts to fetch common OpenAPI and GraphQL endpoints returned 404, indicating no machine‑readable specification is published.
  evidence:
  - status: 404
    url: https://www.naturstrom.de/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Naturstrom AG is a German energy provider that supplies 100 % renewable electricity, green gas, heating solutions and e‑mobility services to residential and business customers. The company emphasizes sustainability, offers transparent tariffs, and operates under the corporate headquarters in Düsseldorf. It provides customer portals for account management and publishes information about its services, pricing, terms, and privacy policies on its public website.
image: https://www.naturstrom.de/Privatkunden/_processed_/f/0/csm_naturstrom_privatkunden_strom_header_a77030f48b.jpg
layout: provider
modified: '2026-10-28'
name: Naturstrom
nav: Providers
network: true
overview: 'Naturstrom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Renewables, Electricity, Germany, and Sustainability.


  Naturstrom''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naturstrom/naturstrom-2026-11-03T140029.png
security:
- kind: authentication
  name: Naturstrom Authentication
  slug: naturstrom-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Naturstrom Domain Security
  slug: naturstrom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: naturstrom
tags:
- Energy
- Renewables
- Electricity
- Germany
- Sustainability
- Company
website: https://naturstrom.de/
---
