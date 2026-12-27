---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: iStreamPlanet Agentic Access
  operation_count: 73
  slug: istreamplanet-agentic-access
  summary_line: 73 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Audit Operations for Organization API from iStreamPlanet — 1 operation(s) for audit operations for organization.
  name: iStreamPlanet Audit Operations for Organization API
  slug: istreamplanet-audit-operations-for-organization-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Available Sources API from iStreamPlanet — 2 operation(s) for available sources.
  name: iStreamPlanet Available Sources API
  slug: istreamplanet-available-sources-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Channel Operations for Organization API from iStreamPlanet — 12 operation(s) for channel operations for organization.
  name: iStreamPlanet Channel Operations for Organization API
  slug: istreamplanet-channel-operations-for-organization-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Channels API from iStreamPlanet — 1 operation(s) for channels.
  name: iStreamPlanet Channels API
  slug: istreamplanet-channels-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Channels for Organization API from iStreamPlanet — 4 operation(s) for channels for organization.
  name: iStreamPlanet Channels for Organization API
  slug: istreamplanet-channels-for-organization-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Deprecated Live2VOD API from iStreamPlanet — 8 operation(s) for deprecated live2vod.
  name: iStreamPlanet Deprecated Live2VOD API
  slug: istreamplanet-deprecated-live2vod-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Live2VOD for Organization API from iStreamPlanet — 26 operation(s) for live2vod for organization.
  name: iStreamPlanet Live2VOD for Organization API
  slug: istreamplanet-live2vod-for-organization-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Organizations API from iStreamPlanet — 1 operation(s) for organizations.
  name: iStreamPlanet Organizations API
  slug: istreamplanet-organizations-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Source Previews API from iStreamPlanet — 4 operation(s) for source previews.
  name: iStreamPlanet Source Previews API
  slug: istreamplanet-source-previews-api
- baseURL: https://api.istreamplanet.com
  baseurl_source: declared
  description: The Transcoder Telemetry API from iStreamPlanet — 5 operation(s) for transcoder telemetry.
  name: iStreamPlanet Transcoder Telemetry API
  slug: istreamplanet-transcoder-telemetry-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/istreamplanet/capabilities/istreamplanet-capability-edges.yml
  title: iStreamPlanet Business Capability Map
  type: CapabilityMap
  url: capabilities/istreamplanet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/istreamplanet/agentic-access/istreamplanet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/istreamplanet-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/istreamplanet/rules/istreamplanet-rules.yml
  title: ''
  type: Spectral
  url: rules/istreamplanet-rules.yml
- group: design
  href: https://artifacts.apis.io/istreamplanet/rules/istreamplanet-rest-api-lint-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/istreamplanet-rest-api-lint-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/istreamplanet/json-ld/istreamplanet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/istreamplanet-context.jsonld
- group: design
  href: https://artifacts.apis.io/istreamplanet/vocabulary/istreamplanet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/istreamplanet-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/istreamplanet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/istreamplanet/data-model/istreamplanet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/istreamplanet-data-model.yml
- group: build
  href: https://artifacts.apis.io/istreamplanet/cli/istreamplanet-cli.yml
  title: ''
  type: CLI
  url: cli/istreamplanet-cli.yml
- group: design
  href: https://artifacts.apis.io/istreamplanet/conventions/istreamplanet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/istreamplanet-conventions.yml
- group: operate
  href: https://artifacts.apis.io/istreamplanet/lifecycle/istreamplanet-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/istreamplanet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/istreamplanet/lifecycle/istreamplanet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/istreamplanet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/istreamplanet/errors/istreamplanet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/istreamplanet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/istreamplanet/conformance/istreamplanet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/istreamplanet-conformance.yml
- group: other
  href: https://artifacts.apis.io/istreamplanet/overlays/istreamplanet-aventus-channels-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/istreamplanet-aventus-channels-overlay.yaml
- group: other
  href: https://artifacts.apis.io/istreamplanet/hosts/istreamplanet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/istreamplanet-hosts.yml
- group: other
  href: https://artifacts.apis.io/istreamplanet/vendors/istreamplanet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/istreamplanet-vendors.yml
- group: build
  href: https://artifacts.apis.io/istreamplanet/packages/istreamplanet-packages.yml
  title: ''
  type: SDKs
  url: packages/istreamplanet-packages.yml
- group: build
  href: https://artifacts.apis.io/istreamplanet/packages/istreamplanet-packages.yml
  title: ''
  type: Packages
  url: packages/istreamplanet-packages.yml
- group: auth
  href: https://artifacts.apis.io/istreamplanet/scopes/istreamplanet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/istreamplanet-scopes.yml
- group: auth
  href: https://artifacts.apis.io/istreamplanet/authentication/istreamplanet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/istreamplanet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/istreamplanet/security/istreamplanet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/istreamplanet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.istreamplanet.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/istreamlabs/rest-api-lint/blob/98553242c3d8d4e64c628aa53ce33f9d27dde10b/isp-rules.yaml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/istreamlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/istreamplanet
