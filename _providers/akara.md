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
  href: https://artifacts.apis.io/akara/security/akara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.akara.ai
- group: company
  title: ''
  type: Blog
  url: https://www.akara.ai/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.akara.ai/contact
- group: company
  title: ''
  type: Careers
  url: https://www.akara.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akara-ai/
- group: company
  title: ''
  type: Website
  url: https://akara.ai/
- group: company
  title: ''
  type: Blog
  url: https://akara.ai/blogs
created: '2026-07-17'
description: Akara is a healthcare automation company building AI-powered systems for the operating room and clinical environments. Its platform combines the Akara AI Sensor, a thermal-only computer-vision system that passively tracks surgical and procedure events without capturing identifiable patient data (named to TIME's Best Inventions list); the Akara AI Platform, which delivers real-time OR monitoring, automated alerts, interactive dashboards, analytics, and Clara, an AI chat assistant for exploring surgical data and optimizing scheduling; and the Akara UV Robot (Violet), a fully autonomous UV-C disinfection robot that generates 3D UV dose maps and disinfects occupied clinical spaces up to six times faster than manual cleaning. Akara is trusted by hospitals across Europe and the US. The company does not currently publish a public API or developer program; this profile tracks its identity and public web surface.
image: https://framerusercontent.com/assets/kBYzoVlzISkJAoLupwzm0qAQ.png
layout: provider
modified: '2026-07-17'
name: Akara
nav: Providers
network: true
overview: 'Akara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Robotics, Artificial Intelligence, and Operating Room.


  Akara''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.2
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akara/akara-2026-07-25T195502.png
security:
- kind: domain-security
  name: Akara Domain Security
  slug: akara-domain-security
  summary_line: TLSv1.3 · HSTS
slug: akara
tags:
- Company
- Healthcare
- Robotics
- Artificial Intelligence
- Operating Room
- Automation
- Disinfection
- Computer Vision
- Medical Technology
website: https://www.akara.ai
---
