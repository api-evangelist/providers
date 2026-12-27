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
    agentic_commerce: platform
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
  score: 0.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Upay provides payment processing APIs for merchants. The documentation page does not expose a machine‑readable OpenAPI/AsyncAPI/GraphQL contract.
  name: Upay API
  slug: upay-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/upay/well-known/upay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upay-well-known.yml
- group: other
  href: https://artifacts.apis.io/upay/hosts/upay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upay-hosts.yml
- group: other
  href: https://artifacts.apis.io/upay/vendors/upay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upay-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upay.co.il/pages/terms
- group: auth
  title: ''
  type: Security
  url: https://www.upay.co.il/pages/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upay.co.il/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/upay/security/upay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upay.co.il/
coverage:
  checked: '2026-11-16'
  detail: The Upay website provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is publicly available.
  evidence:
  - status: 200
    url: https://www.upay.co.il/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Upay provides a fast credit card settlement system for merchants in Israel, offering a range of payment services including 3D Secure, tap‑on‑phone, and SMS‑based authentication. The platform integrates with various banking APIs to enable secure, real‑time transactions and supports both online and in‑store payments. Upay’s solutions aim to simplify payment processing for businesses while ensuring compliance with local regulations and delivering a seamless customer experience.
image: https://cdn.prod.website-files.com/6368c28c77892441dfa16889/64b645f4b8e9da28bdbc09d3_UPY_open-grap-image.png
layout: provider
modified: '2026-11-16'
name: Upay
nav: Providers
network: true
overview: Upay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Credit Cards, and Israel.
random_paper: 7
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 10.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.51
  coverage:
    artifact_dirs: 7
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
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upay Domain Security
  slug: upay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upay
tags:
- Company
- Payments
- Fintech
- Credit Cards
- Israel
- Merchant Services
website: https://upay.co.il/
---
