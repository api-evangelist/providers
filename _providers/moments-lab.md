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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 2
  name: Moments Lab Agentic Access
  operation_count: 53
  slug: moments-lab-agentic-access
  summary_line: 53 operations · 28 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The BYOS Credential API from Moments Lab — 2 operation(s) for byos credential.
  name: Moments Lab BYOS Credential API
  slug: moments-lab-byos-credential-api
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The Event API from Moments Lab — 2 operation(s) for event.
  name: Moments Lab Event API
  slug: moments-lab-event-api
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The Just Index API from Moments Lab — 2 operation(s) for just index.
  name: Moments Lab Just Index API
  slug: moments-lab-just-index-api
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The Live recording API from Moments Lab — 5 operation(s) for live recording.
  name: Moments Lab Live recording API
  slug: moments-lab-live-recording-api
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The Media API from Moments Lab — 16 operation(s) for media.
  name: Moments Lab Media API
  slug: moments-lab-media-api
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The MediaHub API from Moments Lab — 2 operation(s) for mediahub.
  name: Moments Lab Media Hub API
  slug: moments-lab-mediahub-api
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The MediaMetadata API from Moments Lab — 2 operation(s) for mediametadata.
  name: Moments Lab Media Metadata API
  slug: moments-lab-mediametadata-api
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The Organisation API from Moments Lab — 2 operation(s) for organisation.
  name: Moments Lab Organisation API
  slug: moments-lab-organisation-api
- baseURL: https://api.momentslab.io
  baseurl_source: declared
  description: The Program API from Moments Lab — 3 operation(s) for program.
  name: Moments Lab Program API
  slug: moments-lab-program-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/moments-lab/capabilities/moments-lab-capability-edges.yml
  title: Moments Lab Business Capability Map
  type: CapabilityMap
  url: capabilities/moments-lab-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moments-lab/agentic-access/moments-lab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moments-lab-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/moments-lab/rules/moments-lab-rules.yml
  title: ''
  type: Spectral
  url: rules/moments-lab-rules.yml
- group: design
  href: https://artifacts.apis.io/moments-lab/json-ld/moments-lab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moments-lab-context.jsonld
- group: design
  href: https://artifacts.apis.io/moments-lab/vocabulary/moments-lab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moments-lab-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/moments-lab/data-model/moments-lab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moments-lab-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.momentslab.com/
- group: design
  href: https://artifacts.apis.io/moments-lab/errors/moments-lab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moments-lab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moments-lab/conformance/moments-lab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moments-lab-conformance.yml
- group: auth
  href: https://artifacts.apis.io/moments-lab/well-known/moments-lab-helpcenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moments-lab-helpcenter-security.txt
- group: agent
  href: https://artifacts.apis.io/moments-lab/well-known/moments-lab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moments-lab-well-known.yml
- group: other
  href: https://artifacts.apis.io/moments-lab/hosts/moments-lab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moments-lab-hosts.yml
- group: other
  href: https://artifacts.apis.io/moments-lab/vendors/moments-lab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moments-lab-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moments-lab/authentication/moments-lab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moments-lab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moments-lab/security/moments-lab-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moments-lab-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moments-lab/security/moments-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moments-lab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://momentslab.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.momentslab.io/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://www.momentslab.com/products/api
- group: company
  title: ''
  type: Blog
  url: https://www.momentslab.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.momentslab.com/general/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.momentslab.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/momentslab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/10454710/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.momentslab.com/general/legal
created: '2026-11-24'
description: Moments Lab (formerly Newsbridge) is a Paris-based AI company whose multimodal indexing technology, MXT, analyzes and indexes large video libraries for media, sports and brand organizations to solve content discovery and unlock new revenue. Its Public API exposes MXT indexing, search and media management over REST at api.momentslab.io.
image: https://cdn.prod.website-files.com/65e09abf952724557f01dd94/6a45074ecd6eb15ed4f1150d_Open%20Graph%20.png
json_schemas:
- name: CreationRecordingRequest
  property_count: 8
  slug: moments-lab-creation-recording-request
- name: IngestRequestJobResponse
  property_count: 6
  slug: moments-lab-ingest-request-job-response
- name: JustIndexRequest
  property_count: 11
  slug: moments-lab-just-index-request
- name: MediaHubRequest
  property_count: 11
  slug: moments-lab-media-hub-request
- name: Media
  property_count: 14
  slug: moments-lab-media
- name: MomentsAnalysis
  property_count: 7
  slug: moments-lab-moments-analysis
jsonld:
- class_count: 70
  name: Moments Lab Context
  property_count: 83
  slug: moments-lab-context
layout: provider
modified: '2026-11-24'
name: Moments Lab
nav: Providers
network: true
overview: 'Moments Lab publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including BYOS Credential API, Event API, Just Index API, and 6 more. Tagged areas include Company, Artificial Intelligence, Video, Media, and Video Indexing.


  The Moments Lab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moments Lab''s developer surface includes authentication, API reference, documentation, engineering blog, support, and 20 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Moments Lab API Rules
  rule_count: 48
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 5
  slug: moments-lab-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 43.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Moments Lab Authentication
  slug: moments-lab-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: Moments Lab Domain Security
  slug: moments-lab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Moments Lab Trust Center
  slug: moments-lab-trust-center
  summary_line: SOC 2
slug: moments-lab
tags:
- Company
- Artificial Intelligence
- Video
- Media
- Video Indexing
- Content Discovery
- Search
website: https://momentslab.com/
---
