---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Dexterity Agentic Access
  operation_count: 8
  slug: dexterity-agentic-access
  summary_line: 8 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dexterity.ai/challenge/api
  baseurl_source: declared
  description: Start, place boxes in, stop and query the status of packing games.
  name: Dexterity Games API
  slug: dexterity-games-api
- baseURL: https://dexterity.ai/challenge/api
  baseurl_source: declared
  conformant_ops: 0
  description: Retrieve the public Foresight Packing Challenge leaderboard.
  name: Dexterity Leaderboard API
  slug: dexterity-leaderboard-api
- baseURL: https://dexterity.ai/challenge/api
  baseurl_source: declared
  description: List a player's games and update their public display name.
  name: Dexterity Players API
  slug: dexterity-players-api
- baseURL: https://dexterity.ai/challenge/api
  baseurl_source: declared
  conformant_ops: 0
  description: Service health and operational endpoints.
  name: Dexterity System API
  slug: dexterity-system-api
artifact_total: 58
collections:
- collection_type: open
  name: Dexterity Foresight Packing Challenge API
  slug: open-dexterity-foresight-packing-challenge
- collection_type: open
  name: Dexterity Foresight Packing Challenge Games API
  slug: open-dexterity-games-api
- collection_type: open
  name: Dexterity Foresight Packing Challenge Games Leaderboard API
  slug: open-dexterity-leaderboard-api
- collection_type: open
  name: Dexterity Foresight Packing Challenge Games Players API
  slug: open-dexterity-players-api
- collection_type: open
  name: Dexterity Foresight Packing Challenge Games System API
  slug: open-dexterity-system-api
common:
- group: agent
  href: https://artifacts.apis.io/dexterity/agentic-access/dexterity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dexterity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dexterity/security/dexterity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexterity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dexterity.ai
- group: other
  title: ''
  type: Platform
  url: https://www.dexterity.ai/platform
- group: other
  title: ''
  type: Foresight
  url: https://www.dexterity.ai/blog/foresight
- group: other
  title: ''
  type: Mech
  url: https://www.dexterity.ai/platform
- group: other
  title: ''
  type: Challenge
  url: https://dexterity.ai/challenge
- group: other
  title: ''
  type: TruckLoadingGame
  url: https://dexterity.ai/play
- group: company
  title: ''
  type: About
  url: https://www.dexterity.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.dexterity.ai/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.dexterity.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dexterity.ai/terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dexterityinc
- group: design
  href: https://artifacts.apis.io/dexterity/rules/dexterity-rules.yml
  title: ''
  type: SpectralRules
  url: rules/dexterity-rules.yml
- group: design
  href: https://artifacts.apis.io/dexterity/vocabulary/dexterity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dexterity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dexterity/json-ld/dexterity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dexterity-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/dexterity/plans/dexterity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dexterity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dexterity/rate-limits/dexterity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dexterity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dexterity/finops/dexterity-finops.yml
  title: ''
  type: FinOps
  url: finops/dexterity-finops.yml
- group: commercial
  href: https://artifacts.apis.io/dexterity/terms/dexterity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dexterity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dexterity/eligibility/dexterity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dexterity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dexterity/ai-preferences/dexterity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dexterity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dexterity/data-license/dexterity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dexterity-data-license.yml
created: '2026-05-24'
description: Dexterity is a Redwood City, California Physical AI company founded in 2017 by Samir Menon and a group of Stanford roboticists. It builds a full-stack industrial robotics platform that combines the Mech — a roving, dual-arm superhumanoid robot — with Foresight, an in-house world model trained on more than 100 million autonomous actions in production. Foresight orchestrates 68+ skill agents (packing, motion, actualization, trajectory, force-control) across the IRIS hardware abstraction layer to drive Kawasaki arms, HiWin motion components, and Dexterity's own mobile bases at sub-400ms decision latency with zero reported safety incidents. Customers include FedEx, UPS, Sagawa Express, Maersk, and VFC, and the company has raised more than 291M USD from Kleiner Perkins, Lightspeed Venture Partners, Obvious Ventures, Sumitomo Corporation, and B37 Ventures. Dexterity's commercial offering is enterprise Physical AI deployment (no self-service developer API), but it does run a public,
  research-grade REST API — the Foresight Packing Challenge — that exposes the bin-packing facet of Foresight as a programmable sequential placement game, with a 50,000 USD grand prize and participation restricted to .edu email holders.
examples:
- key_count: 2
  name: Dexterity Foresight Display Name Example
  slug: dexterity-foresight-display-name-example
- key_count: 2
  name: Dexterity Foresight Get Status Example
  slug: dexterity-foresight-get-status-example
- key_count: 2
  name: Dexterity Foresight Health Example
  slug: dexterity-foresight-health-example
- key_count: 2
  name: Dexterity Foresight Leaderboard Example
  slug: dexterity-foresight-leaderboard-example
- key_count: 2
  name: Dexterity Foresight My Games Example
  slug: dexterity-foresight-my-games-example
- key_count: 2
  name: Dexterity Foresight Place Box Example
  slug: dexterity-foresight-place-box-example
- key_count: 2
  name: Dexterity Foresight Start Game Example
  slug: dexterity-foresight-start-game-example
