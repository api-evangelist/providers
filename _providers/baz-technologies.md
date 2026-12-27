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
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/baz-technologies/security/baz-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baz-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baz.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://baz.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://baz.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://baz.ai/docs/basics/getting-started
- group: company
  title: ''
  type: Blog
  url: https://baz.ai/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/baz-scm
- group: commercial
  title: ''
  type: Pricing
  url: https://baz.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://baz.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baz.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baz.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://baz.ai/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://baz.ai/changelog
- group: operate
  href: https://artifacts.apis.io/baz-technologies/changelog/baz-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/baz-technologies-changelog.yml
- group: agent
  href: https://artifacts.apis.io/baz-technologies/mcp/baz-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/baz-technologies-mcp.yml
- group: build
  href: https://artifacts.apis.io/baz-technologies/cli/baz-technologies-cli.yml
  title: ''
  type: CLI
  url: cli/baz-technologies-cli.yml
- group: build
  href: https://artifacts.apis.io/baz-technologies/packages/baz-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/baz-technologies-packages.yml
- group: agent
  href: https://artifacts.apis.io/baz-technologies/llms/baz-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baz-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/baz-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/baz-technologies/security/baz-technologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/baz-technologies-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://baz.ai/docs/account/security-privacy-and-compliance
- group: auth
  href: https://artifacts.apis.io/baz-technologies/security/baz-technologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/baz-technologies-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://baz.ai/docs/account/security-privacy-and-compliance
- group: commercial
  href: https://artifacts.apis.io/baz-technologies/terms/baz-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baz-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baz-technologies/privacy/baz-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baz-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baz-technologies/compliance/baz-technologies-compliance.yml
  title: ''
  type: Attestations
  url: compliance/baz-technologies-compliance.yml
- group: other
  href: https://artifacts.apis.io/baz-technologies/eligibility/baz-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baz-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/baz-technologies/ai-preferences/baz-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/baz-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/baz-technologies/data-license/baz-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baz-technologies-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://baz.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Baz Technologies (Baz) is a Tel Aviv-based engineering review platform that uses purpose-built AI agents — code review, spec review, advanced security, SRE, and an automated fixer — to review implementation plans, pull requests, security findings, and merge decisions across the whole software development lifecycle. Baz reads the entire codebase alongside production telemetry to catch bugs and vulnerabilities before they ship, integrating with GitHub, GitLab, and Azure DevOps and issue/observability tools (Jira, Linear, Datadog, Sentry). It exposes its context-aware reviews to AI-native IDEs and CLIs (Cursor, Claude, VS Code) through a hosted Model Context Protocol (MCP) server, an npm-distributed CLI, and a coding-agent plugin. Backed by Battery Ventures and boldstart ventures with $17M in seed funding.
image: https://baz.ai/seo.jpg
layout: provider
mcp_servers:
- description: Baz exposes a hosted, remote MCP server that delivers context-aware, org-configured code reviews directly inside any MCP-enabled IDE, CLI, or agent (Cursor, Claude Code / Desktop, VS Code). Review pri
  name: Baz Technologies MCP Server
  slug: baz
modified: '2026-07-18'
name: Baz Technologies
nav: Providers
network: true
overview: 'Baz Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Code Review, Developer Tools, AI Agents, and Application Security.


  Baz Technologies'' developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, changelog, and 23 more developer resources.'
random_paper: 6
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 33.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 35.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baz-technologies/baz-technologies-2026-07-25T202451.png
security:
- kind: domain-security
  name: Baz Technologies Domain Security
  slug: baz-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Baz Technologies Vulnerability Disclosure
  slug: baz-technologies-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Baz Technologies Trust Center
  slug: baz-technologies-trust-center
  summary_line: SOC 2
slug: baz-technologies
tags:
- Company
- Code Review
- Developer Tools
- AI Agents
- Application Security
- Agentic Coding
- DevOps
- MCP
- Software Engineering
website: https://baz.ai
---
