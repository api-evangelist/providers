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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nuepeople.com/datenschutz
- group: agent
  href: https://artifacts.apis.io/nuepeople-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nuepeople-com/llms/nuepeople-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuepeople-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nuepeople-com/hosts/nuepeople-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuepeople-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.nuepeople.com/Identity/Account/Login
- group: auth
  href: https://artifacts.apis.io/nuepeople-com/security/nuepeople-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuepeople-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuepeople.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nuepeople.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.nuepeople.com/contact
coverage:
  checked: '2026-11-20'
  detail: No public API documentation or machine-readable contract discovered.
  evidence:
  - status: 404
    url: https://www.nuepeople.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: nü people GmbH is an HR‑Tech company based in Germany that connects enterprises with freelancers and employees. It offers an AI‑driven platform for matching talent to projects, automating recruitment processes, and managing contracts while ensuring data protection. The service includes job search, CV upload, and a dedicated MCP server for project intelligence, targeting both corporate clients and specialist professionals.
image: https://www.nuepeople.com/img/signee_wb-05.webp
layout: provider
modified: '2026-11-20'
name: nü people
nav: Providers
network: true
overview: 'nü people is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Recruiting, Artificial Intelligence, Freelancers, and Germany.


  nü people''s developer surface includes documentation and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 18.8
      score: 6.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.7
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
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
  name: nü people Domain Security
  slug: nuepeople-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuepeople-com
tags:
- Human Resources
- Recruiting
- Artificial Intelligence
- Freelancers
- Germany
website: https://www.nuepeople.com/
---
