---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: IntoDNS.ai Agentic Access
  operation_count: 30
  slug: intodns-ai-agentic-access
  summary_line: 30 operations · 9 acting
api_count: 1
apis:
- baseURL: https://intodns.ai/api
  baseurl_source: declared
  description: AI-assisted explanations and fixes
  name: IntoDNS.ai AI API
  slug: intodns-ai-ai-api
- baseURL: https://intodns.ai/api
  baseurl_source: declared
  description: DNS lookup and validation
  name: IntoDNS.ai Dns API
  slug: intodns-ai-dns-api
- baseURL: https://intodns.ai/api
  baseurl_source: declared
  description: Email security checks
  name: IntoDNS.ai Email API
  slug: intodns-ai-email-api
- baseURL: https://intodns.ai/api
  baseurl_source: declared
  description: Domain scanning operations
  name: IntoDNS.ai Scan API
  slug: intodns-ai-scan-api
- baseURL: https://intodns.ai/api
  baseurl_source: declared
  description: The system API from IntoDNS.ai — 1 operation(s) for system.
  name: IntoDNS.ai System API
  slug: intodns-ai-system-api
- baseURL: https://intodns.ai/api
  baseurl_source: declared
  description: Web security checks and generators
  name: IntoDNS.ai Web API
  slug: intodns-ai-web-api
artifact_total: 22
asyncapis:
- description: ''
  name: Intodns Ai Webhooks
  slug: intodns-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/intodns-ai/capabilities/intodns-ai-capability-edges.yml
  title: IntoDNS.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/intodns-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/intodns-ai/well-known/intodns-ai-cobytes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intodns-ai-cobytes-security.txt
- group: agent
  href: https://artifacts.apis.io/intodns-ai/agentic-access/intodns-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intodns-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/intodns-ai/plans/intodns-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intodns-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intodns-ai/rules/intodns-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/intodns-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/intodns-ai/json-ld/intodns-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intodns-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/intodns-ai/vocabulary/intodns-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intodns-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/intodns-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/intodns-ai/asyncapi/intodns-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/intodns-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/intodns-ai/data-model/intodns-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intodns-ai-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://cobytes.com/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/intodns-ai/errors/intodns-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intodns-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intodns-ai/conformance/intodns-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intodns-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intodns-ai/llms/intodns-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intodns-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/intodns-ai/mcp/intodns-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intodns-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/intodns-ai/well-known/intodns-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intodns-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/intodns-ai/well-known/intodns-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intodns-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/intodns-ai/well-known/intodns-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intodns-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/intodns-ai/hosts/intodns-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intodns-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intodns.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intodns.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://intodns.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://intodns.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://intodns.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://intodns.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://intodns.ai/citations/how-to-setup-spf-record
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.intodns.io/v1/domain/example.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://intodns.ai/api-docs
- group: auth
  href: https://artifacts.apis.io/intodns-ai/authentication/intodns-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intodns-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/intodns-ai/security/intodns-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intodns-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intodns-ai/security/intodns-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intodns-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intodns.ai/
created: '2026-11-12'
description: IntoDNS.ai provides a free DNS and email security checker that grades domains for SPF, DKIM, DMARC, DNSSEC, MTA-STS, BIMI and other signals. It offers AI‑assisted explanations, a public API for developers, and tools for scanning and reporting security gaps. The service is openly available without an API key and aims to help organizations improve their email and DNS posture.
image: https://intodns.ai/opengraph-image?0129f1c38a8f9984
json_schemas:
- name: AIExplainResponse
  property_count: 4
  slug: intodns-ai-aiexplain-response
- name: AIFixResponse
  property_count: 4
  slug: intodns-ai-aifix-response
- name: CspScanResult
  property_count: 12
  slug: intodns-ai-csp-scan-result
- name: DNSSECResult
  property_count: 7
  slug: intodns-ai-dnssecresult
- name: EverythingReport
  property_count: 8
  slug: intodns-ai-everything-report
- name: SecurityHeadersAnalyzeResult
  property_count: 10
  slug: intodns-ai-security-headers-analyze-result
jsonld:
- class_count: 29
  name: Intodns Ai Context
  property_count: 93
  slug: intodns-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at intodns.ai.
  name: IntoDNS.ai MCP Server
  slug: intodns-ai-mcp-yml
modified: '2026-11-12'
name: IntoDNS.ai
nav: Providers
network: true
overview: 'IntoDNS.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including AI API, Dns API, Email API, and 3 more. Tagged areas include DNS, Email Security, and Artificial Intelligence.


  The IntoDNS.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  IntoDNS.ai''s developer surface includes pricing, changelog, engineering blog, getting-started guide, API reference, authentication, and 26 more developer resources.'
plans:
- name: IntoDNS.ai Plans Pricing
  plan_count: 2
  slug: intodns-ai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: IntoDNS.ai API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 5
  slug: intodns-ai-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.67
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 39.0
    discoverability: 76.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intodns-ai/intodns-ai-2026-12-08T221018.png
security:
- kind: authentication
  name: IntoDNS.ai Authentication
  slug: intodns-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IntoDNS.ai Domain Security
  slug: intodns-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IntoDNS.ai Vulnerability Disclosure
  slug: intodns-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: scan
  slug: intodns-ai-scan-skill
  url: https://artifacts.apis.io/intodns-ai/skills/intodns-ai-scan-skill.md
slug: intodns-ai
tags:
- DNS
- Email Security
- Artificial Intelligence
website: https://intodns.ai/
---
