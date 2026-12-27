---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 12
  name: Bunny.net Agentic Access
  operation_count: 126
  slug: bunny-net-agentic-access
  summary_line: 126 operations · 87 acting · 12 human-in-the-loop
api_count: 1
apis:
- description: REST API for managing account-level bunny.net resources - Pull Zones, Storage Zones, DNS Zones, Stream Video Libraries, statistics, billing, purge, API keys, and reference data (countries, regions).
  name: Bunny.net Core Platform API
  slug: core
- description: Endpoints for creating and configuring CDN Pull Zones - origin configuration, edge rules, hostnames, SSL certificates, cache settings, and security headers.
  name: Bunny.net Pull Zones API
  slug: pull-zones
- description: Endpoints for creating and managing edge Storage Zones, replication regions, and access keys used by the Edge Storage data-plane.
  name: Bunny.net Storage Zones API
  slug: storage-zones
- description: Object-storage data-plane API for uploading, downloading, listing, and deleting files inside a Storage Zone. Regional hosts are derived from the zone's primary region (e.g. ny.storage.bunnycdn.com, la
  name: Bunny.net Edge Storage API
  slug: edge-storage
- description: Endpoints for managing DNS zones and records on the Bunny.net DNS platform, including geo-steering and load-balancing record types.
  name: Bunny.net DNS API
  slug: dns
- description: Video streaming API for managing Video Libraries, videos, collections, captions, chapters, transcoding profiles, and DRM. Upload and playback are served via dedicated video.bunnycdn.com endpoints; lib
  name: Bunny.net Stream API
  slug: stream
