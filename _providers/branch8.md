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
  href: https://artifacts.apis.io/branch8/security/branch8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/branch8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://branch8.com
- group: company
  title: ''
  type: Blog
  url: https://branch8.com/posts
- group: operate
  title: ''
  type: Support
  url: https://branch8.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://branch8.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://branch8.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/branch8/llms/branch8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/branch8-llms.txt
- group: commercial
  href: https://artifacts.apis.io/branch8/terms/branch8-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/branch8-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/branch8/privacy/branch8-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/branch8-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/branch8/eligibility/branch8-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/branch8-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/branch8/ai-preferences/branch8-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/branch8-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/branch8/data-license/branch8-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/branch8-data-license.yml
created: '2026-07-17'
description: Branch8 is a digital solutions and managed contracting company headquartered in Hong Kong with operations across Asia (Singapore, Taiwan, Vietnam, Malaysia, Indonesia, and the Philippines). Founded in 2015, it provides managed technical squads and blended onshore/offshore teams that deliver e-commerce implementation (Adobe Commerce, Shopify Plus, and marketplace operations on Shopee, Lazada, and Amazon), CRM and CDP strategy (Salesforce, HubSpot, Segment, mParticle, Braze, Dynamics 365), digital product and mobile engineering, AI and workflow automation (n8n, Make, Windmill), and data engineering (Snowflake, BigQuery, dbt, Fivetran). Branch8 serves mid-market to enterprise clients including Chow Tai Fook, Chow Sang Sang, Lacoste, Hong Kong International Airport, Hotai/Toyota, and HKBN. It is a services firm rather than an API producer and publishes no public developer API, but it does expose an agent-native llms.txt describing its services.
image: https://branch8.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Branch8
nav: Providers
network: true
overview: 'Branch8 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, CRM, CDP, and Managed Service.


  Branch8''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/branch8/branch8-2026-07-25T203715.png
security:
- kind: domain-security
  name: Branch8 Domain Security
  slug: branch8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: branch8
tags:
- Company
- E-Commerce
- CRM
- CDP
- Managed Service
- Digital Operations
- Data Engineering
- AI Automation
- Asia Pacific
website: https://branch8.com
---
