---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    error_semantics: documented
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
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The AngelList Investor Management API is a GraphQL API that enables programmatic access to the AngelList investor portal, supporting fund managers and investors in managing transactions, documents, an
  name: AngelList Investor Management API
  slug: investor-management-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/angellist/finops/angellist-finops.yml
  title: ''
  type: FinOps
  url: finops/angellist-finops.yml
- group: auth
  href: https://artifacts.apis.io/angellist/security/angellist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angellist-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/angellist
- group: company
  title: AngelList Website
  type: Website
  url: https://www.angellist.com/
- group: company
  title: Wellfound (AngelList Talent)
  type: Website
  url: https://wellfound.com/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://docs.angellist.com/docs/overview
- group: docs
  title: GraphQL Explorer
  type: GraphQL
  url: https://docs.angellist.com/graphql
- group: design
  title: Data Model
  type: DataModel
  url: https://docs.angellist.com/docs/angellist-data-model
- group: docs
  title: Data Room API
  type: Documentation
  url: https://support.angellist.com/data-room/integrations/API
- group: build
  title: AngelList GitHub Organization
  type: GitHubOrganization
  url: https://github.com/angellist
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://venture.angellist.com/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://venture.angellist.com/privacy
- group: auth
  title: Trust Center
  type: TrustCenter
  url: https://trust-portal.angellist.com/
- group: auth
  href: https://artifacts.apis.io/angellist/security/angellist-trust-center.yml
  title: Trust Center Profile
  type: TrustCenter
  url: security/angellist-trust-center.yml
- group: auth
  title: SOC 2 Type II and GDPR compliance
  type: Compliance
  url: https://trust-portal.angellist.com/
- group: company
  title: Blog
  type: Blog
  url: https://www.angellist.com/blog
- group: operate
  title: AngelList Investor Management Help Center
  type: Support
  url: https://support.angellist.com/
- group: other
  title: AngelList API on X
  type: X
  url: https://x.com/angellistapi
- group: start
  title: Investor Portal
  type: Portal
  url: https://www.angellist.com/private-markets/investor-portal
- group: other
  title: AngelList Talent is now Wellfound
  type: Announcement
  url: https://wellfound.com/blog/angellist-talent-is-now-wellfound
- group: agent
  href: https://artifacts.apis.io/angellist/llms/angellist-llms.txt
  title: AngelList llms.txt
  type: LLMsTxt
  url: llms/angellist-llms.txt
- group: agent
  title: AngelList Help Center llms.txt
  type: LLMsTxt
  url: https://support.angellist.com/llms.txt
- group: other
  href: https://artifacts.apis.io/angellist/a2a/angellist-a2a.yml
  title: AngelList A2A Agent Card
  type: AgentCard
  url: a2a/angellist-a2a.yml
- group: agent
  href: https://artifacts.apis.io/angellist/skills/_index.yml
  title: AngelList Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/angellist/skills/angellist-investor-management-platform.md
  title: AngelList Investor Management Platform Agent Skill
  type: AgentSkill
  url: skills/angellist-investor-management-platform.md
- group: agent
  href: https://artifacts.apis.io/angellist/well-known/angellist-well-known.yml
  title: AngelList Well-Known Discovery Probe
  type: WellKnown
  url: well-known/angellist-well-known.yml
- group: auth
  href: https://artifacts.apis.io/angellist/authentication/angellist-authentication.yml
  title: AngelList Authentication Profile
  type: Authentication
  url: authentication/angellist-authentication.yml
- group: auth
  href: https://artifacts.apis.io/angellist/scopes/angellist-scopes.yml
  title: AngelList OAuth Scopes
  type: OAuthScopes
  url: scopes/angellist-scopes.yml
- group: design
  href: https://artifacts.apis.io/angellist/conventions/angellist-conventions.yml
  title: AngelList API Conventions
  type: Conventions
  url: conventions/angellist-conventions.yml
- group: design
  href: https://artifacts.apis.io/angellist/errors/angellist-error-codes.yml
  title: AngelList Error Catalog
  type: ErrorCatalog
  url: errors/angellist-error-codes.yml
- group: design
  href: https://artifacts.apis.io/angellist/lifecycle/angellist-lifecycle.yml
  title: AngelList API Lifecycle
  type: Lifecycle
  url: lifecycle/angellist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/angellist/conformance/angellist-conformance.yml
  title: AngelList Standards Conformance
  type: Conformance
  url: conformance/angellist-conformance.yml
