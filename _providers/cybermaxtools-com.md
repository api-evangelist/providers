---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: cybermaxtools-com Agentic Access
  operation_count: 4
  slug: cybermaxtools-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://namewhere.cybermaxtools.com
  baseurl_source: declared
  description: The Namewhere API from cybermaxtools-com — 2 operation(s) for namewhere.
  name: cybermaxtools-com Namewhere API
  phrasing_intents:
  - id: companyToDomainGet
    intent: Find a company's official website
    question: How do I find the official website of a company from its name?
  - id: companyToDomainPost
    intent: Find a company's website domain
    question: What is the official website of a company?
  - id: companyToDomainGetPayPerCall
    intent: Pay-per-call lookup of a company's website
    question: Can I pay per call to find a company's website without an API key?
  - id: companyToDomainPostPayPerCall
    intent: Look up a company domain with pay-per-call
    question: Can I pay per company domain lookup without an API key?
  phrasing_ops: 4
  slug: cybermaxtools-com-namewhere-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/cybermaxtools-com/capabilities/cybermaxtools-com-capability-edges.yml
  title: cybermaxtools-com Business Capability Map
  type: CapabilityMap
  url: capabilities/cybermaxtools-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cybermaxtools-com/agentic-access/cybermaxtools-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cybermaxtools-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cybermaxtools-com/rate-limits/cybermaxtools-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cybermaxtools-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cybermaxtools-com/plans/cybermaxtools-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cybermaxtools-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cybermaxtools-com/rules/cybermaxtools-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cybermaxtools-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cybermaxtools-com/json-ld/cybermaxtools-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cybermaxtools-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cybermaxtools-com/vocabulary/cybermaxtools-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cybermaxtools-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cybermaxtools-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cybermaxtools-com/data-model/cybermaxtools-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cybermaxtools-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cybermaxtools-com/authentication/cybermaxtools-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cybermaxtools-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cybermaxtools-com/errors/cybermaxtools-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cybermaxtools-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cybermaxtools-com/conformance/cybermaxtools-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cybermaxtools-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cybermaxtools-com/llms/cybermaxtools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cybermaxtools-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cybermaxtools-com/a2a/cybermaxtools-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cybermaxtools-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/cybermaxtools-com/mcp/cybermaxtools-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cybermaxtools-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cybermaxtools-com/mcp/cybermaxtools-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cybermaxtools-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cybermaxtools-com/well-known/cybermaxtools-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cybermaxtools-com-security.txt
- group: agent
  href: https://artifacts.apis.io/cybermaxtools-com/well-known/cybermaxtools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cybermaxtools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cybermaxtools-com/hosts/cybermaxtools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cybermaxtools-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cybermaxtools-com/vendors/cybermaxtools-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cybermaxtools-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://cybermaxtools.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://cybermaxtools.com/press/
- group: auth
  href: https://artifacts.apis.io/cybermaxtools-com/security/cybermaxtools-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cybermaxtools-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cybermaxtools-com/security/cybermaxtools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybermaxtools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cybermaxtools.com/
- group: company
  title: ''
  type: Blog
  url: https://cybermaxtools.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cybermaxtools.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cybermaxtools.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://cybermaxtools.com/store/c/apis/
- group: docs
  title: ''
  type: Documentation
  url: https://cybermaxtools.com/store/c/apis/
- group: commercial
  href: https://artifacts.apis.io/cybermaxtools-com/terms/cybermaxtools-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cybermaxtools-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cybermaxtools-com/privacy/cybermaxtools-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cybermaxtools-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cybermaxtools-com/eligibility/cybermaxtools-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cybermaxtools-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cybermaxtools-com/ai-preferences/cybermaxtools-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cybermaxtools-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cybermaxtools-com/data-license/cybermaxtools-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cybermaxtools-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cybermaxtools.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cybermaxtools.com/.well-known/skills/index.json
created: '2026-10-29'
description: CyberMax offers a marketplace of free browser games, AI-powered applications, data APIs, and creator kits for game developers and small businesses. Users can play daily games, access AI tools, purchase Roblox asset packs, and integrate a variety of data APIs such as company domain lookup, Google Trends, and US tariff information. The platform provides one‑click checkout with a 14‑day fix‑or‑refund policy and supports both developers and end‑users with free tiers and paid options.
finops:
- has_sources: true
  method: derived
  name: cybermaxtools-com Finops
  primary_unit: ''
  service_category: ''
  slug: cybermaxtools-com-finops
  template: true
image: https://cybermaxtools.com/store/img/favicon.webp
jsonld:
- class_count: 1
  name: Cybermaxtools Com Context
  property_count: 4
  slug: cybermaxtools-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at namewhere.cybermaxtools.com requiring an API key.
  name: cybermaxtools-com MCP Server
  slug: cybermaxtools-com-mcp-yml
modified: '2026-10-29'
name: cybermaxtools-com
nav: Providers
network: true
overview: 'cybermaxtools-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Namewhere API. Tagged areas include Games, Artificial Intelligence, Data API, Creator Kits, and Marketplace.


  The cybermaxtools-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cybermaxtools-com''s developer surface includes authentication, engineering blog, API reference, documentation, and 33 more developer resources.'
plans:
- name: cybermaxtools-com Plans Pricing
  plan_count: 8
  slug: cybermaxtools-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: cybermaxtools-com Rate Limits
  slug: cybermaxtools-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: cybermaxtools-com API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: cybermaxtools-com-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.41
  coverage:
    artifact_dirs: 43
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 36.5
    discoverability: 86.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cybermaxtools-com/cybermaxtools-com-2026-11-03T125945.png
security:
- kind: authentication
  name: cybermaxtools-com Authentication
  slug: cybermaxtools-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: cybermaxtools-com Domain Security
  slug: cybermaxtools-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: cybermaxtools-com Vulnerability Disclosure
  slug: cybermaxtools-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: company-to-domain
  slug: cybermaxtools-com-company_to_domain
  url: https://artifacts.apis.io/cybermaxtools-com/skills/cybermaxtools-com-company_to_domain.md
slug: cybermaxtools-com
tags:
- Games
- Artificial Intelligence
- Data API
- Creator Kits
- Marketplace
website: https://cybermaxtools.com/
---
