---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Elicitly AI provides AI platform APIs for language model integration, data annotation, and workflow automation as described in the documentation.
  name: Elicitly AI API
  slug: elicitly-ai-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/elicitly-ai/mcp/elicitly-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/elicitly-ai-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/elicitly-ai/rate-limits/elicitly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elicitly-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/elicitly-ai/plans/elicitly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elicitly-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elicitly-ai/changelog/elicitly-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elicitly-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/elicitly-ai/llms/elicitly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elicitly-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/elicitly-ai/well-known/elicitly-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elicitly-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/elicitly-ai/well-known/elicitly-ai-elicitly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elicitly-ai-elicitly-security.txt
- group: agent
  href: https://artifacts.apis.io/elicitly-ai/well-known/elicitly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elicitly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/elicitly-ai/hosts/elicitly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elicitly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/elicitly-ai/vendors/elicitly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elicitly-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.elicitly.ai/security/
- group: start
  title: ''
  type: Login
  url: https://app.elicitly.ai/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.elicitly.ai/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/elicitly-ai/security/elicitly-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elicitly-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elicitly-ai/security/elicitly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elicitly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elicitly.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elicitly.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.elicitly.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://elicitly.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elicitly.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elicitly.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/elicitly-ai/terms/elicitly-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elicitly-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elicitly-ai/privacy/elicitly-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elicitly-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elicitly-ai/eligibility/elicitly-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elicitly-ai-eligibility.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.elicitly.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Elicitly AI is an emerging artificial intelligence platform that provides developers with advanced language model integration, data annotation tools, and AI-driven workflow automation. The company focuses on simplifying AI adoption for enterprises by offering scalable APIs, comprehensive documentation, and robust security features. Elicitly AI aims to empower businesses to build intelligent applications faster, reduce operational overhead, and unlock new insights from their data through cutting‑edge machine learning capabilities.
image: https://www.elicitly.ai/og.png
layout: provider
modified: '2026-10-30'
name: elicitly-ai
nav: Providers
network: true
overview: 'elicitly-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Platform, and Automation.


  elicitly-ai''s developer surface includes changelog, documentation, pricing, and 21 more developer resources.'
plans:
- name: elicitly-ai Plans Pricing
  plan_count: 3
  slug: elicitly-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: elicitly-ai Rate Limits
  slug: elicitly-ai-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.0
    catalog_earned_first_party: 20.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elicitly-ai/elicitly-ai-2026-11-03T131427.png
security:
- kind: domain-security
  name: elicitly-ai Domain Security
  slug: elicitly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: elicitly-ai Vulnerability Disclosure
  slug: elicitly-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: elicitly-ai
tags:
- Company
- Artificial Intelligence
- Platform
- Automation
website: https://elicitly.ai/
---
