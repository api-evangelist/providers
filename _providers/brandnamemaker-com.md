---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: True Frontier Agentic Access
  operation_count: 4
  slug: brandnamemaker-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://brandnamemaker.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Hero API from True Frontier — 1 operation(s) for hero.
  name: True Frontier Hero API
  slug: brandnamemaker-com-hero-api
- baseURL: https://brandnamemaker.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Name API from True Frontier — 1 operation(s) for name.
  name: True Frontier Name API
  slug: brandnamemaker-com-name-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/brandnamemaker-com/capabilities/brandnamemaker-com-capability-edges.yml
  title: True Frontier Business Capability Map
  type: CapabilityMap
  url: capabilities/brandnamemaker-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/brandnamemaker-com/agentic-access/brandnamemaker-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brandnamemaker-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/brandnamemaker-com/rules/brandnamemaker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/brandnamemaker-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/brandnamemaker-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/brandnamemaker-com/errors/brandnamemaker-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandnamemaker-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brandnamemaker-com/conformance/brandnamemaker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandnamemaker-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brandnamemaker-com/llms/brandnamemaker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandnamemaker-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/brandnamemaker-com/mcp/brandnamemaker-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brandnamemaker-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/brandnamemaker-com/hosts/brandnamemaker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brandnamemaker-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brandnamemaker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brandnamemaker.com/privacy
- group: auth
  href: https://artifacts.apis.io/brandnamemaker-com/authentication/brandnamemaker-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandnamemaker-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandnamemaker-com/security/brandnamemaker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandnamemaker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brandnamemaker.com/
- group: commercial
  href: https://artifacts.apis.io/brandnamemaker-com/terms/brandnamemaker-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brandnamemaker-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brandnamemaker-com/privacy/brandnamemaker-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brandnamemaker-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brandnamemaker-com/eligibility/brandnamemaker-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brandnamemaker-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brandnamemaker-com/ai-preferences/brandnamemaker-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brandnamemaker-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brandnamemaker-com/data-license/brandnamemaker-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brandnamemaker-com-data-license.yml
created: '2026-11-02'
description: Brandname Maker, operated by True Frontier, offers an AI-powered brand and product naming service with real-time .com, .app, and .ai domain availability checks. It provides a pay‑per‑call API for founders and agents, charging $0.25 via stablecoins or $1 via card per naming pass, delivering curated name shortlists with rationales and domain status. The platform emphasizes fast, automated naming assistance integrated into developer workflows.
image: https://brandnamemaker.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at brandnamemaker.com.
  name: True Frontier MCP Server
  slug: brandnamemaker-com-mcp-yml
modified: '2026-11-02'
name: True Frontier
nav: Providers
network: true
overview: 'True Frontier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Hero API and Name API. Tagged areas include Artificial Intelligence, Naming, Branding, and Domain Check.


  The True Frontier catalog on APIs.io includes 1 Spectral governance ruleset.


  True Frontier''s developer surface includes authentication and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: True Frontier API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: brandnamemaker-com-rules
score:
  band: thin
  composite: 32.5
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
    base: 32.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.45
  coverage:
    artifact_dirs: 23
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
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
- kind: authentication
  name: True Frontier Authentication
  slug: brandnamemaker-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: True Frontier Domain Security
  slug: brandnamemaker-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: naming
  slug: brandnamemaker-com-naming-skill
  url: https://artifacts.apis.io/brandnamemaker-com/skills/brandnamemaker-com-naming-skill.md
slug: brandnamemaker-com
tags:
- Artificial Intelligence
- Naming
- Branding
- Domain Check
website: https://brandnamemaker.com/
---
