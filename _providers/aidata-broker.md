---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Licensed market data on AI training data prices, buyers, deals and lawsuits, served as files and through the API with a Market Data Licence key; a selection is open to anyone via the read-only MCP ser
  name: AIData.Broker market data API
  slug: aidata-broker-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/aidata-broker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/aidata-broker/plans/aidata-broker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aidata-broker-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aidata-broker/well-known/aidata-broker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aidata-broker-well-known.yml
- group: build
  href: https://artifacts.apis.io/aidata-broker/integrations/aidata-broker-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aidata-broker-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://aidata.broker/support
- group: company
  title: ''
  type: Newsroom
  url: https://aidata.broker/press
- group: agent
  href: https://artifacts.apis.io/aidata-broker/llms/aidata-broker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aidata-broker-llms.txt
- group: other
  href: https://artifacts.apis.io/aidata-broker/hosts/aidata-broker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aidata-broker-hosts.yml
- group: other
  href: https://artifacts.apis.io/aidata-broker/vendors/aidata-broker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aidata-broker-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aidata-broker/security/aidata-broker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidata-broker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aidata.broker
- group: docs
  title: ''
  type: Documentation
  url: https://aidata.broker/datasets
- group: company
  title: ''
  type: Blog
  url: https://aidata.broker/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aidata.broker/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aidata.broker/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aidata.broker/legal/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://aidata.broker/about
- group: commercial
  href: https://artifacts.apis.io/aidata-broker/terms/aidata-broker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aidata-broker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aidata-broker/privacy/aidata-broker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aidata-broker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aidata-broker/eligibility/aidata-broker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aidata-broker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aidata-broker/ai-preferences/aidata-broker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aidata-broker-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aidata-broker/data-license/aidata-broker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aidata-broker-data-license.yml
- group: docs
  title: ''
  type: Guides
  url: https://aidata.broker/guides
created: '2026-10-15'
description: 'AIData.Broker is a broker for companies selling their data to AI buyers: it values a company''s data free and introduces it to the AI labs and data buyers that take it, with the buyers paying the broker. Its market data on AI training data (price observations, buyers, deals and lawsuits) is licensed under the Market Data Licence ($490 a month or $4,900 a year, one organisation, API key), while a selection is open to anyone through its remote MCP server, which answers with a sample without a key and in full with a licence key.'
image: https://aidata.broker/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at aidata.broker; 12 tools listed.
  name: AIData.Broker MCP server
  slug: aidata-broker-mcp-server
modified: '2026-12-02'
name: AIData.Broker
nav: Providers
network: true
overview: 'AIData.Broker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Marketplace, AI Training, Pricing, and Buyers.


  AIData.Broker''s developer surface includes support, documentation, engineering blog, pricing, getting-started guide, and 18 more developer resources.'
plans:
- name: AIData.Broker Plans Pricing
  plan_count: 4
  slug: aidata-broker-plans-pricing
random_paper: 22
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 29.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 93.3
    operational_transparency: 0.0
  previous_composite: 28.4
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aidata-broker/aidata-broker-2026-11-03T120456.png
security:
- kind: domain-security
  name: AIData.Broker Domain Security
  slug: aidata-broker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aidata-broker
tags:
- Company
- Data Marketplace
- AI Training
- Pricing
- Buyers
website: https://aidata.broker
---
