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
  href: https://artifacts.apis.io/mcpcalc-com/hosts/mcpcalc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpcalc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpcalc-com/vendors/mcpcalc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpcalc-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpcalc.com/privacy
- group: auth
  href: https://artifacts.apis.io/mcpcalc-com/security/mcpcalc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpcalc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpcalc.com/
coverage:
  checked: '2026-11-18'
  detail: No public API documentation or contract was found; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://mcpcalc.com/api
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MCPCalc provides a collaborative math suite featuring shared CAS workspaces, spreadsheets, plotting, proofs, and RPN tools, along with hundreds of online calculators covering finance, science, health, construction, and more. Users can create, share, and explore mathematical calculations in real time, supporting both individual and team workflows. The platform emphasizes ease of use, extensive calculator library, and integration of advanced computational features for diverse professional and educational needs.
image: https://mcpcalc.com/icon.svg
layout: provider
modified: '2026-11-18'
name: MCPCalc
nav: Providers
network: true
overview: MCPCalc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Math, Collaboration, Calculator, Workspace, and Education.
random_paper: 7
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 18.4
      score: 3.7
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpcalc-com/mcpcalc-com-2026-12-08T230430.png
security:
- kind: domain-security
  name: MCPCalc Domain Security
  slug: mcpcalc-com-domain-security
  summary_line: TLSv1.3
slug: mcpcalc-com
tags:
- Math
- Collaboration
- Calculator
- Workspace
- Education
website: https://mcpcalc.com/
---
