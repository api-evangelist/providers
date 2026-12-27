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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.salto.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.salto.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.salto.io/en/collections/3768505-getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.salto.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salto.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.salto.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.salto.io/login
- group: operate
  title: ''
  type: Support
  url: https://help.salto.io/en/articles/10548389-contacting-salto-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salto-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salto.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salto.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.salto.io/security-overview
- group: auth
  title: ''
  type: Compliance
  url: https://www.salto.io/security-overview
- group: auth
  href: https://artifacts.apis.io/salto/security/salto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/salto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/salto/security/salto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/salto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/salto/security/salto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salto-domain-security.yml
- group: build
  href: https://artifacts.apis.io/salto/packages/salto-packages.yml
  title: ''
  type: Packages
  url: packages/salto-packages.yml
- group: agent
  href: https://artifacts.apis.io/salto/llms/salto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salto-llms.txt
- group: commercial
  href: https://artifacts.apis.io/salto/terms/salto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salto/privacy/salto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salto/compliance/salto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/salto-compliance.yml
- group: other
  href: https://artifacts.apis.io/salto/eligibility/salto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salto-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/salto/data-license/salto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/salto-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/salto-io/salto-agent-plugin
created: '2026-07-17'
description: Salto is an AI-powered configuration-management platform for enterprise business and IT applications. It lets teams search, analyze, compare, document, and deploy configuration changes across systems such as Salesforce, Salesforce CPQ, NetSuite, Zendesk, Jira, Confluence, Google Workspace, Okta, Microsoft Entra ID, Jamf, Cloudflare and CrowdStrike — treating application configuration as version-controlled NACL code with Git-based CI/CD, environment synchronization, automated backup and restore, dependency and impact analysis, and AI agents (including Claude Code and OpenAI Codex integrations) that implement and validate changes with full instance context. Salto publishes open-source adapters, a VS Code extension and monitoring tooling on npm rather than a public REST API; the product is used through its web app, CLI/NACL tooling, and a Slack-accessible AI agent.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salto.png
layout: provider
modified: '2026-07-21'
name: Salto
nav: Providers
network: true
overview: 'Salto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Configuration Management, DevOps, and Change Management.


  Salto''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, and 18 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 22.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 24.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/salto/salto-2026-09-02T154331.png
security:
- kind: domain-security
  name: Salto Domain Security
  slug: salto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Salto Vulnerability Disclosure
  slug: salto-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Salto Trust Center
  slug: salto-trust-center
  summary_line: SOC 2 Type II
slug: salto
tags:
- Company
- Cloud Saas
- Configuration Management
- DevOps
- Change Management
- CI/CD
- Salesforce
- NetSuite
- SaaS Management
- AI Agents
- Developer Tools
website: https://www.salto.io/
---
