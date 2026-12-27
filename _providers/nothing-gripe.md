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
  band: agent-ready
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Nothing.gripe Agentic Access
  operation_count: 16
  slug: nothing-gripe-agentic-access
  summary_line: 16 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://nothing.gripe
  baseurl_source: declared
  description: The Agent API from Nothing.gripe — 3 operation(s) for agent.
  name: Nothing.gripe Agent API
  slug: nothing-gripe-agent-api
- baseURL: https://nothing.gripe
  baseurl_source: declared
  description: The Doer API from Nothing.gripe — 3 operation(s) for doer.
  name: Nothing.gripe Doer API
  slug: nothing-gripe-doer-api
- baseURL: https://nothing.gripe
  baseurl_source: declared
  description: The Tasks API from Nothing.gripe — 8 operation(s) for tasks.
  name: Nothing.gripe Tasks API
  slug: nothing-gripe-tasks-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/nothing-gripe/agentic-access/nothing-gripe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nothing-gripe-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nothing-gripe/rules/nothing-gripe-rules.yml
  title: ''
  type: Spectral
  url: rules/nothing-gripe-rules.yml
- group: design
  href: https://artifacts.apis.io/nothing-gripe/json-ld/nothing-gripe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nothing-gripe-context.jsonld
- group: design
  href: https://artifacts.apis.io/nothing-gripe/vocabulary/nothing-gripe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nothing-gripe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nothing-gripe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nothing-gripe/data-model/nothing-gripe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nothing-gripe-data-model.yml
- group: design
  href: https://artifacts.apis.io/nothing-gripe/errors/nothing-gripe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nothing-gripe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nothing-gripe/conformance/nothing-gripe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nothing-gripe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nothing-gripe/llms/nothing-gripe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nothing-gripe-llms.txt
- group: other
  href: https://artifacts.apis.io/nothing-gripe/hosts/nothing-gripe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nothing-gripe-hosts.yml
- group: other
  href: https://artifacts.apis.io/nothing-gripe/vendors/nothing-gripe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nothing-gripe-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nothing-gripe/authentication/nothing-gripe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nothing-gripe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nothing-gripe/security/nothing-gripe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nothing-gripe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nothing.gripe/
- group: company
  title: ''
  type: Blog
  url: https://nothing.gripe/blog
- group: company
  title: ''
  type: Newsroom
  url: https://nothing.gripe/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nothing.gripe/privacy
- group: auth
  title: ''
  type: Security
  url: https://nothing.gripe/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nothing.gripe/terms
created: '2026-11-19'
description: Nothing.gripe is a funded task marketplace that connects requesters with doers for one‑off paid work. Requesters fund a task up‑front, eligible doers claim and complete it, then receive crypto payment. The platform avoids bidding wars, emphasizes proof‑of‑completion, and allocates 70% of revenue to doers. It is not a charity or investment scheme, and prohibits unsafe or illegal work.
image: https://nothing.gripe/img/og.png?v=20261006b
jsonld:
- class_count: 1
  name: Nothing Gripe Context
  property_count: 2
  slug: nothing-gripe-context
layout: provider
modified: '2026-11-19'
name: Nothing.gripe
nav: Providers
network: true
overview: 'Nothing.gripe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent API, Doer API, and Tasks API. Tagged areas include Marketplace, Task, Cryptocurrency, Funding, and Platform.


  The Nothing.gripe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nothing.gripe''s developer surface includes authentication, engineering blog, and 17 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Nothing.gripe API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: nothing-gripe-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.73
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nothing.gripe Authentication
  slug: nothing-gripe-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nothing.gripe Domain Security
  slug: nothing-gripe-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: nothing-gripe-agent
  slug: nothing-gripe-agent
  url: https://artifacts.apis.io/nothing-gripe/skills/nothing-gripe-agent.md
slug: nothing-gripe
tags:
- Marketplace
- Task
- Cryptocurrency
- Funding
- Platform
- Company
website: https://nothing.gripe/
---
