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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
asyncapis:
- description: ''
  name: Legit Security Webhooks
  slug: legit-security-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/legit-security/security/legit-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legit-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.legitsecurity.com/
- group: start
  title: ''
  type: Login
  url: https://www.legitsecurity.co/app/login
- group: company
  title: ''
  type: Blog
  url: https://www.legitsecurity.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.legitsecurity.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Legit-Labs
- group: operate
  title: ''
  type: Support
  url: mailto:support@legitsecurity.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.legitsecurity.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.legitsecurity.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/legit-security/security/legit-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/legit-security-trust-center.yml
- group: build
  href: https://artifacts.apis.io/legit-security/packages/legit-security-packages.yml
  title: ''
  type: Packages
  url: packages/legit-security-packages.yml
- group: build
  href: https://artifacts.apis.io/legit-security/cli/legit-security-cli.yml
  title: ''
  type: CLI
  url: cli/legit-security-cli.yml
- group: agent
  href: https://artifacts.apis.io/legit-security/mcp/legit-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/legit-security-mcp.yml
- group: agent
  href: https://artifacts.apis.io/legit-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/legit-security/asyncapi/legit-security-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/legit-security-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/legit-security/changelog/legit-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/legit-security-changelog.yml
- group: agent
  href: https://artifacts.apis.io/legit-security/llms/legit-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legit-security-llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://www.legitsecurity.com/integrations
- group: other
  title: ''
  type: KnowledgeBase
  url: https://www.legitsecurity.com/aspm-knowledge-base
- group: operate
  title: ''
  type: ContactUs
  url: https://www.legitsecurity.com/contact-us
- group: start
  title: ''
  type: Demo
  url: https://info.legitsecurity.com/request-a-demo
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/Legit-Labs/legitify
- group: commercial
  href: https://artifacts.apis.io/legit-security/terms/legit-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/legit-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/legit-security/privacy/legit-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/legit-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/legit-security/compliance/legit-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/legit-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/legit-security/eligibility/legit-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/legit-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/legit-security/ai-preferences/legit-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/legit-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/legit-security/data-license/legit-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/legit-security-data-license.yml
created: '2026-07-17'
description: 'Legit Security is an AI-native Application Security Posture Management (ASPM) platform that gives security and engineering teams a unified view of everything being built across the software factory — source code management, CI/CD pipelines, artifact registries, cloud platforms and AI coding assistants — then discovers, correlates, prioritizes and helps remediate application security findings from that one place. The platform spans code security (SAST and SCA), enterprise secrets detection and prevention, software supply chain security, advanced code change management, and continuous compliance and SBOM. Legit also ships an agent-facing surface: the Legit MCP Server, which delivers security intelligence into AI code assistants such as Cursor, GitHub Copilot, Claude Code and Windsurf, and VibeGuard / AI Guard, a Claude Code plugin that blocks secrets leakage, prompt injection, hidden characters and disallowed MCP tools in real time. The company also maintains the open source
  legitify scanner for GitHub and GitLab misconfiguration detection. Legit Security integrates with more than 100 AppSec, SCM, CI, registry, cloud, identity and ticketing tools, including outbound webhook notifications for custom integrations. Backed by Bessemer Venture Partners and CRV.'
image: https://www.legitsecurity.com/hubfs/Logo.svg
layout: provider
mcp_servers:
- description: ''
  name: Legit MCP Server
  slug: legit-mcp-server
modified: '2026-07-19'
name: Legit Security
nav: Providers
network: true
overview: 'Legit Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Application Security, ASPM, and DevSecOps.


  The Legit Security catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Legit Security''s developer surface includes engineering blog, support, CLI, changelog, and 24 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 33.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 23.3
    discoverability: 55.0
    operational_transparency: 26.2
  previous_composite: 33.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legit-security/legit-security-2026-07-25T224837.png
security:
- kind: domain-security
  name: Legit Security Domain Security
  slug: legit-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Legit Security Trust Center
  slug: legit-security-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Audit GitHub/GitLab posture with legitify
  slug: legit-security-legitify-scm-audit
  url: https://artifacts.apis.io/legit-security/skills/legit-security-legitify-scm-audit.md
- name: Install and run Legit VibeGuard (AI Guard) in Claude Code
  slug: legit-security-vibeguard-ai-guard
  url: https://artifacts.apis.io/legit-security/skills/legit-security-vibeguard-ai-guard.md
slug: legit-security
tags:
- Company
- Cybersecurity
- Application Security
- ASPM
- DevSecOps
- Software Supply Chain Security
- Secrets Detection
- SAST
- Software Composition Analysis
- Compliance
- AI Security
- MCP
website: https://www.legitsecurity.com/
---
