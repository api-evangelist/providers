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
  url: https://www.twelve.co/
- group: company
  title: ''
  type: Blog
  url: https://www.twelve.co/catalyst
- group: operate
  title: ''
  type: Support
  url: https://www.twelve.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twelve.co/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twelve.co/termsofservice
- group: agent
  href: https://artifacts.apis.io/twelve/mcp/twelve-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/twelve-mcp.yml
- group: agent
  href: https://artifacts.apis.io/twelve/llms/twelve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twelve-llms.txt
- group: auth
  href: https://artifacts.apis.io/twelve/security/twelve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twelve-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/twelve/terms/twelve-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/twelve-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/twelve/privacy/twelve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twelve-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/twelve/eligibility/twelve-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/twelve-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/twelve/ai-preferences/twelve-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/twelve-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/twelve/data-license/twelve-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/twelve-data-license.yml
created: '2026-07-17'
description: Twelve is a carbon transformation company that converts CO2, water, and renewable electricity into fuels and chemicals that serve as drop-in replacements for petroleum-based products. Its proprietary eManufacturing technology powers AirPlant One in Moses Lake, Washington, which produces E-Jet sustainable aviation fuel and E-Naphtha, while its eMade program partners with consumer brands on CO2-made materials. Investors include TPG, DCVC, Microsoft, Carbon Direct, Breakout Ventures, and the Chan Zuckerberg Initiative. Twelve publishes no public developer API, but its Wix-hosted site exposes an llms.txt and a live site MCP endpoint for agentic access.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/twelve.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.twelve.co over HTTP; 10 tools listed.
  name: Site Visitor Assistant for site "Twelve | A World Made from Air"
  slug: site-visitor-assistant-for-site-twelve-a-world-made-from-air
modified: '2026-07-21'
name: Twelve
nav: Providers
network: true
overview: 'Twelve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Transformation, Climate Tech, Sustainable Aviation Fuel, and Chemicals.


  Twelve''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.0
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
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twelve/twelve-2026-09-02T164611.png
security:
- kind: domain-security
  name: Twelve Domain Security
  slug: twelve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: twelve
tags:
- Company
- Carbon Transformation
- Climate Tech
- Sustainable Aviation Fuel
- Chemicals
- Clean Energy
- Manufacturing
- Power-to-X
- Energy
website: https://www.twelve.co/
---
