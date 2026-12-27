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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: iLang Agentic Access
  operation_count: 3
  slug: ilang-ai-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://ilang.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Agent API from iLang — 3 operation(s) for agent.
  name: iLang Agent API
  slug: ilang-ai-agent-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/ilang-ai/agentic-access/ilang-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ilang-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ilang-ai/rules/ilang-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ilang-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ilang-ai/json-ld/ilang-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ilang-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ilang-ai/vocabulary/ilang-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ilang-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ilang-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ilang-ai/data-model/ilang-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ilang-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/ilang-ai/errors/ilang-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ilang-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ilang-ai/conformance/ilang-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ilang-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ilang-ai/llms/ilang-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ilang-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ilang-ai/a2a/ilang-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ilang-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/ilang-ai/mcp/ilang-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ilang-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ilang-ai/mcp/ilang-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ilang-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ilang-ai/well-known/ilang-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ilang-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ilang-ai/hosts/ilang-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ilang-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ilang-ai/vendors/ilang-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ilang-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ilang.ai/security/
- group: start
  title: ''
  type: Sandbox
  url: https://ilang.ai/playground/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ilang-ai
- group: auth
  href: https://artifacts.apis.io/ilang-ai/security/ilang-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ilang-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ilang.ai
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/ilang-ai/ilang-spec
- group: docs
  title: ''
  type: APIReference
  url: https://ilang.ai/spec/
- group: company
  title: ''
  type: Blog
  url: https://ilang.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ilang.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ilang.ai/terms
- group: commercial
  href: https://artifacts.apis.io/ilang-ai/terms/ilang-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ilang-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ilang-ai/privacy/ilang-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ilang-ai-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/ilang-ai/data-license/ilang-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ilang-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/autocode
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/Imprint
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/agent-ready-geo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/humanizer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/Mem-Forever
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/ilang-guide
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/ilang-openclaw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/ilang.ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ilang-ai/iReview
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ilang.ai/.well-known/agent-skills/index.json
created: '2026-11-04'
description: iLang is an open protocol that enables communication between artificial intelligences. It defines a structured language for AI agents to exchange intents, data, and judgments, supporting versioned specifications, a runtime interpreter, and a suite of tools for developers. The protocol is MIT‑licensed, community‑driven, and aims to become a universal lingua franca for AI systems, facilitating interoperability, reproducibility, and transparent AI reasoning across platforms.
image: https://ilang.ai/ilang-logo.png
json_schemas:
- name: FaqResult
  property_count: 3
  slug: ilang-ai-faq-result
- name: Health
  property_count: 3
  slug: ilang-ai-health
- name: LookupResult
  property_count: 5
  slug: ilang-ai-lookup-result
jsonld:
- class_count: 5
  name: Ilang Ai Context
  property_count: 17
  slug: ilang-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at ilang.ai.
  name: iLang MCP Server
  slug: ilang-ai-mcp-yml
modified: '2026-11-04'
name: iLang
nav: Providers
network: true
overview: 'iLang publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Company, Artificial Intelligence, Protocol, Open Source, and Interoperability.


  The iLang catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iLang''s developer surface includes sandbox, documentation, API reference, engineering blog, and 34 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: iLang API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: ilang-ai-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 45.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.91
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.5
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ilang-ai/ilang-ai-2026-12-08T220003.png
security:
- kind: domain-security
  name: iLang Domain Security
  slug: ilang-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: lookup
  slug: lookup-skill
  url: https://artifacts.apis.io/ilang-ai/skills/lookup-skill.md
slug: ilang-ai
tags:
- Company
- Artificial Intelligence
- Protocol
- Open Source
- Interoperability
website: https://ilang.ai
---
