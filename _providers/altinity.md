---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 21.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://acm.altinity.cloud/api/
  baseurl_source: declared
  conformant_ops: 0
  description: The Auth API from Altinity — 8 operation(s) for auth.
  name: Altinity Auth API
  phrasing_intents:
  - id: Login
    intent: Log in with username and password
    question: How do I get an access token for Altinity Cloud Manager?
  - id: LoginRecovery
    intent: Send a password reset email
    question: How do I reset a forgotten password?
  - id: LoginResetCheck
    intent: Check a password reset token
    question: Is my password reset token still valid?
  - id: LoginReset
    intent: Set a new password with a reset token
    question: How do I set a new password after a reset link?
  - id: LoginVerify
    intent: Log in with a 2FA code
    question: How do I finish logging in with my 2FA code?
  - id: SystemProbe
    intent: Probe the auth service
    question: Is the auth service up?
  - id: SignupQuick
    intent: Create a trial account from an email
    question: How do I sign up for a trial account with just an email?
  - id: SignupCheck
    intent: Check a trial signup token
    question: Is my trial signup token still valid?
  phrasing_ops: 11
  slug: altinity-auth-api
artifact_total: 11
collections:
- collection_type: open
  name: Altinity Cloud Manager Auth API
  slug: open-altinity-auth-api
common:
- group: commercial
  href: https://artifacts.apis.io/altinity/plans/altinity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altinity-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://altinity.com/feed/
- group: other
  href: https://artifacts.apis.io/altinity/overlays/altinity-acm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/altinity-acm-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://altinity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.altinity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.altinity.com/
- group: docs
  title: ''
  type: APIReference
  url: https://acm.altinity.cloud/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.altinity.com/altinitycloud/altinity-cloud-101/
- group: company
  title: ''
  type: Blog
  url: https://altinity.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/altinity
- group: operate
  title: ''
  type: Support
  url: https://docs.altinity.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://altinity.com/clickhouse-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://acm.altinity.cloud/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altinity.com/wp-content/uploads/2022/09/Altinity.Cloud-Terms-of-Service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altinity.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/altinity/authentication/altinity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altinity-authentication.yml
- group: build
  href: https://artifacts.apis.io/altinity/packages/altinity-packages.yml
  title: ''
  type: Packages
  url: packages/altinity-packages.yml
- group: build
  href: https://artifacts.apis.io/altinity/packages/altinity-packages.yml
  title: ''
  type: SDKs
  url: packages/altinity-packages.yml
- group: agent
  href: https://artifacts.apis.io/altinity/mcp/altinity-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/altinity-mcp.yml
- group: agent
  href: https://artifacts.apis.io/altinity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/altinity/llms/altinity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altinity-llms.txt
- group: design
  href: https://artifacts.apis.io/altinity/lifecycle/altinity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altinity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/altinity/changelog/altinity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/altinity-changelog.yml
- group: design
  href: https://artifacts.apis.io/altinity/conventions/altinity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altinity-conventions.yml
- group: design
  href: https://artifacts.apis.io/altinity/conformance/altinity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altinity-conformance.yml
- group: auth
  href: https://artifacts.apis.io/altinity/security/altinity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altinity-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/altinity/terms/altinity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altinity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altinity/privacy/altinity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altinity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altinity/eligibility/altinity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altinity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/altinity/ai-preferences/altinity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/altinity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/altinity/data-license/altinity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altinity-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altinity/altinity-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/altinity/altinity-mcp
created: '2026-07-17'
description: Altinity is the enterprise provider for open-source ClickHouse, the real-time analytical database. It builds and operates Altinity.Cloud, a fully managed ClickHouse service available on AWS, GCP, Azure and Hetzner, plus a bring-your-own-cloud (BYOC) option, and delivers 24/7 expert support, performance tuning, and training. Altinity is a leading ClickHouse contributor and maintains widely used open-source tooling including the Altinity Kubernetes Operator for ClickHouse, clickhouse-backup, the clickhouse-sink-connector, a Grafana datasource plugin, Altinity Stable Builds, and an official MCP server for AI agents. Its Altinity Cloud Manager (ACM) exposes a REST API for managing environments and ClickHouse clusters programmatically.
finops:
- has_sources: true
  method: derived
  name: Altinity Finops
  primary_unit: vcpu
  service_category: ''
  slug: altinity-finops
  template: false
image: https://altinity.com/wp-content/uploads/2025/06/sharing-icon.png
layout: provider
mcp_servers:
- description: Official Altinity Model Context Protocol (MCP) server for using ClickHouse databases in AI agents. Written in Go, Apache-2.0. Exposes SQL query execution and dynamically generates tools and resource t
  name: Altinity MCP Server
  slug: altinity-mcp
modified: '2026-10-06'
name: Altinity
nav: Providers
network: true
overview: 'Altinity publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Auth API. Tagged areas include Company, Big Data, ClickHouse, Analytics, and Database.


  The Altinity catalog on APIs.io includes 1 Spectral governance ruleset.


  Altinity''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Altinity Plans Pricing
  plan_count: 7
  slug: altinity-plans-pricing
- name: Altinity Price Estimates
  plan_count: 0
  slug: altinity-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Altinity API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: altinity-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.68
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 46.0
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 50.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/altinity/altinity-2026-07-25T195834.png
security:
- kind: authentication
  name: Altinity Authentication
  slug: altinity-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Altinity Domain Security
  slug: altinity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Authenticate to the Altinity Cloud Manager API
  slug: altinity-authenticate
  url: https://artifacts.apis.io/altinity/skills/altinity-authenticate.md
- name: Create an Altinity.Cloud trial account
  slug: altinity-signup-trial
  url: https://artifacts.apis.io/altinity/skills/altinity-signup-trial.md
slug: altinity
tags:
- Company
- Big Data
- ClickHouse
- Analytics
- Database
- Managed Cloud
- Kubernetes
- Real-Time Analytics
- Open Source
website: https://altinity.com/
---
