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
    agentic_access: false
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
    openapi_examples: partial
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
  score: 26.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.worldlabs.ai
  baseurl_source: spec
  description: The credits API from World Labs — 1 operation(s) for credits.
  name: World Labs Credits API
  slug: world-labs-credits-api
- baseURL: https://api.worldlabs.ai
  baseurl_source: spec
  description: The Marble API from World Labs — 8 operation(s) for marble.
  name: World Labs Marble API
  slug: world-labs-marble-api
artifact_total: 9
collections:
- collection_type: open
  name: Marble Public API v1 credits API
  slug: open-world-labs-credits-api
- collection_type: open
  name: Public API v1 credits Marble API
  slug: open-world-labs-marble-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.worldlabs.ai/blog
- group: agent
  href: https://artifacts.apis.io/world-labs/skills/world-labs-marble-developer-api.md
  title: ''
  type: AgentSkill
  url: skills/world-labs-marble-developer-api.md
- group: agent
  href: https://artifacts.apis.io/world-labs/mcp/world-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/world-labs-mcp.yml
- group: other
  href: https://artifacts.apis.io/world-labs/overlays/world-labs-marble-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/world-labs-marble-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/world-labs/security/world-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/world-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/world-labs/security/world-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/world-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/world-labs/authentication/world-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/world-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://worldlabs.ai
created: '2026-07-17'
description: 'World Labs is a company surfaced as a portfolio company of sv-angel and added to the API Evangelist network as a stub for enrichment. Sector: ai. This profile is a lead awaiting the enrichment pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/world-labs.png
layout: provider
modified: '2026-10-06'
name: World Labs
nav: Providers
network: true
overview: 'World Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Credits API and Marble API. Tagged areas include Company and Artificial Intelligence.


  The World Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  World Labs'' developer surface includes engineering blog, authentication, and 6 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: World Labs API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 7
  slug: world-labs-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 59.4
    developer_ergonomics: 20.2
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 26.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/world-labs/world-labs-2026-10-11T193546.png
security:
- kind: authentication
  name: World Labs Authentication
  slug: world-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: World Labs Domain Security
  slug: world-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: World Labs Vulnerability Disclosure
  slug: world-labs-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: marble-developer-api
  slug: world-labs-marble-developer-api
  url: https://artifacts.apis.io/world-labs/skills/world-labs-marble-developer-api.md
slug: world-labs
tags:
- Company
- Artificial Intelligence
website: https://worldlabs.ai
---
