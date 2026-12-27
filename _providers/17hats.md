---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.17hats.com/feed/
- group: auth
  href: https://artifacts.apis.io/17hats/security/17hats-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/17hats-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.17hats.com/security
- group: auth
  href: https://artifacts.apis.io/17hats/security/17hats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/17hats-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/17hats/authentication/17hats-authentication.yml
  title: ''
  type: Authentication
  url: authentication/17hats-authentication.yml
- group: agent
  href: https://artifacts.apis.io/17hats/llms/17hats-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/17hats-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.17hats.com/
- group: company
  title: ''
  type: About
  url: https://www.17hats.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://help.17hats.com/
- group: operate
  title: ''
  type: Support
  url: https://help.17hats.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.17hats.com/en/articles/3110556-what-is-17hats
- group: company
  title: ''
  type: Blog
  url: https://blog.17hats.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/17hats
- group: commercial
  title: ''
  type: Pricing
  url: https://www.17hats.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.17hats.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.17hats.com/loginredirect
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.17hats.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.17hats.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.17hats.com/integrations
- group: commercial
  href: https://artifacts.apis.io/17hats/terms/17hats-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/17hats-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/17hats/privacy/17hats-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/17hats-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/17hats/eligibility/17hats-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/17hats-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/17hats/ai-preferences/17hats-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/17hats-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/17hats/data-license/17hats-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/17hats-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: 17hats' only programmatic surface is an account API key issued from Account Settings > Integrations that authenticates its Zapier connector (2 contact triggers, 4 contact actions) — there is no 17hats-hosted API reference, and api.17hats.com / developer.17hats.com only answer because *.17hats.com is a wildcard catch-all that returns the same app shell for a hostname that does not exist.
  evidence:
  - status: 200
    url: https://help.17hats.com/en/articles/2761371-zapier-integration
  - status: 200
    url: https://zapier.com/apps/17hats/integrations
  - status: 404
    url: https://www.17hats.com/openapi.json
  - status: 404
    url: https://www.17hats.com/.well-known/api-catalog
  - status: 302
    url: https://nonexistent-xyz123.17hats.com/
  reason: marketplace-only
  state: gated
created: '2026-08-05'
description: 17hats is an all-in-one CRM and business-management platform for service-based small businesses and solopreneurs, built around the idea that a one-person business wears seventeen hats. The platform combines lead capture, client pipelines, contact and project management, online scheduling, quotes, contracts and e-signature, questionnaires, invoicing and online payments, bookkeeping, email and SMS texting, and workflow automation into a single subscription product. 17hats states it serves more than 25,000 business owners across 100+ industries, including photographers, designers, coaches, planners and other service providers. 17hats does not publish a public developer program, API reference, or machine-readable specification; its only documented programmatic surface is an account-level API key issued from Account Settings > Integrations that authenticates its Zapier app, which exposes contact triggers and actions only.
image: https://cdn.prod.website-files.com/5fb453e0437ba3e5108c7389/63409b6c8c1d69fa92f3339b_17hats-SocialShare-2022-HomePage.png
layout: provider
modified: '2026-10-06'
name: 17hats
nav: Providers
network: true
overview: '17hats is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Small Business, Invoicing, and Scheduling.


  17hats'' developer surface includes authentication, documentation, support, getting-started guide, engineering blog, pricing, signup flow, and 17 more developer resources.'
random_paper: 16
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 19.5
      score: 25.1
      weight: 0.15
    base: 25.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 26.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/17hats/17hats-2026-08-07T160647.png
security:
- kind: authentication
  name: 17hats Authentication
  slug: 17hats-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: 17hats Domain Security
  slug: 17hats-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 17hats Vulnerability Disclosure
  slug: 17hats-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: 17hats
tags:
- Company
- CRM
- Small Business
- Invoicing
- Scheduling
- Bookkeeping
- Workflow Automation
- Payments
- Software-as-a-Service
website: https://www.17hats.com/
---
