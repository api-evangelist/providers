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
  band_gated_from: agent-native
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ToolsMonk Agentic Access
  operation_count: 5
  slug: toolsmonk-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://toolsmonk.com
  baseurl_source: declared
  description: Read the tool catalog.
  name: ToolsMonk Catalog API
  slug: toolsmonk-com-catalog-api
- baseURL: https://toolsmonk.com
  baseurl_source: declared
  description: Model Context Protocol.
  name: ToolsMonk MCP API
  slug: toolsmonk-com-mcp-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/toolsmonk-com/capabilities/toolsmonk-com-capability-edges.yml
  title: ToolsMonk Business Capability Map
  type: CapabilityMap
  url: capabilities/toolsmonk-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toolsmonk-com/agentic-access/toolsmonk-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toolsmonk-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/toolsmonk-com/rules/toolsmonk-com-rules.yml
  title: ''
  type: Spectral
  url: rules/toolsmonk-com-rules.yml
- group: design
  href: https://artifacts.apis.io/toolsmonk-com/json-ld/toolsmonk-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toolsmonk-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/toolsmonk-com/vocabulary/toolsmonk-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolsmonk-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/toolsmonk-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/toolsmonk-com/data-model/toolsmonk-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toolsmonk-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/toolsmonk-com/security/toolsmonk-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/toolsmonk-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/toolsmonk-com/errors/toolsmonk-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toolsmonk-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toolsmonk-com/conformance/toolsmonk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolsmonk-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolsmonk-com/llms/toolsmonk-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolsmonk-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/toolsmonk-com/well-known/toolsmonk-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toolsmonk-com-security.txt
- group: agent
  href: https://artifacts.apis.io/toolsmonk-com/well-known/toolsmonk-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toolsmonk-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/toolsmonk-com/hosts/toolsmonk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolsmonk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolsmonk-com/vendors/toolsmonk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolsmonk-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toolsmonk.com/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://toolsmonk.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://toolsmonk.com/developers
- group: auth
  href: https://artifacts.apis.io/toolsmonk-com/security/toolsmonk-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toolsmonk-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toolsmonk-com/security/toolsmonk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolsmonk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolsmonk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://toolsmonk.com/docs
- group: company
  title: ''
  type: Blog
  url: https://toolsmonk.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toolsmonk.com/privacy-policy
created: '2026-11-26'
description: ToolsMonk provides a free online toolkit of PDF, image, SEO, code, resume and business utilities that run primarily in the browser, ensuring user privacy by keeping files client‑side. The platform offers over 180 tools across categories such as PDF editing, image processing, AI‑powered generators, and developer helpers, all without sign‑up, watermarks, or hidden fees. It is operated by ToolsMonk Labs LLP in India and emphasizes fast, cross‑device access via web browsers and optional desktop or Android apps.
image: https://toolsmonk.com/opengraph-image-1j7jya?8503b07ed9f3f3f9
json_schemas:
- name: Category
  property_count: 5
  slug: toolsmonk-com-category
- name: Tool
  property_count: 11
  slug: toolsmonk-com-tool
jsonld:
- class_count: 3
  name: Toolsmonk Com Context
  property_count: 13
  slug: toolsmonk-com-context
layout: provider
modified: '2026-11-26'
name: ToolsMonk
nav: Providers
network: true
overview: 'ToolsMonk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Catalog API and MCP API. Tagged areas include Tools, PDF, Image, SEO, and Developers.


  The ToolsMonk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ToolsMonk''s developer surface includes API reference, documentation, engineering blog, and 21 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ToolsMonk API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: toolsmonk-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.61
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 24.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ToolsMonk Domain Security
  slug: toolsmonk-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ToolsMonk Vulnerability Disclosure
  slug: toolsmonk-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: toolsmonk-com
tags:
- Tools
- PDF
- Image
- SEO
- Developers
- Free
website: https://toolsmonk.com/
---
