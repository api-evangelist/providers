---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API - Threat intelligence platform API (private endpoints excluded)
  name: Core API
  slug: core-api
artifact_total: 6
asyncapis:
- description: ''
  name: Mallory Webhooks
  slug: mallory-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/mallory/plans/mallory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mallory-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mallory/asyncapi/mallory-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mallory-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/mallory/security/mallory-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mallory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mallory/authentication/mallory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mallory-authentication.yml
- group: design
  href: https://artifacts.apis.io/mallory/conformance/mallory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mallory-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mallory/llms/mallory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mallory-llms.txt
- group: other
  href: https://artifacts.apis.io/mallory/a2a/mallory-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mallory-a2a.yml
- group: auth
  href: https://artifacts.apis.io/mallory/well-known/mallory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mallory-security.txt
- group: agent
  href: https://artifacts.apis.io/mallory/well-known/mallory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mallory-well-known.yml
- group: other
  href: https://artifacts.apis.io/mallory/hosts/mallory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mallory-hosts.yml
- group: other
  href: https://artifacts.apis.io/mallory/vendors/mallory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mallory-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mallory.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mallory.ai
- group: company
  title: ''
  type: Newsroom
  url: https://mallory.ai/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mallory.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mallory.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/mallory/security/mallory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mallory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mallory/security/mallory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mallory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mallory.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mallory.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mallory.ai/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://mallory.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/malloryai
- group: commercial
  title: ''
  type: Pricing
  url: https://mallory.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mallory.ai/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mallory.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mallory.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/mallory/terms/mallory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mallory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mallory/privacy/mallory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mallory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mallory/eligibility/mallory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mallory-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mallory/ai-preferences/mallory-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mallory-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mallory/data-license/mallory-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mallory-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/malloryai/marketplace
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mallory.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mallory.ai/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.mallory.ai/mcp
  - status: 401
    url: https://app.mallory.ai/api/mcp
  - status: 200
    url: https://mallory.ai
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Mallory provides an AI‑native threat intelligence and exposure management platform that aggregates data from numerous sources into a unified intelligence graph. It helps security teams prioritize real adversary activity over raw CVSS scores, offering use‑case driven workflows, integrations with existing tools, and live dashboards to monitor emerging threats and vulnerabilities across the enterprise.
image: https://mallory.ai/opengraph-image?9b69806d880b0874
layout: provider
modified: '2026-10-29'
name: Mallory
nav: Providers
network: true
overview: 'Mallory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Threat Intelligence, Artificial Intelligence, Platform, and Exposure Management.


  The Mallory catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Mallory''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Mallory Plans Pricing
  plan_count: 2
  slug: mallory-plans-pricing
random_paper: 8
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 49.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.58
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 48.1
    discoverability: 85.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mallory/mallory-2026-11-03T135303.png
security:
- kind: authentication
  name: Mallory Authentication
  slug: mallory-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mallory Domain Security
  slug: mallory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mallory Vulnerability Disclosure
  slug: mallory-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mallory
tags:
- Security
- Threat Intelligence
- Artificial Intelligence
- Platform
- Exposure Management
website: https://mallory.ai
---
