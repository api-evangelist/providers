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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/enerkem/hosts/enerkem-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enerkem-hosts.yml
- group: other
  href: https://artifacts.apis.io/enerkem/vendors/enerkem-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enerkem-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://enerkem.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://enerkem.com/company/team
- group: auth
  href: https://artifacts.apis.io/enerkem/security/enerkem-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enerkem-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enerkem/security/enerkem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enerkem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enerkem.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enerkem.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enerkem.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://enerkem.com/contact-us
coverage:
  checked: '2026-12-01'
  detail: Enerkem provides clean‑technology waste‑to‑energy solutions and does not expose a software API.
  evidence:
  - status: 200
    url: https://enerkem.com
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Enerkem is a Canadian clean technology company that converts non‑recyclable waste into biofuels, chemicals and renewable methanol. With over 25 years of innovation, it operates commercial plants in Canada and Europe, holds 135+ patents, and partners with major energy firms to deliver low‑carbon solutions for hard‑to‑abate sectors such as maritime, aviation and chemicals.
layout: provider
modified: '2026-12-01'
name: Enerkem
nav: Providers
network: true
overview: Enerkem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cleantech, Waste-to-Energy, Biofuels, Renewable Methanol, and Circular Economy.
random_paper: 23
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enerkem Domain Security
  slug: enerkem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Enerkem Vulnerability Disclosure
  slug: enerkem-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: enerkem
tags:
- Cleantech
- Waste-to-Energy
- Biofuels
- Renewable Methanol
- Circular Economy
website: https://enerkem.com
---
