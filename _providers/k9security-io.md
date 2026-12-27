---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.k9security.io
  baseurl_source: declared
  description: k9 Security's REST API, used to trigger IAM access analysis on demand, configure partner accounts and monitoring, list monitored accounts, generate resource access paths and access capabilities, and g
  name: k9 Security API
  slug: k9security-io-api
- description: Remote MCP server for k9 Reachable Risk. The docs list the tools lookup_epss, lookup_kev, lookup_vulns, resolve_vuln_ids and score_risk. They score CVE and dependency backlogs by reachability and acti
  name: k9 Reachable Risk MCP Server
  slug: k9security-io-reachable-risk-mcp
artifact_total: 10
common:
- group: build
  href: https://artifacts.apis.io/k9security-io/integrations/k9security-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/k9security-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/k9security-io/rate-limits/k9security-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/k9security-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/k9security-io/plans/k9security-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/k9security-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/k9security-io/rules/k9security-io-rules.yml
  title: ''
  type: Spectral
  url: rules/k9security-io-rules.yml
- group: design
  href: https://artifacts.apis.io/k9security-io/vocabulary/k9security-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/k9security-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/k9security-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/k9security-io/cli/k9security-io-cli.yml
  title: ''
  type: CLI
  url: cli/k9security-io-cli.yml
- group: design
  href: https://artifacts.apis.io/k9security-io/conventions/k9security-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/k9security-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/k9security-io/security/k9security-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/k9security-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/k9security-io/authentication/k9security-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/k9security-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/k9security-io/errors/k9security-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/k9security-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/k9security-io/conformance/k9security-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/k9security-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/k9security-io/overlays/k9security-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/k9security-io-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/k9security-io/mcp/k9security-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/k9security-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/k9security-io/mcp/k9security-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/k9security-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/k9security-io/well-known/k9security-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/k9security-io-security.txt
- group: auth
  href: https://artifacts.apis.io/k9security-io/well-known/k9security-io-k9security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/k9security-io-k9security-security.txt
- group: agent
  href: https://artifacts.apis.io/k9security-io/well-known/k9security-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/k9security-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/k9security-io/hosts/k9security-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/k9security-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/k9security-io/vendors/k9security-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/k9security-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/k9security-io/packages/k9security-io-packages.yml
  title: ''
  type: SDKs
  url: packages/k9security-io-packages.yml
- group: build
  href: https://artifacts.apis.io/k9security-io/packages/k9security-io-packages.yml
  title: ''
  type: Packages
  url: packages/k9security-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/k9security-io/security/k9security-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/k9security-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/k9security-io/security/k9security-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/k9security-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.k9security.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.k9security.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.k9security.io/API/
- group: company
  title: ''
  type: Blog
  url: https://www.k9security.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/k9securityio/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.k9security.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.k9security.io/accounts/signup/
- group: start
  title: ''
  type: Login
  url: https://app.k9security.io/accounts/login/
- group: operate
  title: ''
  type: Support
  url: https://www.k9security.io/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.k9security.io/docs/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.k9security.io/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/k9securityio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/k9-security/
created: '2026-12-25'
description: k9 Security helps cloud teams protect data in Amazon Web Services by understanding their risk position and improving IAM security policies, with access analysis, alerting and Terraform and CDK infrastructure-code libraries. Its Reachable Risk product, offered through an MCP server and an API, scores CVE and dependency backlogs by what is reachable in code and actively exploited (CISA KEV and EPSS), so AI coding agents and automations can triage vulnerabilities.
image: https://www.k9security.io/assets/k9-compact-logo.png
layout: provider
mcp_servers:
- description: k9 Security's official remote MCP server for Reachable Risk. It scores CVE and dependency backlogs by what is reachable in code and actively exploited (CISA KEV + FIRST EPSS) and returns a FIX_TODAY /
  name: k9 Reachable Risk MCP Server
  slug: k9-reachable-risk-mcp-server
modified: '2026-12-25'
name: k9 Security
nav: Providers
network: true
overview: 'k9 Security is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, Amazon Web Services, and Identity and Access Management.


  The k9 Security catalog on APIs.io includes 1 Spectral governance ruleset.


  k9 Security''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: k9 Security Plans Pricing
  plan_count: 2
  slug: k9security-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: k9 Security Rate Limits
  slug: k9security-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: k9 Security API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: k9security-io-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 41.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.65
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 52.9
    discoverability: 78.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: k9 Security Authentication
  slug: k9security-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: k9 Security Domain Security
  slug: k9security-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: k9 Security Vulnerability Disclosure
  slug: k9security-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: drop-iam-admin-privileges
  slug: k9security-io-drop-iam-admin-privileges
  url: https://artifacts.apis.io/k9security-io/skills/k9security-io-drop-iam-admin-privileges.md
slug: k9security-io
tags:
- Company
- Security
- Cloud Security
- Amazon Web Services
- Identity and Access Management
- Vulnerability Management
- MCP
website: https://www.k9security.io/
---
