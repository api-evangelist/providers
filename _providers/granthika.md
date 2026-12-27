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
  url: https://www.granthika.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.granthika.com/faq
- group: company
  title: ''
  type: Blog
  url: https://blog.granthika.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.granthika.com/product
- group: start
  title: ''
  type: SignUp
  url: https://app.granthika.com/console/
- group: operate
  title: ''
  type: Support
  url: https://www.granthika.com/let-s-connect
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.granthika.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.granthika.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/granthika/mcp/granthika-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/granthika-mcp.yml
- group: agent
  href: https://artifacts.apis.io/granthika/llms/granthika-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/granthika-llms.txt
- group: auth
  href: https://artifacts.apis.io/granthika/security/granthika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/granthika-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/granthika/terms/granthika-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/granthika-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/granthika/privacy/granthika-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/granthika-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/granthika/eligibility/granthika-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/granthika-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/granthika/ai-preferences/granthika-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/granthika-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/granthika/data-license/granthika-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/granthika-data-license.yml
created: '2026-07-17'
description: Granthika is a writing-software company founded by novelist Vikram Chandra (author of Sacred Games) and Borislav Iordanov. Its product is a first-of-its-kind semantic editor for professional and aspiring writers that lets authors capture and manage the knowledge inside a manuscript — characters, locations, events, and narrative structure — as they write, then integrate that knowledge back into the text. Features include universe/knowledge building, a timeline, semantic search, an intelligent analyzer, and language assistance, delivered as both an online app and a desktop application with free trials and educational subscriptions. Granthika was surfaced as a portfolio company of Bloomberg Beta. It publishes no bespoke developer/product API; its marketing site runs on Wix, which exposes a public Wix Site MCP endpoint and an llms.txt for agentic access to public site content.
image: https://static.wixstatic.com/media/fda06a_feac5f1753e343b1aa0fabb79a399f0f~mv2.avif/v1/fit/w_2500,h_1330,al_c/fda06a_feac5f1753e343b1aa0fabb79a399f0f~mv2.avif
layout: provider
mcp_servers:
- description: 'Granthika''s public website (granthika.com) is built on Wix, which exposes a hosted "Site Visitor Assistant" Model Context Protocol (MCP) server for agentic access to public site content and installed '
  name: Granthika Site MCP
  slug: granthika-site-mcp
modified: '2026-07-19'
name: Granthika
nav: Providers
network: true
overview: 'Granthika is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Writing Software, Semantic Editor, Authoring, and Productivity.


  Granthika''s developer surface includes documentation, engineering blog, pricing, signup flow, support, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 15.8
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/granthika/granthika-2026-07-25T220224.png
security:
- kind: domain-security
  name: Granthika Domain Security
  slug: granthika-domain-security
  summary_line: TLSv1.3 · HSTS
slug: granthika
tags:
- Company
- Writing Software
- Semantic Editor
- Authoring
- Productivity
- Fiction
- MCP
website: https://www.granthika.com/
---
