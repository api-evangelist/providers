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
- description: API documentation is not publicly available; the provider offers a financial platform but no machine-readable API spec was found.
  name: Odyssey Energy Solutions API
  slug: odyssey-energy-solutions-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/odysseyenergysolutions/hosts/odysseyenergysolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odysseyenergysolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/odysseyenergysolutions/vendors/odysseyenergysolutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/odysseyenergysolutions-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.odysseyenergysolutions.com/portal/en/kb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odysseyenergysolutions.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://odysseyenergysolutions.com/categories/press
- group: start
  title: ''
  type: Login
  url: https://odysseyenergysolutions.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.odysseyenergysolutions.com/
- group: auth
  href: https://artifacts.apis.io/odysseyenergysolutions/security/odysseyenergysolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odysseyenergysolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odysseyenergysolutions.com
coverage:
  checked: '2026-12-17'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing documented hosts.
  evidence:
  - status: 404
    url: https://api.odysseyenergysolutions.com/openapi.json
  - status: 404
    url: https://api.odysseyenergysolutions.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Odyssey Energy Solutions provides a financial infrastructure platform that accelerates the clean energy transition in emerging markets. It connects infrastructure companies, financiers, and equipment suppliers to streamline financing, procurement, and operation of distributed renewable energy projects across Africa, Asia, and Latin America. The mission is to unlock capital for clean distributed infrastructure, enabling faster project deployment and scaling impact.
image: https://cdn.prod.website-files.com/64215dde2dcacceaa70d7bd9/645132634b49737dfbe750ce_odyssey-open-graph.jpg
layout: provider
modified: '2026-12-17'
name: Odyssey Energy Solutions
nav: Providers
network: true
overview: 'Odyssey Energy Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Fintech, Infrastructure, and Renewables.


  Odyssey Energy Solutions'' developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 12.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Odyssey Energy Solutions Domain Security
  slug: odysseyenergysolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: odysseyenergysolutions
tags:
- Company
- Clean Energy
- Fintech
- Infrastructure
- Renewables
website: https://odysseyenergysolutions.com
---
