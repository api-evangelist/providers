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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Quiver Quantitative Agentic Access
  operation_count: 53
  slug: quiver-quantitative-agentic-access
  summary_line: 53 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.quiverquant.com
  baseurl_source: declared
  description: The Beta API from Quiver Quantitative — 2 operation(s) for beta.
  name: Quiver Quantitative Beta API
  slug: quiver-quantitative-beta-api
- baseURL: https://api.quiverquant.com
  baseurl_source: declared
  conformant_ops: 1
  description: tier 1 endpoint
  name: Quiver Quantitative Tier 1 API
  slug: quiver-quantitative-tier-1-api
- baseURL: https://api.quiverquant.com
  baseurl_source: declared
  description: tier 2 endpoint
  name: Quiver Quantitative Tier 2 API
  slug: quiver-quantitative-tier-2-api
- baseURL: https://api.quiverquant.com
  baseurl_source: declared
  description: The Tier New Constructs Ratings API from Quiver Quantitative — 1 operation(s) for tier new constructs ratings.
  name: Quiver Quantitative Tier New Constructs Ratings API
  slug: quiver-quantitative-tier-new-constructs-ratings-api
artifact_total: 9
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quiverquant.com/termsofservice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quiverquant.com/privacypolicy/
- group: agent
  href: https://artifacts.apis.io/quiver-quantitative/agentic-access/quiver-quantitative-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quiver-quantitative-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/quiver-quantitative/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quiver-quantitative/data-model/quiver-quantitative-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quiver-quantitative-data-model.yml
- group: design
  href: https://artifacts.apis.io/quiver-quantitative/conformance/quiver-quantitative-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quiver-quantitative-conformance.yml
- group: other
  href: https://artifacts.apis.io/quiver-quantitative/overlays/quiver-quantitative-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/quiver-quantitative-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/quiver-quantitative/llms/quiver-quantitative-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quiver-quantitative-llms.txt
- group: company
  title: ''
  type: Newsroom
  url: https://www.quiverquant.com/news/
- group: auth
  href: https://artifacts.apis.io/quiver-quantitative/authentication/quiver-quantitative-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quiver-quantitative-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quiver-quantitative/security/quiver-quantitative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quiver-quantitative-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quiverquant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.quiverquant.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.quiverquant.com/api/
- group: company
  title: ''
  type: Blog
  url: https://www.quiverquant.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quiverquant.com/register/?next=pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.quiverquant.com/register/
- group: docs
  title: ''
  type: Documentation
  url: https://api.quiverquant.com/docs/
- group: commercial
  href: https://artifacts.apis.io/quiver-quantitative/terms/quiver-quantitative-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quiver-quantitative-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quiver-quantitative/privacy/quiver-quantitative-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quiver-quantitative-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quiver-quantitative/eligibility/quiver-quantitative-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quiver-quantitative-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quiver-quantitative/ai-preferences/quiver-quantitative-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quiver-quantitative-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quiver-quantitative/data-license/quiver-quantitative-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quiver-quantitative-data-license.yml
created: '2026-09-21'
description: Quiver Quantitative provides comprehensive political and financial data APIs, delivering real‑time and historical datasets on congressional trading, insider transactions, lobbying, government contracts, election fundraising, and market‑moving events. Users can query datasets on politicians, stocks, bills, and economic indicators, with subscription plans for analysts, journalists, and fintech developers.
image: https://www.quiverquant.com/static/images/site_preview.png
layout: provider
modified: '2026-09-21'
name: Quiver Quantitative
nav: Providers
network: true
overview: 'Quiver Quantitative publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Beta API, Tier 1 API, Tier 2 API, and 1 more. Tagged areas include Company, Data, Finance, Politics, and Alternative Data.


  The Quiver Quantitative catalog on APIs.io includes 1 Spectral governance ruleset.


  Quiver Quantitative''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Quiver Quantitative API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 10
  slug: quiver-quantitative-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.28
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quiver-quantitative/quiver-quantitative-2026-10-11T113047.png
security:
- kind: authentication
  name: Quiver Quantitative Authentication
  slug: quiver-quantitative-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quiver Quantitative Domain Security
  slug: quiver-quantitative-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: quiver-quantitative-login-logout
  slug: quiver-quantitative-login-logout
  url: https://artifacts.apis.io/quiver-quantitative/skills/quiver-quantitative-login-logout.md
slug: quiver-quantitative
tags:
- Company
- Data
- Finance
- Politics
- Alternative Data
- Financial Data
- Investment Research
- Market Data
- Government Data
- Congressional Trading
website: https://www.quiverquant.com/
---