- key_count: 2
  name: Dexterity Foresight Stop Game Example
  slug: dexterity-foresight-stop-game-example
features:
- description: In-house world model trained on 100M+ autonomous actions for spatial reasoning, prediction, and dual-arm orchestration.
  name: Foresight World Model
- description: Specialized agents including Packing, Motion, Actualization, Trajectory, and Force-Control coordinated in real time.
  name: 68+ Autonomous Skill Agents
- description: Unified API enabling deployment of Physical AI across Kawasaki arms, HiWin motion components, and Dexterity-built mobile bases.
  name: IRIS Hardware Abstraction Layer
- description: Roving superhumanoid robot with two arms designed for industrial logistics tasks.
  name: Mech Dual-Arm Robot
- description: End-to-end perception-to-action loop under 400ms in production environments.
  name: Sub-400ms Decision Loop
- description: 100M+ autonomous decisions in production with no reported safety incidents to date.
  name: Zero Safety Incidents
- description: Public, research-grade REST API exposing the bin-packing facet of Foresight with a public leaderboard and 50,000 USD prize.
  name: Foresight Packing Challenge API
finops:
- has_sources: false
  method: generated
  name: Dexterity Finops
  primary_unit: ''
  service_category: PhysicalAI
  slug: dexterity-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dexterity.png
integrations:
- description: Partnership producing intelligent industrial robot arms for warehouse applications.
  name: Kawasaki Heavy Industries
- description: Precision motion control components integrated into Dexterity systems.
  name: HiWin
- description: GPU acceleration of Foresight via TensorRT and CUDA delivering a 17x speedup.
  name: NVIDIA
- description: Production deployment partner; Dexterity highlighted at FedEx Investor Day 2026.
  name: FedEx
- description: Production logistics deployment in Japan via partnership with Sumitomo Corporation.
  name: Sagawa Express
- description: Japan market partner and investor; led recent funding rounds.
  name: Sumitomo Corporation
- description: Enterprise customer deploying Dexterity robots in production logistics operations.
  name: UPS
- description: Global logistics customer running Dexterity systems.
  name: Maersk
- description: Enterprise customer.
  name: VFC
json_schemas:
- name: Box
  property_count: 3
  slug: dexterity-foresight-box
- name: Game
  property_count: 9
  slug: dexterity-foresight-game
- name: LeaderboardEntry
  property_count: 6
  slug: dexterity-foresight-leaderboard-entry
- name: PlacedBox
  property_count: 4
  slug: dexterity-foresight-placed-box
- name: TruckConfig
  property_count: 3
  slug: dexterity-foresight-truck-config
json_structures:
- name: Dexterity Foresight Game Structure
  property_count: 0
  slug: dexterity-foresight-game-structure
jsonld:
- class_count: 36
  name: Dexterity Context
  property_count: 2
  slug: dexterity-context
layout: provider
modified: '2026-05-24'
name: Dexterity
nav: Providers
network: true
overview: 'Dexterity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Games API, Leaderboard API, Players API, and 1 more. Tagged areas include Physical AI, Industrial Robotics, Robotics, Warehouse Automation, and Logistics.


  The Dexterity catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Dexterity''s developer surface includes engineering blog and 22 more developer resources.'
plans:
- name: Dexterity Plans Pricing
  plan_count: 2
  slug: dexterity-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Dexterity Rate Limits
  slug: dexterity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dexterity — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: dexterity-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Dexterity API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 3
  slug: dexterity-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.65
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 64.7
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dexterity/dexterity-2026-06-20T180009.png
security:
- kind: domain-security
  name: Dexterity Domain Security
  slug: dexterity-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: dexterity
solutions:
- description: End-to-end automation of trailer-, pallet-, and case-handling tasks in warehouse and parcel operations.
  name: Logistics Automation
- description: Dual-arm material handling on the manufacturing floor.
  name: Manufacturing Material Handling
- description: Loading and unloading cargo for air freight workflows.
  name: Air Cargo Handling
- description: Free research access for academic teams to a slice of Foresight via a public REST API and competition.
  name: Research Access (Foresight Packing Challenge)
tags:
- Physical AI
- Industrial Robotics
- Robotics
- Warehouse Automation
- Logistics
- Manufacturing
- World Model
- Foresight
- Mech
- Dual-Arm
- Truck Loading
- Palletizing
- Depalletizing
- Singulation
- Research API
- Packing Challenge
use_cases:
- description: Autonomous dual-arm loading of mixed-SKU boxes into truck trailers at the dock.
  name: Trailer Loading
- description: Autonomous depalletization and unloading of inbound trailers.
  name: Trailer Unloading
- description: Building stable pallets from heterogeneous case mixes.
  name: Palletizing
- description: Breaking down pallets into individual cases for downstream handling.
  name: Depalletizing
- description: Separating items from bulk flow into a single, oriented stream for sortation.
  name: Singulation
- description: Cargo loading and unloading for air freight operations.
  name: Aircraft Loading and Unloading
- description: Academic and industry research into sequential 3D bin packing using the public Foresight Packing Challenge API.
  name: Bin Packing Research
website: https://www.dexterity.ai
---
