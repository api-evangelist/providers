---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lexius/plans/lexius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexius-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lexius/security/lexius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lexius.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lexius.ai/price-calculator
- group: start
  title: ''
  type: SignUp
  url: https://www.lexius.ai/request-access
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lexius.ai/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.lexius.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lexiusss
- group: agent
  href: https://artifacts.apis.io/lexius/llms/lexius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexius-llms.txt
created: '2026-07-17'
description: Lexius is a Y Combinator-backed AI loss-prevention platform that turns a retailer's existing security cameras into proactive, revenue-protecting systems. It detects shoplifting in real time (concealment, product sweeping, known-offender entry), sends instant mobile alerts with video clips, and offers traceback search — natural-language search across every connected camera feed. Lexius also builds case files for law enforcement, flags known offenders chain-wide, and detects slip-and-fall events for liability protection. It connects to existing NVR/VMS systems from any brand, including Hikvision, Axis, Dahua, Hanwha, Bosch, Honeywell, Uniview, Lorex, LTS, Avigilon, and Genetec, and is typically deployed remotely in under 24 hours without replacing hardware. Lexius publishes no public developer API, SDK, or documentation surface as of this profile; it is delivered as a hosted dashboard plus camera/NVR integrations.
image: https://www.lexius.ai/opengraph.jpg
layout: provider
modified: '2026-07-19'
name: Lexius
nav: Providers
network: true
overview: 'Lexius is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Loss Prevention, Retail, Physical Security, and Computer Vision.


  Lexius'' developer surface includes pricing, signup flow, and 7 more developer resources.'
plans:
- name: Lexius Plans Pricing
  plan_count: 0
  slug: lexius-plans-pricing
random_paper: 26
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexius/lexius-2026-07-25T224959.png
security:
- kind: domain-security
  name: Lexius Domain Security
  slug: lexius-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lexius
tags:
- Company
- Loss Prevention
- Retail
- Physical Security
- Computer Vision
- Video Analytics
- Theft Detection
- Artificial Intelligence
- Retail Technology
website: https://www.lexius.ai/
---
