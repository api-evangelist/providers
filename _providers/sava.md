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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.sava.health/
- group: company
  title: ''
  type: Blog
  url: https://www.sava.health/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.sava.health/waiting-list
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sava.health/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sava.health/privacy-notice
- group: agent
  href: https://artifacts.apis.io/sava/mcp/sava-mcp.yml
  title: SAVA Site MCP (Wix)
  type: MCPServer
  url: mcp/sava-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sava/llms/sava-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sava-llms.txt
- group: auth
  href: https://artifacts.apis.io/sava/security/sava-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sava-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sava/terms/sava-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sava-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sava/privacy/sava-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sava-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sava/eligibility/sava-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sava-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sava/ai-preferences/sava-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sava-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sava/data-license/sava-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sava-data-license.yml
created: '2026-07-17'
description: SAVA (sava.health) is a health-monitoring company developing a minimally invasive, continuous multi-molecule biosensor worn just beneath the skin. The platform is designed to capture real-time molecular data - glucose, lactate, ketones, sodium, histamine, urea, alcohol, and cortisol - and surface it through a connected mobile app, aiming to shift healthcare toward preventative monitoring and personal wellness. The company is early stage and pre-launch, operating a waiting-list model for early access to its device rather than a public product. It publishes no first-party developer API or health-data API; its marketing site is built on Wix and exposes the Wix Site MCP endpoint and a published llms.txt for agentic access to public site content only. Backed by Balderton Capital.
image: https://static.wixstatic.com/media/aaa55f_2da7a13e2e4f419c87e476acfc59b6a7~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.sava.health over HTTP; 7 tools listed.
  name: SAVA Site MCP (Wix)
  slug: sava-site-mcp
modified: '2026-07-21'
name: SAVA
nav: Providers
network: true
overview: 'SAVA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Biosensor, and Wearables.


  SAVA''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.17
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sava/sava-2026-09-02T154437.png
security:
- kind: domain-security
  name: SAVA Domain Security
  slug: sava-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sava
tags:
- Company
- Health
- Digital Health
- Biosensor
- Wearables
- Continuous Monitoring
- Preventative Health
- Health Tech
- MCP
website: https://www.sava.health/
---
