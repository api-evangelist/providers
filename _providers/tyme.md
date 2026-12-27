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
- group: other
  href: https://artifacts.apis.io/tyme/hosts/tyme-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tyme-hosts.yml
- group: other
  href: https://artifacts.apis.io/tyme/vendors/tyme-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tyme-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tyme/security/tyme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tyme.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gotyme.com/privacy-policy
coverage:
  checked: '2026-12-25'
  detail: Tyme Group runs consumer digital banks (GoTyme Bank Philippines, GoTyme Bank South Africa) and publishes no public developer program; the corporate site tyme.com redirects to www.gotyme.com whose navigation (Who we are, GoTymeX, Capabilities, Careers, News Room) has no Developer, API, or Docs section, the Capabilities and GoTymeX pages describe a private internal multi-country banking platform, and every candidate developer/API/docs host across tyme.com, gotyme.com, gotyme.com.ph, gotyme.co.za and tymebank.co.za returns NXDOMAIN.
  evidence:
  - status: 200
    url: https://www.gotyme.com/
  - status: 200
    url: https://www.gotyme.com/capabilities
  - status: 200
    url: https://www.gotyme.com.ph/
  - status: 200
    url: https://gotyme.co.za/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tyme (Tyme Group) is a digital banking group headquartered in Singapore that builds and operates full-stack digital banks in emerging markets. Its brands include GoTyme Bank in the Philippines, launched in partnership with the Gokongwei Group, and TymeBank in South Africa, alongside GoTymeX, the group's multi-country technology and product engine based in Vietnam, India, and China that supplies design, engineering, and data analytics capabilities to its in-country banks.
image: https://images.ctfassets.net/u2qg68avd6fa/2rq5qqkiHEPm8WpxV4TW5W/73bd8c92a836c6dd11ffcf6baf158a47/T100Companies-tymebank-group.webp
layout: provider
modified: '2026-12-25'
name: Tyme
nav: Providers
network: true
overview: Tyme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Banking, Fintech, Financial Services, and Emerging Markets.
random_paper: 7
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tyme Domain Security
  slug: tyme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tyme
tags:
- Company
- Digital Banking
- Fintech
- Financial Services
- Emerging Markets
- Banking Platform
- South Africa
- Philippines
- Singapore
website: https://tyme.com
---
