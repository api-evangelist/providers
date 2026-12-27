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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/corrently/llms/corrently-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corrently-llms.txt
- group: other
  href: https://artifacts.apis.io/corrently/hosts/corrently-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corrently-hosts.yml
- group: other
  href: https://artifacts.apis.io/corrently/vendors/corrently-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corrently-vendors.yml
- group: build
  href: https://artifacts.apis.io/corrently/packages/corrently-packages.yml
  title: ''
  type: SDKs
  url: packages/corrently-packages.yml
- group: build
  href: https://artifacts.apis.io/corrently/packages/corrently-packages.yml
  title: ''
  type: Packages
  url: packages/corrently-packages.yml
- group: auth
  href: https://artifacts.apis.io/corrently/security/corrently-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corrently-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corrently.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corrently.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corrently.de/agb
- group: other
  title: ''
  type: Imprint
  url: https://corrently.de/impressum
coverage:
  checked: '2026-11-17'
  detail: Corrently provides a consumer-facing energy information service but does not expose a public developer API or machine‑readable contract.
  evidence:
  - status: 200
    url: https://corrently.de/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: STROMDAO GmbH, operating under the brand Corrently, provides a digital platform for transparent electricity and gas tariffs in Germany. It offers a GrünstromIndex that shows renewable energy availability in the grid, helping consumers make informed decisions. The service includes tariff calculators, scenario planning, and detailed energy source information, aiming to simplify energy choices and promote sustainable consumption.
layout: provider
modified: '2026-11-16'
name: STROMDAO GmbH
nav: Providers
network: true
overview: STROMDAO GmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Transparency, Germany, Renewables, and Digital.
random_paper: 34
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 9.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: STROMDAO GmbH Domain Security
  slug: corrently-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: corrently
tags:
- Energy
- Transparency
- Germany
- Renewables
- Digital
website: https://corrently.de/
---
