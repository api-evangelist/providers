---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zocks/plans/zocks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zocks-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.zocks.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.zocks.io/en/
- group: operate
  title: ''
  type: Support
  url: https://help.zocks.io/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.zocks.io/
- group: company
  title: ''
  type: Blog
  url: https://www.zocks.io/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zocks.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.zocks.io/signup
- group: start
  title: ''
  type: Login
  url: https://console.zocks.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zocks.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zocks.io/privacy-policy
- group: agent
  href: https://artifacts.apis.io/zocks/mcp/zocks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zocks-mcp.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zocks.io/security
- group: design
  href: https://artifacts.apis.io/zocks/conformance/zocks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zocks-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zocks/security/zocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zocks-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zocks/well-known/zocks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zocks-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zocks/llms/zocks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zocks-llms.txt
- group: commercial
  href: https://artifacts.apis.io/zocks/terms/zocks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zocks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zocks/privacy/zocks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zocks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zocks/compliance/zocks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zocks-compliance.yml
- group: other
  href: https://artifacts.apis.io/zocks/eligibility/zocks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zocks-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zocks/data-license/zocks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zocks-data-license.yml
created: '2026-07-17'
description: 'Zocks is an AI assistant for financial advisors that captures client conversations and automates the administrative side of advice — meeting note-taking with speaker attribution, meeting preparation, intake and account form filling, client email drafting, document intelligence, and centralized client/household profiles. Captured client intelligence syncs across CRM and wealth-management systems including Wealthbox, HubSpot, Salesforce, Redtail, Practifi, eMoney, and Orion, with Zoom and Google Meet as meeting sources. Rather than a public REST API, Zocks exposes this intelligence to AI tools through an official hosted MCP server secured with OAuth 2.0 over Streamable HTTP, installable as a connector in Claude, ChatGPT, and Microsoft Copilot with tool-call-level audit logging. The company is SOC 2 Type 2 certified and was surfaced as a portfolio company of QED Investors. Sector: fintech / wealthtech.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zocks.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP requiring OAuth.
  name: Zocks
  slug: zocks
modified: '2026-07-21'
name: Zocks
nav: Providers
network: true
overview: 'Zocks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, WealthTech, Financial Advisors, and Artificial Intelligence.


  Zocks'' developer surface includes documentation, support, getting-started guide, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Zocks Plans Pricing
  plan_count: 8
  slug: zocks-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 28.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 28.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zocks/zocks-2026-09-02T171817.png
security:
- kind: domain-security
  name: Zocks Domain Security
  slug: zocks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zocks
tags:
- Company
- Fintech
- WealthTech
- Financial Advisors
- Artificial Intelligence
- MCP
- Meeting Intelligence
- CRM
website: https://www.zocks.io
---
