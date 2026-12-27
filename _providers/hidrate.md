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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://hidratespark.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hidratespark.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hidratespark.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://hidratespark.com/pages/contact-hidrate-spark
- group: agent
  href: https://artifacts.apis.io/hidrate/well-known/hidrate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hidrate-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hidrate/llms/hidrate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hidrate-llms.txt
- group: agent
  href: https://artifacts.apis.io/hidrate/mcp/hidrate-mcp.yml
  title: HidrateSpark UCP commerce MCP (Shopify platform)
  type: MCPServer
  url: mcp/hidrate-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hidrate/security/hidrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hidrate-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hidrate/terms/hidrate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hidrate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hidrate/privacy/hidrate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hidrate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hidrate/eligibility/hidrate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hidrate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hidrate/ai-preferences/hidrate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hidrate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hidrate/data-license/hidrate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hidrate-data-license.yml
created: '2026-07-17'
description: HidrateSpark is the world's smartest water bottle brand, tracking daily water intake with a Bluetooth-connected sensor puck that glows to remind you to drink and syncs to the HidrateSpark hydration app, Fitbit, and Apple Watch. The company (originally Hidrate, Inc., a Techstars-backed startup) sells its smart bottles and accessories through a Shopify-hosted direct-to-consumer storefront at hidratespark.com. It does not publish a first-party developer or product API; the only machine-facing surface is the Shopify platform layer — OIDC/OAuth customer accounts and the Universal Commerce Protocol (UCP) agent-commerce endpoints that let buyer-approved AI shopping agents browse and check out.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hidrate.png
layout: provider
mcp_servers:
- description: Remote MCP server at hidrateme-shop.myshopify.com.
  name: HidrateSpark UCP commerce MCP (Shopify platform)
  slug: hidratespark-ucp-shopping
modified: '2026-07-19'
name: Hidrate
nav: Providers
network: true
overview: 'Hidrate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Water Bottle, Hydration, Consumer Hardware, and Wearables.


  Hidrate''s developer surface includes support and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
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
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hidrate/hidrate-2026-08-07T170124.png
security:
- kind: domain-security
  name: Hidrate Domain Security
  slug: hidrate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hidrate
tags:
- Company
- Smart Water Bottle
- Hydration
- Consumer Hardware
- Wearables
- Health and Fitness
- Bluetooth
- IoT
- E-Commerce
- Shopify
website: https://hidratespark.com/
---
