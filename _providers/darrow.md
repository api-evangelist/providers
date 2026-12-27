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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/darrow/security/darrow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darrow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.darrow.ai/
- group: company
  title: ''
  type: About
  url: https://www.darrow.ai/company/about
- group: company
  title: ''
  type: Blog
  url: https://www.darrow.ai/resources
- group: company
  title: ''
  type: Newsroom
  url: https://www.darrow.ai/company/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.darrow.ai/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.darrow.ai/faq
- group: start
  title: ''
  type: Login
  url: https://portal.darrow.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.darrow.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.darrow.ai/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.darrow.ai/cookie-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/darrow-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/darrow-ai/
- group: company
  title: ''
  type: Partners
  url: https://www.darrow.ai/partnerships
- group: agent
  href: https://artifacts.apis.io/darrow/well-known/darrow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/darrow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/darrow/authentication/darrow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/darrow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/darrow/scopes/darrow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/darrow-scopes.yml
- group: design
  href: https://artifacts.apis.io/darrow/conformance/darrow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/darrow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/darrow/llms/darrow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/darrow-llms.txt
- group: commercial
  href: https://artifacts.apis.io/darrow/plans/darrow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/darrow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/darrow/rate-limits/darrow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/darrow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/darrow/terms/darrow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/darrow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/darrow/privacy/darrow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/darrow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/darrow/eligibility/darrow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/darrow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/darrow/ai-preferences/darrow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/darrow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/darrow/data-license/darrow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/darrow-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: Darrow markets no API anywhere on darrow.ai — docs., developers. and api.darrow.ai do not resolve in DNS, the 248-URL sitemap contains no developer, docs or pricing page, the GitHub org holds two repos and neither is a client library, and the only HTTP API reachable on the public internet is the customer application's own backend at platform.darrow.ai/api/*, which answers 401 Unauthorized to anonymous callers.
  evidence:
  - status: 404
    url: https://www.darrow.ai/developers
  - status: 401
    url: https://platform.darrow.ai/api/openapi.json
  - status: 404
    url: https://www.darrow.ai/.well-known/agent-card.json
  - status: 200
    url: https://auth.darrow.ai/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-08-11'
description: 'Darrow is an AI legal-intelligence company (founded 2020, offices in New York, Miami, Arizona and Tel Aviv) that scans public real-world signals — regulatory filings, court dockets, incident reports, corporate disclosures and web behavior — to detect legal violations at scale, size the affected class, predict outcomes and value the resulting cases. Its platform serves plaintiff law firms (case origination, predictive litigation analytics, portfolio management, PlaintiffLink intake), insurers (predictive underwriting) and corporate compliance teams (Privacy Radar, listed in the Microsoft Marketplace). Darrow publishes no public developer program: the product is delivered through an Auth0-protected customer portal at portal.darrow.ai, and the only machine-readable surface reachable without credentials is the OpenID Connect discovery document served by its identity tenant.'
image: https://cdn.prod.website-files.com/66c2f6a7d0f70f91592bbaa7/69d55692cb9358ee200d9517_home-OG.png
layout: provider
modified: '2026-08-11'
name: Darrow
nav: Providers
network: true
overview: 'Darrow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal-Intelligence, Litigation, and Artificial Intelligence.


  Darrow''s developer surface includes engineering blog, support, FAQ, authentication, and 22 more developer resources.'
plans:
- name: Darrow Plans Pricing
  plan_count: 0
  slug: darrow-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Darrow Rate Limits
  slug: darrow-rate-limits
scopes:
- name: Darrow Scopes
  scope_count: 14
  slug: darrow-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.33
      facet: regulatory
      mean: 16.6
      score: 25.5
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 22.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/darrow/darrow-2026-09-02T145214.png
security:
- kind: authentication
  name: Darrow Authentication
  slug: darrow-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Darrow Domain Security
  slug: darrow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: darrow
tags:
- Company
- Legal
- Legal-Intelligence
- Litigation
- Artificial Intelligence
- Compliance
- Risk Management
- Insurance
- Data Analytics
website: https://www.darrow.ai/
---
