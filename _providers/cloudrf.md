---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: CloudRF Agentic Access
  operation_count: 29
  slug: cloudrf-agentic-access
  summary_line: 29 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.cloudrf.com
  baseurl_source: spec
  description: Account-level resources such as metrics.
  name: CloudRF Account API
  slug: cloudrf-account-api
- baseURL: https://api.cloudrf.com
  baseurl_source: spec
  description: Analyse calculations including best-site, best-server, interference, merge, and signal location.
  name: CloudRF Analyse API
  slug: cloudrf-analyse-api
- baseURL: https://api.cloudrf.com
  baseurl_source: spec
  description: Create coverage, path, multipoint, mesh, and HF calculations.
  name: CloudRF Create API
  slug: cloudrf-create-api
- baseURL: https://api.cloudrf.com
  baseurl_source: spec
  description: Archive, export, clutter, and noise data management.
  name: CloudRF Manage API
  slug: cloudrf-manage-api
- baseURL: https://api.cloudrf.com
  baseurl_source: spec
  description: Satellite coverage modeling.
  name: CloudRF Satellite API
  slug: cloudrf-satellite-api
- baseURL: https://api.cloudrf.com
  baseurl_source: spec
  description: User and system templates.
  name: CloudRF Template API
  slug: cloudrf-template-api
- baseURL: https://api.cloudrf.com
  baseurl_source: declared
  description: This set of endpoints allows the user to interact with the 3D processing engine.
  name: CloudRF 3 D API
  slug: cloudrf-3-d-api
artifact_total: 23
collections:
- collection_type: open
  name: CloudRF 3D API
  slug: open-cloudrf-3d-api
- collection_type: open
  name: CloudRF 3D Account API
  slug: open-cloudrf-account-api
- collection_type: open
  name: CloudRF 3D Analyse API
  slug: open-cloudrf-analyse-api
- collection_type: open
  name: CloudRF 3D Create API
  slug: open-cloudrf-create-api
- collection_type: open
  name: CloudRF 3D Manage API
  slug: open-cloudrf-manage-api
- collection_type: open
  name: CloudRF 3D Satellite API
  slug: open-cloudrf-satellite-api
- collection_type: open
  name: CloudRF 3D Template API
  slug: open-cloudrf-template-api
- collection_type: open
  name: CloudRF API
  slug: open-cloudrf
common:
- group: commercial
  href: https://artifacts.apis.io/cloudrf/plans/cloudrf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudrf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudrf/rate-limits/cloudrf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudrf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudrf/finops/cloudrf-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudrf-finops.yml
- group: other
  href: https://artifacts.apis.io/cloudrf/capabilities/cloudrf-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cloudrf-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudrf/agentic-access/cloudrf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudrf-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudrf/security/cloudrf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudrf-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudrf/authentication/cloudrf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudrf-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudrf
- group: company
  title: ''
  type: Website
  url: https://cloudrf.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudrf.com/documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudrf.com/documentation/developer/
- group: docs
  title: ''
  type: APIReference
  url: https://cloudrf.com/documentation/developer/swagger-ui/
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/Cloud-RF/CloudRF-API-clients
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudrf.com/privacy
- group: docs
  href: https://artifacts.apis.io/cloudrf/openapi/_original/cloudrf-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/cloudrf-openapi.yml
- group: design
  href: https://artifacts.apis.io/cloudrf/json-ld/cloudrf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudrf-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudrf/rules/cloudrf-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudrf-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://cloudrf.com/feed/
- group: other
  href: https://artifacts.apis.io/cloudrf/privacy/cloudrf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudrf-privacy-policy.yml
created: '2024-07-02'
description: CloudRF is a radio frequency (RF) propagation, coverage modeling, and wireless network planning service. The HTTPS REST API at api.cloudrf.com offers point-to-multipoint coverage heatmaps, point-to-point path analysis, mesh networks, multisite, HF point-to-multipoint and point-to-point analysis, 3D coverage, satellite modeling, interference detection, geo-location of signals, archive and export of calculations, clutter and noise data management, account metrics, and reusable templates. Authentication is by API key passed as the `key` HTTP header.
finops:
- has_sources: false
  method: generated
  name: CloudRF Finops
  primary_unit: request
  service_category: API
  slug: cloudrf-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudrf.png
jsonld:
- class_count: 0
  name: Cloudrf Context
  property_count: 6
  slug: cloudrf-context
layout: provider
modified: '2026-05-19'
name: CloudRF
nav: Providers
network: true
overview: 'CloudRF publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analyse API, Create API, and 4 more. Tagged areas include Coverage Modeling, HF Propagation, Mesh Network, Radio Frequency, and RF.


  The CloudRF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CloudRF''s developer surface includes authentication, documentation, API reference, code examples, engineering blog, and 14 more developer resources.'
plans:
- name: CloudRF Plans Pricing
  plan_count: 3
  slug: cloudrf-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: CloudRF Rate Limits
  slug: cloudrf-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: CloudRF API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: cloudrf-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 11.4
    contract_quality: 61.1
    developer_ergonomics: 23.8
    discoverability: 71.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudrf/cloudrf-2026-06-20T174617.png
security:
- kind: authentication
  name: CloudRF Authentication
  slug: cloudrf-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CloudRF Domain Security
  slug: cloudrf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloudrf
tags:
- Coverage Modeling
- HF Propagation
- Mesh Network
- Radio Frequency
- RF
- Satellite
- Signal Analysis
- Telecommunications
- Wireless Planning
website: https://cloudrf.com/
---
