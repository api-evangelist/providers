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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: LaunchChair Agentic Access
  operation_count: 18
  slug: launchchair-io-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- baseURL: https://www.launchchair.io
  baseurl_source: declared
  description: The Agent API from LaunchChair, for agent.
  name: LaunchChair Agent API
  slug: launchchair-io-agent-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/launchchair-io/agentic-access/launchchair-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/launchchair-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/launchchair-io/rules/launchchair-io-rules.yml
  title: ''
  type: Spectral
  url: rules/launchchair-io-rules.yml
- group: design
  href: https://artifacts.apis.io/launchchair-io/json-ld/launchchair-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/launchchair-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/launchchair-io/vocabulary/launchchair-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/launchchair-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/launchchair-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/launchchair-io/data-model/launchchair-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launchchair-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/launchchair-io/cli/launchchair-io-cli.yml
  title: ''
  type: CLI
  url: cli/launchchair-io-cli.yml
- group: design
  href: https://artifacts.apis.io/launchchair-io/conventions/launchchair-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/launchchair-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/launchchair-io/conventions/launchchair-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/launchchair-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/launchchair-io/conformance/launchchair-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchchair-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/launchchair-io/llms/launchchair-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchchair-io-llms.txt
- group: other
  href: https://artifacts.apis.io/launchchair-io/hosts/launchchair-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/launchchair-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchchair-io/vendors/launchchair-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/launchchair-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.launchchair.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.launchchair.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.launchchair.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.launchchair.io/docs/hermes-agent
- group: docs
  title: ''
  type: APIReference
  url: https://www.launchchair.io/docs
- group: auth
  href: https://artifacts.apis.io/launchchair-io/authentication/launchchair-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchchair-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/launchchair-io/security/launchchair-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchchair-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchchair.io/
created: '2026-12-25'
description: LaunchChair helps founders validate, plan, and build MVPs with any AI model by turning market strategy into a living spec, spec-aware prompts, SEO, and launch workflow. It offers an AI-driven product and feature planner that generates validated research, focused PRDs, build cards, and agent-ready work, targeting solo founders, indie hackers, startup teams, and product-minded operators.
image: https://www.launchchair.io/homepage-og-twitter-v2.png
json_schemas:
- name: AnyObject
  property_count: 0
  slug: launchchair-io-any-object
- name: ClaimRunResponse
  property_count: 2
  slug: launchchair-io-claim-run-response
- name: ProjectScorecardsResponse
  property_count: 9
  slug: launchchair-io-project-scorecards-response
jsonld:
- class_count: 5
  name: Launchchair Io Context
  property_count: 29
  slug: launchchair-io-context
layout: provider
modified: '2026-12-25'
name: LaunchChair
nav: Providers
network: true
overview: 'LaunchChair publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Artificial Intelligence, Product-Planning, MVP, Founder Tools, and No-Code.


  The LaunchChair catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LaunchChair''s developer surface includes CLI, engineering blog, getting-started guide, API reference, authentication, and 16 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: LaunchChair API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 1
  slug: launchchair-io-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.24
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LaunchChair Authentication
  slug: launchchair-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LaunchChair Domain Security
  slug: launchchair-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: launchchair-io-claim-and-complete-run
  slug: launchchair-io-claim-and-complete-run
  url: https://artifacts.apis.io/launchchair-io/skills/launchchair-io-claim-and-complete-run.md
slug: launchchair-io
tags:
- Artificial Intelligence
- Product-Planning
- MVP
- Founder Tools
- No-Code
website: https://launchchair.io/
---
