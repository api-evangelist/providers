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
    agent_card: conformant
    agent_skills: partial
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: flautoquotes-com Agentic Access
  operation_count: 3
  slug: flautoquotes-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://flautoquotes.com
  baseurl_source: declared
  description: The Eligibility API from flautoquotes-com — 1 operation(s) for eligibility.
  name: flautoquotes-com Eligibility API
  slug: flautoquotes-com-eligibility-api
- baseURL: https://flautoquotes.com
  baseurl_source: declared
  description: The Quotes API from flautoquotes-com — 1 operation(s) for quotes.
  name: flautoquotes-com Quotes API
  slug: flautoquotes-com-quotes-api
- baseURL: https://flautoquotes.com
  baseurl_source: declared
  description: The Contact API from flautoquotes-com, for contact.
  name: flautoquotes-com Contact API
  slug: flautoquotes-com-contact-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/flautoquotes-com/capabilities/flautoquotes-com-capability-edges.yml
  title: flautoquotes-com Business Capability Map
  type: CapabilityMap
  url: capabilities/flautoquotes-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flautoquotes-com/agentic-access/flautoquotes-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flautoquotes-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/flautoquotes-com/rules/flautoquotes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flautoquotes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flautoquotes-com/errors/flautoquotes-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flautoquotes-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flautoquotes-com/conformance/flautoquotes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flautoquotes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flautoquotes-com/llms/flautoquotes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flautoquotes-com-llms.txt
- group: other
  href: https://artifacts.apis.io/flautoquotes-com/a2a/flautoquotes-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flautoquotes-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/flautoquotes-com/mcp/flautoquotes-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flautoquotes-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flautoquotes-com/mcp/flautoquotes-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flautoquotes-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flautoquotes-com/well-known/flautoquotes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flautoquotes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flautoquotes-com/hosts/flautoquotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flautoquotes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flautoquotes-com/vendors/flautoquotes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flautoquotes-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flautoquotes.com/privacy
- group: auth
  href: https://artifacts.apis.io/flautoquotes-com/security/flautoquotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flautoquotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flautoquotes.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flautoquotes.com/v1/terms
- group: docs
  title: ''
  type: APIReference
  url: https://flautoquotes.com/openapi.json
- group: commercial
  href: https://artifacts.apis.io/flautoquotes-com/terms/flautoquotes-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flautoquotes-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flautoquotes-com/privacy/flautoquotes-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flautoquotes-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flautoquotes-com/eligibility/flautoquotes-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flautoquotes-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flautoquotes.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Florida Insurance provides auto insurance quotes in Florida by connecting users with licensed agents. The platform gathers vehicle and driver information, then presents multiple competing quotes, allowing users to compare coverage options and prices. It emphasizes privacy, does not sell data without consent, and offers a straightforward quoting process via phone or text.
layout: provider
mcp_servers:
- description: Remote MCP server at flautoquotes.com.
  name: flautoquotes-com MCP Server
  slug: flautoquotes-com-mcp-yml
modified: '2026-10-30'
name: flautoquotes-com
nav: Providers
network: true
overview: 'flautoquotes-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Eligibility API, Quotes API, and Contact API. Tagged areas include Insurance, Auto, Quotes, Florida, and Marketplace.


  The flautoquotes-com catalog on APIs.io includes 1 Spectral governance ruleset.


  flautoquotes-com''s developer surface includes API reference and 20 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: flautoquotes-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: flautoquotes-com-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.73
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 45.8
    developer_ergonomics: 13.3
    discoverability: 81.7
    operational_transparency: 0.0
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flautoquotes-com/flautoquotes-com-2026-11-03T132125.png
security:
- kind: domain-security
  name: flautoquotes-com Domain Security
  slug: flautoquotes-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: auto-insurance-leads-fl
  slug: flautoquotes-com-auto-insurance-leads-fl
  url: https://artifacts.apis.io/flautoquotes-com/skills/flautoquotes-com-auto-insurance-leads-fl.md
- name: auto-insurance-quote-fl
  slug: flautoquotes-com-auto-insurance-quote-fl
  url: https://artifacts.apis.io/flautoquotes-com/skills/flautoquotes-com-auto-insurance-quote-fl.md
slug: flautoquotes-com
tags:
- Insurance
- Auto
- Quotes
- Florida
- Marketplace
website: https://flautoquotes.com/
---
