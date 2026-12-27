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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Anonymous, hosted Model Context Protocol server published by Umbra on the Canopy documentation host. Exposes six tools that let an agent enumerate the Canopy OpenAPI specs, list and search endpoints, '
  name: Umbra Canopy Documentation MCP Server
  slug: docs-mcp
- baseURL: https://api.canopy.umbra.space/admin
  baseurl_source: contract
  description: The Client Credentials API from Umbra — 1 operation(s) for client credentials.
  name: Umbra Client Credentials API
  phrasing_intents:
  - id: get_token
    intent: Get the M2M client credentials
    question: Where do I find my organization's machine-to-machine client ID and secret?
  - id: rotate_token
    intent: Rotate the M2M client credentials
    question: How do I rotate the client ID and secret for our machine-to-machine app?
  - id: create_token
    intent: Create the M2M application
    question: How do I set up a machine-to-machine app for my organization?
  - id: delete_token
    intent: Delete the M2M application
    question: How do I delete the machine-to-machine app?
  phrasing_ops: 4
  slug: umbra-client-credentials-api
- baseURL: https://api.canopy.umbra.space/v2/stac
  baseurl_source: contract
  description: The Collections API from Umbra — 4 operation(s) for collections.
  name: Umbra Collections API
  phrasing_intents:
  - id: Get_Item_collections__collection_id__items__item_id__get
    intent: Get a single STAC item
    question: How do I fetch one item from a collection by its item ID?
  - id: Get_Collections_collections_get
    intent: List all collections
    question: What collections are available?
  - id: Get_Collection_collections__collection_id__get
    intent: Get a single collection
    question: How do I look up one collection's metadata?
  - id: Get_ItemCollection_collections__collection_id__items_get
    intent: List items in a collection
    question: How do I list every item in a collection?
  phrasing_ops: 4
  slug: umbra-collections-api
- baseURL: https://api.canopy.umbra.space/delivery
  baseurl_source: contract
  description: The CollectMetadata API from Umbra — 1 operation(s) for collectmetadata.
  name: Umbra Collect Metadata API
  phrasing_intents:
  - id: get_schema
    intent: Get the metadata collection schema
    question: What fields does Umbra collect for metadata?
  phrasing_ops: 1
  slug: umbra-collectmetadata-api
- baseURL: https://api.canopy.umbra.space/tasking
  baseurl_source: declared
  description: The Collects API from Umbra — 2 operation(s) for collects.
  name: Umbra Collects API
  phrasing_intents:
  - id: get_collect
    intent: Get a collect
    question: How do I look up one collect by id?
  - id: post_search_collects
    intent: Search collects
    question: How do I find collects that match a query?
  phrasing_ops: 2
  slug: umbra-collects-api
- baseURL: https://api.canopy.umbra.space/delivery
  baseurl_source: contract
  description: The DeliveryConfig API from Umbra — 3 operation(s) for deliveryconfig.
  name: Umbra Delivery Config API
  phrasing_intents:
  - id: list_delivery_configs
    intent: List delivery configurations
    question: What delivery configurations exist for my organization?
  - id: post_delivery_config
    intent: Create a delivery configuration
    question: How do I create a new delivery configuration for my organization?
  - id: delete_delivery_config
    intent: Delete a delivery configuration
    question: How do I delete a delivery configuration?
  - id: verify_delivery_config
    intent: Verify a delivery configuration
    question: How do I verify a delivery configuration?
  phrasing_ops: 4
  slug: umbra-deliveryconfig-api
- baseURL: https://api.canopy.umbra.space/tasking
  baseurl_source: declared
  description: The Feasibility API from Umbra — 2 operation(s) for feasibility.
  name: Umbra Feasibility API
  phrasing_intents:
  - id: create_feasibility
    intent: Request tasking feasibility
    question: Can I check whether a given tasking window is feasible before committing?
  - id: get_feasibility
    intent: Check a feasibility request
    question: Has my feasibility request finished, and what opportunities were found?
  phrasing_ops: 2
  slug: umbra-feasibility-api
- baseURL: https://api.canopy.umbra.space/admin
  baseurl_source: contract
  description: The Organizations API from Umbra — 2 operation(s) for organizations.
  name: Umbra Organizations API
  phrasing_intents:
  - id: get_organization_settings
    intent: Get my organization's settings
    question: What settings are configured for my organization?
  - id: list_all_product_constraints_for_logged_in_org
    intent: List product constraints for my organization
    question: Which products are constrained for my organization?
  phrasing_ops: 2
  slug: umbra-organizations-api
- baseURL: https://api.canopy.umbra.space/archive
  baseurl_source: contract
  description: The Preview API from Umbra — 1 operation(s) for preview.
  name: Umbra Preview API
  phrasing_intents:
  - id: get_thumbnail
    intent: Get a thumbnail for an archive
    question: Can I get a preview thumbnail for an archive?
  phrasing_ops: 1
  slug: umbra-preview-api
