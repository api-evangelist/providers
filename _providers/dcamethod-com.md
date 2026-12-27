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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference discovered at dcamethod.com
  name: dcamethod API
  slug: dcamethod-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dcamethod-com/llms/dcamethod-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dcamethod-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dcamethod-com/well-known/dcamethod-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dcamethod-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dcamethod-com/hosts/dcamethod-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dcamethod-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dcamethod-com/vendors/dcamethod-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dcamethod-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dcamethod-com/security/dcamethod-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dcamethod-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dcamethod.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dcamethod.com/method
- group: company
  title: ''
  type: Blog
  url: https://dcamethod.com/blog
- group: company
  title: ''
  type: About
  url: https://dcamethod.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://dcamethod.com/calculator
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dcamethod.com/.well-known/agent-skills/index.json
created: '2026-11-05'
description: DCA Method provides free calculators and backtests for dollar cost averaging into crypto, stocks, and commodities. It offers educational tools with over 15 years of historical data, aiming to make the investing strategy accessible without financial advice. The site includes calculators, method explanations, a blog, and an about page detailing its mission to simplify investing for users.
image: https://dcamethod.com/opengraph-image
layout: provider
modified: '2026-11-05'
name: DCA Method
nav: Providers
network: true
overview: 'DCA Method is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Calculator, Cryptocurrency, and Education.


  DCA Method''s developer surface includes documentation, engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DCA Method Domain Security
  slug: dcamethod-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dcamethod-com
tags:
- Finance
- Investment
- Calculator
- Cryptocurrency
- Education
website: https://dcamethod.com/
---
