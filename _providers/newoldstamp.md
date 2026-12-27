---
access_model:
  confidence: medium
  label: Self-service
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - https://newoldstamp.com/pricing/
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The undocumented application GraphQL API that powers the Newoldstamp dashboard — signatures, departments, campaigns, segments, Google Workspace and Microsoft 365 deployment, and billing. Introspection
  name: Newoldstamp GraphQL API
  slug: newoldstamp-graphql-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/newoldstamp/security/newoldstamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newoldstamp-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/newoldstamp/llms/newoldstamp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newoldstamp-llms.txt
- group: agent
  href: https://artifacts.apis.io/newoldstamp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/newoldstamp/plans/newoldstamp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newoldstamp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/newoldstamp/rate-limits/newoldstamp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newoldstamp-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://newoldstamp.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.newoldstamp.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://newoldstamp.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://newoldstamp.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.newoldstamp.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.newoldstamp.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.newoldstamp.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newoldstamp.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newoldstamp.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/newoldstamp/terms/newoldstamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newoldstamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newoldstamp/privacy/newoldstamp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newoldstamp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newoldstamp/eligibility/newoldstamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newoldstamp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/newoldstamp/data-license/newoldstamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newoldstamp-data-license.yml
created: '2026-07-17'
description: Newoldstamp is an email signature management platform that lets companies create, brand, and centrally manage professional email signatures across their teams. It provides a signature generator with customizable templates, department- and role-based signature deployment, email signature marketing banners and campaigns, click analytics, and integrations with Google Workspace, Microsoft 365, and popular email clients. Newoldstamp also operates Pearl Diver, a website-visitor identification product. Founded in 2016 and a wholly-owned subsidiary of Blackpearl Group since 2025 (previously backed by 500 Global), it serves marketing, sales, and IT teams that want consistent branded email signatures at scale. Newoldstamp publishes no documented public developer program, but its dashboard is powered by a GraphQL API at newoldstamp.com/api/graphql (41 queries, 71 mutations, 4 subscriptions) whose introspection is anonymously open.
image: https://newoldstamp.com/images/logo-v4.svg
layout: provider
modified: '2026-08-13'
name: Newoldstamp
nav: Providers
network: true
overview: 'Newoldstamp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Signatures, Email Signature Management, Email Marketing, and Branding.


  Newoldstamp''s developer surface includes documentation, pricing, engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: Newoldstamp Plans Pricing
  plan_count: 2
  slug: newoldstamp-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Newoldstamp Rate Limits
  slug: newoldstamp-rate-limits
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 34.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 34.4
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newoldstamp/newoldstamp-2026-08-07T185122.png
security:
- kind: authentication
  name: Newoldstamp Authentication
  slug: newoldstamp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Newoldstamp Domain Security
  slug: newoldstamp-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: Roll out branded signatures to a department
  slug: newoldstamp-deploy-department-signatures
  url: https://artifacts.apis.io/newoldstamp/skills/newoldstamp-deploy-department-signatures.md
- name: Run a signature banner marketing campaign
  slug: newoldstamp-run-banner-campaign
  url: https://artifacts.apis.io/newoldstamp/skills/newoldstamp-run-banner-campaign.md
slug: newoldstamp
tags:
- Company
- Email Signatures
- Email Signature Management
- Email Marketing
- Branding
- Software-as-a-Service
- Productivity
- Website Visitor Identification
- GraphQL
website: https://newoldstamp.com
---
