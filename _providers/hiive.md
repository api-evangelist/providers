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
- description: Public API documentation is listed under the Guides section of Clarity's website. No machine‑readable contract was discovered.
  name: Clarity API
  slug: clarity-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hiive/well-known/hiive-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hiive-clarity-security.txt
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: auth
  href: https://artifacts.apis.io/hiive/well-known/hiive-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hiive-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/hiive/well-known/hiive-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hiive-security.txt
- group: auth
  href: https://artifacts.apis.io/hiive/well-known/hiive-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hiive-app-security.txt
- group: auth
  href: https://artifacts.apis.io/hiive/well-known/hiive-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hiive-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hiive/well-known/hiive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hiive-well-known.yml
- group: other
  href: https://artifacts.apis.io/hiive/hosts/hiive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hiive-hosts.yml
- group: other
  href: https://artifacts.apis.io/hiive/vendors/hiive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hiive-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.clarity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clarity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clarity.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.clarity.com/guides
- group: auth
  href: https://artifacts.apis.io/hiive/security/hiive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hiive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hiive/security/hiive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clarity.com/
coverage:
  checked: '2026-12-03'
  detail: Guides page lists API endpoints but provides no OpenAPI/GraphQL spec; GraphQL endpoint returns 403 without schema.
  evidence:
  - status: 403
    url: https://api.clarity.com/openapi.json
  - status: 403
    url: https://api.clarity.com/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Clarity, formerly Hiive, is a private‑market investment platform that connects sophisticated investors with late‑stage venture opportunities. The company provides capital‑flow solutions, secondary‑market liquidity, and technology‑driven services to improve transparency and confidence in private securities trading. It operates under The Clarity Group Limited, offering services such as primary and secondary capital, shareholder liquidity management, and private market access for institutional and accredited investors.
image: https://cdn.builder.io/api/v1/image/assets%2F5fc339ec0bb241e085e9b8b69f667831%2F7d7b5c5c460541fab0778e152ede3987
layout: provider
modified: '2026-12-03'
name: Clarity
nav: Providers
network: true
overview: 'Clarity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Private-Market, Investment, and Technology.


  Clarity''s developer surface includes documentation and 15 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 14.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hiive/hiive-2026-12-08T214647.png
security:
- kind: domain-security
  name: Clarity Domain Security
  slug: hiive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Clarity Vulnerability Disclosure
  slug: hiive-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hiive
tags:
- Company
- Finance
- Private-Market
- Investment
- Technology
website: https://www.clarity.com/
---
