---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Vistar Media Agentic Access
  operation_count: 96
  slug: vistarmedia-agentic-access
  summary_line: 96 operations · 45 acting
api_count: 3
apis:
- baseURL: https://platform-api.vistarmedia.com/api/ssp/v1
  baseurl_source: declared
  description: A Bidder is a DSP where a campaign originated. You can use the Bidder APIs to resolve the `bidder_id` on a Creative to a human-readable name.
  name: Vistar Media Bidders API
  slug: vistarmedia-bidders-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: 'Campaigns are the individual line items that belong to an insertion order. You can apply targeting and associate creatives with campaigns. Each creative is associated with a single creative category. '
  name: Vistar Media Campaigns API
  slug: vistarmedia-campaigns-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: The Creative Instances API from Vistar Media, for creative instances.
  name: Vistar Media Creative Instances API
  slug: vistarmedia-creative-instances-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: The Flex Creatives API from Vistar Media, for flex creatives.
  name: Vistar Media Flex Creatives API
  slug: vistarmedia-flex-creatives-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: Insertion orders represent a contractual agreement between the buyer and the media owner. Each insertion order is associated with a single advertiser and contains one or more campaigns (line items). T
  name: Vistar Media Insertion Orders API
  slug: vistarmedia-insertion-orders-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: The Line Items API from Vistar Media, for line items.
  name: Vistar Media Line Items API
  slug: vistarmedia-line-items-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: The Orders API from Vistar Media, for orders.
  name: Vistar Media Orders API
  slug: vistarmedia-orders-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: The Publishers API from Vistar Media, for publishers.
  name: Vistar Media Publishers API
  slug: vistarmedia-publishers-api
- baseURL: https://platform-api.vistarmedia.com/api/ssp/v1
  baseurl_source: declared
  description: A Seat is buyer of a Campaign. You can use the Seat APIs to resolve the `seat_id` on a Creative to a human-readable name.
  name: Vistar Media Seats API
  slug: vistarmedia-seats-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: In Vistar’s DSP, you can add targeting to run your campaigns on different formats and locations of DOOH (digital out-of-home) inventory. You can layer multiple targeting options on your campaigns to r
  name: Vistar Media Targeting API
  slug: vistarmedia-targeting-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: The Venues API from Vistar Media, for venues.
  name: Vistar Media Venues API
  slug: vistarmedia-venues-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: An advertiser identifies the brand or organization associated with an insertion order or creative. Using this API, you can list and create advertisers. Advertisers in the Vistar DSP are global and sha
  name: Vistar Media Advertisers API
  slug: vistarmedia-advertisers-api
- baseURL: https://platform-api.vistarmedia.com/api/dsp/v1
  baseurl_source: declared
  description: Creatives are the images, videos, audio, and dynamic assets that make up your campaign. Using the DSP API, you can view creatives, update creative metadata, and associate existing creatives with campa
  name: Vistar Media Creatives API
  slug: vistarmedia-creatives-api
- baseURL: https://platform-api.vistarmedia.com/api/ssp/v1
  baseurl_source: declared
  description: A Network is a Media Owner's venue collection. You can use the Network APIs to list your Networks.
  name: Vistar Media Networks API
  slug: vistarmedia-networks-api
artifact_total: 44
common:
- group: agent
  href: https://artifacts.apis.io/vistarmedia/agentic-access/vistarmedia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vistarmedia-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vistarmedia/rate-limits/vistarmedia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vistarmedia-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vistarmedia/rules/vistarmedia-rules.yml
  title: ''
  type: Spectral
  url: rules/vistarmedia-rules.yml
- group: design
  href: https://artifacts.apis.io/vistarmedia/json-ld/vistarmedia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vistarmedia-context.jsonld
- group: design
  href: https://artifacts.apis.io/vistarmedia/vocabulary/vistarmedia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vistarmedia-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vistarmedia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vistarmedia/data-model/vistarmedia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vistarmedia-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vistarmedia/changelog/vistarmedia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vistarmedia-changelog.yml
- group: design
  href: https://artifacts.apis.io/vistarmedia/conventions/vistarmedia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vistarmedia-conventions.yml
