---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: hosted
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Ninar AI Agentic Access
  operation_count: 9
  slug: ninar-ai-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://ninar.ai
  baseurl_source: declared
  description: Contact and campaign integration endpoints.
  name: Ninar AI CRM API
  slug: ninar-ai-crm-api
- baseURL: https://ninar.ai
  baseurl_source: declared
  description: AI visibility endpoints used by supported integrations.
  name: Ninar AI Visibility API
  slug: ninar-ai-visibility-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/ninar-ai/capabilities/ninar-ai-capability-edges.yml
  title: Ninar AI Business Capability Map
  type: CapabilityMap
  url: capabilities/ninar-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ninar-ai/agentic-access/ninar-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ninar-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ninar-ai/plans/ninar-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ninar-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ninar-ai/rules/ninar-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ninar-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ninar-ai/json-ld/ninar-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ninar-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ninar-ai/vocabulary/ninar-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ninar-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ninar-ai/data-model/ninar-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ninar-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ninar.ai/security
- group: auth
  href: https://artifacts.apis.io/ninar-ai/security/ninar-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ninar-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ninar-ai/errors/ninar-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ninar-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ninar-ai/conformance/ninar-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ninar-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ninar-ai/llms/ninar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ninar-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ninar-ai/mcp/ninar-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ninar-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ninar-ai/well-known/ninar-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ninar-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ninar-ai/hosts/ninar-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ninar-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ninar.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://ninar.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ninar.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ninar.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://ninar.ai/auth/login
- group: company
  title: ''
  type: Blog
  url: https://ninar.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://ninar.ai/docs
- group: auth
  href: https://artifacts.apis.io/ninar-ai/authentication/ninar-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ninar-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ninar-ai/security/ninar-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ninar-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ninar-ai/security/ninar-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ninar-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ninar-ai/security/ninar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ninar.ai/
created: '2026-11-19'
description: Ninar AI provides a platform that measures brand visibility across multiple AI answer engines. By scanning and analyzing AI-generated responses, it delivers an AI Visibility Index, identifies content gaps, and offers tools for generating and publishing optimized GEO content. The service is free to start with no credit card required, targeting marketers and brands seeking to understand and improve their presence in AI-driven search results.
image: https://ninar.ai/static/og-image.png
jsonld:
- class_count: 1
  name: Ninar Ai Context
  property_count: 2
  slug: ninar-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at ninar.ai.
  name: Ninar AI MCP Server
  slug: ninar-ai-mcp-yml
modified: '2026-11-19'
name: Ninar AI
nav: Providers
network: true
overview: 'Ninar AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: CRM API and Visibility API. Tagged areas include Artificial Intelligence, Marketing, Analytics, Brand Visibility, and Software-as-a-Service.


  The Ninar AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ninar AI''s developer surface includes support, pricing, engineering blog, API reference, authentication, and 22 more developer resources.'
plans:
- name: Ninar AI Plans Pricing
  plan_count: 6
  slug: ninar-ai-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Ninar AI API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: ninar-ai-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.92
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 55.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ninar AI Authentication
  slug: ninar-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Ninar AI Domain Security
  slug: ninar-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ninar AI Vulnerability Disclosure
  slug: ninar-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Ninar AI Trust Center
  slug: ninar-ai-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: ninar-ai
tags:
- Artificial Intelligence
- Marketing
- Analytics
- Brand Visibility
- Software-as-a-Service
website: https://ninar.ai/
---
