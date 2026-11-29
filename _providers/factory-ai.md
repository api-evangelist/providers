---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-11-28'
api_count: 3
apis:
- description: TypeScript SDK for building, invoking, and orchestrating Droids. Public source on GitHub at Factory-AI/droid-sdk-typescript.
  name: Factory Droid SDK (TypeScript)
  slug: droid-sdk
- description: Terminal-based interface for running Droids interactively or via Droid Exec for non-interactive CI/CD workflows. Installed via curl install script from app.factory.ai/cli.
  name: Factory Droid CLI
  slug: droid-cli
- description: Official GitHub Action for invoking Droids inside CI pipelines for automated code review, PR generation, and other agentic tasks.
  name: Factory Droid GitHub Action
  slug: droid-action
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/factory-ai/plans/factory-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/factory-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/factory-ai/rate-limits/factory-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/factory-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/factory-ai/finops/factory-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/factory-ai-finops.yml
- group: auth
  href: https://artifacts.apis.io/factory-ai/security/factory-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/factory-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/factory-ai/security/factory-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factory-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factory.ai
- group: start
  title: ''
  type: Portal
  url: https://app.factory.ai/
- group: start
  title: ''
  type: Signup
  url: https://app.factory.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.factory.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.factory.ai/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.factory.ai/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://factory.ai/pricing
- group: other
  title: ''
  type: Enterprise
  url: https://factory.ai/enterprise
- group: operate
  title: ''
  type: Contact
  url: https://factory.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://factory.ai/news
- group: other
  title: ''
  type: CaseStudies
  url: https://factory.ai/news#case-studies
- group: company
  title: ''
  type: Careers
  url: https://factory.ai/company#careers
- group: other
  title: ''
  type: OpenSource
  url: https://factory.ai/oss
- group: other
  title: ''
  type: Research
  url: https://factory.ai/science
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://factory.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://factory.ai/terms
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://factory.ai/sla
- group: other
  title: ''
  type: DPA
  url: https://factory.ai/dpa
- group: other
  title: ''
  type: BAA
  url: https://factory.ai/baa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Factory-AI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Factory-AI/factory
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Factory-AI/droid-sdk-typescript
- group: build
  title: ''
  type: Plugins
  url: https://github.com/Factory-AI/factory-plugins
- group: build
  title: ''
  type: Plugin
  url: https://github.com/Factory-AI/eslint-plugin
- group: build
  title: ''
  type: Examples
  url: https://github.com/Factory-AI/examples
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/FactoryAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/factory-hq/
- group: commercial
  href: https://artifacts.apis.io/factory-ai/terms/factory-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/factory-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/factory-ai/compliance/factory-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/factory-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/factory-ai/eligibility/factory-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/factory-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/factory-ai/ai-preferences/factory-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/factory-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/factory-ai/data-license/factory-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/factory-ai-data-license.yml
created: '2026-05-23'
description: Factory is an agent-native software development platform whose Droids act as autonomous AI engineers that plan, execute, and maintain code work across CLI, desktop app, IDE plugins, and cloud. The product is B2B sales-led with a public Droid SDK (TypeScript), Droid Exec for CI/CD, a plugin marketplace, and MCP support. No public REST API surface is documented as of May 2026 - integration happens through the Droid CLI, SDK, and Droid GitHub Action.
features:
- Droid CLI for interactive agent-pair programming
- Droid Exec for non-interactive CI/CD agent runs
- Desktop Factory App connecting Droids to local machines
- Droid Computers - Factory-managed persistent cloud machines
- Factory Missions for multi-step structured workflows
- Custom Droids with dedicated prompts and models
- AGENTS.md repository conventions
- Reusable Skills and team-shared Plugins
- Local code review via /review workflow
- Agent-readiness scoring for repositories
- Model Context Protocol (MCP) integration
- Bring Your Own Key (BYOK) for OpenAI, Anthropic, Google, others
- IDE plugins for VS Code, JetBrains, Zed
- Slack and Linear integrations
- Cloud Templates for pre-configured dev environments
- GPT-5, Claude Opus/Sonnet, Gemini frontier model support
- Pricing Pro $20, Plus $100, Max $200, Team and Enterprise tiers
- Enterprise SSO, SAML/SCIM, Zero Data Retention, on-prem deploy
finops:
- has_sources: false
  method: generated
  name: Factory Finops
  primary_unit: ''
  service_category: API
  slug: factory-ai-finops
  template: true
image: https://factory.ai/og-image.png
layout: provider
modified: '2026-05-23'
name: Factory
nav: Providers
network: true
overview: 'Factory is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, Autonomous, Developer Tools, and Software Engineering.


  Factory''s developer surface includes developer portal, signup flow, documentation, pricing, engineering blog, code examples, and 31 more developer resources.'
plans:
- name: Factory Plans Pricing
  plan_count: 1
  slug: factory-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Factory Rate Limits
  slug: factory-ai-rate-limits
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 26.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 21.4
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 26.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/factory-ai/factory-ai-2026-06-20T181010.png
security:
- kind: domain-security
  name: Factory Domain Security
  slug: factory-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Factory Trust Center
  slug: factory-ai-trust-center
  summary_line: SOC 2
slug: factory-ai
tags:
- Artificial Intelligence
- Agents
- Autonomous
- Developer Tools
- Software Engineering
- Code Generation
- DevOps
website: https://factory.ai
---
