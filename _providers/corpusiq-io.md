---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CorpusIQ Agentic Access
  operation_count: 6
  slug: corpusiq-io-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://mcp2.corpusiq.io
  baseurl_source: declared
  description: OAuth 2.0 authorization code with PKCE, and the device authorization flow for CLI tools and agents.
  name: CorpusIQ Authentication API
  slug: corpusiq-io-authentication-api
- baseURL: https://mcp2.corpusiq.io
  baseurl_source: declared
  conformant_ops: 1
  description: OAuth 2.0 and protected-resource metadata used by MCP clients to find the authorization server without manual configuration.
  name: CorpusIQ Discovery API
  slug: corpusiq-io-discovery-api
- baseURL: https://mcp2.corpusiq.io
  baseurl_source: declared
  description: Managed Model Context Protocol endpoint over streamable HTTP.
  name: CorpusIQ MCP API
  slug: corpusiq-io-mcp-api
- baseURL: https://mcp2.corpusiq.io
  baseurl_source: declared
  conformant_ops: 1
  description: Aggregate, non-identifying usage counters.
  name: CorpusIQ Usage API
  slug: corpusiq-io-usage-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/corpusiq-io/agentic-access/corpusiq-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corpusiq-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/corpusiq-io/rate-limits/corpusiq-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corpusiq-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corpusiq-io/plans/corpusiq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corpusiq-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corpusiq-io/rules/corpusiq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/corpusiq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/corpusiq-io/vocabulary/corpusiq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corpusiq-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corpusiq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/corpusiq-io/changelog/corpusiq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corpusiq-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/corpusiq-io/conventions/corpusiq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corpusiq-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.corpusiq.io/security
- group: operate
  href: https://artifacts.apis.io/corpusiq-io/lifecycle/corpusiq-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/corpusiq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corpusiq-io/lifecycle/corpusiq-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corpusiq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corpusiq-io/errors/corpusiq-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corpusiq-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corpusiq-io/errors/corpusiq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corpusiq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corpusiq-io/conformance/corpusiq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corpusiq-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/corpusiq-io/overlays/corpusiq-io-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corpusiq-io-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/corpusiq-io/llms/corpusiq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corpusiq-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/corpusiq-io/llms/corpusiq-io-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corpusiq-io-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/corpusiq-io/mcp/corpusiq-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/corpusiq-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corpusiq-io/mcp/corpusiq-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corpusiq-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/corpusiq-io/well-known/corpusiq-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corpusiq-io-security.txt
- group: auth
  href: https://artifacts.apis.io/corpusiq-io/well-known/corpusiq-io-corpusiq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corpusiq-io-corpusiq-security.txt
- group: agent
  href: https://artifacts.apis.io/corpusiq-io/well-known/corpusiq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corpusiq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/corpusiq-io/hosts/corpusiq-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corpusiq-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/corpusiq-io/integrations/corpusiq-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corpusiq-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corpusiq-io/vendors/corpusiq-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corpusiq-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/corpusiq-io/authentication/corpusiq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corpusiq-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.corpusiq.io/
- group: auth
  href: https://artifacts.apis.io/corpusiq-io/security/corpusiq-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/corpusiq-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/corpusiq-io/security/corpusiq-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corpusiq-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corpusiq-io/security/corpusiq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corpusiq-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.corpusiq.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corpusiq.io/
- group: docs
  title: ''
  type: APIReference
  url: https://www.corpusiq.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.corpusiq.io/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.corpusiq.io/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.corpusiq.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.corpusiq.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.corpusiq.io/support
- group: operate
  title: ''
  type: Contact
  url: https://www.corpusiq.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.corpusiq.io/faq
- group: company
  title: ''
  type: Newsroom
  url: https://www.corpusiq.io/press
- group: auth
  title: ''
  type: Security
  url: https://www.corpusiq.io/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CorpusIQ
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/CorpusIQ/corpusiq-docs
- group: start
  title: ''
  type: SignUp
  url: https://www.corpusiq.io/register
- group: start
  title: ''
  type: Login
  url: https://www.corpusiq.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corpusiq.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corpusiq.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/corpusiq
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/corpusiq
- group: commercial
  href: https://artifacts.apis.io/corpusiq-io/terms/corpusiq-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corpusiq-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corpusiq-io/privacy/corpusiq-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corpusiq-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corpusiq-io/compliance/corpusiq-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/corpusiq-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/corpusiq-io/eligibility/corpusiq-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corpusiq-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corpusiq-io/ai-preferences/corpusiq-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corpusiq-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corpusiq-io/data-license/corpusiq-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corpusiq-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/corpusiq/corpusiq-docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/corpusiq/corpusiq-claude-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/corpusiq/corpusiq-kiro-power
created: '2026-11-04'
description: CorpusIQ (CorpusIQ LLC, Scottsdale, Arizona) is a private AI acceleration layer for small businesses. One connection gives ChatGPT, Claude, Perplexity and Slack governed access to a business's live systems -- 40+ connected tools such as QuickBooks and Shopify -- returning source-cited answers and dashboards. It is distributed as an MCP server and a ChatGPT app, with API docs, a developer area, and paid plans starting at $29.95/month with a 30-day free trial. Surfaced via the MCP registry harvest.
image: https://www.corpusiq.io/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp2.corpusiq.io over streamable HTTP requiring OAuth; 121 tools listed.
  name: CorpusIQ MCP Server
  slug: multi-source-mcp
modified: '2026-11-04'
name: CorpusIQ
nav: Providers
network: true
overview: 'CorpusIQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Discovery API, MCP API, and 1 more. Tagged areas include Company, Artificial Intelligence, MCP, Business Intelligence, and Small Business.


  The CorpusIQ catalog on APIs.io includes 1 Spectral governance ruleset.


  CorpusIQ''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 52 more developer resources.'
plans:
- name: CorpusIQ Plans Pricing
  plan_count: 4
  slug: corpusiq-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: CorpusIQ Rate Limits
  slug: corpusiq-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: CorpusIQ API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: corpusiq-io-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.9
  coverage:
    artifact_dirs: 33
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 56.2
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CorpusIQ Authentication
  slug: corpusiq-io-authentication
  summary_line: http/oauth2-device-flow · 1 scheme
- kind: domain-security
  name: CorpusIQ Domain Security
  slug: corpusiq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CorpusIQ Vulnerability Disclosure
  slug: corpusiq-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CorpusIQ Trust Center
  slug: corpusiq-io-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: corpusiq-io-connect-an-mcp-client
  slug: corpusiq-io-connect-an-mcp-client
  url: https://artifacts.apis.io/corpusiq-io/skills/corpusiq-io-connect-an-mcp-client.md
- name: corpusiq-io-run-a-business-skill
  slug: corpusiq-io-run-a-business-skill
  url: https://artifacts.apis.io/corpusiq-io/skills/corpusiq-io-run-a-business-skill.md
slug: corpusiq-io
tags:
- Company
- Artificial Intelligence
- MCP
- Business Intelligence
- Small Business
- Integration
- ChatGPT
- Analytics
website: https://www.corpusiq.io/
---
