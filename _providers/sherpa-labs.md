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
  href: https://artifacts.apis.io/sherpa-labs/hosts/sherpa-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sherpa-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/sherpa-labs/vendors/sherpa-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sherpa-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sherpa-labs/security/sherpa-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sherpa-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sherpalabs.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sherpalabs.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sherpalabs.ai/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.sherpalabs.ai/careers
- group: company
  title: ''
  type: About
  url: https://www.sherpalabs.ai/about
- group: other
  title: ''
  type: X
  url: https://x.com/SherpaLabsAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sherpalabs-ai
coverage:
  checked: '2026-12-23'
  detail: Sherpa Labs sells RL environments, benchmarks and expert-written training data to frontier labs as a services business; every page in its sitemap is marketing, benchmark results, careers or privacy, with no docs, API reference, llms.txt or MCP surface, and api.sherpalabs.ai and docs.sherpalabs.ai do not resolve.
  evidence:
  - status: 200
    url: https://www.sherpalabs.ai/sitemap.xml
  - status: 200
    url: https://www.sherpalabs.ai/data-products
  - status: 404
    url: https://www.sherpalabs.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sherpa Labs (Sherpa Labs AI Inc., a Delaware corporation based in San Francisco, backed by Y Combinator) builds reinforcement learning environments, benchmarks and training data for frontier AI labs, and runs a confidential network of finance and coding experts who design the tasks and grading rubrics. It publishes benchmarks such as megafund-bench-1 (private equity finance) and prod-bench-1 (production coding), with quantitative-research and AI-for-science environments announced. It offers no public API or developer program.
image: https://www.sherpalabs.ai/opengraph-image
layout: provider
modified: '2026-12-23'
name: Sherpa Labs
nav: Providers
network: true
overview: Sherpa Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Reinforcement Learning, Training Data, and Benchmarks.
random_paper: 26
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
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
  name: Sherpa Labs Domain Security
  slug: sherpa-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sherpa-labs
tags:
- Company
- Artificial Intelligence
- Reinforcement Learning
- Training Data
- Benchmarks
- Machine Learning
- Y Combinator
website: https://www.sherpalabs.ai
---
