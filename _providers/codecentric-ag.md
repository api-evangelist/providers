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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/codecentric-ag/security/codecentric-ag-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/codecentric-ag-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/codecentric-ag/llms/codecentric-ag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codecentric-ag-llms.txt
- group: auth
  href: https://artifacts.apis.io/codecentric-ag/well-known/codecentric-ag-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codecentric-ag-security.txt
- group: auth
  href: https://artifacts.apis.io/codecentric-ag/well-known/codecentric-ag-codecentric-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codecentric-ag-codecentric-security.txt
- group: agent
  href: https://artifacts.apis.io/codecentric-ag/well-known/codecentric-ag-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codecentric-ag-well-known.yml
- group: other
  href: https://artifacts.apis.io/codecentric-ag/hosts/codecentric-ag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codecentric-ag-hosts.yml
- group: build
  href: https://artifacts.apis.io/codecentric-ag/packages/codecentric-ag-packages.yml
  title: ''
  type: SDKs
  url: packages/codecentric-ag-packages.yml
- group: build
  href: https://artifacts.apis.io/codecentric-ag/packages/codecentric-ag-packages.yml
  title: ''
  type: Packages
  url: packages/codecentric-ag-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.codecentric.de/en/news
- group: auth
  href: https://artifacts.apis.io/codecentric-ag/security/codecentric-ag-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codecentric-ag-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codecentric-ag/security/codecentric-ag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codecentric-ag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codecentric.de/
- group: company
  title: ''
  type: Blog
  url: https://www.codecentric.de/wissens-hub/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.codecentric.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codecentric.de/datenschutzerklaerung
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codecentric
- group: operate
  title: ''
  type: Support
  url: https://www.codecentric.de/kontakt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codecentric/Genie-Agents-Evaluation-Harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codecentric/llm-knowledge-graph
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codecentric/ai-enablement-training
coverage:
  checked: '2026-11-24'
  detail: codecentric.de is an IT consultancy site whose own llms.txt lists services, references and blog posts but no API, developer portal or docs; api.codecentric.de does not resolve and contract discovery found no OpenAPI/AsyncAPI/GraphQL/MCP on its hosts.
  evidence:
  - status: 200
    url: https://www.codecentric.de/llms.txt
  - status: 0
    url: https://api.codecentric.de/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: codecentric AG is a German IT consulting and software development firm (550+ experts, 13 locations in Germany) specializing in software modernization, AI, cloud-native architectures, platform engineering and API management/API experience consulting. It publishes open-source Java tooling such as Spring Boot Admin and Chaos Monkey for Spring Boot, but operates no public API of its own.
image: https://eu-central-1.graphassets.com/AiE4QoWSSiIQO3k152ugkz/output=format:webp/Lc2ItmOuSAqP8xbsEQ9A
layout: provider
modified: '2026-11-24'
name: codecentric AG
nav: Providers
network: true
overview: 'codecentric AG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Software Development, Cloud-Native, and Artificial Intelligence.


  codecentric AG''s developer surface includes engineering blog, support, and 18 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    base: 16.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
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
    developer_ergonomics: 20.2
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: codecentric AG Domain Security
  slug: codecentric-ag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: codecentric AG Vulnerability Disclosure
  slug: codecentric-ag-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: codecentric-ag
tags:
- Company
- Consulting
- Software Development
- Cloud-Native
- Artificial Intelligence
- API Management
- Open Source
website: https://codecentric.de/
---
