---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AI Village Agentic Access
  operation_count: 1
  slug: jsdelivr-net-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: A gRPC service for remote large-language-model invocation used by AI Village tooling (the companion of the llm_verification plug-in for CTFd). The llm_rpc.proto contract defines a single RemoteLLM ser
  name: Remote LLM gRPC API
  slug: remote-llm-grpc-api
- description: The Moderate API from AI Village, for moderate.
  name: AI Village Moderate API
  slug: jsdelivr-net-moderate-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/jsdelivr-net/agentic-access/jsdelivr-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jsdelivr-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jsdelivr-net/rules/jsdelivr-net-rules.yml
  title: ''
  type: Spectral
  url: rules/jsdelivr-net-rules.yml
- group: design
  href: https://artifacts.apis.io/jsdelivr-net/json-ld/jsdelivr-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jsdelivr-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/jsdelivr-net/vocabulary/jsdelivr-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jsdelivr-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jsdelivr-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jsdelivr-net/data-model/jsdelivr-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jsdelivr-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/jsdelivr-net/conventions/jsdelivr-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jsdelivr-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jsdelivr-net/authentication/jsdelivr-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jsdelivr-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/jsdelivr-net/errors/jsdelivr-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jsdelivr-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jsdelivr-net/conformance/jsdelivr-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jsdelivr-net-conformance.yml
- group: other
  href: https://artifacts.apis.io/jsdelivr-net/hosts/jsdelivr-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jsdelivr-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/jsdelivr-net/vendors/jsdelivr-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jsdelivr-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/jsdelivr-net/packages/jsdelivr-net-packages.yml
  title: ''
  type: SDKs
  url: packages/jsdelivr-net-packages.yml
- group: build
  href: https://artifacts.apis.io/jsdelivr-net/packages/jsdelivr-net-packages.yml
  title: ''
  type: Packages
  url: packages/jsdelivr-net-packages.yml
- group: auth
  href: https://artifacts.apis.io/jsdelivr-net/security/jsdelivr-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jsdelivr-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivillage.org/
- group: company
  title: ''
  type: Blog
  url: https://aivillage.org/blog/
- group: company
  title: ''
  type: About
  url: https://aivillage.org/about/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://aivillage.org/about/conduct/
- group: operate
  title: ''
  type: Community
  url: https://aivillage.org/community/
- group: other
  title: ''
  type: Events
  url: https://aivillage.org/events/
- group: learn
  title: ''
  type: Learn
  url: https://aivillage.org/learn/
- group: other
  title: ''
  type: Research
  url: https://aivillage.org/research/
- group: other
  title: ''
  type: Sponsors
  url: https://aivillage.org/sponsors/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aivillage
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aivillage
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/aivillage_dc
- group: other
  title: ''
  type: RSS
  url: https://aivillage.org/feed.xml
created: '2026-12-24'
description: AI Village is a 501(c)(3) nonprofit public-interest community of hackers, data scientists, researchers, engineers, and policymakers advancing hands-on AI security education through red-teaming exercises, workshops, events, and open resources. Founded in 2018 at DEF CON, it runs the Generative Red Team program, publishes technical field notes and recaps, hosts community events at DEF CON and BSides, and brings diverse viewpoints to AI security and privacy practice.
image: https://avatars.githubusercontent.com/u/35939263?v=4
json_schemas:
- name: CheckRequest
  property_count: 1
  slug: jsdelivr-net-check-request
- name: CheckResponse
  property_count: 2
  slug: jsdelivr-net-check-response
jsonld:
- class_count: 3
  name: Jsdelivr Net Context
  property_count: 5
  slug: jsdelivr-net-context
layout: provider
modified: '2026-12-24'
name: AI Village
nav: Providers
network: true
overview: 'AI Village publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Moderate API, and 1 more. Tagged areas include AI Security, Red Teaming, Non-Profit, Community, and DEF CON.


  The AI Village catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Village''s developer surface includes authentication, engineering blog, and 26 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: AI Village API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: jsdelivr-net-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 18.4
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 27.3
    discoverability: 57.1
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AI Village Authentication
  slug: jsdelivr-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AI Village Domain Security
  slug: jsdelivr-net-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: moderate-chat-message
  slug: jsdelivr-net-moderate-chat-message
  url: https://artifacts.apis.io/jsdelivr-net/skills/jsdelivr-net-moderate-chat-message.md
slug: jsdelivr-net
tags:
- AI Security
- Red Teaming
- Non-Profit
- Community
- DEF CON
- Education
- Research
- Company
website: https://aivillage.org/
---
