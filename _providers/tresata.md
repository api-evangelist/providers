---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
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
- group: auth
  href: https://artifacts.apis.io/tresata/security/tresata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tresata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tresata.ai/
- group: other
  title: ''
  type: Products
  url: https://tresata.ai/products
- group: commercial
  title: ''
  type: Pricing
  url: https://tresata.ai/pricing
- group: build
  title: ''
  type: Integrations
  url: https://tresata.ai/integrations
- group: company
  title: ''
  type: Blog
  url: https://tresata.ai/perspective
- group: operate
  title: ''
  type: Support
  url: https://community.tresata.com/
- group: start
  title: ''
  type: Login
  url: https://app-azure.tresata.com/web/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tresata.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tresata.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tresata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tresata/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/tresatalife/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/tresata_stock/
- group: build
  href: https://artifacts.apis.io/tresata/packages/tresata-packages.yml
  title: ''
  type: Packages
  url: packages/tresata-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tresata/plans/tresata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tresata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tresata/rate-limits/tresata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tresata-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/tresata/llms/tresata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tresata-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tresata/terms/tresata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tresata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tresata/privacy/tresata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tresata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tresata/eligibility/tresata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tresata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tresata/ai-preferences/tresata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tresata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tresata/data-license/tresata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tresata-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: Tresata's entire public surface is a ten-page Next.js marketing site plus a Discourse community — its own sitemap.xml lists no developer, docs, or API page, docs.tresata.com and developer.tresata.com do not resolve, and /openapi.json, /swagger.json, /api-docs, /graphql and every /.well-known/* path 404 on both tresata.ai and community.tresata.com; the only product entry point is the login-gated tenant app at app-azure.tresata.com, whose TCP connection timed out on a single bounded probe.
  evidence:
  - status: 200
    url: https://tresata.ai/sitemap.xml
  - status: 404
    url: https://tresata.ai/openapi.json
  - status: 404
    url: https://tresata.ai/.well-known/api-catalog
  - status: 404
    url: https://community.tresata.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-30'
description: 'Tresata is a Charlotte, North Carolina enterprise software company building what it describes as the foundational data layer for agentic AI. Its platform is marketed under the product names AB (Asset Builder), AU (Unreal Data Engine) and AF (Agent Foundation), alongside the Deduce and Discover surfaces, and automates data accuracy, entity resolution and enrichment across AWS, Azure and Google Cloud with a low-code interface. Pricing is usage-based, metered in Tresata Transaction Units (TTUs). Tresata publishes first-party open-source Scala/Spark libraries under the com.tresata group on Maven Central and co-authors the NANDini research effort with MIT on decentralised agentic data architectures. As of this profile it operates no public developer program: the platform is reached only through a login-gated tenant application, and no API reference, OpenAPI, GraphQL SDL, AsyncAPI or other machine-readable contract is published on any Tresata host.'
image: https://tresata.ai/logo.svg
layout: provider
modified: '2026-08-30'
name: Tresata
nav: Providers
network: true
overview: 'Tresata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Analytics, Artificial Intelligence, and Machine Learning.


  Tresata''s developer surface includes pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: Tresata Plans Pricing
  plan_count: 2
  slug: tresata-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Tresata Rate Limits
  slug: tresata-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 19.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tresata/tresata-2026-09-02T164212.png
security:
- kind: domain-security
  name: Tresata Domain Security
  slug: tresata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tresata
tags:
- Company
- Data
- Analytics
- Artificial Intelligence
- Machine Learning
- Data Management
- Entity Resolution
- Big Data
- Enterprise Software
- Agents
website: https://tresata.ai/
---
