---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 19
  human_in_the_loop: 3
  name: Anduril Industries Agentic Access
  operation_count: 29
  slug: anduril-agentic-access
  summary_line: 29 operations · 19 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: The Lattice SDK provides programmatic access to Anduril's Lattice platform so partners can publish entities, issue tasks to connected agents, and exchange binary objects across a shared mission data f
  name: Anduril Lattice SDK
  slug: lattice-sdk
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: Publish, query, override, and stream entities in the Lattice data fabric.
  name: Anduril Industries Entities API
  slug: anduril-entities-api
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: Upload, fetch, list, and delete distributed binary objects.
  name: Anduril Industries Objects API
  slug: anduril-objects-api
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: Create, update, query, cancel, and stream tasks; agent-side listen/stream endpoints.
  name: Anduril Industries Tasks API
  slug: anduril-tasks-api
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: Token issuance for client-credentials authentication.
  name: Anduril Industries O Auth API
  slug: anduril-oauth-api
- baseURL: https://developer.anduril.com
  baseurl_source: declared
  description: The video API from Anduril Industries — 4 operation(s) for video.
  name: Anduril Industries Video API
  slug: anduril-video-api
artifact_total: 20
collections:
- collection_type: open
  name: Anduril Lattice REST Entities API
  slug: open-anduril-entities-api
- collection_type: open
  name: Anduril Lattice REST Entities OAuth API
  slug: open-anduril-oauth-api
- collection_type: open
  name: Anduril Lattice REST Entities Objects API
  slug: open-anduril-objects-api
- collection_type: open
  name: Anduril Lattice REST Entities Tasks API
  slug: open-anduril-tasks-api
- collection_type: open
  name: Anduril Lattice REST API
  slug: open-anduril
common:
- group: other
  href: https://artifacts.apis.io/anduril/capabilities/anduril-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/anduril-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/anduril/plans/anduril-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anduril-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anduril/rate-limits/anduril-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anduril-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anduril/finops/anduril-finops.yml
  title: ''
  type: FinOps
  url: finops/anduril-finops.yml
- group: agent
  href: https://artifacts.apis.io/anduril/agentic-access/anduril-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anduril-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anduril/security/anduril-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anduril-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anduril/security/anduril-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anduril-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anduril/authentication/anduril-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anduril-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anduril/scopes/anduril-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anduril-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.anduril.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.anduril.com/
- group: other
  title: ''
  type: Lattice
  url: https://www.anduril.com/lattice/
- group: build
  title: ''
  type: LatticeSDK
  url: https://www.anduril.com/lattice/lattice-sdk/
- group: other
  title: ''
  type: Products
  url: https://www.anduril.com/hardware/
- group: company
  title: ''
  type: Careers
  url: https://www.anduril.com/careers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/anduril
- group: start
  title: ''
  type: SchemaRegistry
  url: https://buf.build/anduril/lattice-sdk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anduril-industries/
- group: company
  title: ''
  type: News
  url: https://www.anduril.com/article/
- group: company
  title: ''
  type: Blog
  url: https://www.anduril.com/feed.xml
created: '2026-05-23'
description: 'Anduril Industries builds AI-defined defense products that pair purpose-built hardware with the Lattice software platform to give operators a unified, machine-speed view of the battlespace. The company''s portfolio spans autonomous air, ground, and maritime systems (Ghost, Anvil, Bolt, ALTIUS, Dive-LD, Roadrunner) along with command-and-control software and counter-UAS systems. Lattice OS is the connective tissue: it ingests sensor and effector data across vendors and exposes it as a common data fabric for both Anduril operators and partner developers. A public Lattice Developer Portal and multi-language SDKs (Python, Go, Java, JavaScript) document the Entities, Tasks, and Objects APIs for partners integrating sensors, effectors, and mission applications. Access to live Lattice environments is partner-gated and subject to U.S. export controls (ITAR/EAR).'
finops:
- has_sources: false
  method: generated
  name: Anduril Industries Finops
  primary_unit: ''
  service_category: API
  slug: anduril-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anduril.png
layout: provider
modified: '2026-05-23'
name: Anduril Industries
nav: Providers
network: true
overview: 'Anduril Industries publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Entities API, Objects API, Tasks API, and 3 more. Tagged areas include Defense, Autonomy, Lattice, Command and Control, and C2.


  The Anduril Industries catalog on APIs.io includes 1 Spectral governance ruleset.


  Anduril Industries'' developer surface includes authentication, GitHub presence, product news, engineering blog, and 16 more developer resources.'
plans:
- name: Anduril Industries Plans Pricing
  plan_count: 1
  slug: anduril-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Anduril Industries Rate Limits
  slug: anduril-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Anduril Industries API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 11
  slug: anduril-rules
scopes:
- name: Anduril Industries Scopes
  scope_count: 0
  slug: anduril-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.8
    developer_ergonomics: 40.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 50.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anduril/anduril-2026-06-20T171951.png
security:
- kind: authentication
  name: Anduril Industries Authentication
  slug: anduril-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Anduril Industries Domain Security
  slug: anduril-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anduril Industries Vulnerability Disclosure
  slug: anduril-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: anduril
tags:
- Defense
- Autonomy
- Lattice
- Command and Control
- C2
- Sensors
- Effectors
- Counter-UAS
- Unmanned Systems
- Mission Software
- Edge AI
- ITAR
website: https://www.anduril.com/
---
