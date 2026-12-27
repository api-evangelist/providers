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
- description: Student accommodation platform API documented at DigsConnect guides.
  name: DigsConnect API
  slug: digsconnect-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/digsconnect/conformance/digsconnect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digsconnect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/digsconnect/llms/digsconnect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digsconnect-llms.txt
- group: other
  href: https://artifacts.apis.io/digsconnect/hosts/digsconnect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digsconnect-hosts.yml
- group: other
  href: https://artifacts.apis.io/digsconnect/vendors/digsconnect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digsconnect-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digsconnect.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digsconnect.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.digsconnect.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.digsconnect.com/guides
- group: auth
  href: https://artifacts.apis.io/digsconnect/security/digsconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digsconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.digsconnect.com
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.digsconnect.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Digsconnect provides a platform for student accommodation across South Africa, offering verified listings near major universities such as UCT, Wits, and Stellenbosch. The service includes real photos, trusted landlords, and a WhatsApp chat for enquiries, all free for students. It helps students find safe, affordable digs near campus with detailed distance information to universities and amenities.
image: https://www.digsconnect.com/images/og-home.png
layout: provider
modified: '2026-11-30'
name: Digsconnect
nav: Providers
network: true
overview: 'Digsconnect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Student Housing, South Africa, Accommodation, University, and Real Estate.


  Digsconnect''s developer surface includes documentation and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 18.4
      score: 15.4
      weight: 0.15
    base: 14.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Digsconnect Domain Security
  slug: digsconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: digsconnect
tags:
- Student Housing
- South Africa
- Accommodation
- University
- Real Estate
website: https://www.digsconnect.com
---