created: '2026-10-09'
description: iStreamPlanet was a Las Vegas-based live video streaming company, founded in 2000, whose cloud-based Aventus live video workflow platform delivered live events and linear channels over the internet to multiple platforms and devices. Turner Broadcasting took a majority stake in 2015; the company later sat under WarnerMedia and then Warner Bros. Discovery, which shut it down in August 2023. Its open-source arm, iStreamPlanet Labs (github.com/istreamlabs), publishes Apache 2.0 projects including the rest-api-lint Spectral ruleset.
image: https://avatars.githubusercontent.com/u/30184888?v=4
json_schemas:
- name: ChannelCostReport
  property_count: 10
  slug: istreamplanet-channel-cost-report
- name: Channel
  property_count: 19
  slug: istreamplanet-channel
- name: ChannelTimelineEntry
  property_count: 7
  slug: istreamplanet-channel-timeline-entry
- name: DeprecatedGetClipResponseBody
  property_count: 9
  slug: istreamplanet-deprecated-get-clip-response-body
- name: DeprecatedGetProgramResponseBody
  property_count: 10
  slug: istreamplanet-deprecated-get-program-response-body
- name: DeprecatedGetProgramTimeResponseBody
  property_count: 4
  slug: istreamplanet-deprecated-get-program-time-response-body
- name: DeprecatedListClipsResponseBody
  property_count: 8
  slug: istreamplanet-deprecated-list-clips-response-body
- name: DeprecatedListVODsResponseBody
  property_count: 9
  slug: istreamplanet-deprecated-list-vods-response-body
- name: DeprecatedMakeMP4ResponseBody
  property_count: 2
  slug: istreamplanet-deprecated-make-mp4-response-body
- name: GenericSignal
  property_count: 10
  slug: istreamplanet-generic-signal
- name: GetChannelCostReportResponseBody
  property_count: 11
  slug: istreamplanet-get-channel-cost-report-response-body
- name: GetSourcePreviewStreamResponseBody
  property_count: 7
  slug: istreamplanet-get-source-preview-stream-response-body
- name: GetTaskResponseBody
  property_count: 16
  slug: istreamplanet-get-task-response-body
- name: ListContentSegmentHistoryResponseBody
  property_count: 2
  slug: istreamplanet-list-content-segment-history-response-body
- name: ListRawSCTEHistoryByChannelResponseBody
  property_count: 2
  slug: istreamplanet-list-raw-sctehistory-by-channel-response-body
- name: ListRawSCTEHistoryResponseBody
  property_count: 2
  slug: istreamplanet-list-raw-sctehistory-response-body
- name: OrgSummary
  property_count: 2
  slug: istreamplanet-org-summary
- name: PutChannelRequestBody
  property_count: 19
  slug: istreamplanet-put-channel-request-body
- name: Segment
  property_count: 8
  slug: istreamplanet-segment
- name: SourceDetail
  property_count: 4
  slug: istreamplanet-source-detail
- name: SourceSummary
  property_count: 3
  slug: istreamplanet-source-summary
- name: Summary
  property_count: 8
  slug: istreamplanet-summary
jsonld:
- class_count: 120
  name: Istreamplanet Context
  property_count: 313
  slug: istreamplanet-context
layout: provider
modified: '2026-10-09'
name: iStreamPlanet
nav: Providers
network: true
overview: 'iStreamPlanet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audit Operations for Organization API, Available Sources API, Channel Operations for Organization API, and 7 more. Tagged areas include Company, Video Streaming, Live Streaming, Media, and Cloud Video.


  The iStreamPlanet catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  iStreamPlanet''s developer surface includes CLI, authentication, and 24 more developer resources.'
plans:
- name: iStreamPlanet Plans Pricing
  plan_count: 0
  slug: istreamplanet-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: iStreamPlanet Rate Limits
  slug: istreamplanet-rate-limits
rules:
- authorship: provider
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: iStreamPlanet — rest api lint rules
  rule_count: 19
  severity_counts:
    error: 14
    hint: 0
    info: 0
    warn: 5
  slug: istreamplanet-rest-api-lint-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: iStreamPlanet API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: istreamplanet-rules
scopes:
- name: iStreamPlanet Scopes
  scope_count: 2
  slug: istreamplanet-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 46.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.61
  coverage:
    artifact_dirs: 32
    catalog_earned: 76.3
    catalog_earned_first_party: 18.0
    catalog_gap: 38.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 76.5
    contract_quality: 84.3
    developer_ergonomics: 39.0
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: iStreamPlanet Authentication
  slug: istreamplanet-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: iStreamPlanet Domain Security
  slug: istreamplanet-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: istreamplanet-ad-signaling
  slug: istreamplanet-ad-signaling
  url: https://artifacts.apis.io/istreamplanet/skills/istreamplanet-ad-signaling.md
- name: istreamplanet-channel-lifecycle
  slug: istreamplanet-channel-lifecycle
  url: https://artifacts.apis.io/istreamplanet/skills/istreamplanet-channel-lifecycle.md
- name: istreamplanet-live-to-vod-clip
  slug: istreamplanet-live-to-vod-clip
  url: https://artifacts.apis.io/istreamplanet/skills/istreamplanet-live-to-vod-clip.md
slug: istreamplanet
tags:
- Company
- Video Streaming
- Live Streaming
- Media
- Cloud Video
- Spectral
- API Governance
website: https://www.istreamplanet.com/
---