- group: start
  href: https://artifacts.apis.io/vistarmedia/sandbox/vistarmedia-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vistarmedia-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/vistarmedia/authentication/vistarmedia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vistarmedia-authentication.yml
- group: design
  href: https://artifacts.apis.io/vistarmedia/lifecycle/vistarmedia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vistarmedia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vistarmedia/errors/vistarmedia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vistarmedia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vistarmedia/conformance/vistarmedia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vistarmedia-conformance.yml
- group: other
  href: https://artifacts.apis.io/vistarmedia/overlays/vistarmedia-dsp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vistarmedia-dsp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vistarmedia/llms/vistarmedia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vistarmedia-llms.txt
- group: other
  href: https://artifacts.apis.io/vistarmedia/a2a/vistarmedia-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vistarmedia-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vistarmedia/well-known/vistarmedia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vistarmedia-well-known.yml
- group: other
  href: https://artifacts.apis.io/vistarmedia/hosts/vistarmedia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vistarmedia-hosts.yml
- group: build
  href: https://artifacts.apis.io/vistarmedia/integrations/vistarmedia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vistarmedia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vistarmedia/vendors/vistarmedia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vistarmedia-vendors.yml
- group: build
  href: https://artifacts.apis.io/vistarmedia/packages/vistarmedia-packages.yml
  title: ''
  type: SDKs
  url: packages/vistarmedia-packages.yml
- group: build
  href: https://artifacts.apis.io/vistarmedia/packages/vistarmedia-packages.yml
  title: ''
  type: Packages
  url: packages/vistarmedia-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vistarmedia.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.vistarmedia.com/news
- group: docs
  title: ''
  type: APIReference
  url: https://developers.vistarmedia.com/manual_oas/ssp.md
- group: auth
  href: https://artifacts.apis.io/vistarmedia/security/vistarmedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vistarmedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vistarmedia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.vistarmedia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.vistarmedia.com/apis/setup-and-authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.vistarmedia.com/apis/dsp/get-started
- group: operate
  title: ''
  type: Support
  url: https://help.vistarmedia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vistarmedia.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vistarmedia
- group: start
  title: ''
  type: Login
  url: https://trafficking.vistarmedia.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vistarmedia.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.vistarmedia.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vistar-media
created: '2026-12-24'
description: Vistar Media is an out-of-home (OOH) and digital out-of-home (DOOH) advertising technology company. It runs a programmatic marketplace with a demand-side platform (DSP) for marketers and agencies, a supply-side platform (SSP) and ad server for media owners, plus traditional OOH planning (Adstruc), the Cortex enterprise operations platform, retail media and a DOOH creative studio. Its developer portal at developers.vistarmedia.com documents a DSP API and a Media Owner API.
image: https://developers.vistarmedia.com/assets/logo-horizontal-orange.7907ce64f525bd317fa9b58c2d74859649116603c1d8dbc9c6b34e81dc65c72d.9c1bb791.svg
json_schemas:
- name: api.dsp.v1.Campaign
  property_count: 20
  slug: vistarmedia-api-dsp-v1-campaign
- name: api.dsp.v1.Creative
  property_count: 16
  slug: vistarmedia-api-dsp-v1-creative
- name: api.dsp.v1.DSP.UpdateCampaignBody
  property_count: 10
  slug: vistarmedia-api-dsp-v1-dsp-update-campaign-body
- name: api.dsp.v1.DSP.UpdateInsertionOrderBody
  property_count: 6
  slug: vistarmedia-api-dsp-v1-dsp-update-insertion-order-body
- name: api.dsp.v1.InsertionOrder
  property_count: 13
  slug: vistarmedia-api-dsp-v1-insertion-order
- name: api.dsp.v1.Venue
  property_count: 10
  slug: vistarmedia-api-dsp-v1-venue
- name: api.ssp.inventory.external.v1.OrderManagementApiV1.CreateFlexLineItemBody
  property_count: 11
  slug: vistarmedia-api-ssp-inventory-external-v1-order-management-api-v1-create-flex-line-item-body
