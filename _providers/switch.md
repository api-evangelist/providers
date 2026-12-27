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
- group: company
  title: ''
  type: Blog
  url: https://www.livekick.com/blog/
- group: auth
  href: https://artifacts.apis.io/switch/security/switch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livekick.com
created: '2026-07-17'
description: Switch (operating as Livekick at livekick.com) is a 500 Global-backed company running a virtual fitness and yoga SaaS platform. The Livekick Serve product lets movement teachers and wellness creators deliver live and on-demand classes, videos, courses, and programs to students and communities, with subscription billing and creator tooling to grow an online audience. The public surface is a consumer/creator web and mobile application backed by an internal Django REST API; as of this enrichment pass Livekick publishes no public developer program — no developer portal, documentation, OpenAPI specification, SDKs, MCP server, or security.txt (all /.well-known and /llms.txt paths return the single-page-app shell). This profile is therefore identity-only, enriched with a probed domain-security posture rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/switch.png
layout: provider
modified: '2026-10-06'
name: Switch
nav: Providers
network: true
overview: 'Switch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Yoga, Wellness, and Virtual Classes.


  Switch''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/switch/switch-2026-09-02T161424.png
security:
- kind: domain-security
  name: Switch Domain Security
  slug: switch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: switch
tags:
- Company
- Fitness
- Yoga
- Wellness
- Virtual Classes
- Creator Platform
- Software-as-a-Service
- Health
website: https://livekick.com
---
