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
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloudappi.net/servicios/apis-360/developer-portal/
- group: agent
  href: https://artifacts.apis.io/cloudappi/llms/cloudappi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudappi-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudappi/hosts/cloudappi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudappi-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudappi/vendors/cloudappi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudappi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloudappi/security/cloudappi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudappi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudappi.net/
- group: company
  title: ''
  type: Blog
  url: https://cloudappi.net/blog-2/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudappi.net/privacidad/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudappi.net/aviso-legal/
- group: operate
  title: ''
  type: Support
  url: https://cloudappi.net/contacto/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudappi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudappi
coverage:
  checked: '2026-11-24'
  detail: CloudAPPi is an API/cloud consultancy whose site sells API management, governance and developer-portal services to clients; api.cloudappi.net does not resolve, its GitHub org has no public repos, and no contract, SDK or MCP of its own was found.
  evidence:
  - status: 200
    url: https://cloudappi.net/
  - status: 0
    url: https://api.cloudappi.net/
  - status: 200
    url: https://github.com/cloudappi
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: 'CloudAPPi is a Spanish technology consultancy (cloudappi.net) specialising in APIs, cloud and AI: API management (API Managers such as IBM API Connect), API governance, developer portals, Cloud & DevOps/APIOps, architecture and artificial intelligence services. It delivers APIs for its clients rather than operating a public API of its own; no OpenAPI, SDK, MCP server or developer program of its own was found.'
image: https://cloudappi.net/wp-content/uploads/2021/11/Banner-web-cloudappi-2.jpg
layout: provider
modified: '2026-11-24'
name: CloudAPPi
nav: Providers
network: true
overview: 'CloudAPPi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Consulting, API Management, API Governance, and Cloud.


  CloudAPPi''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CloudAPPi Domain Security
  slug: cloudappi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudappi
tags:
- Company
- API Consulting
- API Management
- API Governance
- Cloud
- DevOps
- Artificial Intelligence
website: https://cloudappi.net/
---