- description: Signed HTTP POST webhooks delivered by Bunny Stream to the WebhookUrl configured on a Video Library whenever a video transitions to a new processing state (Queued, Processing, Encoding, Finished, Reso
  name: Bunny.net Stream Webhooks
  slug: stream-webhooks
- description: Security and WAF configuration API for Bunny Shield - managed rules, custom rules, bot detection, rate-limiting policies, and DDoS mitigation settings attached to Pull Zones.
  name: Bunny.net Shield API
  slug: shield
- description: 'Image and front-end optimisation service attached to Pull Zones - image resizing, format conversion (WebP/AVIF), quality controls, and automatic CSS/JS minification. Configured via Pull Zone settings '
  name: Bunny.net Optimizer
  slug: optimizer
- description: Edge-compute API for deploying and managing Bunny Edge Scripts - JavaScript/TypeScript functions that run on the Bunny.net edge network to mutate requests and responses, with associated routes, enviro
  name: Bunny.net Scripting / Edge Compute API
  slug: scripting
- description: Cache purge endpoints for invalidating cached content by URL, by Pull Zone, or by tag across the Bunny.net global edge network.
  name: Bunny.net Purge API
  slug: purge
- description: Endpoints returning bandwidth, request, status-code, and geographic traffic statistics for the account and per Pull Zone or Storage Zone.
  name: Bunny.net Statistics API
  slug: statistics
- description: Billing endpoints for retrieving account balance, monthly usage and invoices, and applying promo codes.
  name: Bunny.net Billing API
  slug: billing
- description: Endpoints for managing API keys (AccessKey) issued for the account.
  name: Bunny.net API Keys API
  slug: api-keys
- description: Reference endpoint returning the list of countries Bunny.net supports for geo-targeting in Pull Zone and DNS rules.
  name: Bunny.net Countries API
  slug: countries
- description: Reference endpoint returning the list of Bunny.net edge and storage regions for use in zone configuration.
  name: Bunny.net Regions API
  slug: regions
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The Countries API from Bunny.net — 1 operation(s) for countries.
  name: Bunny.net Countries API
  slug: bunny-net-countries-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The PullZones API from Bunny.net — 12 operation(s) for pullzones.
  name: Bunny.net PullZones API
  slug: bunny-net-pullzones-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The Purge API from Bunny.net — 1 operation(s) for purge.
  name: Bunny.net Purge API
  slug: bunny-net-purge-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The Statistics API from Bunny.net — 3 operation(s) for statistics.
  name: Bunny.net Statistics API
  slug: bunny-net-statistics-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The API Keys API from Bunny.net — 1 operation(s) for api keys.
  name: Bunny.net API Keys API
  slug: bunny-net-api-keys-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The DNS Zones API from Bunny.net — 6 operation(s) for dns zones.
  name: Bunny.net DNS Zones API
  slug: bunny-net-dns-zones-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The DNS Zone API from Bunny.net — 12 operation(s) for dns zone.
  name: Bunny.net DNS Zone API
  slug: bunny-net-dns-zone-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The Pull Zone API from Bunny.net — 24 operation(s) for pull zone.
  name: Bunny.net Pull Zone API
  slug: bunny-net-pull-zone-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  conformant_ops: 1
  description: The Region API from Bunny.net — 1 operation(s) for region.
  name: Bunny.net Region API
  slug: bunny-net-region-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The Search API from Bunny.net — 1 operation(s) for search.
  name: Bunny.net Search API
  slug: bunny-net-search-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The Storage Zone API from Bunny.net — 6 operation(s) for storage zone.
  name: Bunny.net Storage Zone API
  slug: bunny-net-storage-zone-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The Stream Video Library API from Bunny.net — 16 operation(s) for stream video library.
  name: Bunny.net Stream Video Library API
  slug: bunny-net-stream-video-library-api
- baseURL: https://api.bunny.net
  baseurl_source: declared
  description: The User API from Bunny.net — 2 operation(s) for user.
  name: Bunny.net User API
  slug: bunny-net-user-api
artifact_total: 86
asyncapis:
- description: AsyncAPI definition of the Bunny Stream webhook surface. Bunny Stream sends a signed HTTP POST callback to the `WebhookUrl` configured on a Video Library whenever the state of a video changes (upload,
  name: Bunny.net Stream Webhooks
  slug: bunny-net-stream-webhooks-asyncapi
- description: ''
  name: Bunny Net Webhooks
  slug: bunny-net-webhooks
collections:
- collection_type: open
  name: Bunny.net Core Platform APIKeys API
  slug: open-bunny-net-apikeys-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys Billing API
  slug: open-bunny-net-billing-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys Countries API
  slug: open-bunny-net-countries-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys DNSZones API
  slug: open-bunny-net-dnszones-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys PullZones API
  slug: open-bunny-net-pullzones-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys Purge API
  slug: open-bunny-net-purge-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys Regions API
  slug: open-bunny-net-regions-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys Statistics API
  slug: open-bunny-net-statistics-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys StorageZones API
  slug: open-bunny-net-storagezones-api
- collection_type: open
  name: Bunny.net Core Platform APIKeys Stream API
  slug: open-bunny-net-stream-api
- collection_type: open
  name: Bunny.net Core Platform API
  slug: open-bunny-net
common:
- group: start
  href: https://artifacts.apis.io/bunny-net/sandbox/bunny-net-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bunny-net-sandbox.yml
- group: operate
  title: ''
  type: Support
  url: https://support.bunny.net
- group: start
  title: ''
  type: SignUp
  url: https://dash.bunny.net/auth/register?pk_buttonlocation=hero&pk_buttonurl=homepage
- group: design
  href: https://artifacts.apis.io/bunny-net/rules/bunny-net-rules.yml
  title: ''
  type: Spectral
  url: rules/bunny-net-rules.yml
- group: design
  href: https://artifacts.apis.io/bunny-net/rules/bunny-net-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bunny-net-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bunny-net/json-ld/bunny-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bunny-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/bunny-net/vocabulary/bunny-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bunny-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bunny-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bunny-net/asyncapi/bunny-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bunny-net-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bunny-net/asyncapi/bunny-net-stream-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/bunny-net-stream-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/bunny-net/data-model/bunny-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bunny-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bunny-net/changelog/bunny-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bunny-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/bunny-net/conventions/bunny-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bunny-net-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bunny.net/
- group: design
  href: https://artifacts.apis.io/bunny-net/errors/bunny-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bunny-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bunny-net/conformance/bunny-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bunny-net-conformance.yml
- group: other
  href: https://artifacts.apis.io/bunny-net/overlays/bunny-net-region-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bunny-net-region-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bunny-net/llms/bunny-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bunny-net-llms.txt
- group: other
  href: https://artifacts.apis.io/bunny-net/a2a/bunny-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bunny-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bunny-net/well-known/bunny-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bunny-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/bunny-net/hosts/bunny-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bunny-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/bunny-net/integrations/bunny-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bunny-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bunny-net/vendors/bunny-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bunny-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/bunny-net/packages/bunny-net-packages.yml
  title: ''
  type: SDKs
  url: packages/bunny-net-packages.yml
- group: build
  href: https://artifacts.apis.io/bunny-net/packages/bunny-net-packages.yml
  title: ''
  type: Packages
  url: packages/bunny-net-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bunny.net/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bunny.net/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://bunny.net/docs/scripting/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://bunny.net/docs/api-reference/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://bunny.net/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/bunny-net/security/bunny-net-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bunny-net-trust-center.yml
- group: other
  href: https://artifacts.apis.io/bunny-net/vendor-facets/bunny-net-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/bunny-net-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/bunny-net/capabilities/bunny-net-capability-edges.yml
  title: Bunny.net Business Capability Map
  type: CapabilityMap
  url: capabilities/bunny-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bunny-net/agentic-access/bunny-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bunny-net-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bunny-net/security/bunny-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunny-net-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bunny-net/authentication/bunny-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bunny-net-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bunny.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bunny.net/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/BunnyWay
- group: operate
  title: ''
  type: Status
  url: https://status.bunny.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://bunny.net/pricing/
- group: commercial
  href: https://artifacts.apis.io/bunny-net/plans/bunny-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bunny-net-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bunny-net/rate-limits/bunny-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bunny-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bunny-net/finops/bunny-net-finops.yml
  title: ''
  type: FinOps
  url: finops/bunny-net-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.bunny.net/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://bunny.net/blog/
coverage:
  checked: '2026-12-07'
  detail: Provider documentation is public but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://bunny.net/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: 'Bunny.net is a content-delivery and edge platform offering a global CDN, edge storage, video streaming, DNS, image optimisation, edge scripting, and WAF / security shielding. The Bunny.net Core Platform REST API at api.bunny.net manages account-level resources - Pull Zones, Storage Zones, DNS Zones, Stream video libraries, statistics, billing, purge, API keys, and reference data (countries, regions). Product-specific data-plane APIs sit on dedicated hosts: Edge Storage at storage.bunnycdn.com, Stream uploads at video.bunnycdn.com, Shield (WAF), Optimizer, and the Scripting / Magic Containers edge-compute API. All APIs use the AccessKey header for authentication, with API keys issued from the bunny.net dashboard.'
finops:
- has_sources: false
  method: generated
  name: Bunny.net Finops
  primary_unit: ''
  service_category: API
  slug: bunny-net-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bunny-net.png
json_schemas:
- name: AddDnsRecordModel
  property_count: 21
  slug: bunny-net-add-dns-record-model
- name: CloseAccountRequestModel
  property_count: 2
  slug: bunny-net-close-account-request-model
- name: CloseAccountResponseModel
  property_count: 2
  slug: bunny-net-close-account-response-model
- name: CountryModel
  property_count: 7
  slug: bunny-net-country-model
- name: DnsRecordModel
  property_count: 25
  slug: bunny-net-dns-record-model
- name: DnsRecord
  property_count: 13
  slug: bunny-net-dns-record
- name: DnsZoneModel
  property_count: 16
  slug: bunny-net-dns-zone-model
- name: DnsZoneStatisticsModel
  property_count: 5
  slug: bunny-net-dns-zone-statistics-model
- name: EdgeRuleV2Model
  property_count: 11
  slug: bunny-net-edge-rule-v2-model
- name: GetUserAuditLogResponse
  property_count: 4
  slug: bunny-net-get-user-audit-log-response
- name: OptimizerStatisticsModel
  property_count: 8
  slug: bunny-net-optimizer-statistics-model
- name: PaginationListModelOfApiKeyModel
  property_count: 4
  slug: bunny-net-pagination-list-model-of-api-key-model
- name: PaginationListModelOfVideoLibraryModel
  property_count: 4
  slug: bunny-net-pagination-list-model-of-video-library-model
- name: PullZoneAddModel
  property_count: 143
  slug: bunny-net-pull-zone-add-model
- name: PullZoneModel
  property_count: 162
  slug: bunny-net-pull-zone-model
- name: PullZoneSettingsModel
  property_count: 142
  slug: bunny-net-pull-zone-settings-model
- name: RegionModel
  property_count: 9
  slug: bunny-net-region-model
- name: RemoveBlockedReferrerRequestModel
  property_count: 1
  slug: bunny-net-remove-blocked-referrer-request-model
- name: SafeHopStatisticsModel
  property_count: 4
  slug: bunny-net-safe-hop-statistics-model
- name: SearchResultsModel
  property_count: 5
  slug: bunny-net-search-results-model
- name: StatisticsModel
  property_count: 19
  slug: bunny-net-statistics-model
- name: StorageZoneModelAdd
  property_count: 5
  slug: bunny-net-storage-zone-model-add
- name: StorageZoneModel
  property_count: 20
  slug: bunny-net-storage-zone-model
- name: StorageZoneSettingsModel
  property_count: 4
  slug: bunny-net-storage-zone-settings-model
- name: StorageZoneStatisticsModel
  property_count: 2
  slug: bunny-net-storage-zone-statistics-model
- name: UpdateDnsRecordModel
  property_count: 22
  slug: bunny-net-update-dns-record-model
- name: UpdateDnsZoneModel
  property_count: 8
  slug: bunny-net-update-dns-zone-model
- name: VideoLibraryCreateModel
  property_count: 3
  slug: bunny-net-video-library-create-model
- name: VideoLibraryModel
  property_count: 78
  slug: bunny-net-video-library-model
- name: VideoLibraryTranscriptionStatisticsModel
  property_count: 2
  slug: bunny-net-video-library-transcription-statistics-model
- name: VideoLibraryUpdateModel
  property_count: 59
  slug: bunny-net-video-library-update-model
- name: ZoneAvailabilityRequestModel
  property_count: 1
  slug: bunny-net-zone-availability-request-model
jsonld:
- class_count: 95
  name: Bunny Net Context
  property_count: 423
  slug: bunny-net-context
layout: provider
modified: '2026-05-30'
name: Bunny.net
nav: Providers
network: true
overview: 'Bunny.net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Stream Webhooks, Countries API, PullZones API, and 26 more. Tagged areas include CDN, Edge, Video, Storage, and DNS.


  The Bunny.net catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Bunny.net''s developer surface includes sandbox, support, signup flow, changelog, getting-started guide, API reference, authentication, and 39 more developer resources.'
plans:
- name: Bunny.net Plans Pricing
  plan_count: 9
  slug: bunny-net-plans-pricing
- name: Bunny.net Price Estimates
  plan_count: 0
  slug: bunny-net-price-estimates
random_paper: 8
rate_limits:
- limit_count: 2
  name: Bunny.net Rate Limits
  slug: bunny-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: Bunny.net — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 2
  slug: bunny-net-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Bunny.net API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 5
  slug: bunny-net-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.31
  coverage:
    artifact_dirs: 38
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 66.7
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 84.6
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bunny-net/bunny-net-2026-06-20T173805.png
security:
- kind: authentication
  name: Bunny.net Authentication
  slug: bunny-net-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bunny.net Domain Security
  slug: bunny-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bunny.net Trust Center
  slug: bunny-net-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 1
skills:
- name: pullzone-add
  slug: bunny-net-pullzone-add
  url: https://artifacts.apis.io/bunny-net/skills/bunny-net-pullzone-add.md
slug: bunny-net
tags:
- CDN
- Edge
- Video
- Storage
- DNS
- WAF
- Edge Compute
- Image Optimization
website: https://bunny.net/
---
