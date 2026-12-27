---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/harness-wealth/security/harness-wealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harness-wealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.harness.co/
- group: company
  title: ''
  type: About
  url: https://www.harness.co/about
- group: company
  title: ''
  type: Blog
  url: https://www.harness.co/articles
- group: operate
  title: ''
  type: Support
  url: https://help.harness.co/
- group: operate
  title: ''
  type: Roadmap
  url: https://harness.canny.io/
- group: start
  title: ''
  type: Login
  url: https://app.harness.co/app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harness-wealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harness.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harness.co/privacy-policy
- group: auth
  title: ''
  type: Disclosures
  url: https://www.harness.co/regulatory-disclosures
- group: company
  title: ''
  type: Press
  url: https://www.harness.co/press
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/harnesswealth
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/harnesswealth/
- group: agent
  href: https://artifacts.apis.io/harness-wealth/llms/harness-wealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harness-wealth-llms.txt
- group: commercial
  href: https://artifacts.apis.io/harness-wealth/terms/harness-wealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harness-wealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harness-wealth/privacy/harness-wealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harness-wealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harness-wealth/eligibility/harness-wealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harness-wealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harness-wealth/ai-preferences/harness-wealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harness-wealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harness-wealth/data-license/harness-wealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harness-wealth-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Harness ships its tax-advisory platform only as an end-user web application at app.harness.co — api.harness.co, docs.harness.co and developer.harness.co do not resolve in DNS, the marketing site returns a hard 404 for /llms.txt, /openapi.json and every /.well-known/ path, and the only host that answers a spec probe is the client SPA, which returns the same 18,352-byte HTML shell for every unmatched path.
  evidence:
  - status: 404
    url: https://www.harness.co/openapi.json
  - status: 404
    url: https://www.harness.co/llms.txt
  - status: 404
    url: https://www.harness.co/.well-known/agent-card.json
  - status: 200
    url: https://app.harness.co/openapi.json
  - status: 404
    url: https://app.harness.co/.well-known/agent-card.json
  - status: 200
    url: https://harnesswealth.com/
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: 'Harness — the company that launched as Harness Wealth, and today a wholly owned business of Multiplier, Inc. — is a New York City firm that runs an advisory platform for tax and wealth practices. It operates three connected surfaces: a marketplace that matches individuals with complex financial situations (equity compensation, liquidity events, business owners, real estate, high net worth) to vetted tax advisors; a client portal and workflow platform that tax firms run their engagements, documents, questionnaires and e-file on; and Harness Wealth Advisers, LLC, an SEC-registered investment adviser that recommends third-party advisers. Harness publishes no public developer program — there is no developer portal, API reference, OpenAPI/GraphQL/AsyncAPI specification, SDK, CLI or webhook documentation on any Harness host, and the product is delivered entirely as an end-user web application at app.harness.co.'
image: https://www.harness.co/assets/logo.svg
layout: provider
modified: '2026-08-22'
name: Harness Wealth
nav: Providers
network: true
overview: 'Harness Wealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Tax, Wealth Management, and Accounting.


  Harness Wealth''s developer surface includes engineering blog, support, and 18 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harness-wealth/harness-wealth-2026-09-02T145705.png
security:
- kind: domain-security
  name: Harness Wealth Domain Security
  slug: harness-wealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harness-wealth
tags:
- Company
- Financial Services
- Tax
- Wealth Management
- Accounting
- Investment Advisory
- Marketplace
- Professional Services
- Fintech
website: https://www.harness.co/
---
