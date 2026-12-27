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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer portal for Level job platform
  name: Level API
  slug: level
- description: 'Level API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Level API
  slug: jobsbylevel-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/jobsbylevel-com/capabilities/jobsbylevel-com-capability-edges.yml
  title: Level Business Capability Map
  type: CapabilityMap
  url: capabilities/jobsbylevel-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/jobsbylevel-com/rules/jobsbylevel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jobsbylevel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jobsbylevel-com/vocabulary/jobsbylevel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobsbylevel-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/jobsbylevel-com/security/jobsbylevel-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jobsbylevel-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/jobsbylevel-com/conformance/jobsbylevel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobsbylevel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobsbylevel-com/llms/jobsbylevel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobsbylevel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobsbylevel-com/mcp/jobsbylevel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobsbylevel-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jobsbylevel-com/well-known/jobsbylevel-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobsbylevel-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jobsbylevel-com/well-known/jobsbylevel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobsbylevel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobsbylevel-com/hosts/jobsbylevel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobsbylevel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobsbylevel-com/vendors/jobsbylevel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobsbylevel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobsbylevel.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://jobsbylevel.com/jobs/registered-client-service-associate-at-morgan-stanley-8752c6
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobsbylevel.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://jobsbylevel.com/jobs/pricing-manager-at-etihad-airways-44ed09
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jobsbylevel.com/developers
- group: auth
  href: https://artifacts.apis.io/jobsbylevel-com/security/jobsbylevel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jobsbylevel-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jobsbylevel-com/security/jobsbylevel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobsbylevel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobsbylevel.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jobsbylevel.com/.well-known/agent-skills/index.json
created: '2026-11-12'
description: Level provides a platform that rates tech jobs based on how much AI the role actually uses, offering over 186,000 live AI‑related job listings, detailed AI level metrics, salary data, market guides, and tools for job seekers to assess their AI skill fit. The service aggregates data from companies worldwide, delivering insights into AI adoption across roles and helping both candidates and employers understand AI integration in the workplace.
image: https://jobsbylevel.com/opengraph-image-35z9bs?2a05da15723a5c25
layout: provider
mcp_servers:
- description: Remote MCP server at jobsbylevel.com.
  name: Level MCP Server
  slug: jobsbylevel-com-mcp-yml
modified: '2026-11-12'
name: Level
nav: Providers
network: true
overview: 'Level is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Job, Tech, and Data.


  The Level catalog on APIs.io includes 1 Spectral governance ruleset.


  Level''s developer surface includes signup flow, pricing, and 18 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Level API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: jobsbylevel-com-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 24.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 15.6
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobsbylevel-com/jobsbylevel-com-2026-12-08T221921.png
security:
- kind: domain-security
  name: Level Domain Security
  slug: jobsbylevel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Level Vulnerability Disclosure
  slug: jobsbylevel-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jobsbylevel-com
tags:
- Company
- Artificial Intelligence
- Job
- Tech
- Data
website: https://jobsbylevel.com/
---
