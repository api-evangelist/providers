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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: NormStack Agentic Access
  operation_count: 9
  slug: normstack-io-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, JSON-RPC 2.0) exposing compliance audit, crawl, badge, fix-patch, remediation verification, scan history and monitored-domain tools to AI agents; tool calls require
  name: NormStack Web Compliance MCP Server
  slug: normstack-mcp-server
- baseURL: https://normstack.io
  baseurl_source: declared
  description: The Attestations API from NormStack, for attestations.
  name: NormStack Attestations API
  slug: normstack-io-attestations-api
- baseURL: https://normstack.io
  baseurl_source: declared
  description: The Badge API from NormStack, for badge.
  name: NormStack Badge API
  slug: normstack-io-badge-api
- baseURL: https://normstack.io
  baseurl_source: declared
  description: The Crawl API from NormStack, for crawl.
  name: NormStack Crawl API
  slug: normstack-io-crawl-api
- baseURL: https://normstack.io
  baseurl_source: declared
  description: The Health API from NormStack, for health.
  name: NormStack Health API
  slug: normstack-io-health-api
- baseURL: https://normstack.io
  baseurl_source: declared
  description: The Mcp API from NormStack, for mcp.
  name: NormStack MCP API
  slug: normstack-io-mcp-api
- baseURL: https://normstack.io
  baseurl_source: declared
  description: The Pipeline API from NormStack, for pipeline.
  name: NormStack Pipeline API
  slug: normstack-io-pipeline-api
- baseURL: https://normstack.io
  baseurl_source: declared
  description: The Scan API from NormStack, for scan.
  name: NormStack Scan API
  slug: normstack-io-scan-api
- baseURL: https://normstack.io
  baseurl_source: declared
  description: The .well Known API from NormStack, for .well known.
  name: NormStack .well Known API
  slug: normstack-io-well-known-api
artifact_total: 22
asyncapis:
- description: ''
  name: Normstack Io Webhooks
  slug: normstack-io-webhooks
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://normstack.io/trust/duami.ai
- group: agent
  href: https://artifacts.apis.io/normstack-io/agentic-access/normstack-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/normstack-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/normstack-io/rate-limits/normstack-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/normstack-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/normstack-io/plans/normstack-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/normstack-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/normstack-io/rules/normstack-io-rules.yml
  title: ''
  type: Spectral
  url: rules/normstack-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/normstack-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/normstack-io/asyncapi/normstack-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/normstack-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/normstack-io/cli/normstack-io-cli.yml
  title: ''
  type: CLI
  url: cli/normstack-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/normstack-io/changelog/normstack-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/normstack-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/normstack-io/conventions/normstack-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/normstack-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/normstack-io/security/normstack-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/normstack-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/normstack-io/lifecycle/normstack-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/normstack-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/normstack-io/errors/normstack-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/normstack-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/normstack-io/errors/normstack-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/normstack-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/normstack-io/conformance/normstack-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/normstack-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/normstack-io/llms/normstack-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/normstack-io-llms.txt
- group: other
  href: https://artifacts.apis.io/normstack-io/a2a/normstack-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/normstack-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/normstack-io/mcp/normstack-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/normstack-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/normstack-io/mcp/normstack-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/normstack-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/normstack-io/well-known/normstack-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/normstack-io-security.txt
- group: agent
  href: https://artifacts.apis.io/normstack-io/well-known/normstack-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/normstack-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/normstack-io/hosts/normstack-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/normstack-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/normstack-io/integrations/normstack-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/normstack-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/normstack-io/vendors/normstack-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/normstack-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/normstack-io/authentication/normstack-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/normstack-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/normstack-io/security/normstack-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/normstack-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/normstack-io/security/normstack-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/normstack-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://normstack.io/
- group: docs
  title: ''
  type: APIReference
  url: https://normstack.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://normstack.io/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://normstack.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://normstack.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://normstack.io/signup
- group: start
  title: ''
  type: Login
  url: https://normstack.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://normstack.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://normstack.io/privacy
- group: company
  title: ''
  type: BlogRSS
  url: https://normstack.io/feed.xml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://normstack.io/privacy
created: '2026-12-25'
description: 'NormStack is a continuous web compliance monitoring SaaS that runs deterministic, rules-based audits of public websites across four pillars: WCAG 2.2 / European Accessibility Act / ADA Title II accessibility, EU AI Act Article 50 transparency, GDPR/LGPD pre-consent trackers and Google Consent Mode v2, and OWASP security headers. It offers a free zero-auth scan endpoint, multi-page crawls, a CI/CD pipeline gate with SARIF output and signed release attestations, embeddable compliance badges, a remote MCP server and an A2A agent card.'
image: https://normstack.io/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at normstack.io over streamable HTTP requiring an API key; 8 tools listed.
  name: NormStack Web Compliance MCP Server
  slug: normstack-web-compliance-mcp-server
- description: ''
  name: NormStack MCP Server
  slug: mcp-json
modified: '2026-12-25'
name: NormStack
nav: Providers
network: true
overview: 'NormStack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Attestations API, Badge API, Crawl API, and 6 more. Tagged areas include Company, Compliance, Accessibility, WCAG, and GDPR.


  The NormStack catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  NormStack''s developer surface includes CLI, changelog, authentication, API reference, documentation, pricing, signup flow, and 31 more developer resources.'
plans:
- name: NormStack Plans Pricing
  plan_count: 4
  slug: normstack-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: NormStack Rate Limits
  slug: normstack-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: NormStack API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: normstack-io-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 15.1
      score: 41.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.6
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 62.8
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NormStack Authentication
  slug: normstack-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NormStack Domain Security
  slug: normstack-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: NormStack Vulnerability Disclosure
  slug: normstack-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: normstack-web-compliance
  slug: normstack-io-SKILL
  url: https://artifacts.apis.io/normstack-io/skills/normstack-io-SKILL.md
- name: normstack-audit-website
  slug: normstack-io-audit-website
  url: https://artifacts.apis.io/normstack-io/skills/normstack-io-audit-website.md
- name: normstack-pipeline-gate
  slug: normstack-io-pipeline-gate
  url: https://artifacts.apis.io/normstack-io/skills/normstack-io-pipeline-gate.md
slug: normstack-io
tags:
- Company
- Compliance
- Accessibility
- WCAG
- GDPR
- Security
- AI Act
- MCP
- CI/CD
website: https://normstack.io/
---
