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
- group: agent
  href: https://artifacts.apis.io/onevalor-com/llms/onevalor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onevalor-com-llms.txt
- group: other
  href: https://artifacts.apis.io/onevalor-com/hosts/onevalor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onevalor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onevalor-com/vendors/onevalor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onevalor-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.onevalor.com/mineral-management/trust/regulation-9-mineral-asset-reviews/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onevalor.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://www.onevalor.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onevalor.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.onevalor.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.onevalor.com/team/
- group: docs
  title: ''
  type: Documentation
  url: https://www.onevalor.com/operator-services/guides/severance-tax-basics/
- group: company
  title: ''
  type: Blog
  url: https://blog.onevalor.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.onevalor.com/operator-services/guides/division-order-setup-for-operators/
- group: auth
  href: https://artifacts.apis.io/onevalor-com/security/onevalor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onevalor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onevalor.com/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: dns_error
    url: https://api.onevalor.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Valor provides comprehensive mineral rights management, accounting, and royalty administration solutions for owners of all sizes. Based in Fort Worth, Texas, Valor offers services including mineral management, lease negotiation, ownership verification, and a proprietary software platform mineral.tech®. The company serves a wide range of clients such as banks, corporations, families, governments, and oil & gas operators, delivering back‑office solutions and expert consulting across the United States.
image: https://cdn.onevalor.com/assets/images/responsive/images/valor_oil_gas_mineral_management_outsourcing-v2.webp
layout: provider
modified: '2026-11-19'
name: Valor
nav: Providers
network: true
overview: 'Valor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Oil and Gas, Mineral Management, Financial Services, Consulting, and Technology.


  Valor''s developer surface includes documentation, engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 16.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Valor Domain Security
  slug: onevalor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onevalor-com
tags:
- Oil and Gas
- Mineral Management
- Financial Services
- Consulting
- Technology
website: https://onevalor.com/
---
