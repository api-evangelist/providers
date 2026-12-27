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
  band: agent-ready
  dimensions:
    agent_card: false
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Distilla AI Agentic Access
  operation_count: 12
  slug: distilla-ai-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.distilla.ai
  baseurl_source: declared
  description: The Health API from Distilla AI — 1 operation(s) for health.
  name: Distilla AI Health API
  slug: distilla-ai-health-api
- baseURL: https://api.distilla.ai
  baseurl_source: declared
  description: The Internal API from Distilla AI — 2 operation(s) for internal.
  name: Distilla AI Internal API
  slug: distilla-ai-internal-api
- baseURL: https://api.distilla.ai
  baseurl_source: declared
  description: The Mcp API from Distilla AI — 1 operation(s) for mcp.
  name: Distilla AI MCP API
  slug: distilla-ai-mcp-api
- baseURL: https://api.distilla.ai
  baseurl_source: declared
  description: The Tools API from Distilla AI — 1 operation(s) for tools.
  name: Distilla AI Tools API
  slug: distilla-ai-tools-api
- baseURL: https://api.distilla.ai
  baseurl_source: declared
  description: The .well Known API from Distilla AI — 4 operation(s) for .well known.
  name: Distilla AI .well Known API
  slug: distilla-ai-well-known-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/distilla-ai/capabilities/distilla-ai-capability-edges.yml
  title: Distilla AI Business Capability Map
  type: CapabilityMap
  url: capabilities/distilla-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/distilla-ai/agentic-access/distilla-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/distilla-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/distilla-ai/rules/distilla-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/distilla-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/distilla-ai/json-ld/distilla-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/distilla-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/distilla-ai/vocabulary/distilla-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/distilla-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/distilla-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/distilla-ai/data-model/distilla-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/distilla-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/distilla-ai/errors/distilla-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/distilla-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/distilla-ai/conformance/distilla-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/distilla-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/distilla-ai/llms/distilla-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/distilla-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/distilla-ai/well-known/distilla-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/distilla-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/distilla-ai/hosts/distilla-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/distilla-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/distilla-ai/vendors/distilla-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/distilla-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.distilla.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.distilla.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/distilla-ai/security/distilla-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/distilla-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://distilla.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.distilla.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.distilla.ai/blog
- group: company
  title: ''
  type: AboutUs
  url: https://www.distilla.ai/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.distilla.ai/contact-us
- group: start
  title: ''
  type: TryItNow
  url: https://app.distilla.ai
created: '2026-11-05'
description: Distilla AI provides an AI‑powered equity research platform for fundamental investors. It aggregates and analyzes US, Japan and Hong Kong stock data, delivering institution‑grade insights from a proprietary knowledge base. Users can search, read, and integrate research via web UI or API, and the service supports plugins for large language models such as Claude and ChatGPT.
image: https://www.distilla.ai/images/og.png
jsonld:
- class_count: 2
  name: Distilla Ai Context
  property_count: 4
  slug: distilla-ai-context
layout: provider
modified: '2026-11-05'
name: Distilla AI
nav: Providers
network: true
overview: 'Distilla AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Internal API, MCP API, and 2 more. Tagged areas include Artificial Intelligence, Finance, Equity Research, Stock Market, and Investment.


  The Distilla AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Distilla AI''s developer surface includes documentation, engineering blog, and 20 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Distilla AI API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: distilla-ai-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 47.4
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Distilla AI Domain Security
  slug: distilla-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: health-check
  slug: distilla-ai-health-check
  url: https://artifacts.apis.io/distilla-ai/skills/distilla-ai-health-check.md
slug: distilla-ai
tags:
- Artificial Intelligence
- Finance
- Equity Research
- Stock Market
- Investment
website: https://distilla.ai/
---
