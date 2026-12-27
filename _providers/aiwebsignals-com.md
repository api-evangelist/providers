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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AIWebSignals Agentic Access
  operation_count: 19
  slug: aiwebsignals-com-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://aiwebsignals.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent Experience API from AIWebSignals — 1 operation(s) for agent experience.
  name: AIWebSignals Agent Experience API
  slug: aiwebsignals-com-agent-experience-api
- baseURL: https://aiwebsignals.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent Reflective API from AIWebSignals — 1 operation(s) for agent reflective.
  name: AIWebSignals Agent Reflective API
  slug: aiwebsignals-com-agent-reflective-api
- baseURL: https://aiwebsignals.com
  baseurl_source: declared
  conformant_ops: 0
  description: Machine-readable service discovery and pricing.
  name: AIWebSignals Discovery API
  slug: aiwebsignals-com-discovery-api
- baseURL: https://aiwebsignals.com
  baseurl_source: declared
  conformant_ops: 0
  description: Machine-readable related-property discovery.
  name: AIWebSignals Network API
  slug: aiwebsignals-com-network-api
- baseURL: https://aiwebsignals.com
  baseurl_source: declared
  description: Bounded public AI web readiness scanning and reports.
  name: AIWebSignals Readiness API
  slug: aiwebsignals-com-readiness-api
- baseURL: https://aiwebsignals.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Research API from AIWebSignals — 3 operation(s) for research.
  name: AIWebSignals Research API
  slug: aiwebsignals-com-research-api
- baseURL: https://aiwebsignals.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Self Observation API from AIWebSignals — 1 operation(s) for self observation.
  name: AIWebSignals Self Observation API
  slug: aiwebsignals-com-self-observation-api
- baseURL: https://aiwebsignals.com
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from AIWebSignals — 3 operation(s) for .well known.
  name: AIWebSignals .well Known API
  slug: aiwebsignals-com-well-known-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/aiwebsignals-com/agentic-access/aiwebsignals-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiwebsignals-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aiwebsignals-com/rules/aiwebsignals-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aiwebsignals-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aiwebsignals-com/json-ld/aiwebsignals-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiwebsignals-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiwebsignals-com/vocabulary/aiwebsignals-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiwebsignals-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aiwebsignals-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aiwebsignals-com/data-model/aiwebsignals-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiwebsignals-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/aiwebsignals-com/errors/aiwebsignals-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiwebsignals-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiwebsignals-com/conformance/aiwebsignals-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiwebsignals-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiwebsignals-com/llms/aiwebsignals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiwebsignals-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aiwebsignals-com/a2a/aiwebsignals-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aiwebsignals-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aiwebsignals-com/mcp/aiwebsignals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiwebsignals-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aiwebsignals-com/well-known/aiwebsignals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiwebsignals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiwebsignals-com/hosts/aiwebsignals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiwebsignals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiwebsignals-com/vendors/aiwebsignals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiwebsignals-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiwebsignals-com/security/aiwebsignals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiwebsignals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiwebsignals.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aiwebsignals.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aiwebsignals.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aiwebsignals.com/guides
- group: operate
  title: ''
  type: Support
  url: https://aiwebsignals.com/contact
- group: company
  title: ''
  type: Blog
  url: https://aiwebsignals.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aiwebsignals.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiwebsignals.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiwebsignals.com/privacy
- group: company
  title: ''
  type: About
  url: https://aiwebsignals.com/about
- group: commercial
  href: https://artifacts.apis.io/aiwebsignals-com/terms/aiwebsignals-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiwebsignals-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiwebsignals-com/privacy/aiwebsignals-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiwebsignals-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiwebsignals-com/eligibility/aiwebsignals-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiwebsignals-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aiwebsignals-com/data-license/aiwebsignals-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiwebsignals-com-data-license.yml
created: '2026-11-01'
description: AIWebSignals (AI Web Signals) provides evidence-first AI website readiness, first-party AI traffic intelligence, agent observability, and machine-access tooling. AI Web Signals helps websites measure AI crawler readiness, observe first-party AI traffic, analyze agent journeys, and manage machine access.
image: https://aiwebsignals.com/assets/aiwebsignals-social-preview.jpg
jsonld:
- class_count: 1
  name: Aiwebsignals Com Context
  property_count: 2
  slug: aiwebsignals-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at aiwebsignals.com.
  name: AIWebSignals MCP Server
  slug: aiwebsignals-com-mcp-yml
modified: '2026-11-01'
name: AIWebSignals
nav: Providers
network: true
overview: 'AIWebSignals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent Experience API, Agent Reflective API, Discovery API, and 5 more. Tagged areas include Artificial Intelligence, Web, Signals, Analytics, and Machine Access.


  The AIWebSignals catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AIWebSignals'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: AIWebSignals Plans Pricing
  plan_count: 0
  slug: aiwebsignals-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: AIWebSignals Rate Limits
  slug: aiwebsignals-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: AIWebSignals API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: aiwebsignals-com-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 34.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.51
  coverage:
    artifact_dirs: 35
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 48.0
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aiwebsignals-com/aiwebsignals-com-2026-12-08T191831.png
security:
- kind: authentication
  name: AIWebSignals Authentication
  slug: aiwebsignals-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AIWebSignals Domain Security
  slug: aiwebsignals-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: evaluate-ai-web-readiness
  slug: aiwebsignals-com-evaluate_ai_web_readiness
  url: https://artifacts.apis.io/aiwebsignals-com/skills/aiwebsignals-com-evaluate_ai_web_readiness.md
- name: get-machine-capabilities
  slug: aiwebsignals-com-get_machine_capabilities
  url: https://artifacts.apis.io/aiwebsignals-com/skills/aiwebsignals-com-get_machine_capabilities.md
- name: get-machine-pricing
  slug: aiwebsignals-com-get_machine_pricing
  url: https://artifacts.apis.io/aiwebsignals-com/skills/aiwebsignals-com-get_machine_pricing.md
- name: scan-ai-web-readiness
  slug: aiwebsignals-com-scan_ai_web_readiness
  url: https://artifacts.apis.io/aiwebsignals-com/skills/aiwebsignals-com-scan_ai_web_readiness.md
slug: aiwebsignals-com
tags:
- Artificial Intelligence
- Web
- Signals
- Analytics
- Machine Access
- Crawler Readiness
website: https://aiwebsignals.com/
---
