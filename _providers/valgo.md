---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Valgo Agentic Access
  operation_count: 14
  slug: valgo-agentic-access
  summary_line: 14 operations · 9 acting
api_count: 1
apis:
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Compute API from Valgo — 1 operation(s) for compute.
  name: Valgo Compute API
  slug: valgo-compute-api
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Compute Batch API from Valgo — 1 operation(s) for compute batch.
  name: Valgo Compute Batch API
  slug: valgo-compute-batch-api
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Compute Depot Route API from Valgo — 1 operation(s) for compute depot route.
  name: Valgo Compute Depot Route API
  slug: valgo-compute-depot-route-api
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Compute Route API from Valgo — 1 operation(s) for compute route.
  name: Valgo Compute Route API
  slug: valgo-compute-route-api
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Health API from Valgo — 1 operation(s) for health.
  name: Valgo Health API
  slug: valgo-health-api
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Manifest API from Valgo — 1 operation(s) for manifest.
  name: Valgo Manifest API
  slug: valgo-manifest-api
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Request Api Key API from Valgo — 1 operation(s) for request api key.
  name: Valgo Request Api Key API
  slug: valgo-request-api-key-api
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Filters API from Valgo — 1 operation(s) for filters.
  name: Valgo Filters API
  slug: valgo-filters-api
- baseURL: https://humanbaselines.com/v1
  baseurl_source: declared
  description: The Regions API from Valgo — 1 operation(s) for regions.
  name: Valgo Regions API
  slug: valgo-regions-api
artifact_total: 21
collections:
- collection_type: open
  name: Human Crash Baselines Compute API
  slug: open-valgo-compute-api
- collection_type: open
  name: Human Crash Baselines Compute Compute Batch API
  slug: open-valgo-compute-batch-api
- collection_type: open
  name: Human Crash Baselines Compute Compute Depot Route API
  slug: open-valgo-compute-depot-route-api
- collection_type: open
  name: Human Crash Baselines Compute Compute Route API
  slug: open-valgo-compute-route-api
- collection_type: open
  name: Human Crash Baselines Compute Health API
  slug: open-valgo-health-api
- collection_type: open
  name: Human Crash Baselines Compute Manifest API
  slug: open-valgo-manifest-api
- collection_type: open
  name: Human Crash Baselines Compute Request Api Key API
  slug: open-valgo-request-api-key-api
- collection_type: open
  name: Human Crash Baselines Compute v1 API
  slug: open-valgo-v1-api
common:
- group: other
  href: https://artifacts.apis.io/valgo/overlays/valgo-humanbaselines-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valgo-humanbaselines-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/valgo/agentic-access/valgo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valgo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/valgo/security/valgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valgo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/valgo/well-known/valgo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valgo-well-known.yml
- group: other
  href: https://artifacts.apis.io/valgo/well-known/valgo-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/valgo-robots.txt
- group: agent
  href: https://artifacts.apis.io/valgo/llms/valgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valgo-llms.txt
- group: build
  href: https://artifacts.apis.io/valgo/packages/valgo-packages.yml
  title: ''
  type: Packages
  url: packages/valgo-packages.yml
- group: build
  href: https://artifacts.apis.io/valgo/packages/valgo-packages.yml
  title: ''
  type: SDKs
  url: packages/valgo-packages.yml
- group: auth
  href: https://artifacts.apis.io/valgo/authentication/valgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valgo-authentication.yml
- group: design
  href: https://artifacts.apis.io/valgo/errors/valgo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valgo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valgo/conventions/valgo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/valgo-conventions.yml
- group: design
  href: https://artifacts.apis.io/valgo/conformance/valgo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valgo-conformance.yml
- group: design
  href: https://artifacts.apis.io/valgo/lifecycle/valgo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/valgo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/valgo/changelog/valgo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valgo-changelog.yml
- group: agent
  href: https://artifacts.apis.io/valgo/mcp/valgo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/valgo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valgo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://docs.humanbaselines.com/getting-started/api-access
- group: start
  title: ''
  type: SignUp
  url: https://docs.humanbaselines.com/getting-started/api-access
- group: company
  title: ''
  type: Website
  url: https://valgo.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/valgorithmic
- group: company
  title: ''
  type: Blog
  url: https://valgo.ai/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valgo.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valgo.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/valgo/terms/valgo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valgo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valgo/privacy/valgo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valgo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valgo/eligibility/valgo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valgo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/valgo/ai-preferences/valgo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/valgo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/valgo/data-license/valgo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/valgo-data-license.yml
created: '2026-07-17'
description: Valgo is a public benefit corporation building the risk quantification layer for physical AI - the insurance risk layer autonomous systems need. Insurers struggle to price autonomous trucks, robotaxis, and robots because the historical claims data does not exist, so Valgo builds probabilistic models of routes, tasks, and environments from the bottom up and outputs the simulated loss estimates insurers need to price coverage across validation, deployment, and insurance. Founded by Stanford safety-validation researchers and an actuary with over a decade of insurance leadership, Valgo is a Y Combinator W26 company backed by Floodgate and Menlo Ventures, and publishes research including human crash baselines for robotaxis and robotrucks.
image: https://valgo.ai/media/valgo-social-media.png
layout: provider
modified: '2026-07-21'
name: Valgo
nav: Providers
network: true
overview: 'Valgo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Compute API, Compute Batch API, Compute Depot Route API, and 6 more. Tagged areas include Company, Insurance, Risk Management, Autonomous Vehicles, and Robotics.


  The Valgo catalog on APIs.io includes 1 Spectral governance ruleset.


  Valgo''s developer surface includes authentication, changelog, support, signup flow, engineering blog, and 23 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Valgo API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: valgo-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 16.6
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.92
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 48.6
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/valgo/valgo-2026-09-02T165318.png
security:
- kind: authentication
  name: Valgo Authentication
  slug: valgo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Valgo Domain Security
  slug: valgo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: valgo
tags:
- Company
- Insurance
- Risk Management
- Autonomous Vehicles
- Robotics
- Artificial Intelligence
- Safety Validation
- Actuarial
website: https://valgo.ai
---
