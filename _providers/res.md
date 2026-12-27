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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 31.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/res/security/res-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/res-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getresq.com
- group: company
  title: ''
  type: Blog
  url: https://www.getresq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getresq.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.getresq.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.getresq.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getresq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getresq.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/res/terms/res-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/res-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/res/privacy/res-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/res-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/res/eligibility/res-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/res-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/res/ai-preferences/res-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/res-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/res/data-license/res-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/res-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.getresq.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getresq.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Res (ResQ) is an AI-powered operations platform for the service economy, connecting restaurants, hospitality groups, and facilities-management teams with vetted trades vendors to manage repair-and-maintenance work orders end to end. The platform covers work-order intake and dispatch, vendor sourcing and communication, invoicing and payments, and reporting across trades such as HVAC, plumbing, refrigeration, and electrical. Backed by Homebrew and surfaced through the API Evangelist network, ResQ operates a web and mobile SaaS product; it publishes no public developer API, OpenAPI definitions, SDKs, or webhook surface at this time, so this profile captures company identity, website properties, and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/res.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.getresq.com over HTTP.
  name: Res MCP Server
  slug: res
modified: '2026-07-20'
name: Res
nav: Providers
network: true
overview: 'Res is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Facilities Management, Field Service Management, and Work Orders.


  Res'' developer surface includes engineering blog, pricing, support, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.39
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 13.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/res/res-2026-09-02T153525.png
security:
- kind: domain-security
  name: Res Domain Security
  slug: res-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: res
tags:
- Company
- Consumer
- Facilities Management
- Field Service Management
- Work Orders
- Trade
- Maintenance
- Hospitality
- Restaurant
- Software-as-a-Service
- Vendor Management
website: https://www.getresq.com
---
