---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: A public, unauthenticated JSON API served by the Wand platform status page. It reports overall platform health, the four Wand products and the twenty-two production services behind them, plus thirty-d
  name: Wand Status API
  slug: status-api
- description: Wand runs Keycloak at auth.wand.ai as the identity provider for its platform. The master realm serves an anonymous OpenID Connect discovery document declaring the authorization, token, userinfo, intro
  name: Wand Identity (OpenID Connect)
  slug: identity
- description: The platform API behind Wand's Process Agentizer product, named "AI Workforce API" in Wand's own machine-readable status feed at https://status.wand.ai/api/services. The host api.wand.ai resolves insi
  name: Wand AI Workforce API
  slug: ai-workforce-api
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://wand.ai/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/wand-ai/security/wand-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wand-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wand.ai/
- group: company
  title: ''
  type: Blog
  url: https://wand.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wand.ai/tc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wand.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wand-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wand1/
- group: company
  title: ''
  type: Careers
  url: https://wand.ai/careers
- group: operate
  title: ''
  type: ContactUs
  url: https://wand.ai/book-your-personalized-enterprise-ai-demo
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wand.ai/
- group: agent
  href: https://artifacts.apis.io/wand-ai/llms/wand-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wand-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/wand-ai/well-known/wand-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wand-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wand-ai/well-known/wand-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wand-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/wand-ai/security/wand-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wand-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wand-ai/authentication/wand-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wand-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wand-ai/scopes/wand-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wand-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/wand-ai/conformance/wand-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wand-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/wand-ai/lifecycle/wand-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wand-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wand-ai/conventions/wand-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wand-ai-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/wand-ai/plans/wand-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wand-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wand-ai/rate-limits/wand-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wand-ai-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/wand-ai/security/wand-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wand-ai-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/wand-ai/terms/wand-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wand-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wand-ai/privacy/wand-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wand-ai-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/wand-ai/data-license/wand-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wand-ai-data-license.yml
created: '2026-09-04'
description: Wand (Wand Synthesis AI, Inc.) is a Palo Alto, California enterprise software company, founded in 2022 by Rotem Alaluf, that builds what it calls agentic labor infrastructure — an operating system for hybrid workforces in which AI agents are managed, executed and created as trusted team members alongside human employees. Its four published product areas are Process Agentizer (workforce automation, messaging and task orchestration), Collab (collaboration, chat and content ingestion), Governance (organization management and metrics) and Integration Hub (economy, billing and knowledge-vault integrations), offered on-premise, in a private cloud, or hosted. Wand publishes no developer portal, API reference or machine-readable contract; its platform API — named "AI Workforce API" in its own status feed — sits behind an enterprise sales gate at api.wand.ai. The public surfaces reached here are a JSON status API, a Keycloak OpenID Connect discovery document, a security.txt, and an llms.txt.
image: https://wand.ai/hubfs/logo.png
layout: provider
modified: '2026-10-06'
name: Wand
nav: Providers
network: true
overview: 'Wand is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Enterprise Software, and Workforce Automation.


  Wand''s developer surface includes engineering blog, authentication, and 24 more developer resources.'
plans:
- name: Wand Plans Pricing
  plan_count: 0
  slug: wand-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Wand Rate Limits
  slug: wand-ai-rate-limits
scopes:
- name: Wand Scopes
  scope_count: 11
  slug: wand-ai-scopes
  summary_line: 11 scopes
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    base: 23.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 89.3
    operational_transparency: 33.3
  previous_composite: 27.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wand-ai/wand-ai-2026-10-11T133245.png
security:
- kind: authentication
  name: Wand Authentication
  slug: wand-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Wand Domain Security
  slug: wand-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Wand Vulnerability Disclosure
  slug: wand-ai-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: wand-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Enterprise Software
- Workforce Automation
- Orchestration
- Process Automation
- Collaboration
- Governance
website: https://wand.ai/
---
