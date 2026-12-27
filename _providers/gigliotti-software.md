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
- description: API surface not publicly documented; no developer program or public API discovered.
  name: Gigliotti Software API
  slug: gigliotti-software-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/gigliotti-software/security/gigliotti-software-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gigliotti-software-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/gigliotti-software/llms/gigliotti-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigliotti-software-llms.txt
- group: auth
  href: https://artifacts.apis.io/gigliotti-software/well-known/gigliotti-software-sichta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gigliotti-software-sichta-security.txt
- group: auth
  href: https://artifacts.apis.io/gigliotti-software/well-known/gigliotti-software-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gigliotti-software-security.txt
- group: auth
  href: https://artifacts.apis.io/gigliotti-software/well-known/gigliotti-software-rechna-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gigliotti-software-rechna-security.txt
- group: auth
  href: https://artifacts.apis.io/gigliotti-software/well-known/gigliotti-software-anmelda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gigliotti-software-anmelda-security.txt
- group: auth
  href: https://artifacts.apis.io/gigliotti-software/well-known/gigliotti-software-angaba-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gigliotti-software-angaba-security.txt
- group: agent
  href: https://artifacts.apis.io/gigliotti-software/well-known/gigliotti-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gigliotti-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/gigliotti-software/hosts/gigliotti-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gigliotti-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/gigliotti-software/vendors/gigliotti-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gigliotti-software-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gigliotti.software/privacy/
- group: auth
  href: https://artifacts.apis.io/gigliotti-software/security/gigliotti-software-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gigliotti-software-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gigliotti-software/security/gigliotti-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigliotti-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigliotti.software/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec found on any discovered host.
  evidence:
  - status: 404
    url: https://gigliotti.software/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gigliotti Software is an independent studio based in Lugano, building compliance‑grade Shopify apps and web tools for European merchants. Their products focus on verification, e‑invoicing and AI readiness, adhering to official standards. Established in 2026, they emphasize careful, structured software that refuses to be wrong, supporting merchants with plumbing, structured data, catalog, and policy compliance.
image: https://gigliotti.software/icon-1024.png
layout: provider
modified: '2026-11-10'
name: Gigliotti Software
nav: Providers
network: true
overview: Gigliotti Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopify, Compliance, European, and Verification.
random_paper: 12
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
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
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigliotti-software/gigliotti-software-2026-12-08T212344.png
security:
- kind: domain-security
  name: Gigliotti Software Domain Security
  slug: gigliotti-software-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Gigliotti Software Vulnerability Disclosure
  slug: gigliotti-software-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gigliotti-software
tags:
- Company
- Shopify
- Compliance
- European
- Verification
website: https://gigliotti.software/
---
