---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Moca Network Agentic Access
  operation_count: 9
  slug: moca-network-agentic-access
  summary_line: 9 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL_template: '{AIR_API}'
  baseurl_source: spec_template
  description: Mint a merchant checkout JWT (AIR API).
  name: Moca Network Agent checkout API
  slug: moca-network-agent-checkout-api
- baseURL_template: '{AIR_API}'
  baseurl_source: spec_template
  description: Bind and manage partner-bound agent keys (AIR API).
  name: Moca Network Agent keys API
  slug: moca-network-agent-keys-api
- baseURL_template: '{AIR_API}'
  baseurl_source: spec_template
  description: Mint a short-lived agent JWT (AIR API).
  name: Moca Network Agent session API
  slug: moca-network-agent-session-api
- baseURL_template: '{AIR_API}'
  baseurl_source: spec_template
  description: List and verify the holder's credentials (Credential API).
  name: Moca Network Credentials API
  slug: moca-network-credentials-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/moca-network/agentic-access/moca-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moca-network-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/moca-network/plans/moca-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moca-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moca-network/rules/moca-network-rules.yml
  title: ''
  type: Spectral
  url: rules/moca-network-rules.yml
- group: design
  href: https://artifacts.apis.io/moca-network/json-ld/moca-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moca-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/moca-network/vocabulary/moca-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moca-network-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/moca-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moca-network/data-model/moca-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moca-network-data-model.yml
- group: operate
  href: https://artifacts.apis.io/moca-network/changelog/moca-network-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moca-network-changelog.yml
- group: design
  href: https://artifacts.apis.io/moca-network/errors/moca-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moca-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moca-network/conformance/moca-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moca-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moca-network/llms/moca-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moca-network-llms.txt
- group: other
  href: https://artifacts.apis.io/moca-network/a2a/moca-network-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moca-network-a2a.yml
- group: agent
  href: https://artifacts.apis.io/moca-network/well-known/moca-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moca-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/moca-network/hosts/moca-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moca-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/moca-network/vendors/moca-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moca-network-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.air3.com/get-started/quickstarts/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moca.network/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.air3.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/moca-network/authentication/moca-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moca-network-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moca-network/security/moca-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moca-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moca.network/
- group: company
  title: ''
  type: Blog
  url: https://moca.network/blog/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Moca_Network
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moca-network/
created: '2026-12-16'
description: Moca Network builds a unified, privacy‑preserving identity infrastructure powered by zero‑knowledge proofs. It offers a verifiable, portable identity layer that works across Web2 and Web3 ecosystems, enabling on‑chain reputation, credential verification, and decentralized data storage. The platform connects millions of users through partners like Animoca Brands, providing tools such as zkTLS, identity oracle, and AIR Kit for secure login and cross‑chain interactions.
image: http://127.0.0.1:3100/images/moca-network-social-card.png
jsonld:
- class_count: 17
  name: Moca Network Context
  property_count: 29
  slug: moca-network-context
layout: provider
modified: '2026-12-16'
name: Moca Network
nav: Providers
network: true
overview: 'Moca Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent checkout API, Agent keys API, Agent session API, and 1 more. Tagged areas include Company, Identity, Blockchain, Web3, and Privacy.


  The Moca Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moca Network''s developer surface includes changelog, getting-started guide, documentation, API reference, authentication, engineering blog, and 18 more developer resources.'
plans:
- name: Moca Network Plans Pricing
  plan_count: 2
  slug: moca-network-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Moca Network API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 3
  slug: moca-network-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 8.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 43.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Moca Network Authentication
  slug: moca-network-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Moca Network Domain Security
  slug: moca-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: moca-network-bind-and-manage-agent-key
  slug: moca-network-bind-and-manage-agent-key
  url: https://artifacts.apis.io/moca-network/skills/moca-network-bind-and-manage-agent-key.md
slug: moca-network
tags:
- Company
- Identity
- Blockchain
- Web3
- Privacy
website: https://moca.network/
---
