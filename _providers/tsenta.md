---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tsenta's backend API (api.autojobs.me) powers the job-matching, resume tailoring, and application-submission agent, and is exposed to AI clients as a hosted MCP server authorized over OAuth 2.0 (autho
  name: Tsenta API
  slug: tsenta-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://tsenta.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tsenta.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tsenta.com
- group: start
  title: ''
  type: GettingStarted
  url: https://tsenta.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://tsenta.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tsenta.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tsenta.com/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tsenta.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tsenta.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://tsenta.com/#faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tsenta
- group: operate
  title: ''
  type: ChangeLog
  url: https://tsenta.com/changelog
- group: operate
  href: https://artifacts.apis.io/tsenta/changelog/tsenta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tsenta-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tsenta/mcp/tsenta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tsenta-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tsenta/llms/tsenta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tsenta-llms.txt
- group: agent
  href: https://artifacts.apis.io/tsenta/well-known/tsenta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tsenta-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tsenta/well-known/tsenta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tsenta-security.txt
- group: auth
  href: https://artifacts.apis.io/tsenta/authentication/tsenta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tsenta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tsenta/security/tsenta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tsenta-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://tsenta.com/bug-bounty
- group: design
  href: https://artifacts.apis.io/tsenta/conformance/tsenta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tsenta-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tsenta/security/tsenta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsenta-domain-security.yml
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/tsenta/id6760728258
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.tsenta.tsenta
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tsenta/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.ycombinator.com/companies/tsenta
- group: commercial
  href: https://artifacts.apis.io/tsenta/terms/tsenta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tsenta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tsenta/privacy/tsenta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tsenta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tsenta/eligibility/tsenta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tsenta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tsenta/ai-preferences/tsenta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tsenta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tsenta/data-license/tsenta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tsenta-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tsenta/tsenta-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://tsenta.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Tsenta is a Y Combinator-backed (S26) AI job-application agent that watches 50,000+ company career pages, tailors a resume and cover letter per role from the actual job description, and submits applications across 19 applicant tracking systems (Workday, Greenhouse, Lever, Ashby, Rippling, iCIMS, BambooHR, Workable, JazzHR, Jobvite, BreezyHR, Oracle Cloud, SmartRecruiters, Paylocity, UltiPro, ADP, Dover, Gem, Zoho Recruit). Every change is shown to the user before it goes out ("Review Before Submit"), or it can run headless. Tsenta is available on web, native iOS and Android apps, desktop, iMessage, WhatsApp, a Chrome extension, and as a hosted Model Context Protocol (MCP) server / CLI at api.autojobs.me for Claude, Cursor, Codex and any tool-using AI agent, authorized over OAuth 2.0 with PKCE and dynamic client registration.
image: https://tsenta.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.autojobs.me over HTTP.
  name: Tsenta MCP Server
  slug: tsenta
modified: '2026-07-21'
name: Tsenta
nav: Providers
network: true
overview: 'Tsenta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Job Search, and AI Agents.


  Tsenta''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, changelog, and 26 more developer resources.'
random_paper: 15
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 34.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 36.7
  provenance:
    conformance: first-party
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tsenta/tsenta-2026-09-02T164443.png
security:
- kind: authentication
  name: Tsenta Authentication
  slug: tsenta-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tsenta Domain Security
  slug: tsenta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tsenta Vulnerability Disclosure
  slug: tsenta-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tsenta
tags:
- Company
- Job
- Recruiting
- Job Search
- AI Agents
- Automation
- Applicant Tracking
- Careers
- MCP
- Y Combinator
website: https://tsenta.com
---
