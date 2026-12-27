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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at the developer portal, but no machine‑readable contract was found.
  name: Fysio Care API
  slug: fysio-care-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/fysio-care/conformance/fysio-care-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fysio-care-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fysio-care/llms/fysio-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fysio-care-llms.txt
- group: agent
  href: https://artifacts.apis.io/fysio-care/mcp/fysio-care-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fysio-care-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fysio-care/well-known/fysio-care-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fysio-care-security.txt
- group: auth
  href: https://artifacts.apis.io/fysio-care/well-known/fysio-care-clinic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fysio-care-clinic-security.txt
- group: agent
  href: https://artifacts.apis.io/fysio-care/well-known/fysio-care-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fysio-care-well-known.yml
- group: other
  href: https://artifacts.apis.io/fysio-care/hosts/fysio-care-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fysio-care-hosts.yml
- group: other
  href: https://artifacts.apis.io/fysio-care/vendors/fysio-care-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fysio-care-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://clinic.fysio.care/help
- group: auth
  title: ''
  type: Security
  url: https://clinic.fysio.care/security
- group: start
  title: ''
  type: Login
  url: https://fysio.care/portal/login
- group: docs
  title: ''
  type: Documentation
  url: https://fysio.care/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fysio.care/developers
- group: auth
  href: https://artifacts.apis.io/fysio-care/security/fysio-care-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fysio-care-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fysio-care/security/fysio-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fysio-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fysio.care/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fysio.care/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fysio.care/terms
coverage:
  checked: '2026-11-09'
  detail: Developer portal https://fysio.care/developers provides documentation but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered.
  evidence:
  - status: 200
    url: https://fysio.care/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Fysio Care is a Swedish digital health platform that connects patients with physiotherapists, naprapaths, chiropractors and other musculoskeletal care providers. Users can search for clinics, compare prices and availability, and book appointments directly without phone calls. The service is operated by Fysiocare Nordic AB and complies with GDPR, offering transparent privacy policies and data handling. It aims to simplify access to care for muscle, joint and skeletal issues, supporting both patients and clinics with a streamlined booking experience.
image: https://fysio.care/brand/og-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at fysio.care.
  name: Fysio Care MCP Server
  slug: fysio-care-mcp-yml
modified: '2026-11-09'
name: Fysio Care
nav: Providers
network: true
overview: 'Fysio Care is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Digital Health, Sweden, Booking, and Physiotherapy.


  Fysio Care''s developer surface includes support, documentation, and 16 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 12.1
      score: 22.2
      weight: 0.15
    base: 21.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fysio-care/fysio-care-2026-12-08T211159.png
security:
- kind: domain-security
  name: Fysio Care Domain Security
  slug: fysio-care-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fysio Care Vulnerability Disclosure
  slug: fysio-care-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fysio-care
tags:
- Health
- Digital Health
- Sweden
- Booking
- Physiotherapy
website: https://fysio.care/
---
