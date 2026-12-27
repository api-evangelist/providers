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
    agent_skills: verified
    agentic_access: false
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
    pagination_ratio: false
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
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAI-compatible chat completions with Memtro's memory, connector tools, routing, agent mode and jobs.
  name: Memtro API
  slug: memtro-api
- baseURL: https://platform.memtro.com/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions with Memtro's memory, connector tools, routing, agent mode and jobs.
  name: Memtro API API
  slug: memtro-api-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/memtro-com/rules/memtro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/memtro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/memtro-com/json-ld/memtro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memtro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/memtro-com/vocabulary/memtro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memtro-com-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/memtro-com/plans/memtro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memtro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/memtro-com/data-model/memtro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memtro-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/memtro-com/changelog/memtro-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/memtro-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/memtro-com/authentication/memtro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memtro-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/memtro-com/errors/memtro-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/memtro-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/memtro-com/conformance/memtro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memtro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memtro-com/llms/memtro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memtro-com-llms.txt
- group: other
  href: https://artifacts.apis.io/memtro-com/hosts/memtro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memtro-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.memtro.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.memtro.com/use-cases/support/
- group: auth
  title: ''
  type: Security
  url: https://www.memtro.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.memtro.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.memtro.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://platform.memtro.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/memtro-org
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.memtro.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://www.memtro.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.memtro.com/docs/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://www.memtro.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/memtro-com/security/memtro-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/memtro-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memtro-com/security/memtro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memtro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.memtro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.memtro.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.memtro.com/docs/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/memtro-org/claude-memtro
created: '2026-11-10'
description: Memtro provides a unified memory platform for companies, offering over 130 AI‑compatible connectors that let large language models access and query internal data such as CRM records, support tickets, financial ledgers, and warehouse inventories. The service delivers a single OpenAI‑compatible API, enabling seamless integration across business systems while maintaining data provenance and citation. Pricing starts at $50 per month, with tiered plans for higher usage.
image: https://www.memtro.com/opengraph-image?d7e407bf2974e04f
json_schemas:
- name: ChatRequest
  property_count: 12
  slug: memtro-com-chat-request
- name: ChatResponse
  property_count: 7
  slug: memtro-com-chat-response
jsonld:
- class_count: 4
  name: Memtro Com Context
  property_count: 26
  slug: memtro-com-context
layout: provider
modified: '2026-11-10'
name: Memtro
nav: Providers
network: true
overview: 'Memtro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Memory, Connectors, and Data Integration.


  The Memtro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Memtro''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, API reference, and 21 more developer resources.'
plans:
- name: Memtro Plans Pricing
  plan_count: 7
  slug: memtro-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Memtro API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: memtro-com-rules
score:
  band: strong
  composite: 57.0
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
    base: 55.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.04
  coverage:
    artifact_dirs: 23
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 61.9
    developer_ergonomics: 62.1
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/memtro-com/memtro-com-2026-12-08T230729.png
security:
- kind: authentication
  name: Memtro Authentication
  slug: memtro-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Memtro Domain Security
  slug: memtro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Memtro Vulnerability Disclosure
  slug: memtro-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: memtro-com
tags:
- Company
- Artificial Intelligence
- Memory
- Connectors
- Data Integration
website: https://www.memtro.com/
---
