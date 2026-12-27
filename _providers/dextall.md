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
- description: API for Dextall platform (no public machine-readable contract discovered).
  name: Dextall API
  slug: dextall-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/dextall/hosts/dextall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dextall-hosts.yml
- group: other
  href: https://artifacts.apis.io/dextall/vendors/dextall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dextall-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dextall.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dextall.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.dextall.com/blog/ai-facade-design
- group: auth
  href: https://artifacts.apis.io/dextall/security/dextall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dextall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dextall.com/
coverage:
  checked: '2026-11-30'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found after probing known API hosts.
  evidence:
  - status: 0
    url: https://api.dextall.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Dextall provides unitized prefabricated exterior wall panels and design software for the AEC industry. Their platform bridges the gap between design and on‑site execution, offering products, projects, education, and training programs for architects and installers. The company also shares resources such as a blog, case studies, and a studio for custom solutions, aiming to streamline modular building component workflows.
image: https://cdn.prod.website-files.com/660b2e240927c981310651a3/6622e7b301111c098651a676_660ec322ff187ddb6379ca59_dextall-hero-2.webp
layout: provider
modified: '2026-11-30'
name: Dextall
nav: Providers
network: true
overview: 'Dextall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AEC, Prefabrication, Design Software, Modular Construction, and Architecture.


  Dextall''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.09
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dextall/dextall-2026-12-08T202224.png
security:
- kind: domain-security
  name: Dextall Domain Security
  slug: dextall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dextall
tags:
- AEC
- Prefabrication
- Design Software
- Modular Construction
- Architecture
website: https://www.dextall.com/
---
