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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://shadowfax.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shadowfax.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shadowfax.ai/docs/introduction/getting-started
- group: company
  title: ''
  type: Blog
  url: https://shadowfax.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://shadowfax.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://shadowfax.ai/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shadowfax.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shadowfax.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shadowfax.ai/
- group: auth
  href: https://artifacts.apis.io/shadowfax/security/shadowfax-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shadowfax-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shadowfax/security/shadowfax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shadowfax-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shadowfax/plans/shadowfax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shadowfax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shadowfax/rate-limits/shadowfax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shadowfax-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/shadowfax/conformance/shadowfax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shadowfax-conformance.yml
- group: auth
  href: https://artifacts.apis.io/shadowfax/conformance/shadowfax-conformance.yml
  title: ''
  type: Compliance
  url: conformance/shadowfax-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shadowfax/llms/shadowfax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shadowfax-llms.txt
- group: commercial
  href: https://artifacts.apis.io/shadowfax/terms/shadowfax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shadowfax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shadowfax/privacy/shadowfax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shadowfax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shadowfax/compliance/shadowfax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shadowfax-compliance.yml
- group: other
  href: https://artifacts.apis.io/shadowfax/eligibility/shadowfax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shadowfax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shadowfax/ai-preferences/shadowfax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shadowfax-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shadowfax/data-license/shadowfax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shadowfax-data-license.yml
coverage:
  checked: '2026-08-27'
  detail: 'Shadowfax AI ships its agentic-analytics platform only as an end-user web application: the 35-page Docusaurus documentation site has no API reference section, the pricing tiers name no API allowance, github.com/shadowfax-ai has zero public repositories, and the only HTTP contract on any host is the SPA backend route app.shadowfax.ai/openapi.json, which is not a product API and answers unauthenticated callers with a Clerk session-token 401.'
  evidence:
  - status: 401
    url: https://app.shadowfax.ai/openapi.json
  - status: 200
    url: https://docs.shadowfax.ai/sitemap.xml
  - status: 404
    url: https://shadowfax.ai/api
  - status: 404
    url: https://shadowfax.ai/llms.txt
  - status: 404
    url: https://shadowfax.ai/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-27'
description: 'Shadowfax AI is an AI-native, agentic analytics platform founded in 2025 and based in Menlo Park, California, built by veterans of Snowflake, Palantir, Rubrik and Alteryx and backed by Khosla Ventures and the Snowflake Startup Accelerator. The product combines a spreadsheet, a BI tool, a visual pipeline and a code notebook into one analyst-in-the-loop workflow: users upload CSV, TSV, Excel or Parquet sources, which are held immutable, and every transformation produces a new View with full lineage, inspectable SQL and an auditable node graph. Features include AI Tables, an AI chat interface, schema discovery, slash commands, a reactive dependency system, manual SQL mode and a Vega-based visualization framework. It is in free public beta; live database connections to Snowflake and BigQuery are announced as coming soon. Shadowfax AI publishes no public developer API — the platform is an end-user product and its only HTTP contract sits behind a Clerk-authenticated session on app.shadowfax.ai.'
image: https://docs.shadowfax.ai/img/shadowfax-social-card.png
layout: provider
modified: '2026-08-27'
name: Shadowfax AI
nav: Providers
network: true
overview: 'Shadowfax AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Business Intelligence, Artificial Intelligence, and Data.


  Shadowfax AI''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Shadowfax AI Plans Pricing
  plan_count: 3
  slug: shadowfax-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Shadowfax AI Rate Limits
  slug: shadowfax-rate-limits
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 31.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shadowfax/shadowfax-2026-09-02T155100.png
security:
- kind: domain-security
  name: Shadowfax AI Domain Security
  slug: shadowfax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Shadowfax AI Trust Center
  slug: shadowfax-trust-center
  summary_line: SOC 2
slug: shadowfax
tags:
- Company
- Analytics
- Business Intelligence
- Artificial Intelligence
- Data
- Agentic Analytics
- Data Engineering
- Software-as-a-Service
website: https://shadowfax.ai/
---
