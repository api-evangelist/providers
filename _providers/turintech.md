---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: half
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
  score: 6.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.turintech.ai/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.turintech.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.turintech.ai/developer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.artemis.turintech.ai
- group: company
  title: ''
  type: Blog
  url: https://www.turintech.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.turintech.ai/book-a-demo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/turintech
- group: build
  href: https://artifacts.apis.io/turintech/cli/turintech-cli.yml
  title: ''
  type: CLI
  url: cli/turintech-cli.yml
- group: auth
  href: https://artifacts.apis.io/turintech/authentication/turintech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turintech-authentication.yml
- group: design
  href: https://artifacts.apis.io/turintech/conventions/turintech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/turintech-conventions.yml
- group: agent
  href: https://artifacts.apis.io/turintech/llms/turintech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turintech-llms.txt
- group: auth
  href: https://artifacts.apis.io/turintech/security/turintech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turintech-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/turintech/skills
created: '2026-07-17'
description: TurinTech AI builds Artemis, a code and AI optimization platform that searches configuration spaces across models, runtime, hardware, and source code to make production AI systems and software faster, cheaper, and more reliable without changing the existing stack. Artemis spans AI inference, agentic software, latency-critical infrastructure, and planning & scheduling, and is driven through the Artemis CLI, which imports Git repositories, generates and validates AI-optimized code versions (via LLM, agent, or genetic-algorithm methods), runs compile/test/benchmark validation, and opens optimization pull requests. TurinTech also offers evoML for automated machine-learning model building. Access is via the Artemis CLI and platform using an API key (ARTEMIS_API_KEY). The company is backed by Speedinvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turintech.png
layout: provider
modified: '2026-10-06'
name: Turintech
nav: Providers
network: true
overview: 'Turintech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Code Optimization, and Developer Tools.


  Turintech''s developer surface includes documentation, engineering blog, signup flow, CLI, authentication, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 17.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.1
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/turintech/turintech-2026-09-02T164540.png
security:
- kind: authentication
  name: Turintech Authentication
  slug: turintech-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Turintech Domain Security
  slug: turintech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turintech
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Code Optimization
- Developer Tools
- DevOps
- LLM
- AI Agents
- CLI
website: https://www.turintech.ai
---
