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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vetclinic-info/llms/vetclinic-info-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vetclinic-info-llms.txt
- group: agent
  href: https://artifacts.apis.io/vetclinic-info/mcp/vetclinic-info-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vetclinic-info-mcp.yml
- group: other
  href: https://artifacts.apis.io/vetclinic-info/hosts/vetclinic-info-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vetclinic-info-hosts.yml
- group: other
  href: https://artifacts.apis.io/vetclinic-info/vendors/vetclinic-info-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vetclinic-info-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vetclinic-info/security/vetclinic-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetclinic-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vetclinic.info/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetclinic.info/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetclinic.info/privacy-policy/
coverage:
  checked: '2026-11-28'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://vetclinic.info/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: VetClinic.info is a board‑certified veterinary specialist directory that connects pet owners with specialty veterinarians across the United States. The platform lists clinics by specialty and city, offering detailed procedure information, emergency services, and the ability for practices to promote their listings. It aims to improve visibility for specialist vets and help owners find qualified care for complex conditions.
image: https://vetclinic.info/assets/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at vetclinic.info.
  name: VetClinic.info MCP Server
  slug: vetclinic-info-mcp-yml
modified: '2026-11-27'
name: VetClinic.info
nav: Providers
network: true
overview: VetClinic.info is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Directory, Healthcare, and Pets.
random_paper: 34
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VetClinic.info Domain Security
  slug: vetclinic-info-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vetclinic-info
tags:
- Company
- Veterinary
- Directory
- Healthcare
- Pets
- US
website: https://vetclinic.info/
---
