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
- group: company
  title: ''
  type: BlogRSS
  url: https://verdagy.com/feed/
- group: auth
  href: https://artifacts.apis.io/verdagy/security/verdagy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verdagy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verdagy.com/
- group: other
  title: ''
  type: Product
  url: https://verdagy.com/product-electrolyzers-clean-hydrogen/
- group: company
  title: ''
  type: Blog
  url: https://verdagy.com/news/
- group: company
  title: ''
  type: News
  url: https://verdagy.com/news/
- group: operate
  title: ''
  type: Support
  url: https://verdagy.com/contact/
- group: operate
  title: ''
  type: Contact
  url: https://verdagy.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://verdagy.com/hydrogen-jobs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verdagy.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verdagy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Verdagy
- group: other
  title: ''
  type: Simulator
  url: https://simulator.verdagy.com/
- group: agent
  href: https://artifacts.apis.io/verdagy/llms/verdagy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verdagy-llms.txt
- group: other
  href: https://artifacts.apis.io/verdagy/privacy/verdagy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verdagy-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Verdagy manufactures alkaline electrolyzer hardware for industrial hydrogen plants; its only web application, the Energize simulator, is a client-side Angular calculator whose bundle contains no first-party API host, and every OpenAPI, GraphQL, MCP and agent-card path on verdagy.com returns 404.
  evidence:
  - status: 404
    url: https://verdagy.com/openapi.json
  - status: 404
    url: https://verdagy.com/llms.txt
  - status: 404
    url: https://verdagy.com/.well-known/agent-card.json
  - status: 404
    url: https://verdagy.com/.well-known/security.txt
  - status: 200
    url: https://simulator.verdagy.com/definitely-not-a-real-path-zzz9
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Verdagy is a Moss Landing, California clean-energy hardware company that designs and manufactures dynamic alkaline water electrolysis systems for large-scale green hydrogen production. Its eDynamic platform runs very large-area membrane-based electrochemical cells at high current density with dynamic turndown, so electrolyzers can follow intermittent renewable power, targeting fossil-fuel cost parity for clean hydrogen by 2028 without subsidies. The company operates a 2 MW eDynamic demonstration plant at Moss Landing with more than 21,000 commercial cell hours, plus 500 kW and 100 kW test plants, and opened a DOE-supported gigawatt-scale manufacturing facility of more than 100,000 square feet in Newark, California. Verdagy sells electrolyzer hardware and project capacity to industrial hydrogen buyers — refining, ammonia, methanol, e-fuels and SAF — rather than software; it publishes no developer program, no public API, and no machine-readable API contract.
image: https://verdagy.com/wp-content/themes/verdagy/img/logo.png
layout: provider
modified: '2026-10-06'
name: Verdagy
nav: Providers
network: true
overview: 'Verdagy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Clean Energy, Green Hydrogen, and Hydrogen.


  Verdagy''s developer surface includes engineering blog, product news, support, and 12 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verdagy/verdagy-2026-09-02T165706.png
security:
- kind: domain-security
  name: Verdagy Domain Security
  slug: verdagy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: verdagy
tags:
- Company
- Energy
- Clean Energy
- Green Hydrogen
- Hydrogen
- Electrolyzers
- Industrial Equipment
- Manufacturing
- Decarbonization
- Climate Tech
website: https://verdagy.com/
---
