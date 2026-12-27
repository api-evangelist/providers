---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/eino/plans/eino-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eino-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://eino.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eino.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.eino.ai/knowledge-base/quickstart
- group: agent
  href: https://artifacts.apis.io/eino/llms/eino-llms.txt
  title: eino Knowledge Base llms.txt
  type: LLMsTxt
  url: llms/eino-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://eino.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://eino.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://eino.ai/get-started
- group: start
  title: ''
  type: Login
  url: https://app.eino.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eino.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eino.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@eino.ai
- group: auth
  href: https://artifacts.apis.io/eino/security/eino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eino-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/eino/terms/eino-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eino-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eino/privacy/eino-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eino-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eino/eligibility/eino-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eino-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eino/data-license/eino-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eino-data-license.yml
created: '2026-07-17'
description: EINO (eino.ai) is an AI-native platform for designing, simulating, validating, and monitoring wireless networks — Wi-Fi, Cellular, DAS, Fixed Wireless, LoRa, IoT, and 5G/LTE. It builds connectivity digital twins that let network providers, systems integrators, and enterprises automate network design (cutting multi-day design cycles to minutes) and run 24/7 agentic monitoring with real-time anomaly detection and root-cause analysis. Founded in 2018 and headquartered in New York City, EINO is backed by 500 Global and Techstars. The company exposes a SaaS web application and a product knowledge base rather than a public developer API.
image: https://cdn.prod.website-files.com/699f0f742cb5193877c003a3/69a5a201af4f89e038a62e44_og2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.eino.ai over HTTP.
  name: EINO MCP Server
  slug: eino
modified: '2026-07-19'
name: EINO
nav: Providers
network: true
overview: 'EINO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wireless, Networking, Digital Twin, and Network Design.


  EINO''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: EINO Plans Pricing
  plan_count: 3
  slug: eino-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eino/eino-2026-07-25T213018.png
security:
- kind: domain-security
  name: EINO Domain Security
  slug: eino-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eino
tags:
- Company
- Wireless
- Networking
- Digital Twin
- Network Design
- Network Monitoring
- Connectivity
- Artificial Intelligence
- 5G
- IoT
- Telecommunications
website: https://eino.ai
---
