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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/junaai/security/junaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/junaai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/junaai/llms/junaai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/junaai-llms.txt
- group: company
  title: ''
  type: Website
  url: https://juna.ai
- group: company
  title: ''
  type: About
  url: https://juna.ai/about
- group: company
  title: ''
  type: Blog
  url: https://juna.ai/resources
- group: operate
  title: ''
  type: Support
  url: https://juna.ai/get-in-touch
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://juna.ai/privacy
- group: company
  title: ''
  type: Careers
  url: https://juna-ai.jobs.personio.de/?language=en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juna-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@juna-ai-berlin
- group: other
  href: https://artifacts.apis.io/junaai/privacy/junaai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/junaai-privacy-policy.yml
created: '2026-07-17'
description: Juna.ai is a Berlin-based industrial AI company building an Agentic Factory OS — a platform of autonomous AI agents that plan, steer, and continuously improve complex industrial production processes. Its agents ingest live plant data through integrations with existing IT/OT systems (SAP, Siemens, AVEVA, PI Server, Snowflake), model assets and processes into a Factory Graph and Knowledge Graph, detect anomalies, run root-cause analysis, generate reports, and recommend or execute control actions 24/7 with human-in-the-loop oversight and full traceability. Juna targets heavy and process industries including chemicals, cement, pulp & paper, glass, food & beverage, pharma, consumer goods, and industrial manufacturing, focused on maximizing output, quality, energy efficiency, and sustainability. The company is backed by Kleiner Perkins, Norrsken VC, and John Doerr. Juna delivers integration through enterprise engagements and does not currently publish a public developer API, SDK,
  or documentation portal.
image: https://juna.ai/media/pages/home/51adc03f8f-1771978926/junaai-1200x630-crop.jpg
layout: provider
modified: '2026-07-19'
name: Juna.ai
nav: Providers
network: true
overview: 'Juna.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Industrial AI, Manufacturing, and AI Agents.


  Juna.ai''s developer surface includes engineering blog, support, YouTube channel, and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.2
      score: 4.7
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/junaai/junaai-2026-07-25T223318.png
security:
- kind: domain-security
  name: Juna.ai Domain Security
  slug: junaai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: junaai
tags:
- Company
- Artificial Intelligence
- Industrial AI
- Manufacturing
- AI Agents
- Process Control
- Energy Efficiency
- Sustainability
- Enterprise
website: https://juna.ai
---
