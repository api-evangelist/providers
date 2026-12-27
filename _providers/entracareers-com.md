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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/entracareers-com/llms/entracareers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entracareers-com-llms.txt
- group: other
  href: https://artifacts.apis.io/entracareers-com/hosts/entracareers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entracareers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/entracareers-com/vendors/entracareers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entracareers-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entracareers
- group: auth
  href: https://artifacts.apis.io/entracareers-com/security/entracareers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entracareers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entracareers.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entracareers/entra-search
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at known API hosts.
  evidence:
  - status: 0
    url: https://api.entracareers.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: ENTRA is a global AI jobs platform operating in over 20 countries, offering AI hiring solutions, job search, and developer APIs. The company provides tools for employers to post vacancies, branded company pages, and AI-driven candidate matching, while also offering resources such as resume tips and interview guides. Based in Dubai, United Arab Emirates, ENTRA serves both job seekers and developers with a focus on AI-driven recruitment.
layout: provider
modified: '2026-11-06'
name: ENTRA
nav: Providers
network: true
overview: ENTRA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Job, Recruiting, and Platform.
random_paper: 3
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 7.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ENTRA Domain Security
  slug: entracareers-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: entracareers-com
tags:
- Company
- Artificial Intelligence
- Job
- Recruiting
- Platform
website: https://entracareers.com/
---
