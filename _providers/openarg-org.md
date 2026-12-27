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
  href: https://artifacts.apis.io/openarg-org/llms/openarg-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openarg-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/openarg-org/well-known/openarg-org-pba-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openarg-org-pba-security.txt
- group: auth
  href: https://artifacts.apis.io/openarg-org/well-known/openarg-org-mendoza-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openarg-org-mendoza-security.txt
- group: agent
  href: https://artifacts.apis.io/openarg-org/well-known/openarg-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openarg-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/openarg-org/hosts/openarg-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openarg-org-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openarg.org/privacy
- group: auth
  href: https://artifacts.apis.io/openarg-org/security/openarg-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openarg-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openarg.org/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.openarg.org/empezar.html
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.openarg.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/colossuslab
created: '2026-11-19'
description: OpenArg provides AI-powered access to over 33,000 official Argentine public datasets from sources such as INDEC, BCRA, ministries, provinces, and municipalities. Users can query data via natural language, API, or MCP, receiving cited sources. The platform aims to increase transparency and open data accessibility across Argentina.
image: https://openarg.org/og-image.png
layout: provider
modified: '2026-11-19'
name: OpenArg
nav: Providers
network: true
overview: 'OpenArg is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Artificial Intelligence, Open Data, Argentina, and Public Datasets.


  OpenArg''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.3
      score: 9.9
      weight: 0.15
    base: 13.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenArg Domain Security
  slug: openarg-org-domain-security
  summary_line: no transport/DNS hardening detected
slug: openarg-org
tags:
- Data
- Artificial Intelligence
- Open Data
- Argentina
- Public Datasets
website: https://openarg.org/
---
