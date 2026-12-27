---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server operated by Wayground at https://wayground.com/_quizizzmcp/main/mcp. Its existence is declared by Wayground's own /.well-known/oauth-protected-resource document, w
  name: Wayground MCP Server
  slug: wayground-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://wayground.com/
- group: start
  title: ''
  type: SignUp
  url: https://wayground.com/signup
- group: start
  title: ''
  type: Login
  url: https://wayground.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://wayground.com/home/plans
- group: operate
  title: ''
  type: Support
  url: https://help.wayground.com/support/home
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.wayground.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://wayground.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quizizz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wayground.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wayground.com/privacy
- group: agent
  href: https://artifacts.apis.io/quizizz/well-known/quizizz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quizizz-well-known.yml
- group: agent
  href: https://artifacts.apis.io/quizizz/llms/quizizz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quizizz-llms.txt
- group: commercial
  href: https://artifacts.apis.io/quizizz/plans/quizizz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quizizz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quizizz/rate-limits/quizizz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quizizz-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/quizizz/conformance/quizizz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quizizz-conformance.yml
- group: auth
  href: https://artifacts.apis.io/quizizz/conformance/quizizz-conformance.yml
  title: ''
  type: Compliance
  url: conformance/quizizz-conformance.yml
- group: design
  href: https://artifacts.apis.io/quizizz/conventions/quizizz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quizizz-conventions.yml
- group: design
  href: https://artifacts.apis.io/quizizz/lifecycle/quizizz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quizizz-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/quizizz/packages/quizizz-packages.yml
  title: ''
  type: Packages
  url: packages/quizizz-packages.yml
- group: auth
  href: https://artifacts.apis.io/quizizz/security/quizizz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quizizz-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/quizizz/terms/quizizz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quizizz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quizizz/privacy/quizizz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quizizz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quizizz/eligibility/quizizz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quizizz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quizizz/ai-preferences/quizizz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quizizz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quizizz/data-license/quizizz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quizizz-data-license.yml
created: '2026-08-26'
description: Wayground (formerly Quizizz) is a K-12 supplemental learning platform from Santa Monica, California that blends instruction, practice and assessment with AI generation. Teachers build and run quizzes, lessons, flashcards, worksheets and video activities; administrators get school and district dashboards, rostering and grade sync. The company reports use in over 150 countries and by 90% of U.S. schools. Its integration surface is aimed at learning platforms rather than at general developers - LTI embedding into Canvas, Schoology, Blackboard and Moodle, rostering and SSO through Clever, ClassLink and Google Classroom, and automatic grade passback. Wayground publishes no public REST API or developer portal, but it does operate an undocumented remote Model Context Protocol server, declared by its own /.well-known/oauth-protected-resource document and fronted by a full OAuth 2.1 authorization server with dynamic client registration and PKCE.
image: https://cdn.prod.website-files.com/68355113496452bf05789e95/68499b8588e356f4263c24d0_57fcc3f00463cd6477e78e279a926b72_wayground-OG.png
layout: provider
mcp_servers:
- description: Remote MCP server at wayground.com requiring OAuth.
  name: Wayground MCP Server
  slug: wayground-mcp-server
modified: '2026-08-26'
name: Wayground
nav: Providers
network: true
overview: 'Wayground is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Learning.


  Wayground''s developer surface includes signup flow, pricing, support, engineering blog, and 21 more developer resources.'
plans:
- name: Wayground Plans Pricing
  plan_count: 2
  slug: quizizz-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Wayground Rate Limits
  slug: quizizz-rate-limits
scopes:
- name: Wayground Scopes
  scope_count: 1
  slug: quizizz-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 18.4
      score: 31.4
      weight: 0.15
    base: 28.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 30.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quizizz/quizizz-2026-09-02T152710.png
security:
- kind: authentication
  name: Wayground Authentication
  slug: quizizz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wayground Domain Security
  slug: quizizz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quizizz
tags:
- Company
- Education
- EdTech
- K-12
- Learning
- Assessment
- Artificial Intelligence
- MCP
- LTI
- Rostering
- SSO
website: https://wayground.com/
---
