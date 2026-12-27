---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SystemLineage Agentic Access
  operation_count: 2
  slug: systemlineage-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://systemlineage.com
  baseurl_source: declared
  description: The Deadlines API from SystemLineage, for deadlines.
  name: SystemLineage Deadlines API
  slug: systemlineage-com-deadlines-api
- baseURL: https://systemlineage.com
  baseurl_source: declared
  description: The Mcp API from SystemLineage, for mcp.
  name: SystemLineage MCP API
  slug: systemlineage-com-mcp-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/systemlineage-com/agentic-access/systemlineage-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/systemlineage-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/systemlineage-com/plans/systemlineage-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/systemlineage-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/systemlineage-com/rules/systemlineage-com-rules.yml
  title: ''
  type: Spectral
  url: rules/systemlineage-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/systemlineage-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/systemlineage-com/errors/systemlineage-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/systemlineage-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/systemlineage-com/conformance/systemlineage-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/systemlineage-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/systemlineage-com/llms/systemlineage-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/systemlineage-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/systemlineage-com/mcp/systemlineage-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/systemlineage-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/systemlineage-com/well-known/systemlineage-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/systemlineage-com-security.txt
- group: auth
  href: https://artifacts.apis.io/systemlineage-com/well-known/systemlineage-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/systemlineage-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/systemlineage-com/well-known/systemlineage-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/systemlineage-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/systemlineage-com/hosts/systemlineage-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/systemlineage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/systemlineage-com/vendors/systemlineage-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/systemlineage-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://systemlineage.com/status/
- group: auth
  title: ''
  type: Security
  url: https://systemlineage.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://systemlineage.com/changelog/
- group: auth
  href: https://artifacts.apis.io/systemlineage-com/security/systemlineage-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/systemlineage-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/systemlineage-com/security/systemlineage-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/systemlineage-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/systemlineage-com/security/systemlineage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/systemlineage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://systemlineage.com
- group: docs
  title: ''
  type: Documentation
  url: https://systemlineage.com/deadlines/
- group: docs
  title: ''
  type: APIReference
  url: https://systemlineage.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://systemlineage.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://systemlineage.com/privacy-policy/
created: '2026-12-23'
description: SystemLineage provides a static, public compliance deadline dataset covering regulatory requirements across multiple industries. The dataset is offered in JSON, CSV, and iCal formats under a CC BY 4.0 license, and is read‑only with no transactional capabilities. It includes tools such as whistleblowing, heat‑network compliance, battery passport, packaging EPR, OSHA record‑keeping, and more, all accessible via a free‑trial interface. The service is intended for compliance professionals and does not constitute legal advice.
image: https://systemlineage.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.systemlineage.com.
  name: SystemLineage MCP Server
  slug: systemlineage-com-mcp-yml
modified: '2026-12-23'
name: SystemLineage
nav: Providers
network: true
overview: 'SystemLineage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Deadlines API and MCP API. Tagged areas include Company, Compliance, Datasets, Regulatory, and Open Data.


  The SystemLineage catalog on APIs.io includes 1 Spectral governance ruleset.


  SystemLineage''s developer surface includes changelog, documentation, API reference, and 21 more developer resources.'
plans:
- name: SystemLineage Plans Pricing
  plan_count: 4
  slug: systemlineage-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: SystemLineage API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: systemlineage-com-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.67
      facet: regulatory
      mean: 13.3
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SystemLineage Domain Security
  slug: systemlineage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SystemLineage Vulnerability Disclosure
  slug: systemlineage-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SystemLineage Trust Center
  slug: systemlineage-com-trust-center
  summary_line: trust center published
slug: systemlineage-com
tags:
- Company
- Compliance
- Datasets
- Regulatory
- Open Data
website: https://systemlineage.com
---
