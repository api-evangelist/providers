---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/apiant/vendors/apiant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiant-vendors.yml
- group: operate
  href: https://artifacts.apis.io/apiant/rate-limits/apiant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apiant-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/apiant/authentication/apiant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiant-authentication.yml
- group: agent
  href: https://artifacts.apis.io/apiant/llms/apiant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiant-llms.txt
- group: agent
  href: https://artifacts.apis.io/apiant/well-known/apiant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiant-well-known.yml
- group: other
  href: https://artifacts.apis.io/apiant/hosts/apiant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiant-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apiant.com/tos
- group: operate
  title: ''
  type: Support
  url: https://help.apiant.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apiant.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.apiant.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/APIANT
- group: auth
  href: https://artifacts.apis.io/apiant/security/apiant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apiant.com/platform/
- group: docs
  title: ''
  type: APIReference
  url: https://apiant.com/platform/automation-editor
- group: start
  title: ''
  type: GettingStarted
  url: https://apiant.com/for-saas
- group: company
  title: ''
  type: Blog
  url: https://apiant.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://apiant.com/compare/
- group: start
  title: ''
  type: SignUp
  url: https://app.apiant.ai/register
- group: commercial
  href: https://artifacts.apis.io/apiant/terms/apiant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apiant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apiant/privacy/apiant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apiant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apiant/eligibility/apiant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apiant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apiant/ai-preferences/apiant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apiant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apiant/data-license/apiant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apiant-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apiant/apiant-plugins
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.apiant.ai/mcp
  - status: 200
    url: https://apiant.com/
  reason: partner-login
  state: gated
created: '2026-10-20'
description: APIANT provides an AI‑driven integration platform that lets users build, test, and run API integrations automatically. The service offers a visual editor, automation and assembly tools, and a marketplace of pre‑built connectors for SaaS applications like Mindbody, Shopify, and many others. Users can start for free, connect their APIs, define workflows, and deploy them to production with monitoring and error handling. APIANT targets SaaS companies, system integrators, and enterprises seeking to accelerate integration development with AI assistance.
image: https://apiant.com/images/Apiant-iso1-02.png
layout: provider
modified: '2026-10-20'
name: APIANT
nav: Providers
network: true
overview: 'APIANT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Artificial Intelligence, Automation, and Software-as-a-Service.


  APIANT''s developer surface includes authentication, support, documentation, API reference, getting-started guide, engineering blog, pricing, and 18 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 1
  name: APIANT Rate Limits
  slug: apiant-rate-limits
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 31.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.97
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.1
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apiant/apiant-2026-11-03T120944.png
security:
- kind: authentication
  name: APIANT Authentication
  slug: apiant-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: APIANT Domain Security
  slug: apiant-domain-security
  summary_line: TLSv1.2 · DMARC
slug: apiant
tags:
- Company
- Integration
- Artificial Intelligence
- Automation
- Software-as-a-Service
website: https://apiant.com/
---