- group: start
  href: https://artifacts.apis.io/angellist/sandbox/angellist-sandbox.yml
  title: AngelList Staging Environment
  type: Sandbox
  url: sandbox/angellist-sandbox.yml
- group: build
  href: https://artifacts.apis.io/angellist/packages/angellist-packages.yml
  title: AngelList Client Libraries
  type: Packages
  url: packages/angellist-packages.yml
- group: commercial
  href: https://artifacts.apis.io/angellist/plans/angellist-plans-pricing.yml
  title: AngelList Plans and Pricing
  type: Plans
  url: plans/angellist-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/angellist/rate-limits/angellist-rate-limits.yml
  title: AngelList Rate Limits
  type: RateLimits
  url: rate-limits/angellist-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/angellist/graphql/angellist-graphql-probe.yml
  title: AngelList GraphQL Endpoint Probe
  type: GraphQL
  url: graphql/angellist-graphql-probe.yml
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.angellist.com/pricing
- group: start
  title: Sign In
  type: Login
  url: https://venture.angellist.com/v/login
- group: start
  title: AngelList Developer Documentation
  type: DeveloperPortal
  url: https://docs.angellist.com/
- group: docs
  title: GraphQL API Reference
  type: APIReference
  url: https://docs.angellist.com/graphql
- group: start
  title: Welcome to AngelList Digital Subscriptions
  type: GettingStarted
  url: https://support.angellist.com/investor-help/new/new-investor
- group: company
  title: Careers
  type: Careers
  url: https://www.angellist.com/careers
- group: commercial
  href: https://artifacts.apis.io/angellist/terms/angellist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/angellist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/angellist/privacy/angellist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/angellist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/angellist/compliance/angellist-compliance.yml
  title: ''
  type: Attestations
  url: compliance/angellist-compliance.yml
- group: other
  href: https://artifacts.apis.io/angellist/eligibility/angellist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/angellist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/angellist/ai-preferences/angellist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/angellist-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/angellist/data-license/angellist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/angellist-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/angellist/arti-oss
created: '2026-03-24'
description: AngelList provides an investor management GraphQL API that enables fund managers and investors to programmatically manage transactions, entities, organizations, documents, and capital flows via the AngelList investor portal. The platform supports venture capital workflows including transaction lifecycle management, document signing, data rooms, and investor onboarding.
finops:
- has_sources: true
  method: derived
  name: AngelList Finops
  primary_unit: fund
  service_category: ''
  slug: angellist-finops
  template: false
graphqls:
- description: The AngelList Investor Management API is a GraphQL API that enables programmatic access to the AngelList investor portal, supporting fund managers and investors in managing transactions, documents, an
  name: AngelList GraphQL API
  slug: angellist-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/angellist.png
layout: provider
modified: '2026-09-02'
name: AngelList
nav: Providers
network: true
overview: 'AngelList is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Documents, Fund, Investing, Job, and Startups.


  AngelList''s developer surface includes documentation, engineering blog, support, developer portal, authentication, sandbox, pricing, and 43 more developer resources.'
plans:
- name: AngelList Plans Pricing
  plan_count: 2
  slug: angellist-plans-pricing
- name: AngelList Price Estimates
  plan_count: 0
  slug: angellist-price-estimates
random_paper: 3
rate_limits:
- limit_count: 0
  name: AngelList Rate Limits
  slug: angellist-rate-limits
scopes:
- name: AngelList Scopes
  scope_count: 4
  slug: angellist-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 43.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.76
  coverage:
    artifact_dirs: 32
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 46.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/angellist/angellist-2026-06-20T171953.png
security:
- kind: authentication
  name: AngelList Authentication
  slug: angellist-authentication
  summary_line: apiKey/openIdConnect/oauth2 · 3 schemes
- kind: domain-security
  name: AngelList Domain Security
  slug: angellist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AngelList Vulnerability Disclosure
  slug: angellist-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: AngelList Trust Center
  slug: angellist-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: Angellist
  slug: angellist-investor-management-platform
  url: https://artifacts.apis.io/angellist/skills/angellist-investor-management-platform.md
slug: angellist
tags:
- Documents
- Fund
- Investing
- Job
- Startups
- Transaction
- Venture Capital
- A2A
website: https://www.angellist.com/
---