- baseURL: https://api.canopy.umbra.space/tiles
  baseurl_source: contract
  description: The Preview Image API from Umbra — 1 operation(s) for preview image.
  name: Umbra Preview Image API
  phrasing_intents:
  - id: preview_cog_preview_get
    intent: Preview a COG dataset
    question: Can I get a preview image of a COG dataset?
  phrasing_ops: 1
  slug: umbra-preview-image-api
- baseURL: https://api.canopy.umbra.space/admin
  baseurl_source: contract
  description: The Product Constraints API from Umbra — 1 operation(s) for product constraints.
  name: Umbra Product Constraints API
  phrasing_intents:
  - id: get_constraints_for_contract_or_org_default
    intent: Get product constraints for a contract or org
    question: What product constraints apply to a specific contract?
  phrasing_ops: 1
  slug: umbra-product-constraints-api
- baseURL: https://api.canopy.umbra.space/tasking
  baseurl_source: declared
  description: The Restricted Access Areas API from Umbra — 1 operation(s) for restricted access areas.
  name: Umbra Restricted Access Areas API
  phrasing_intents:
  - id: get_restricted_access_areas
    intent: List restricted access areas
    question: Where is tasking disallowed for my organization?
  phrasing_ops: 1
  slug: umbra-restricted-access-areas-api
- baseURL: https://api.canopy.umbra.space/v2/stac
  baseurl_source: contract
  description: The Search API from Umbra — 2 operation(s) for search.
  name: Umbra Search API
  phrasing_intents:
  - id: Landing_Page__get
    intent: Open the Umbra Landing Page
    question: Where is the Umbra search landing page?
  - id: Search_search_post
    intent: Search STAC items with a POST request
    question: How do I search STAC items with a full POST search instead of a simple URL query?
  - id: Search_search_get
    intent: Search STAC items with simple filtering
    question: How do I find satellite imagery for a bounding box with the simple search?
  phrasing_ops: 3
  slug: umbra-search-api
- baseURL: https://api.canopy.umbra.space/tasking
  baseurl_source: declared
  description: The Tasks API from Umbra — 5 operation(s) for tasks.
  name: Umbra Tasks API
  phrasing_intents:
  - id: create_task
    intent: Create a task for a contract window
    question: How do I create a task that must be submitted within a specific time window?
  - id: cancel_task
    intent: Cancel a submitted task
    question: Can I cancel a task that has already been submitted?
  - id: get_task
    intent: Get a task's status
    question: Has my submitted task been accepted yet?
  - id: post_search_tasks
    intent: Search tasks
    question: Which tasks match a given search query?
  - id: create_archive_tasks
    intent: Archive tasks
    question: How do I archive tasks for a different contract?
  phrasing_ops: 5
  slug: umbra-tasks-api
- baseURL: https://api.canopy.umbra.space/archive
  baseurl_source: contract
  description: The Thumbnail API from Umbra — 1 operation(s) for thumbnail.
  name: Umbra Thumbnail API
  phrasing_intents:
  - id: get_thumbnail
    intent: Get a thumbnail for an archive
    question: Can I get a preview thumbnail for a STAC archive?
  phrasing_ops: 1
  slug: umbra-thumbnail-api
artifact_total: 38
collections:
- collection_type: open
  name: Admin Client Credentials API
  slug: open-umbra-client-credentials-api
- collection_type: open
  name: Umbra Collections API
  slug: open-umbra-collections-api
- collection_type: open
  name: Delivery Collect Metadata API
  slug: open-umbra-collectmetadata-api
- collection_type: open
  name: Tasking Collects API
  slug: open-umbra-collects-api
- collection_type: open
  name: Delivery Delivery Config API
  slug: open-umbra-deliveryconfig-api
- collection_type: open
  name: Tasking Feasibility API
  slug: open-umbra-feasibility-api
- collection_type: open
  name: Admin Organizations API
  slug: open-umbra-organizations-api
- collection_type: open
  name: Admin Product Constraints API
  slug: open-umbra-product-constraints-api
- collection_type: open
  name: Tasking Restricted Access Areas API
  slug: open-umbra-restricted-access-areas-api
- collection_type: open
  name: Umbra Search API
  slug: open-umbra-search-api
- collection_type: open
  name: Tasking Tasks API
  slug: open-umbra-tasks-api
- collection_type: open
  name: STAC Archive Thumbnail API
  slug: open-umbra-thumbnail-api
common:
- group: other
  href: https://artifacts.apis.io/umbra/capabilities/umbra-capability-edges.yml
  title: Umbra Business Capability Map
  type: CapabilityMap
  url: capabilities/umbra-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/umbra/plans/umbra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/umbra-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/umbra/overlays/umbra-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/umbra-admin-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://umbra.space/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.canopy.umbra.space/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.canopy.umbra.space/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.canopy.umbra.space/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.canopy.umbra.space/docs/task-lifecycle-tutorial
- group: operate
  title: ''
  type: Support
  url: https://help.umbra.space/
- group: company
  title: ''
  type: Blog
  url: https://umbra.space/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://umbra.space/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Umbra-Space
