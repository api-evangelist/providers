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
- description: API for SWI Group services.
  name: SWI API
  slug: swi-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/swienergy/security/swienergy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/swienergy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swienergy/well-known/swienergy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swienergy-security.txt
- group: agent
  href: https://artifacts.apis.io/swienergy/well-known/swienergy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swienergy-well-known.yml
- group: other
  href: https://artifacts.apis.io/swienergy/hosts/swienergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swienergy-hosts.yml
- group: other
  href: https://artifacts.apis.io/swienergy/vendors/swienergy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swienergy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swi.com/policy/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swi.com/policy/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://swi.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://swi.com/blog/
- group: auth
  href: https://artifacts.apis.io/swienergy/security/swienergy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swienergy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swienergy/security/swienergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swienergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swi.com
coverage:
  checked: '2026-12-14'
  detail: The provider's site https://swi.com offers HTML documentation but no public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found.
  evidence:
  - status: unreachable
    url: https://api.swi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: 'SWI Group (SWI Capital Holding: SWICH) is redefining the future of alternative investments as a transatlantic, vertically integrated group focused on digital infrastructure, real estate, and private capital. It offers a range of investment strategies and services to institutional and private investors worldwide, emphasizing impact and sustainability.'
image: https://swi.com/uploads/swi-og-left-1200x630-1.png
layout: provider
modified: '2026-12-14'
name: SWI Group
nav: Providers
network: true
overview: 'SWI Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment, Digital Infrastructure, Real Estate, and Sustainable Finance.


  SWI Group''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 12.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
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
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SWI Group Domain Security
  slug: swienergy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SWI Group Vulnerability Disclosure
  slug: swienergy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swienergy
tags:
- Company
- Investment
- Digital Infrastructure
- Real Estate
- Sustainable Finance
website: https://swi.com
---
