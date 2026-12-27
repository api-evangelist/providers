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
  href: https://artifacts.apis.io/olam-labs/llms/olam-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olam-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/olam-labs/hosts/olam-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/olam-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/olam-labs/vendors/olam-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/olam-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/olam-labs/security/olam-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olam-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://olamlabs.ai
- group: company
  title: ''
  type: Blog
  url: https://olamlabs.ai/research
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/olamlabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://olamlabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://olamlabs.ai/privacy
- group: company
  title: ''
  type: About
  url: https://olamlabs.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://olamlabs.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: Olam Labs (olamlabs.ai) is a research lab whose site, llms.txt and sitemap list only research, evaluation and arena pages, with no docs host or API; the one OpenAPI in its GitHub org (harbor-multiagent docs-mintlify/api-sdk/openapi.json, "Harbor API", servers 127.0.0.1/{host}) is the third-party Harbor framework serve API, same 22 paths as harbor-framework/harbor, so it was not saved.
  evidence:
  - status: 200
    url: https://olamlabs.ai
  - status: 200
    url: https://olamlabs.ai/llms.txt
  - status: 200
    url: https://olamlabs.ai/sitemap.xml
  - status: 200
    url: https://raw.githubusercontent.com/olamlabs/harbor-multiagent/main/docs-mintlify/api-sdk/openapi.json
  - status: 0
    url: https://api.olamlabs.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Olam Labs is a San Francisco AI research lab (Y Combinator-backed) that builds simulated environments frontier AI labs use to train and evaluate models for capability and safety, including multi-agent game worlds, realistic businesses and robotics. It publishes research, the Multi-Agent Arena evaluations of frontier models across Diplomacy, poker, Codenames and Risk, and open-source benchmarks such as FactorioBench and harbor-multiagent on GitHub. It offers no public developer API.
image: https://olamlabs.ai/icons/lab-icon.png
layout: provider
modified: '2026-12-23'
name: Olam Labs
nav: Providers
network: true
overview: 'Olam Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Evaluation, Benchmarks, and Simulation.


  Olam Labs'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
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
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Olam Labs Domain Security
  slug: olam-labs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: olam-labs
tags:
- Company
- Artificial Intelligence
- AI Evaluation
- Benchmarks
- Simulation
- Multi-Agent Systems
- Reinforcement Learning
- Research
website: https://olamlabs.ai
---
