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
  href: https://artifacts.apis.io/sciloop/hosts/sciloop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sciloop-hosts.yml
- group: other
  href: https://artifacts.apis.io/sciloop/vendors/sciloop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sciloop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sciloop/security/sciloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sciloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sciloop.dev/
- group: company
  title: ''
  type: Blog
  url: https://www.sciloop.dev/blog
- group: start
  title: ''
  type: Login
  url: https://app.sciloop.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sciloop.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sciloop-Labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sciloop-labs/
- group: other
  title: ''
  type: X
  url: https://x.com/SciloopAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sciloop.dev/privacy
coverage:
  checked: '2026-12-23'
  detail: Sciloop sells expert-built AI training and eval datasets as a managed service scoped by call; its only docs site (sciloop-docs.vercel.app, linked from app.sciloop.dev) says 'Documentation coming soon', platform.sciloop.dev is a 'Coming soon' page, and no OpenAPI, GraphQL, MCP or agent card answered on sciloop.dev, www, app or api.sciloop.dev.
  evidence:
  - status: 200
    url: https://www.sciloop.dev/enterprises
  - status: 200
    url: https://sciloop-docs.vercel.app/docs/intro
  - status: 200
    url: https://platform.sciloop.dev/
  - status: 404
    url: https://www.sciloop.dev/docs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Sciloop (Sciloop Labs) is a Y Combinator-backed company that produces expert-crafted training and evaluation data for frontier AI labs: olympiad-style reasoning benchmarks, SFT datasets for math, physics, chemistry, biology and computer science, RLHF and reward-model preference data, and adversarial capability-targeted eval sets written and verified by IMO medalists, Codeforces grandmasters and domain experts. Data is scoped with each lab and delivered as a managed service. It also runs Sciloop Lab (app.sciloop.dev), a browser-based autonomous ML research lab built on SakanaAI''s AI Scientist. No public developer API, SDK or machine-readable contract is published; its documentation site is a ''coming soon'' placeholder.'
image: https://www.sciloop.dev/apple-icon.png
layout: provider
modified: '2026-12-23'
name: Sciloop
nav: Providers
network: true
overview: 'Sciloop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Training Data, Model Evaluation, and Benchmarks.


  Sciloop''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sciloop Domain Security
  slug: sciloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sciloop
tags:
- Company
- Artificial Intelligence
- Training Data
- Model Evaluation
- Benchmarks
- Machine Learning
- Data Labeling
website: https://www.sciloop.dev/
---
