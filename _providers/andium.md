---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Universal Commerce Protocol shopping service on Andium's merchandise storefront, exposed as a Model Context Protocol endpoint over JSON-RPC 2.0. Thirteen tools cover catalog search and lookup, pro
  name: Andium Store UCP / MCP
  slug: store-ucp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/andium/security/andium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.andium.com/
- group: company
  title: ''
  type: Blog
  url: https://www.andium.com/blog
- group: company
  title: ''
  type: Press
  url: https://www.andium.com/press
- group: operate
  title: ''
  type: Support
  url: https://www.andium.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.andium.com/andium-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.andium.com/andium-privacy-statement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/andium
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/andium
- group: company
  title: ''
  type: Careers
  url: https://ats.rippling.com/andium-careers/jobs
- group: agent
  href: https://artifacts.apis.io/andium/mcp/andium-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/andium-mcp.yml
- group: agent
  href: https://artifacts.apis.io/andium/well-known/andium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andium-well-known.yml
- group: agent
  href: https://artifacts.apis.io/andium/llms/andium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andium-llms.txt
- group: agent
  href: https://artifacts.apis.io/andium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/andium/authentication/andium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/andium-authentication.yml
- group: auth
  href: https://artifacts.apis.io/andium/scopes/andium-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/andium-scopes.yml
- group: design
  href: https://artifacts.apis.io/andium/conventions/andium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/andium-conventions.yml
- group: design
  href: https://artifacts.apis.io/andium/conventions/andium-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/andium-conventions.yml
- group: design
  href: https://artifacts.apis.io/andium/errors/andium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/andium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/andium/lifecycle/andium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/andium-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/andium/conformance/andium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andium-conformance.yml
- group: design
  href: https://artifacts.apis.io/andium/data-model/andium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/andium-data-model.yml
- group: build
  href: https://artifacts.apis.io/andium/packages/andium-packages.yml
  title: ''
  type: Packages
  url: packages/andium-packages.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/andium_stock/
- group: commercial
  href: https://artifacts.apis.io/andium/terms/andium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/andium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/andium/privacy/andium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/andium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/andium/eligibility/andium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/andium-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/andium/ai-preferences/andium-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/andium-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/andium/data-license/andium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/andium-data-license.yml
created: '2026-08-06'
description: Andium is a New York City based industrial IoT company that combines its own hardware and AI software into an end-to-end remote field monitoring platform for the energy sector. Its InSite smart camera and edge software watch remote oil and gas wellsites for methane leaks, flare and pilot-light outages, tank levels, liquid spills, fire and asset movement, and push real-time alerts to operators instead of sending crews to look. The company reports cutting site greenhouse-gas emissions by up to 65%, field operating costs by up to 45% and windshield time by 80%, and raised a $21.7M Series B led by Aramco Ventures. Andium publishes no public developer program, documentation or specification for that monitoring platform; the only callable, machine-readable API surface on any andium.com host is the Universal Commerce Protocol MCP endpoint on its Shopify-backed merchandise storefront at shop.andium.com.
image: https://images.prismic.io/andium/a928cac3-dcf8-4940-b631-975802d4ceb0_meta-image-whole-site.jpg?auto=compress,format
layout: provider
mcp_servers:
- description: Andium publishes one live, anonymous Model Context Protocol endpoint — the Universal Commerce Protocol (UCP) shopping service on its merchandise storefront at shop.andium.com. It is the only callable,
  name: Andium Store UCP/MCP
  slug: andium-store-ucp
modified: '2026-08-06'
name: Andium
nav: Providers
network: true
overview: 'Andium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Oil and Gas, Industrial IoT, and Remote Monitoring.


  Andium''s developer surface includes engineering blog, support, authentication, and 26 more developer resources.'
random_paper: 38
scopes:
- name: Andium Scopes
  scope_count: 4
  slug: andium-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 13.2
      score: 24.0
      weight: 0.15
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.46
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 4.8
  previous_composite: 25.5
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andium/andium-2026-08-07T161400.png
security:
- kind: authentication
  name: Andium Authentication
  slug: andium-authentication
  summary_line: oauth2/openIdConnect/none · 3 schemes
- kind: domain-security
  name: Andium Domain Security
  slug: andium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Buy from the Andium Store
  slug: andium-store-buy-flow
  url: https://artifacts.apis.io/andium/skills/andium-store-buy-flow.md
slug: andium
tags:
- Company
- Energy
- Oil and Gas
- Industrial IoT
- Remote Monitoring
- Methane Detection
- Emissions
- Computer Vision
- Edge Computing
- Commerce
- MCP
website: https://www.andium.com/
---
