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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Utility Matrix Agentic Access
  operation_count: 31
  slug: utility-matrix-com-agentic-access
  summary_line: 31 operations · 1 acting
api_count: 1
apis:
- baseURL: https://utility-matrix.com
  baseurl_source: declared
  description: The Calculate API from Utility Matrix, for calculate.
  name: Utility Matrix Calculate API
  slug: utility-matrix-com-calculate-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/utility-matrix-com/agentic-access/utility-matrix-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/utility-matrix-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/utility-matrix-com/rules/utility-matrix-com-rules.yml
  title: ''
  type: Spectral
  url: rules/utility-matrix-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/utility-matrix-com/security/utility-matrix-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/utility-matrix-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/utility-matrix-com/conformance/utility-matrix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/utility-matrix-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/utility-matrix-com/llms/utility-matrix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utility-matrix-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/utility-matrix-com/mcp/utility-matrix-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/utility-matrix-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/utility-matrix-com/well-known/utility-matrix-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/utility-matrix-com-security.txt
- group: agent
  href: https://artifacts.apis.io/utility-matrix-com/well-known/utility-matrix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/utility-matrix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/utility-matrix-com/hosts/utility-matrix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/utility-matrix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/utility-matrix-com/vendors/utility-matrix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/utility-matrix-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/utility-matrix-com/security/utility-matrix-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/utility-matrix-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/utility-matrix-com/security/utility-matrix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utility-matrix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utility-matrix.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://utility-matrix.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utility-matrix.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utility-matrix.com/terms/
created: '2026-11-27'
description: Utility Matrix provides a free collection of browser‑based engineering calculators for DevSecOps, platform, and security teams. All tools run entirely in the user’s browser, requiring no sign‑up, login, or data submission. The site offers calculators for security validation (CVE, CWE, MITRE ATT&CK), infrastructure checks (CIDR, SSL expiry), reliability engineering (SLO burn rate), and developer workflows (JWT decoding). Affiliate links are clearly labeled and do not affect tool accuracy.
layout: provider
mcp_servers:
- description: Remote MCP server at utility-matrix.com.
  name: Utility Matrix MCP Server
  slug: utility-matrix-com-mcp-yml
modified: '2026-11-27'
name: Utility Matrix
nav: Providers
network: true
overview: 'Utility Matrix publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Calculate API. Tagged areas include Engineering Calculators, DevOps Tools, FinOps, Security, and Kubernetes.


  The Utility Matrix catalog on APIs.io includes 1 Spectral governance ruleset.


  Utility Matrix''s developer surface includes getting-started guide and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Utility Matrix API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: utility-matrix-com-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 11.6
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Utility Matrix Domain Security
  slug: utility-matrix-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Utility Matrix Vulnerability Disclosure
  slug: utility-matrix-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: utility-matrix-com
tags:
- Engineering Calculators
- DevOps Tools
- FinOps
- Security
- Kubernetes
- Database
- Platform Engineering
- Cost Intelligence
website: https://utility-matrix.com/
---
