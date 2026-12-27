---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: flavored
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
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Word Orb Agentic Access
  operation_count: 23
  slug: wordorb-ai-agentic-access
  summary_line: 23 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: API key management and usage tracking
  name: Word Orb Account API
  slug: wordorb-ai-account-api
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: Zapier, n8n, Make templates
  name: Word Orb Integrations API
  slug: wordorb-ai-integrations-api
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: Word-to-lesson graph traversal
  name: Word Orb Knowledge Graph API
  slug: wordorb-ai-knowledge-graph-api
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: Structured lessons with 5 phases and 10 archetypes
  name: Word Orb Lesson Orb API
  slug: wordorb-ai-lesson-orb-api
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: Assessment questions with 6 types
  name: Word Orb Quiz Orb API
  slug: wordorb-ai-quiz-orb-api
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: Word search and autocomplete
  name: Word Orb Search API
  slug: wordorb-ai-search-api
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: Health, stats, and platform info
  name: Word Orb System API
  slug: wordorb-ai-system-api
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: AI text processing (write, summarize, compliance check)
  name: Word Orb Text Orb API
  slug: wordorb-ai-text-orb-api
- baseURL: https://api.wordorb.ai
  baseurl_source: declared
  description: Dictionary infrastructure - 162K words, 47 languages
  name: Word Orb Word Orb API
  slug: wordorb-ai-word-orb-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/wordorb-ai/capabilities/wordorb-ai-capability-edges.yml
  title: Word Orb Business Capability Map
  type: CapabilityMap
  url: capabilities/wordorb-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wordorb-ai/agentic-access/wordorb-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wordorb-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wordorb-ai/plans/wordorb-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wordorb-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wordorb-ai/rules/wordorb-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/wordorb-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/wordorb-ai/vocabulary/wordorb-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wordorb-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wordorb-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://lotdpbc.com/security
- group: auth
  href: https://artifacts.apis.io/wordorb-ai/authentication/wordorb-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wordorb-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/wordorb-ai/errors/wordorb-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wordorb-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wordorb-ai/conformance/wordorb-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wordorb-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wordorb-ai/llms/wordorb-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wordorb-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/wordorb-ai/a2a/wordorb-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wordorb-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/wordorb-ai/mcp/wordorb-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wordorb-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wordorb-ai/well-known/wordorb-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wordorb-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/wordorb-ai/well-known/wordorb-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wordorb-ai-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/wordorb-ai/well-known/wordorb-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wordorb-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/wordorb-ai/well-known/wordorb-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wordorb-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wordorb-ai/hosts/wordorb-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordorb-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wordorb-ai/vendors/wordorb-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wordorb-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/wordorb-ai/packages/wordorb-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/wordorb-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/wordorb-ai/packages/wordorb-ai-packages.yml
  title: ''
  type: Packages
  url: packages/wordorb-ai-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://wordorb.ai/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://wordorb.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://wordorb.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://wordorb.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://wordorb.ai/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wordorb.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wordorb.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/wordorb-ai/security/wordorb-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wordorb-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wordorb-ai/security/wordorb-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordorb-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordorb.ai/
created: '2026-11-28'
description: 'wordorb-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://wordorb.ai/media/images/words/courage.png
layout: provider
mcp_servers:
- description: Remote MCP server at wordorb.ai.
  name: Word Orb MCP Server
  slug: wordorb-ai-mcp-yml
modified: '2026-11-28'
name: Word Orb
nav: Providers
network: true
overview: 'Word Orb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Integrations API, Knowledge Graph API, and 6 more. Tagged areas include Vocabulary API, Education, Language Translation, Knowledge Graph, and Lesson Content.


  The Word Orb catalog on APIs.io includes 1 Spectral governance ruleset.


  Word Orb''s developer surface includes authentication, sandbox, pricing, changelog, engineering blog, getting-started guide, documentation, and 24 more developer resources.'
plans:
- name: Word Orb Plans Pricing
  plan_count: 7
  slug: wordorb-ai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Word Orb API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: wordorb-ai-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 18.4
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.95
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 54.4
    developer_ergonomics: 57.6
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Word Orb Authentication
  slug: wordorb-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Word Orb Domain Security
  slug: wordorb-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Word Orb Vulnerability Disclosure
  slug: wordorb-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: wordorb-ai-account-setup-and-usage
  slug: wordorb-ai-account-setup-and-usage
  url: https://artifacts.apis.io/wordorb-ai/skills/wordorb-ai-account-setup-and-usage.md
- name: wordorb-ai-word-lookup
  slug: wordorb-ai-word-lookup
  url: https://artifacts.apis.io/wordorb-ai/skills/wordorb-ai-word-lookup.md
slug: wordorb-ai
tags:
- Vocabulary API
- Education
- Language Translation
- Knowledge Graph
- Lesson Content
- Assessment API
website: https://wordorb.ai/
---
