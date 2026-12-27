---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 2
  name: Quantral Agentic Access
  operation_count: 5
  slug: quantral-agentic-access
  summary_line: 5 operations · 3 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.quantral.com
  baseurl_source: declared
  description: Agent onboarding endpoints on app.quantral.com published in the earlier app-level openapi.json (sample data, agent pass and agent key issuance).
  name: Quantral Agent API
  slug: quantral-agent-api
- description: Remote MCP server exposing Quantral scores, signals, stories, strategies and authors to AI agents; authenticated with OAuth or the same qtl_live_ API key as the REST API.
  name: Quantral MCP Server
  slug: quantral-mcp
- baseURL: https://app.quantral.com/api/v1
  baseurl_source: declared
  description: The Authors API from Quantral, for authors.
  name: Quantral Authors API
  slug: quantral-authors-api
- baseURL: https://app.quantral.com/api/v1
  baseurl_source: declared
  description: The Companies API from Quantral, for companies.
  name: Quantral Companies API
  slug: quantral-companies-api
- baseURL: https://app.quantral.com/api/v1
  baseurl_source: declared
  description: The Events API from Quantral, for events.
  name: Quantral Events API
  slug: quantral-events-api
- baseURL: https://app.quantral.com/api/v1
  baseurl_source: declared
  description: The Industries API from Quantral, for industries.
  name: Quantral Industries API
  slug: quantral-industries-api
- baseURL: https://app.quantral.com/api/v1
  baseurl_source: declared
  description: The Me API from Quantral, for me.
  name: Quantral Me API
  slug: quantral-me-api
- baseURL: https://app.quantral.com/api/v1
  baseurl_source: declared
  description: The Signals API from Quantral, for signals.
  name: Quantral Signals API
  slug: quantral-signals-api
- baseURL: https://app.quantral.com/api/v1
  baseurl_source: declared
  description: The Stories API from Quantral, for stories.
  name: Quantral Stories API
  slug: quantral-stories-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/quantral/vocabulary/quantral-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quantral-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quantral/agentic-access/quantral-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quantral-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quantral/rules/quantral-rules.yml
  title: ''
  type: Spectral
  url: rules/quantral-rules.yml
- group: auth
  href: https://artifacts.apis.io/quantral/authentication/quantral-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quantral-authentication.yml
- group: design
  href: https://artifacts.apis.io/quantral/errors/quantral-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quantral-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quantral/conformance/quantral-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantral-conformance.yml
- group: build
  href: https://artifacts.apis.io/quantral/integrations/quantral-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/quantral-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://app.quantral.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/quantral/plans/quantral-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantral-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quantral/llms/quantral-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantral-llms.txt
- group: agent
  href: https://artifacts.apis.io/quantral/well-known/quantral-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantral-well-known.yml
- group: other
  href: https://artifacts.apis.io/quantral/hosts/quantral-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantral-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantral/vendors/quantral-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quantral-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://quantral.com/support
- group: company
  title: ''
  type: Newsroom
  url: https://quantral.com/press
- group: auth
  href: https://artifacts.apis.io/quantral/security/quantral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantral.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.quantral.com
- group: docs
  title: ''
  type: Documentation
  url: https://quantral.com/learn
- group: start
  title: ''
  type: GettingStarted
  url: https://quantral.com/features
- group: company
  title: ''
  type: Blog
  url: https://quantral.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://quantral.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quantral.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantral.com/privacy
- group: commercial
  href: https://artifacts.apis.io/quantral/terms/quantral-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quantral-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quantral/privacy/quantral-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quantral-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quantral/eligibility/quantral-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quantral-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quantral/ai-preferences/quantral-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quantral-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quantral/data-license/quantral-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quantral-data-license.yml
- group: docs
  title: ''
  type: APIReference
  url: https://app.quantral.com/docs/api
created: '2026-10-30'
description: Quantral is an investment-ideas platform that aggregates alternative data from finance X, Reddit, Substack, YouTube finance shows, Korean Naver blogs, Telegram broker research, U.S. Congress stock disclosures and insider trades, scores each company from 0 to 100 and grades each voice on historical accuracy. It offers a web app, mobile apps, a read-only REST API authenticated with qtl_live_ API keys (or paid per call over x402 in USDC on Base), and a remote MCP server for AI agents.
image: https://quantral.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.quantral.com requiring OAuth.
  name: Quantral MCP Server
  slug: quantral-mcp-yml
modified: '2026-12-11'
name: Quantral
nav: Providers
network: true
overview: 'Quantral publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent API, Authors API, Companies API, and 6 more. Tagged areas include Company, Finance, Data, Analytics, and Artificial Intelligence.


  The Quantral catalog on APIs.io includes 1 Spectral governance ruleset.


  Quantral''s developer surface includes authentication, API reference, support, documentation, getting-started guide, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Quantral Plans Pricing
  plan_count: 3
  slug: quantral-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Quantral Rate Limits
  slug: quantral-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Quantral API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 2
  slug: quantral-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.22
  coverage:
    artifact_dirs: 33
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 46.5
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 12.5
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quantral/quantral-2026-11-03T141817.png
security:
- kind: authentication
  name: Quantral Authentication
  slug: quantral-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Quantral Domain Security
  slug: quantral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quantral
tags:
- Company
- Finance
- Data
- Analytics
- Artificial Intelligence
website: https://quantral.com
---
