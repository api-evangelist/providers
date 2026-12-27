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
api_count: 1
apis:
- description: API documentation not publicly available; no machine‑readable contract discovered.
  name: Howden API
  slug: howden-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hyperioninsurancegroup/security/hyperioninsurancegroup-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hyperioninsurancegroup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hyperioninsurancegroup/well-known/hyperioninsurancegroup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hyperioninsurancegroup-security.txt
- group: agent
  href: https://artifacts.apis.io/hyperioninsurancegroup/well-known/hyperioninsurancegroup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperioninsurancegroup-well-known.yml
- group: other
  href: https://artifacts.apis.io/hyperioninsurancegroup/hosts/hyperioninsurancegroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperioninsurancegroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyperioninsurancegroup/vendors/hyperioninsurancegroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperioninsurancegroup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.howdengroupholdings.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.howdengroupholdings.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.howdengroupholdings.com/news
- group: auth
  href: https://artifacts.apis.io/hyperioninsurancegroup/security/hyperioninsurancegroup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hyperioninsurancegroup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hyperioninsurancegroup/security/hyperioninsurancegroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperioninsurancegroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.howdengroupholdings.com
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.howdengroupholdings.com/openapi.json
  - status: 200
    url: https://www.howdengroupholdings.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Howden Group Holdings Ltd is a global insurance and reinsurance provider offering a wide range of commercial, specialty and personal insurance solutions. It operates across multiple regions, delivering risk management services, underwriting expertise, and innovative digital tools for clients in sectors such as construction, energy, transportation, and technology. The company emphasizes sustainability, corporate responsibility, and advanced analytics to tailor coverage and support resilient business operations worldwide.
image: https://www.howdengroupholdings.com/sites/default/files/styles/facebook/public/2023-09/Howden%20logo%20no%20white%20space.png.webp?h=739fa9de&itok=m7xEMHPr
layout: provider
modified: '2026-12-03'
name: Howden
nav: Providers
network: true
overview: Howden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Reinsurance, Commercial, Specialty, and Global.
random_paper: 3
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 16.6
      score: 19.7
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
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
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperioninsurancegroup/hyperioninsurancegroup-2026-12-08T215629.png
security:
- kind: domain-security
  name: Howden Domain Security
  slug: hyperioninsurancegroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Howden Vulnerability Disclosure
  slug: hyperioninsurancegroup-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hyperioninsurancegroup
tags:
- Insurance
- Reinsurance
- Commercial
- Specialty
- Global
website: https://www.howdengroupholdings.com
---
