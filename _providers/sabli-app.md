---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Sabli Agentic Access
  operation_count: 7
  slug: sabli-app-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://sabli.app/api/v1
  baseurl_source: declared
  description: The Match API from Sabli — 1 operation(s) for match.
  name: Sabli Match API
  slug: sabli-app-match-api
- baseURL: https://sabli.app/api/v1
  baseurl_source: declared
  description: The Minds API from Sabli — 5 operation(s) for minds.
  name: Sabli Minds API
  slug: sabli-app-minds-api
- baseURL: https://sabli.app/api/v1
  baseurl_source: declared
  description: The Runs API from Sabli — 1 operation(s) for runs.
  name: Sabli Runs API
  slug: sabli-app-runs-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/sabli-app/capabilities/sabli-app-capability-edges.yml
  title: Sabli Business Capability Map
  type: CapabilityMap
  url: capabilities/sabli-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sabli-app/agentic-access/sabli-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sabli-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sabli-app/plans/sabli-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sabli-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sabli-app/rules/sabli-app-rules.yml
  title: ''
  type: Spectral
  url: rules/sabli-app-rules.yml
- group: design
  href: https://artifacts.apis.io/sabli-app/json-ld/sabli-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sabli-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/sabli-app/vocabulary/sabli-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sabli-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sabli-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sabli-app/data-model/sabli-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sabli-app-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://sabli.app/privacy#security
- group: design
  href: https://artifacts.apis.io/sabli-app/errors/sabli-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sabli-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sabli-app/conformance/sabli-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sabli-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sabli-app/llms/sabli-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sabli-app-llms.txt
- group: other
  href: https://artifacts.apis.io/sabli-app/a2a/sabli-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sabli-app-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sabli-app/well-known/sabli-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sabli-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sabli-app/well-known/sabli-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sabli-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/sabli-app/hosts/sabli-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sabli-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/sabli-app/vendors/sabli-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sabli-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sabli.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://sabli.app/signup?next=%2Fstudio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sabli.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sabli.app/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://sabli.app/onboarding-review
- group: docs
  title: ''
  type: APIReference
  url: https://sabli.app/developers
- group: auth
  href: https://artifacts.apis.io/sabli-app/authentication/sabli-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sabli-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sabli-app/security/sabli-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sabli-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sabli-app/security/sabli-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sabli-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sabli.app/
created: '2026-11-23'
description: Sabli is a marketplace of AI minds built with real professionals, offering expert advice across product strategy, design, growth, tax, software architecture, and more. Users can consult experts via web, Claude, Cursor, and other AI tools over the Model Context Protocol (MCP). Every paid answer compensates the expert, ensuring high-quality, trustworthy insights.
image: https://sabli.app/opengraph-image.png?opengraph-image.0ouboo6jpzgx7.png
json_schemas:
- name: Answer
  property_count: 4
  slug: sabli-app-answer
- name: Mind
  property_count: 15
  slug: sabli-app-mind
- name: MindSummary
  property_count: 13
  slug: sabli-app-mind-summary
jsonld:
- class_count: 6
  name: Sabli App Context
  property_count: 30
  slug: sabli-app-context
layout: provider
modified: '2026-11-23'
name: Sabli
nav: Providers
network: true
overview: 'Sabli publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Match API, Minds API, and Runs API. Tagged areas include Artificial Intelligence, Marketplace, Expert Advice, MCP, and Software-as-a-Service.


  The Sabli catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sabli''s developer surface includes signup flow, pricing, getting-started guide, API reference, authentication, and 22 more developer resources.'
plans:
- name: Sabli Plans Pricing
  plan_count: 3
  slug: sabli-app-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Sabli API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: sabli-app-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 32.0
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sabli Authentication
  slug: sabli-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sabli Domain Security
  slug: sabli-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sabli Vulnerability Disclosure
  slug: sabli-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: getmind
  slug: sabli-app-getmind
  url: https://artifacts.apis.io/sabli-app/skills/sabli-app-getmind.md
slug: sabli-app
tags:
- Artificial Intelligence
- Marketplace
- Expert Advice
- MCP
- Software-as-a-Service
website: https://sabli.app/
---
