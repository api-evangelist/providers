---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Klue Content API returns an organization's published Klue cards and battlecards to external tools and agents, filterable by competitor, battlecard, tag and date range. Access is authenticated with
  name: Klue Content API
  slug: content-api
- description: 'Klue''s Model Context Protocol server lets internal AI agents and enterprise copilots retrieve permissioned competitive intelligence from Klue. It ships two distinct connector surfaces: v1 exposes card'
  name: Klue MCP Server
  slug: mcp
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/klue/security/klue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klue.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.klue.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.app.klue.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://klue.com/blog/how-to-connect-klue-to-chatgpt
- group: operate
  title: ''
  type: Support
  url: https://klue.com/contact
- group: company
  title: ''
  type: Blog
  url: https://klue.com/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kluein
- group: start
  title: ''
  type: SignUp
  url: https://klue.com/engage/get-demo
- group: start
  title: ''
  type: Login
  url: https://app.klue.com/account/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klue.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klue.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://klue.com/product/security
- group: auth
  href: https://artifacts.apis.io/klue/security/klue-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/klue-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://klue.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/klue/security/klue-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/klue-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/klue/well-known/klue-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/klue-security.txt
- group: agent
  href: https://artifacts.apis.io/klue/well-known/klue-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klue-well-known.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://kluestatus.com/
- group: design
  href: https://artifacts.apis.io/klue/lifecycle/klue-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klue-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/klue/authentication/klue-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klue-authentication.yml
- group: auth
  href: https://artifacts.apis.io/klue/scopes/klue-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/klue-scopes.yml
- group: design
  href: https://artifacts.apis.io/klue/conventions/klue-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klue-conventions.yml
- group: design
  href: https://artifacts.apis.io/klue/conformance/klue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klue-conformance.yml
- group: build
  href: https://artifacts.apis.io/klue/packages/klue-packages.yml
  title: ''
  type: Packages
  url: packages/klue-packages.yml
- group: commercial
  href: https://artifacts.apis.io/klue/plans/klue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klue-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/klue/rate-limits/klue-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/klue-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/klue/mcp/klue-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/klue-mcp.yml
- group: agent
  href: https://artifacts.apis.io/klue/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/klue/llms/klue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klue-llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://klue.com/product/integrations
- group: commercial
  href: https://artifacts.apis.io/klue/terms/klue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klue/privacy/klue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klue/compliance/klue-compliance.yml
  title: ''
  type: Attestations
  url: compliance/klue-compliance.yml
- group: other
  href: https://artifacts.apis.io/klue/eligibility/klue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klue-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/klue/ai-preferences/klue-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/klue-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/klue/data-license/klue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klue-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kluein/klue-mcp-public
created: '2026-07-17'
description: Klue is a Vancouver, BC based B2B SaaS company founded in 2015 that builds a competitive enablement platform combining competitive intelligence and win-loss analysis for revenue teams. The platform collects, curates and distributes competitor intel as cards and battlecards, and layers AI on top through its Compete Agent, Auto Insights, Deal Tips and Smart Answers products, alongside a win-loss suite spanning human expert interviews, an AI interviewer and blindspot interviews. Klue exposes its curated intelligence to developers and AI agents through a Content API secured with bearer API keys and a production Model Context Protocol server offering two connector surfaces plus read and writeback tooling, with an Agent Skill published openly on GitHub. It integrates with Salesforce, Gong, Slack, Microsoft Teams, HubSpot, Highspot, Seismic, Guru and others, and maintains SOC 2 Type II compliance.
image: https://avatars.githubusercontent.com/u/5720878?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at app.klue.com over HTTP; 18 tools listed.
  name: Klue MCP Server
  slug: klue
modified: '2026-08-14'
name: Klue
nav: Providers
network: true
overview: 'Klue is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Competitive Intelligence, Competitive Enablement, and Sales Enablement.


  Klue''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, authentication, and 32 more developer resources.'
plans:
- name: Klue Plans Pricing
  plan_count: 0
  slug: klue-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Klue Rate Limits
  slug: klue-rate-limits
scopes:
- name: Klue Scopes
  scope_count: 23
  slug: klue-scopes
  summary_line: 23 scopes · authorizationCode
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 31.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 36.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 3
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klue/klue-2026-07-25T223952.png
security:
- kind: authentication
  name: Klue Authentication
  slug: klue-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Klue Domain Security
  slug: klue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Klue Vulnerability Disclosure
  slug: klue-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Klue Trust Center
  slug: klue-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: klue-mcp
  slug: klue-mcp-SKILL
  url: https://artifacts.apis.io/klue/skills/klue-mcp-SKILL.md
slug: klue
tags:
- Company
- Software-as-a-Service
- Competitive Intelligence
- Competitive Enablement
- Sales Enablement
- Win-Loss Analysis
- Market Intelligence
- Battlecards
- Agents
- MCP
website: https://klue.com
---
