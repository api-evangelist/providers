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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CukaiMax Agentic Access
  operation_count: 3
  slug: cukaimax-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Public JSON API returning source-linked Malaysian Tax Authority releases (e.g. YA2025 Form BE / Form B rules), documented on the developer page as https://app.cukaimax.com/api/tax-authority/v1?year=20
  name: CukaiMax Tax Authority JSON API
  slug: cukaimax-tax-authority-json-api
- description: Public, anonymous, stateless MCP server answering questions about Malaysian tax rules (list_tax_authority_releases, get_tax_authority_release, search_tax_authority, prepare_be_2025_draft, assess_form_
  name: CukaiMax Tax Authority MCP
  slug: cukaimax-tax-authority-mcp
- description: Private OAuth-protected MCP server through which a signed-in CukaiMax user's assistant reads (and on the Personal plan changes) that user's own tax position, reliefs, receipts, income and documents; a
  name: CukaiMax Account MCP
  slug: cukaimax-account-mcp
- baseURL: https://www.cukaimax.com
  baseurl_source: declared
  description: The Ask API from CukaiMax — 1 operation(s) for ask.
  name: CukaiMax Ask API
  slug: cukaimax-com-ask-api
- baseURL: https://www.cukaimax.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Capabilities API from CukaiMax — 1 operation(s) for capabilities.
  name: CukaiMax Capabilities API
  slug: cukaimax-com-capabilities-api
- baseURL: https://www.cukaimax.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Tax Reliefs API from CukaiMax — 1 operation(s) for tax reliefs.
  name: CukaiMax Tax Reliefs API
  slug: cukaimax-com-tax-reliefs-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/cukaimax-com/capabilities/cukaimax-com-capability-edges.yml
  title: CukaiMax Business Capability Map
  type: CapabilityMap
  url: capabilities/cukaimax-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cukaimax-com/agentic-access/cukaimax-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cukaimax-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cukaimax-com/rate-limits/cukaimax-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cukaimax-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cukaimax-com/plans/cukaimax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cukaimax-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cukaimax-com/rules/cukaimax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cukaimax-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/cukaimax-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/cukaimax-com/cli/cukaimax-com-cli.yml
  title: ''
  type: CLI
  url: cli/cukaimax-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/cukaimax-com/changelog/cukaimax-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cukaimax-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/cukaimax-com/conventions/cukaimax-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cukaimax-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/cukaimax-com/sandbox/cukaimax-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cukaimax-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cukaimax.com/data-security
- group: auth
  href: https://artifacts.apis.io/cukaimax-com/authentication/cukaimax-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cukaimax-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cukaimax-com/lifecycle/cukaimax-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cukaimax-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cukaimax-com/errors/cukaimax-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cukaimax-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cukaimax-com/errors/cukaimax-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cukaimax-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cukaimax-com/conformance/cukaimax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cukaimax-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cukaimax-com/overlays/cukaimax-com-public-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cukaimax-com-public-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cukaimax-com/llms/cukaimax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cukaimax-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cukaimax-com/a2a/cukaimax-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cukaimax-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/cukaimax-com/mcp/cukaimax-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cukaimax-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cukaimax-com/mcp/cukaimax-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cukaimax-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cukaimax-com/well-known/cukaimax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cukaimax-com-security.txt
- group: auth
  href: https://artifacts.apis.io/cukaimax-com/well-known/cukaimax-com-cukaimax-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cukaimax-com-cukaimax-security.txt
- group: agent
  href: https://artifacts.apis.io/cukaimax-com/well-known/cukaimax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cukaimax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cukaimax-com/hosts/cukaimax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cukaimax-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cukaimax-com/integrations/cukaimax-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cukaimax-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cukaimax-com/vendors/cukaimax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cukaimax-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/cukaimax-com/packages/cukaimax-com-packages.yml
  title: ''
  type: SDKs
  url: packages/cukaimax-com-packages.yml
- group: build
  href: https://artifacts.apis.io/cukaimax-com/packages/cukaimax-com-packages.yml
  title: ''
  type: Packages
  url: packages/cukaimax-com-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://cukaimax.com/developers
- group: auth
  href: https://artifacts.apis.io/cukaimax-com/security/cukaimax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cukaimax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cukaimax-com/security/cukaimax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cukaimax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cukaimax.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cukaimax.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.cukaimax.com/mcp.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cukaimax.com/install-agent
- group: start
  title: ''
  type: Sandbox
  url: https://www.cukaimax.com/tax-authority/playground
- group: operate
  title: ''
  type: Support
  url: https://www.cukaimax.com/mcp-support.md
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.cukaimax.com/en/faq
- group: company
  title: ''
  type: Blog
  url: https://cukaimax.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cukaimax.com/pricing.md
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cukaimax.com/status
- group: start
  title: ''
  type: Login
  url: https://app.cukaimax.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cukaimax.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cukaimax.com/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/jakzaizzat/cukaimax-agent
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cukaimax.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cukaimax-com/terms/cukaimax-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cukaimax-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cukaimax-com/privacy/cukaimax-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cukaimax-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cukaimax-com/eligibility/cukaimax-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cukaimax-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cukaimax-com/data-license/cukaimax-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cukaimax-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cukaimax.com/.well-known/agent-skills/index.json
created: '2026-11-04'
description: CukaiMax is a Malaysian tax deduction tracking application that helps individual taxpayers and sole proprietors maximise LHDN (Inland Revenue Board of Malaysia / HASiL) tax refunds. It tracks relief caps across LHDN deduction categories (lifestyle, EPF, PRS, medical, sports, education, insurance, donations) in real time, stores receipts for 7 years (PDPA-compliant), and produces e-Filing-ready summaries, with Free, Personal (RM99/year) and Business (RM249/year) plans. For developers and AI agents it publishes public read-only endpoints, an OpenAPI description, llms.txt, an agent skill and a source-linked Tax Authority MCP server for YA2025 Form BE / Form B rules and YA2026 planning.
image: https://www.cukaimax.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.cukaimax.com; 5 tools listed.
  name: CukaiMax Tax Authority MCP
  slug: cukaimax-tax-authority-mcp
modified: '2026-11-04'
name: CukaiMax
nav: Providers
network: true
overview: 'CukaiMax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ask API, Capabilities API, Tax Reliefs API, and 3 more. Tagged areas include Company, Tax, Personal Finance, Malaysia, and Receipts.


  The CukaiMax catalog on APIs.io includes 1 Spectral governance ruleset.


  CukaiMax''s developer surface includes CLI, changelog, sandbox, authentication, API reference, documentation, getting-started guide, and 45 more developer resources.'
plans:
- name: CukaiMax Plans Pricing
  plan_count: 3
  slug: cukaimax-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: CukaiMax Rate Limits
  slug: cukaimax-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: CukaiMax API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: cukaimax-com-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.16
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 46.7
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CukaiMax Authentication
  slug: cukaimax-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CukaiMax Domain Security
  slug: cukaimax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CukaiMax Vulnerability Disclosure
  slug: cukaimax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: cukaimax-tax-authority
  slug: cukaimax-tax-authority
slug: cukaimax-com
tags:
- Company
- Tax
- Personal Finance
- Malaysia
- Receipts
- Efiling
- MCP
- AI Agents
website: https://cukaimax.com/
---
