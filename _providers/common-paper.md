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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for managing Common Paper agreements and templates — list, create, send, void, reassign, download, and share agreements; manage templates, attachments, users, organizations, invitations, and '
  name: Common Paper API
  slug: common-paper-api
artifact_total: 8
asyncapis:
- description: ''
  name: Common Paper Webhooks
  slug: common-paper-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/common-paper/plans/common-paper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/common-paper-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/common-paper/security/common-paper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/common-paper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commonpaper.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.commonpaper.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.commonpaper.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.commonpaper.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://api.commonpaper.com/docs
- group: auth
  href: https://artifacts.apis.io/common-paper/authentication/common-paper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/common-paper-authentication.yml
- group: agent
  href: https://artifacts.apis.io/common-paper/mcp/common-paper-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/common-paper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/common-paper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/common-paper/asyncapi/common-paper-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/common-paper-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/common-paper/llms/common-paper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/common-paper-llms.txt
- group: design
  href: https://artifacts.apis.io/common-paper/conventions/common-paper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/common-paper-conventions.yml
- group: design
  href: https://artifacts.apis.io/common-paper/errors/common-paper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/common-paper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/common-paper/lifecycle/common-paper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/common-paper-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.commonpaper.com/
- group: design
  href: https://artifacts.apis.io/common-paper/conformance/common-paper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/common-paper-conformance.yml
- group: design
  href: https://artifacts.apis.io/common-paper/data-model/common-paper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/common-paper-data-model.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.commonpaper.com/
- group: operate
  title: ''
  type: Support
  url: https://help.commonpaper.com/en/
- group: company
  title: ''
  type: Blog
  url: https://commonpaper.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commonpaper
- group: commercial
  title: ''
  type: Pricing
  url: https://commonpaper.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.commonpaper.com/auth/auth0?screen_hint=signup
- group: start
  title: ''
  type: Login
  url: https://app.commonpaper.com/auth/auth0?screen_hint=signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commonpaper.com/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commonpaper.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/common-paper/terms/common-paper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/common-paper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/common-paper/privacy/common-paper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/common-paper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/common-paper/compliance/common-paper-compliance.yml
  title: ''
  type: Attestations
  url: compliance/common-paper-compliance.yml
- group: other
  href: https://artifacts.apis.io/common-paper/eligibility/common-paper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/common-paper-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/common-paper/data-license/common-paper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/common-paper-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/commonpaper/claude-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/commonpaper/ai-plugin
created: '2026-07-17'
description: Common Paper is a contract management platform that helps revenue, legal, and operations teams build, negotiate, sign, and manage commercial agreements in minutes using a library of committee-drafted standard agreements (Cloud Service Agreement, Mutual NDA, DPA, BAA, Professional Services, Partnership, Software License, Pilot, Design Partner, and Letter of Intent) paired with AI-assisted contract review. The company exposes a public REST API at api.commonpaper.com/v1 with Bearer-token authentication, JSON:API read responses, Ransack filtering, offset pagination, a documented webhook catalog, an agentic account-provisioning flow, and an official hosted MCP server plus a published Claude agent skill, so agents and integrations can list, create, send, void, reassign, and download agreements and templates programmatically.
finops:
- has_sources: true
  method: derived
  name: Common Paper Finops
  primary_unit: user
  service_category: ''
  slug: common-paper-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/common-paper.png
layout: provider
modified: '2026-07-18'
name: Common Paper
nav: Providers
network: true
overview: 'Common Paper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contracts, Contract Management, Legal Tech, and Agreements.


  The Common Paper catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Common Paper''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Common Paper Plans Pricing
  plan_count: 4
  slug: common-paper-plans-pricing
- name: Common Paper Price Estimates
  plan_count: 0
  slug: common-paper-price-estimates
random_paper: 30
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 52.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 52.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/common-paper/common-paper-2026-07-25T210135.png
security:
- kind: authentication
  name: Common Paper Authentication
  slug: common-paper-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Common Paper Domain Security
  slug: common-paper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: commonpaper
  slug: commonpaper-skill
  url: https://artifacts.apis.io/common-paper/skills/commonpaper-skill.md
slug: common-paper
tags:
- Company
- Contracts
- Contract Management
- Legal Tech
- Agreements
- SaaS Contracts
- E-Signature
- Webhook
- MCP
website: https://commonpaper.com
---
