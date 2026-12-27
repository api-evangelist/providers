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
api_count: 1
apis:
- description: Experimental labs API surface referenced on labs.iconicgames.io, but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  name: Iconic Labs API
  slug: iconic-labs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/iconic/hosts/iconic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iconic-hosts.yml
- group: other
  href: https://artifacts.apis.io/iconic/vendors/iconic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/iconic-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://iconicgames.io
- group: company
  title: ''
  type: Blog
  url: https://iconicgames.io/blog
- group: other
  title: ''
  type: Labs
  url: https://labs.iconicgames.io
- group: other
  title: The Oversight Bureau (Demo) on Steam
  type: Product
  url: https://store.steampowered.com/app/4005360/The_Oversight_Bureau__Demo/
- group: company
  title: ''
  type: Careers
  url: https://ats.rippling.com/en-GB/iconic/jobs
- group: other
  title: ''
  type: X
  url: https://x.com/iconicgamesio
- group: auth
  href: https://artifacts.apis.io/iconic/security/iconic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iconic-domain-security.yml
coverage:
  checked: '2026-12-19'
  detail: Labs page provides documentation but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://labs.iconicgames.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Iconic (Iconic Interactive) is an AI gaming studio building real-time AI systems for video games and interactive storytelling — "Digital Actor" technology that lets game characters listen, react, and evolve alongside the player by combining speech recognition, large language models, and text-to-speech into low-latency conversational performances. Founded by veterans of GTA, Forza, Just Cause, and Sleeping Dogs with AI researchers from Cambridge and Imperial College, the company is backed by Northzone. Its flagship title, The Oversight Bureau, ships a demo on Steam. Iconic operates a marketing site, a Labs surface, and a technical blog; it does not currently publish a public developer API, OpenAPI, or SDKs. This profile was surfaced as a Northzone portfolio company and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iconic.png
layout: provider
modified: '2026-07-19'
name: Iconic
nav: Providers
network: true
overview: 'Iconic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Gaming, Interactive Storytelling, and Generative AI.


  Iconic''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iconic/iconic-2026-07-25T222011.png
security:
- kind: domain-security
  name: Iconic Domain Security
  slug: iconic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iconic
tags:
- Company
- Artificial Intelligence
- Gaming
- Interactive Storytelling
- Generative AI
- Machine Learning
- Video Games
- Conversational AI
website: https://iconicgames.io
---
