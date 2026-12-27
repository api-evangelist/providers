---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vera Health Agentic Access
  operation_count: 6
  slug: vera-health-ai-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.verahealth.ai
  baseurl_source: declared
  description: The Chat API from Vera Health, for chat.
  name: Vera Health Chat API
  slug: vera-health-ai-chat-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/vera-health-ai/agentic-access/vera-health-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vera-health-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vera-health-ai/rate-limits/vera-health-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vera-health-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vera-health-ai/rules/vera-health-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vera-health-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vera-health-ai/json-ld/vera-health-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vera-health-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vera-health-ai/vocabulary/vera-health-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vera-health-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vera-health-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vera-health-ai/data-model/vera-health-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vera-health-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/vera-health-ai/conventions/vera-health-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vera-health-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/vera-health-ai/lifecycle/vera-health-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vera-health-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vera-health-ai/lifecycle/vera-health-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vera-health-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vera-health-ai/errors/vera-health-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vera-health-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vera-health-ai/conformance/vera-health-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vera-health-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vera-health-ai/llms/vera-health-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vera-health-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/vera-health-ai/a2a/vera-health-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vera-health-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/vera-health-ai/mcp/vera-health-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vera-health-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vera-health-ai/mcp/vera-health-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vera-health-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vera-health-ai/well-known/vera-health-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vera-health-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vera-health-ai/hosts/vera-health-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vera-health-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vera-health-ai/vendors/vera-health-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vera-health-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vera-health-ai/authentication/vera-health-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vera-health-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vera-health-ai/security/vera-health-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vera-health-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verahealth.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verahealth.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verahealth.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.verahealth.ai/api-reference/v3/ask-the-agent-with-a-chosen-tool-set
- group: company
  title: ''
  type: Blog
  url: https://www.verahealth.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://verahealth.ai/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verahealth.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verahealth.ai/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.verahealth.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:support@verahealth.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vera-health
- group: company
  title: ''
  type: About
  url: https://www.verahealth.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.verahealth.ai/privacy
created: '2026-12-24'
description: Vera Health builds an AI clinical evidence assistant that answers clinicians' medical questions with evidence-based, cited answers drawn from peer-reviewed literature, alongside clinical calculators and medical news. Its partner Chat API streams answers, DOI/PMID citations, reference metadata and follow-up questions over Server-Sent Events, offers an agentic endpoint where each request chooses which tools Vera's agent may use, and authenticates with an x-api-key issued on request by support@verahealth.ai. Backed by Y Combinator.
image: https://verahealth.ai/og_banner.png
json_schemas:
- name: AgentChatRequest
  property_count: 7
  slug: vera-health-ai-agent-chat-request
- name: AgentChatResponse
  property_count: 6
  slug: vera-health-ai-agent-chat-response
- name: ChatRequest
  property_count: 4
  slug: vera-health-ai-chat-request
- name: ChatResponse
  property_count: 3
  slug: vera-health-ai-chat-response
- name: QuotasResponse
  property_count: 1
  slug: vera-health-ai-quotas-response
jsonld:
- class_count: 24
  name: Vera Health Ai Context
  property_count: 68
  slug: vera-health-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.verahealth.ai over HTTP; 3 tools listed.
  name: Vera Health API
  slug: vera-health-api
modified: '2026-12-24'
name: Vera Health
nav: Providers
network: true
overview: 'Vera Health publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Chat API. Tagged areas include Company, Healthcare, Medical Research, Clinical Decision Support, and Artificial Intelligence.


  The Vera Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vera Health''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, support, and 28 more developer resources.'
plans:
- name: Vera Health Plans Pricing
  plan_count: 0
  slug: vera-health-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Vera Health Rate Limits
  slug: vera-health-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Vera Health API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 6
  slug: vera-health-ai-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 12.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.04
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vera Health Authentication
  slug: vera-health-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vera Health Domain Security
  slug: vera-health-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: verahealth
  slug: vera-health-ai-verahealth
  url: https://artifacts.apis.io/vera-health-ai/skills/vera-health-ai-verahealth.md
slug: vera-health-ai
tags:
- Company
- Healthcare
- Medical Research
- Clinical Decision Support
- Artificial Intelligence
- Server-Sent Events
- Generative AI
website: https://www.verahealth.ai
---