- group: commercial
  title: ''
  type: Pricing
  url: https://umbra.space/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://canopy.umbra.space/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://umbra.space/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://umbra.space/privacy-notice/
- group: other
  title: ''
  type: OpenData
  url: https://umbra.space/open-data/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.canopy.umbra.space/docs/changelog
- group: operate
  href: https://artifacts.apis.io/umbra/changelog/umbra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/umbra-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.canopy.umbra.space/docs/versioning-policy
- group: design
  href: https://artifacts.apis.io/umbra/lifecycle/umbra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/umbra-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/umbra/authentication/umbra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/umbra-authentication.yml
- group: auth
  href: https://artifacts.apis.io/umbra/scopes/umbra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/umbra-scopes.yml
- group: operate
  href: https://artifacts.apis.io/umbra/rate-limits/umbra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/umbra-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/umbra/sandbox/umbra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/umbra-sandbox.yml
- group: design
  href: https://artifacts.apis.io/umbra/conventions/umbra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/umbra-conventions.yml
- group: design
  href: https://artifacts.apis.io/umbra/errors/umbra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/umbra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/umbra/conformance/umbra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/umbra-conformance.yml
- group: design
  href: https://artifacts.apis.io/umbra/data-model/umbra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/umbra-data-model.yml
- group: build
  href: https://artifacts.apis.io/umbra/packages/umbra-packages.yml
  title: ''
  type: Packages
  url: packages/umbra-packages.yml
- group: agent
  href: https://artifacts.apis.io/umbra/well-known/umbra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/umbra-well-known.yml
- group: other
  href: https://artifacts.apis.io/umbra/well-known/umbra-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/umbra-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/umbra/llms/umbra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/umbra-llms.txt
- group: agent
  href: https://artifacts.apis.io/umbra/mcp/umbra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/umbra-mcp.yml
- group: build
  href: https://artifacts.apis.io/umbra/mcp/umbra-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/umbra-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/umbra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/umbra/security/umbra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/umbra-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/umbra/terms/umbra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/umbra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/umbra/privacy/umbra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/umbra-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/umbra/deprecation/umbra-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/umbra-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/umbra/eligibility/umbra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/umbra-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/umbra/data-license/umbra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/umbra-data-license.yml
created: '2026-08-05'
description: 'Umbra is an American space technology company operating a constellation of commercial synthetic aperture radar (SAR) satellites capable of sub-25cm resolution imaging, day or night and through cloud cover. Its Canopy platform gives customers self-service access to the constellation through both a web application and a public REST API: customers calculate tasking feasibility against targets of interest, submit Tasks to collect new imagery in Spotlight, Dwell or Scan imaging modes, track Task and Collect status through the full collection-downlink-processing-delivery lifecycle, search a STAC-compliant archive catalog of existing imagery, and configure direct data delivery into their own AWS S3 or Google Cloud Storage buckets. Umbra licenses its imagery under CC BY 4.0, publishes open pricing, and runs an open data program.'
finops:
- has_sources: true
  method: derived
  name: Umbra Finops
  primary_unit: 5x5km collection
  service_category: ''
  slug: umbra-finops
  template: false
image: https://umbra.space/wp-content/uploads/2025/10/cropped-site-identifier-logo_.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.canopy.umbra.space over HTTP; 6 tools listed.
  name: Umbra MCP Server
  slug: canopy-docs
modified: '2026-08-05'
name: Umbra
nav: Providers
network: true
overview: 'Umbra publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Client Credentials API, Collections API, Collect Metadata API, and 12 more. Tagged areas include Satellite Imagery, Synthetic Aperture Radar, Earth Observation, Geospatial, and Space.


  The Umbra catalog on APIs.io includes 1 Spectral governance ruleset.


  Umbra''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Umbra Plans Pricing
  plan_count: 7
  slug: umbra-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 6
  name: Umbra Rate Limits
  slug: umbra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Umbra API Rules
  rule_count: 52
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 12
  slug: umbra-rules
scopes:
- name: Umbra Scopes
  scope_count: 0
  slug: umbra-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.77
  coverage:
    artifact_dirs: 39
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 59.4
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/umbra/umbra-2026-08-17T082544.png
security:
- kind: authentication
  name: Umbra Authentication
  slug: umbra-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Umbra Domain Security
  slug: umbra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Configure and verify Umbra Canopy data delivery
  slug: umbra-configure-data-delivery
  url: https://artifacts.apis.io/umbra/skills/umbra-configure-data-delivery.md
- name: Search Umbra's SAR archive and retrieve imagery
  slug: umbra-search-archive-imagery
  url: https://artifacts.apis.io/umbra/skills/umbra-search-archive-imagery.md
- name: Task a new SAR collection with Umbra Canopy
  slug: umbra-task-new-collection
  url: https://artifacts.apis.io/umbra/skills/umbra-task-new-collection.md
slug: umbra
tags:
- Satellite Imagery
- Synthetic Aperture Radar
- Earth Observation
- Geospatial
- Space
- STAC
- Remote Sensing
- Tasking
- Defense and Intelligence
- Company
- Satellite
website: https://umbra.space/
---
