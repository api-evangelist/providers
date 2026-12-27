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
  href: https://artifacts.apis.io/resistell/hosts/resistell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/resistell-hosts.yml
- group: other
  href: https://artifacts.apis.io/resistell/vendors/resistell-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/resistell-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://resistell.com/support
- group: start
  title: ''
  type: SignUp
  url: https://app.resistell.com/users/register
- group: company
  title: ''
  type: Newsroom
  url: https://resistell.com/news
- group: auth
  href: https://artifacts.apis.io/resistell/security/resistell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resistell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resistell.com
coverage:
  checked: '2026-12-20'
  detail: Homepage returns HTML with no OpenAPI or API documentation links.
  evidence:
  - status: 200
    url: https://resistell.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Resistell AG develops a rapid, extensible Antibiotic Susceptibility Testing (AST) platform that accelerates the time to result from days to hours. Based in Muttenz, Switzerland, the company provides clinicians with actionable data to select effective antibiotics, improving patient outcomes and combating resistance. Their platform integrates phenotypic testing with advanced analytics, supporting research and clinical decision-making across hospitals and labs.
layout: provider
modified: '2026-12-20'
name: Resistell
nav: Providers
network: true
overview: 'Resistell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Healthcare, Diagnostics, and Switzerland.


  Resistell''s developer surface includes support, signup flow, and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resistell Domain Security
  slug: resistell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resistell
tags:
- Company
- Biotechnology
- Healthcare
- Diagnostics
- Switzerland
website: https://resistell.com
---
