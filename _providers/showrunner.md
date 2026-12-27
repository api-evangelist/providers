---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.showrunner.xyz/'', ''status'': 308, ''note'': ''declared website redirects to https://www.showrunnerstudio.com/ — a different registrable domain (showrunner.xyz -> showrunnerstudio.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/showrunner/llms/showrunner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/showrunner-llms.txt
- group: agent
  href: https://artifacts.apis.io/showrunner/mcp/showrunner-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/showrunner-mcp.yml
- group: auth
  href: https://artifacts.apis.io/showrunner/security/showrunner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/showrunner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.showrunner.xyz/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.showrunner.xyz/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.showrunner.xyz/termsofservice
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/showrunner
- group: commercial
  href: https://artifacts.apis.io/showrunner/terms/showrunner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/showrunner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/showrunner/privacy/showrunner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/showrunner-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/showrunner/eligibility/showrunner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/showrunner-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/showrunner/ai-preferences/showrunner-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/showrunner-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/showrunner/data-license/showrunner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/showrunner-data-license.yml
created: '2026-07-17'
description: Showrunner is an AI streaming and animation platform built by Fable Simulation (founded by Edward Saatchi) and billed as the "Netflix of AI." It lets users create and watch AI-generated serialized animated television shows across genres, acting as directors to write, produce, voice, and remix full episodes within simulated worlds such as Sim Francisco, alongside flagship series like Exit Valley. The platform is powered by Fable's proprietary SHOW-2 model and is delivered as a consumer iOS app and Discord community. Showrunner publishes no first-party developer API; its public site is a Wix-hosted marketing property that exposes the standard Wix Site MCP endpoint for agentic access to public site content.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/showrunner.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.showrunner.xyz over HTTP; 7 tools listed.
  name: Showrunner Site MCP (Wix)
  slug: showrunner-site-mcp-wix
modified: '2026-07-21'
name: Showrunner
nav: Providers
network: true
overview: 'Showrunner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Animation, and Entertainment.


  Showrunner''s developer surface includes support and 11 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 17.9
      score: 4.5
      weight: 0.15
    base: 11.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/showrunner/showrunner-2026-09-02T155319.png
security:
- kind: domain-security
  name: Showrunner Domain Security
  slug: showrunner-domain-security
  summary_line: TLSv1.3 · HSTS
slug: showrunner
tags:
- Company
- Artificial Intelligence
- Generative AI
- Animation
- Entertainment
- Media
- Streaming
website: https://www.showrunner.xyz/
---