- name: api.ssp.inventory.external.v1.OrderManagementApiV1.UpdateFlexLineItemBody
  property_count: 11
  slug: vistarmedia-api-ssp-inventory-external-v1-order-management-api-v1-update-flex-line-item-body
- name: api.ssp.v1.Creative
  property_count: 15
  slug: vistarmedia-api-ssp-v1-creative
- name: api.ssp.v1.ListAdvertisersResponse
  property_count: 2
  slug: vistarmedia-api-ssp-v1-list-advertisers-response
- name: api.ssp.v1.ListCreativeCampaignsResponse
  property_count: 2
  slug: vistarmedia-api-ssp-v1-list-creative-campaigns-response
- name: api.ssp.v1.ListCreativeCategoriesResponse
  property_count: 2
  slug: vistarmedia-api-ssp-v1-list-creative-categories-response
- name: api.ssp.v1.ListCreativesResponse
  property_count: 2
  slug: vistarmedia-api-ssp-v1-list-creatives-response
- name: api.ssp.v1.ListNetworksResponse
  property_count: 2
  slug: vistarmedia-api-ssp-v1-list-networks-response
- name: ExternalApiCreatives.List.Response
  property_count: 3
  slug: vistarmedia-external-api-creatives-list-response
- name: ExternalApiLineItemCreatives.List.Response
  property_count: 3
  slug: vistarmedia-external-api-line-item-creatives-list-response
- name: LoopLineItem.LoopLineItemResponse
  property_count: 11
  slug: vistarmedia-loop-line-item-loop-line-item-response
- name: TakeoverLineItem.TakeoverLineItemResponse
  property_count: 9
  slug: vistarmedia-takeover-line-item-takeover-line-item-response
jsonld:
- class_count: 120
  name: Vistarmedia Context
  property_count: 148
  slug: vistarmedia-context
layout: provider
modified: '2026-12-24'
name: Vistar Media
nav: Providers
network: true
overview: 'Vistar Media publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Bidders API, Campaigns API, Creative Instances API, and 11 more. Tagged areas include Company, Advertising, Out-of-Home Advertising, Digital Out Of Home, and Programmatic Advertising.


  The Vistar Media catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vistar Media''s developer surface includes changelog, sandbox, authentication, API reference, documentation, getting-started guide, support, and 31 more developer resources.'
plans:
- name: Vistar Media Plans Pricing
  plan_count: 0
  slug: vistarmedia-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Vistar Media Rate Limits
  slug: vistarmedia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Vistar Media API Rules
  rule_count: 49
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 6
  slug: vistarmedia-rules
score:
  band: developing
  composite: 52.9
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
    base: 53.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.91
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 71.5
    discoverability: 80.4
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 71.4
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vistar Media Authentication
  slug: vistarmedia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vistar Media Domain Security
  slug: vistarmedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: dsp-discover-inventory
  slug: vistarmedia-dsp-discover-inventory
  url: https://artifacts.apis.io/vistarmedia/skills/vistarmedia-dsp-discover-inventory.md
- name: dsp-launch-campaign
  slug: vistarmedia-dsp-launch-campaign
  url: https://artifacts.apis.io/vistarmedia/skills/vistarmedia-dsp-launch-campaign.md
- name: om-book-loop-order
  slug: vistarmedia-om-book-loop-order
  url: https://artifacts.apis.io/vistarmedia/skills/vistarmedia-om-book-loop-order.md
- name: om-book-takeover-order
  slug: vistarmedia-om-book-takeover-order
  url: https://artifacts.apis.io/vistarmedia/skills/vistarmedia-om-book-takeover-order.md
- name: ssp-review-creatives
  slug: vistarmedia-ssp-review-creatives
  url: https://artifacts.apis.io/vistarmedia/skills/vistarmedia-ssp-review-creatives.md
slug: vistarmedia
tags:
- Company
- Advertising
- Out-of-Home Advertising
- Digital Out Of Home
- Programmatic Advertising
- DSP
- Supply Side Platform
- AdTech
website: https://www.vistarmedia.com/
---
