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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: silverbackmarketing-com Agentic Access
  operation_count: 1
  slug: silverbackmarketing-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://ai.silverbackmarketing.com
  baseurl_source: declared
  description: Model Context Protocol JSON-RPC endpoint
  name: silverbackmarketing-com MCP API
  slug: silverbackmarketing-com-mcp-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/silverbackmarketing-com/capabilities/silverbackmarketing-com-capability-edges.yml
  title: silverbackmarketing-com Business Capability Map
  type: CapabilityMap
  url: capabilities/silverbackmarketing-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/silverbackmarketing-com/agentic-access/silverbackmarketing-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/silverbackmarketing-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/silverbackmarketing-com/rules/silverbackmarketing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/silverbackmarketing-com-rules.yml
- group: design
  href: https://artifacts.apis.io/silverbackmarketing-com/json-ld/silverbackmarketing-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/silverbackmarketing-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/silverbackmarketing-com/vocabulary/silverbackmarketing-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/silverbackmarketing-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/silverbackmarketing-com/data-model/silverbackmarketing-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/silverbackmarketing-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://silverbackmarketing.com/training-data-policy.txt
- group: design
  href: https://artifacts.apis.io/silverbackmarketing-com/errors/silverbackmarketing-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/silverbackmarketing-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/silverbackmarketing-com/conformance/silverbackmarketing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silverbackmarketing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/silverbackmarketing-com/llms/silverbackmarketing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silverbackmarketing-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/silverbackmarketing-com/well-known/silverbackmarketing-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silverbackmarketing-com-security.txt
- group: auth
  href: https://artifacts.apis.io/silverbackmarketing-com/well-known/silverbackmarketing-com-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silverbackmarketing-com-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/silverbackmarketing-com/well-known/silverbackmarketing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silverbackmarketing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/silverbackmarketing-com/hosts/silverbackmarketing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/silverbackmarketing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/silverbackmarketing-com/vendors/silverbackmarketing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/silverbackmarketing-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://silverbackmarketing.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://silverbackmarketing.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://ai.silverbackmarketing.com/#mcp
- group: docs
  title: ''
  type: APIReference
  url: https://silverbackmarketing.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/silverbackmarketing-com/security/silverbackmarketing-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/silverbackmarketing-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/silverbackmarketing-com/security/silverbackmarketing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverbackmarketing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://silverbackmarketing.com/
created: '2026-11-24'
description: Silverback Marketing is a boutique digital marketing agency founded in 2007 in Queen Creek, Arizona. It provides SEO/GEO, paid media, web design and development, conversion rate optimization, analytics, and AI automation services to B2B and considered‑purchase companies. The agency focuses on connecting strategy, execution, and reporting across the full marketing funnel to deliver measurable pipeline and revenue outcomes.
image: https://silverbackmarketing.com/assets/silverback-marketing-poster.jpg
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: silverbackmarketing-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: silverbackmarketing-com-json-rpc-response
jsonld:
- class_count: 6
  name: Silverbackmarketing Com Context
  property_count: 11
  slug: silverbackmarketing-com-context
layout: provider
modified: '2026-11-24'
name: silverbackmarketing-com
nav: Providers
network: true
overview: 'silverbackmarketing-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Digital Marketing, SEO, Paid Media, Web Development, and AI Automation.


  The silverbackmarketing-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  silverbackmarketing-com''s developer surface includes getting-started guide, API reference, and 20 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: silverbackmarketing-com API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: silverbackmarketing-com-rules
score:
  band: thin
  composite: 36.8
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
    base: 35.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.76
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 12.8
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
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
- kind: domain-security
  name: silverbackmarketing-com Domain Security
  slug: silverbackmarketing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: silverbackmarketing-com Vulnerability Disclosure
  slug: silverbackmarketing-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: silverbackmarketing-com
tags:
- Digital Marketing
- SEO
- Paid Media
- Web Development
- AI Automation
- B2B Services
- Growth Strategy
website: https://silverbackmarketing.com/
---
