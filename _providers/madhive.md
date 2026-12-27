---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: MadHive Agentic Access
  operation_count: 77
  slug: madhive-agentic-access
  summary_line: 77 operations · 48 acting
api_count: 2
apis:
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The Ability to pause a campaign and all of its associated line items and creatives API from MadHive — 1 operation(s) for ability to pause a campaign and all of its associated line items and creatives.
  name: MadHive Ability to pause a campaign and all of its associated line items and creatives API
  phrasing_intents:
  - id: deactivateCampaignById
    intent: Pause a campaign and its line items and creatives
    question: How do I pause a campaign and all of its line items and creatives?
  phrasing_ops: 1
  slug: madhive-ability-to-pause-a-campaign-and-all-of-its-associated-line-items-and-creatives-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The Ability to pause a line item API from MadHive — 1 operation(s) for ability to pause a line item.
  name: MadHive Ability to pause a line item API
  phrasing_intents:
  - id: deactivateLineItemById
    intent: Pause a line item and its creatives
    question: How do I pause a line item and all of its creatives?
  phrasing_ops: 1
  slug: madhive-ability-to-pause-a-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The advertiser API from MadHive — 1 operation(s) for advertiser.
  name: MadHive Advertiser API
  phrasing_intents:
  - id: getAdvertisers
    intent: List advertisers in my org
    question: Which advertisers are in my organization?
  - id: createAdvertiser
    intent: Create an advertiser
    question: How do I add a new advertiser to my org?
  phrasing_ops: 2
  slug: madhive-advertiser-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The agency API from MadHive — 1 operation(s) for agency.
  name: MadHive Agency API
  phrasing_intents:
  - id: getAgencies
    intent: List advertising agencies
    question: Which advertising agencies exist in Madhive?
  - id: createAgency
    intent: Create an advertising agency
    question: How do I add a new agency to Madhive?
  phrasing_ops: 2
  slug: madhive-agency-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The all products API from MadHive — 1 operation(s) for all products.
  name: MadHive all products API
  phrasing_intents:
  - id: getProductsByOrg
    intent: List products and their IDs
    question: Which products and their IDs are available to my organization?
  phrasing_ops: 1
  slug: madhive-all-products-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The all publisher groups API from MadHive — 1 operation(s) for all publisher groups.
  name: MadHive all publisher groups API
  phrasing_intents:
  - id: getPublisherGroupsByOrg
    intent: List publisher groups
    question: Which publisher groups exist in my organization?
  phrasing_ops: 1
  slug: madhive-all-publisher-groups-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The all publishers API from MadHive — 1 operation(s) for all publishers.
  name: MadHive all publishers API
  phrasing_intents:
  - id: getPublishersByOrg
    intent: List publishers for a publisher group
    question: Which publishers can I use to build a publisher group?
  phrasing_ops: 1
  slug: madhive-all-publishers-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The archive a line item API from MadHive — 1 operation(s) for archive a line item.
  name: MadHive archive a line item API
  phrasing_intents:
  - id: deleteLineItemById
    intent: Archive a line item
    question: How do I archive a line item?
  phrasing_ops: 1
  slug: madhive-archive-a-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The audiences API from MadHive — 1 operation(s) for audiences.
  name: MadHive Audiences API
  phrasing_intents:
  - id: getAudiencesByOrg
    intent: List custom and standard audiences
    question: Which audiences exist in my organization?
  - id: createAudience
    intent: Create a custom audience
    question: How do I build a custom audience from segments?
  phrasing_ops: 2
  slug: madhive-audiences-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The campaign activation API from MadHive — 1 operation(s) for campaign activation.
  name: MadHive campaign activation API
  phrasing_intents:
  - id: activateCampaignById
    intent: Activate a campaign or line items
    question: How do I turn a campaign live?
  phrasing_ops: 1
  slug: madhive-campaign-activation-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The campaign API from MadHive — 1 operation(s) for campaign.
  name: MadHive Campaign API
  phrasing_intents:
  - id: getCampaignsByOrg
    intent: List campaigns and line items
    question: Which campaigns exist in my organization?
  - id: createCampaign
    intent: Create a campaign
    question: How do I create a new campaign for an advertiser?
  phrasing_ops: 2
  slug: madhive-campaign-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The campaign creatives API from MadHive — 1 operation(s) for campaign creatives.
  name: MadHive campaign creatives API
  phrasing_intents:
  - id: getCreativesByCampaignId
    intent: List creative flights for a campaign
    question: Which creative flights are running under a campaign?
  phrasing_ops: 1
  slug: madhive-campaign-creatives-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The campaign line items API from MadHive — 1 operation(s) for campaign line items.
  name: MadHive campaign line items API
  phrasing_intents:
  - id: getLineItemsByCampaignId
    intent: List line items in a campaign
    question: What line items are in a given campaign?
  phrasing_ops: 1
  slug: madhive-campaign-line-items-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The contextual segments API from MadHive — 1 operation(s) for contextual segments.
  name: MadHive contextual segments API
  phrasing_intents:
  - id: getContextualSegments
    intent: List contextual segments for targeting or avoidance
    question: Which contextual segments can I target or avoid in line items?
  phrasing_ops: 1
  slug: madhive-contextual-segments-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The create new line item API from MadHive — 1 operation(s) for create new line item.
  name: MadHive create new line item API
  phrasing_intents:
  - id: createLineItem
    intent: Create a line item with targeting
    question: How do I create a line item that targets specific audiences?
  phrasing_ops: 1
  slug: madhive-create-new-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The creative API from MadHive — 1 operation(s) for creative.
  name: MadHive Creative API
  phrasing_intents:
  - id: getCreatives
    intent: List creatives
    question: Which video and audio creatives are ready to serve?
  - id: createCreative
    intent: Upload a creative with a VAST URL
    question: How do I upload a video creative from a VAST URL?
  phrasing_ops: 2
  slug: madhive-creative-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The creative flight activation API from MadHive — 1 operation(s) for creative flight activation.
  name: MadHive creative flight activation API
  phrasing_intents:
  - id: activateCreativeById
    intent: Activate a creative flight on a line item
    question: How do I turn on a single creative flight for a line item?
  phrasing_ops: 1
  slug: madhive-creative-flight-activation-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The creative_line_item API from MadHive — 1 operation(s) for creative_line_item.
  name: MadHive Creative Line Item API
  phrasing_intents:
  - id: createCreativeLineItem
    intent: Assign a creative to a line item
    question: How do I attach a creative to a line item and set its flight dates?
  phrasing_ops: 1
  slug: madhive-creative-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The deactivate advertiser API from MadHive — 1 operation(s) for deactivate advertiser.
  name: MadHive deactivate advertiser API
  phrasing_intents:
  - id: deleteAdvertiserById
    intent: Archive an advertiser
    question: How do I archive an advertiser so it can't be added to new campaigns?
  phrasing_ops: 1
  slug: madhive-deactivate-advertiser-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The deactivate agency API from MadHive — 1 operation(s) for deactivate agency.
  name: MadHive deactivate agency API
  phrasing_intents:
  - id: deleteAgencyById
    intent: Archive an agency
    question: How do I archive an agency so it can't be added to campaigns?
  phrasing_ops: 1
  slug: madhive-deactivate-agency-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The deactivate audience API from MadHive — 1 operation(s) for deactivate audience.
  name: MadHive deactivate audience API
  phrasing_intents:
  - id: deleteAudienceById
    intent: Archive an audience
    question: How do I archive an audience so it can't be used in new line items?
  phrasing_ops: 1
  slug: madhive-deactivate-audience-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The deactivate campaign API from MadHive — 1 operation(s) for deactivate campaign.
  name: MadHive deactivate campaign API
  phrasing_intents:
  - id: deleteCampaignById
    intent: Archive a campaign
    question: How do I archive a campaign?
  phrasing_ops: 1
  slug: madhive-deactivate-campaign-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The deactivate creative API from MadHive — 1 operation(s) for deactivate creative.
  name: MadHive deactivate creative API
  phrasing_intents:
  - id: deleteCreativeById
    intent: Archive a creative
    question: How do I archive a creative so it can't be added to new line items?
  phrasing_ops: 1
  slug: madhive-deactivate-creative-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The deactivate creative line item API from MadHive — 1 operation(s) for deactivate creative line item.
  name: MadHive deactivate creative line item API
  phrasing_intents:
  - id: deleteCreativeLineItem
    intent: Pause a single creative flight on a line item
    question: How do I pause one creative flight on a line item?
  phrasing_ops: 1
  slug: madhive-deactivate-creative-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The deactivate publisher group API from MadHive — 1 operation(s) for deactivate publisher group.
  name: MadHive deactivate publisher group API
  phrasing_intents:
  - id: deletePublisherGroupById
    intent: Archive a publisher group
    question: How do I archive a publisher group so it can no longer be applied to line items?
  phrasing_ops: 1
  slug: madhive-deactivate-publisher-group-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The deactivate retargeting segment API from MadHive — 1 operation(s) for deactivate retargeting segment.
  name: MadHive deactivate retargeting segment API
  phrasing_intents:
  - id: deleteRetargetingSegmentById
    intent: Archive a retargeting segment
    question: How do I archive a retargeting segment so it can't be added to new line items?
  phrasing_ops: 1
  slug: madhive-deactivate-retargeting-segment-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The get_advertiser_by_id API from MadHive — 1 operation(s) for get_advertiser_by_id.
  name: MadHive Get Advertiser By ID API
  phrasing_intents:
  - id: getAdvertiserById
    intent: Look up an advertiser by ID
    question: How do I get the details of one advertiser?
  phrasing_ops: 1
  slug: madhive-get-advertiser-by-id-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The get_agency_by_id API from MadHive — 1 operation(s) for get_agency_by_id.
  name: MadHive Get Agency By ID API
  phrasing_intents:
  - id: getAgencyById
    intent: Look up an agency by ID
    question: How do I get an agency's name and external ID from its ID?
  phrasing_ops: 1
  slug: madhive-get-agency-by-id-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The get_audience_by_id API from MadHive — 1 operation(s) for get_audience_by_id.
  name: MadHive Get Audience By ID API
  phrasing_intents:
  - id: getAudienceById
    intent: Get an audience by ID
    question: How do I look up an audience by its ID?
  phrasing_ops: 1
  slug: madhive-get-audience-by-id-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The get_creative_by_id API from MadHive — 1 operation(s) for get_creative_by_id.
  name: MadHive Get Creative By ID API
  phrasing_intents:
  - id: getCreativeById
    intent: Get a creative by ID
    question: How do I fetch the details of one creative by its ID?
  phrasing_ops: 1
  slug: madhive-get-creative-by-id-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The get_pixel_by_id API from MadHive — 1 operation(s) for get_pixel_by_id.
  name: MadHive Get Pixel By ID API
  phrasing_intents:
  - id: getPixelById
    intent: Get a tracking pixel
    question: How do I look up a tracking pixel by its ID?
  phrasing_ops: 1
  slug: madhive-get-pixel-by-id-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The health API from MadHive — 1 operation(s) for health.
  name: MadHive Health API
  phrasing_intents:
  - id: getHealth
    intent: Check service health
    question: Is the MadHive service up and responding?
  phrasing_ops: 1
  slug: madhive-health-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The line item activation API from MadHive — 1 operation(s) for line item activation.
  name: MadHive line item activation API
  phrasing_intents:
  - id: postV1CampaignsByCidLineitemsByIdActivation
    intent: Activate a line item
    question: How do I turn a line item live?
  phrasing_ops: 1
  slug: madhive-line-item-activation-api
- baseURL: https://api2.madhive.com/mcp
  baseurl_source: contract
  description: Model Context Protocol JSON-RPC endpoints
  name: MadHive MCP Protocol API
  phrasing_intents:
  - id: mcpJsonRpc
    intent: Call MCP tools over JSON-RPC
    question: How do I discover the tools available in the MCP protocol?
  - id: mcpSse
    intent: Stream MCP protocol events
    question: How do I get real-time MCP protocol updates over Server-Sent Events?
  phrasing_ops: 2
  slug: madhive-mcp-protocol-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The media trust status API from MadHive — 1 operation(s) for media trust status.
  name: MadHive media trust status API
  phrasing_intents:
  - id: getCreativesMediaTrustStatus
    intent: Check malware scan status of creatives
    question: Has my creative passed the malware scan?
  phrasing_ops: 1
  slug: madhive-media-trust-status-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The metros API from MadHive — 1 operation(s) for metros.
  name: MadHive Metros API
  phrasing_intents:
  - id: getMetros
    intent: List available metro codes
    question: Which metro codes can I target in a campaign?
  phrasing_ops: 1
  slug: madhive-metros-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify advertiser API from MadHive — 1 operation(s) for modify advertiser.
  name: MadHive modify advertiser API
  phrasing_intents:
  - id: updateAdvertiser
    intent: Update an advertiser's name, domain and IAB category
    question: How do I change an advertiser's name, domain and IAB category?
  phrasing_ops: 1
  slug: madhive-modify-advertiser-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify agency API from MadHive — 1 operation(s) for modify agency.
  name: MadHive modify agency API
  phrasing_intents:
  - id: updateAgency
    intent: Rename an agency or change its external ID
    question: How do I rename an agency?
  phrasing_ops: 1
  slug: madhive-modify-agency-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify campaign API from MadHive — 1 operation(s) for modify campaign.
  name: MadHive modify campaign API
  phrasing_intents:
  - id: updateCampaignById
    intent: Edit a campaign's name or estimate
    question: Can I rename an order after it's created?
  phrasing_ops: 1
  slug: madhive-modify-campaign-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify creative API from MadHive — 1 operation(s) for modify creative.
  name: MadHive modify creative API
  phrasing_intents:
  - id: updateCreative
    intent: Update a creative's name, advertiser and category
    question: How do I rename a creative and change its advertiser and IAB category?
  phrasing_ops: 1
  slug: madhive-modify-creative-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify creative line item API from MadHive — 1 operation(s) for modify creative line item.
  name: MadHive modify creative line item API
  phrasing_intents:
  - id: updateCreativeLineItem
    intent: Edit a creative's scheduling
    question: Can I change the start and end dates of a creative line item?
  phrasing_ops: 1
  slug: madhive-modify-creative-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify line item API from MadHive — 1 operation(s) for modify line item.
  name: MadHive modify line item API
  phrasing_intents:
  - id: updateLineItemById
    intent: Edit a line item's attributes
    question: Can I change a line item's name, budget or targeting?
  phrasing_ops: 1
  slug: madhive-modify-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify retargeting campaign API from MadHive — 1 operation(s) for modify retargeting campaign.
  name: MadHive modify retargeting campaign API
  phrasing_intents:
  - id: updateRetargetingCampaign
    intent: Edit a retargeting campaign
    question: How do I change the segments a retargeting campaign targets?
  phrasing_ops: 1
  slug: madhive-modify-retargeting-campaign-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify retargeting creative API from MadHive — 1 operation(s) for modify retargeting creative.
  name: MadHive modify retargeting creative API
  phrasing_intents:
  - id: updateRetargetingCreative
    intent: Edit a retargeting creative
    question: Can I rename a retargeting creative or change its description?
  phrasing_ops: 1
  slug: madhive-modify-retargeting-creative-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify retargeting line item API from MadHive — 1 operation(s) for modify retargeting line item.
  name: MadHive modify retargeting line item API
  phrasing_intents:
  - id: updateRetargetingLineItem
    intent: Edit a retargeting line item
    question: Can I rename a retargeting line item?
  phrasing_ops: 1
  slug: madhive-modify-retargeting-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The modify retargeting tracking pixel API from MadHive — 1 operation(s) for modify retargeting tracking pixel.
  name: MadHive modify retargeting tracking pixel API
  phrasing_intents:
  - id: updateRetargetingTrackingPixel
    intent: Edit a retargeting tracking pixel
    question: How do I rename a retargeting pixel used for audience targeting?
  phrasing_ops: 1
  slug: madhive-modify-retargeting-tracking-pixel-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The optimization templates API from MadHive — 2 operation(s) for optimization templates.
  name: MadHive optimization templates API
  phrasing_intents:
  - id: getOptimizationTemplates
    intent: List optimization templates
    question: Which supply guardrails are set up for my organization?
  - id: createOptimizationTemplate
    intent: Create an optimization template
    question: How do I cap impressions per publisher for a video campaign?
  - id: getOptimizationTemplateById
    intent: Get an optimization template
    question: What publisher settings does a specific optimization template include?
  - id: updateOptimizationTemplate
    intent: Update an optimization template
    question: Can I rename an existing optimization template?
  - id: deleteOptimizationTemplate
    intent: Archive an optimization template
    question: How do I delete an optimization template I no longer use?
  phrasing_ops: 5
  slug: madhive-optimization-templates-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The organizations API from MadHive — 1 operation(s) for organizations.
  name: MadHive Organizations API
  phrasing_intents:
  - id: getOrgs
    intent: List organizations
    question: Which organizations am I associated with?
  phrasing_ops: 1
  slug: madhive-organizations-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The pixel API from MadHive — 2 operation(s) for pixel.
  name: MadHive Pixel API
  phrasing_intents:
  - id: updatePixel
    intent: Update a tracking pixel
    question: How do I rename an existing tracking pixel?
  - id: createPixel
    intent: Create a tracking pixel
    question: How do I add a new tracking pixel for an advertiser?
  phrasing_ops: 2
  slug: madhive-pixel-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The publisher group API from MadHive — 1 operation(s) for publisher group.
  name: MadHive publisher group API
  phrasing_intents:
  - id: createPublisherGroup
    intent: Create a publisher group
    question: How do I group publishers together for ad targeting?
  phrasing_ops: 1
  slug: madhive-publisher-group-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The publisher group modification API from MadHive — 1 operation(s) for publisher group modification.
  name: MadHive publisher group modification API
  phrasing_intents:
  - id: updatePublisherGroupById
    intent: Edit a publisher group
    question: Can I rename a publisher group?
  phrasing_ops: 1
  slug: madhive-publisher-group-modification-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The publisher group retrieval API from MadHive — 1 operation(s) for publisher group retrieval.
  name: MadHive publisher group retrieval API
  phrasing_intents:
  - id: getPublisherGroupById
    intent: List the providers in a publisher group
    question: Which ad providers are in a particular publisher group?
  phrasing_ops: 1
  slug: madhive-publisher-group-retrieval-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The retargeting campaign API from MadHive — 1 operation(s) for retargeting campaign.
  name: MadHive retargeting campaign API
  phrasing_intents:
  - id: createRetargetingCampaign
    intent: Create a retargeting campaign
    question: How do I create a retargeting campaign for specific IDs?
  phrasing_ops: 1
  slug: madhive-retargeting-campaign-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The retargeting creative API from MadHive — 1 operation(s) for retargeting creative.
  name: MadHive retargeting creative API
  phrasing_intents:
  - id: createRetargetingCreative
    intent: Create a retargeting creative
    question: How do I create a retargeting segment for a custom audience?
  phrasing_ops: 1
  slug: madhive-retargeting-creative-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The retargeting line item API from MadHive — 1 operation(s) for retargeting line item.
  name: MadHive retargeting line item API
  phrasing_intents:
  - id: createRetargetingLineItem
    intent: Create a retargeting line item
    question: How do I create a retargeting line item for a custom audience?
  phrasing_ops: 1
  slug: madhive-retargeting-line-item-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The retargeting segment retrieval API from MadHive — 1 operation(s) for retargeting segment retrieval.
  name: MadHive retargeting segment retrieval API
  phrasing_intents:
  - id: getRetargetingSegById
    intent: Get retargeting segment details
    question: How do I look up a retargeting segment by its ID?
  phrasing_ops: 1
  slug: madhive-retargeting-segment-retrieval-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The retargeting tracking pixel API from MadHive — 1 operation(s) for retargeting tracking pixel.
  name: MadHive retargeting tracking pixel API
  phrasing_intents:
  - id: createRetargetingTrackingPixel
    intent: Create a retargeting tracking pixel
    question: How do I set up a tracking pixel for retargeting a segment?
  phrasing_ops: 1
  slug: madhive-retargeting-tracking-pixel-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The retrieve a campaign by its unique identifier API from MadHive — 1 operation(s) for retrieve a campaign by its unique identifier.
  name: MadHive retrieve a campaign by its unique identifier API
  phrasing_intents:
  - id: getCampaignById
    intent: Get a campaign's details
    question: How do I look up a campaign by its ID?
  phrasing_ops: 1
  slug: madhive-retrieve-a-campaign-by-its-unique-identifier-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The retrieve a line item by its unique identifier API from MadHive — 1 operation(s) for retrieve a line item by its unique identifier.
  name: MadHive retrieve a line item by its unique identifier API
  phrasing_intents:
  - id: getLineItemById
    intent: Get a line item's details
    question: How do I look up a single line item by its ID?
  phrasing_ops: 1
  slug: madhive-retrieve-a-line-item-by-its-unique-identifier-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The search_audiences API from MadHive — 1 operation(s) for search_audiences.
  name: MadHive Search Audiences API
  phrasing_intents:
  - id: searchAudiences
    intent: Search segments and audiences by expression
    question: How do I find segments and audiences that match a search expression?
  phrasing_ops: 1
  slug: madhive-search-audiences-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The segments API from MadHive — 1 operation(s) for segments.
  name: MadHive Segments API
  phrasing_intents:
  - id: getSegmentsByOrg
    intent: List segments and their IDs
    question: What retargeting, third-party and first-party segments exist in my org?
  phrasing_ops: 1
  slug: madhive-segments-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The station API from MadHive — 1 operation(s) for station.
  name: MadHive Station API
  phrasing_intents:
  - id: getStations
    intent: List stations by call letters or DMA
    question: What is the station ID for a call letters like MHBND?
  phrasing_ops: 1
  slug: madhive-station-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The update_audience API from MadHive — 1 operation(s) for update_audience.
  name: MadHive Update Audience API
  phrasing_intents:
  - id: updateAudience
    intent: Edit a custom audience's name and logic
    question: How do I rename a custom audience?
  phrasing_ops: 1
  slug: madhive-update-audience-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The update impression goal API from MadHive — 1 operation(s) for update impression goal.
  name: MadHive update impression goal API
  phrasing_intents:
  - id: updateLineItemImpression
    intent: Change a line item's impression goal
    question: How do I raise the number of impressions a line item is aiming for?
  phrasing_ops: 1
  slug: madhive-update-impression-goal-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The update line item budget API from MadHive — 1 operation(s) for update line item budget.
  name: MadHive update line item budget API
  phrasing_intents:
  - id: updateLineItemBudget
    intent: Change a line item's budget goal
    question: How do I raise the daily budget on a line item?
  phrasing_ops: 1
  slug: madhive-update-line-item-budget-api
- baseURL: https://api2.madhive.com/api
  baseurl_source: declared
  description: The update line item start/end dates API from MadHive — 1 operation(s) for update line item start/end dates.
  name: MadHive update line item start/end dates API
  phrasing_intents:
  - id: updateLineItemSchedule
    intent: Change a line item's start and end dates
    question: Can I change the start and end dates of a line item?
  phrasing_ops: 1
  slug: madhive-update-line-item-start-end-dates-api
artifact_total: 144
collections:
- collection_type: open
  name: Madhive Ability to pause a campaign and all of its associated line items and creatives API
  slug: open-madhive-ability-to-pause-a-campaign-and-all-of-its-associated-line-items-and-creatives-api
- collection_type: open
  name: Madhive Ability to pause a line item API
  slug: open-madhive-ability-to-pause-a-line-item-api
- collection_type: open
  name: Madhive Advertiser API
  slug: open-madhive-advertiser-api
- collection_type: open
  name: Madhive Agency API
  slug: open-madhive-agency-api
- collection_type: open
  name: Madhive all products API
  slug: open-madhive-all-products-api
- collection_type: open
  name: Madhive all publisher groups API
  slug: open-madhive-all-publisher-groups-api
- collection_type: open
  name: Madhive all publishers API
  slug: open-madhive-all-publishers-api
- collection_type: open
  name: Madhive archive a line item API
  slug: open-madhive-archive-a-line-item-api
- collection_type: open
  name: Madhive Audiences API
  slug: open-madhive-audiences-api
- collection_type: open
  name: Madhive campaign activation API
  slug: open-madhive-campaign-activation-api
- collection_type: open
  name: Madhive Campaign API
  slug: open-madhive-campaign-api
- collection_type: open
  name: Madhive campaign creatives API
  slug: open-madhive-campaign-creatives-api
- collection_type: open
  name: Madhive campaign line items API
  slug: open-madhive-campaign-line-items-api
- collection_type: open
  name: Madhive contextual segments API
  slug: open-madhive-contextual-segments-api
- collection_type: open
  name: Madhive create new line item API
  slug: open-madhive-create-new-line-item-api
- collection_type: open
  name: Madhive Creative API
  slug: open-madhive-creative-api
- collection_type: open
  name: Madhive creative flight activation API
  slug: open-madhive-creative-flight-activation-api
- collection_type: open
  name: Madhive Creative Line Item API
  slug: open-madhive-creative-line-item-api
- collection_type: open
  name: Madhive deactivate advertiser API
  slug: open-madhive-deactivate-advertiser-api
- collection_type: open
  name: Madhive deactivate agency API
  slug: open-madhive-deactivate-agency-api
- collection_type: open
  name: Madhive deactivate audience API
  slug: open-madhive-deactivate-audience-api
- collection_type: open
  name: Madhive deactivate campaign API
  slug: open-madhive-deactivate-campaign-api
- collection_type: open
  name: Madhive deactivate creative API
  slug: open-madhive-deactivate-creative-api
- collection_type: open
  name: Madhive deactivate creative line item API
  slug: open-madhive-deactivate-creative-line-item-api
- collection_type: open
  name: Madhive deactivate publisher group API
  slug: open-madhive-deactivate-publisher-group-api
- collection_type: open
  name: Madhive deactivate retargeting segment API
  slug: open-madhive-deactivate-retargeting-segment-api
- collection_type: open
  name: Madhive Get Advertiser By ID API
  slug: open-madhive-get-advertiser-by-id-api
- collection_type: open
  name: Madhive Get Agency By ID API
  slug: open-madhive-get-agency-by-id-api
- collection_type: open
  name: Madhive Get Audience By ID API
  slug: open-madhive-get-audience-by-id-api
- collection_type: open
  name: Madhive Get Creative By ID API
  slug: open-madhive-get-creative-by-id-api
- collection_type: open
  name: Madhive Get Pixel By ID API
  slug: open-madhive-get-pixel-by-id-api
- collection_type: open
  name: Madhive Health API
  slug: open-madhive-health-api
- collection_type: open
  name: Madhive line item activation API
  slug: open-madhive-line-item-activation-api
- collection_type: open
  name: Madhive MCP MCP Protocol API
  slug: open-madhive-mcp-protocol-api
- collection_type: open
  name: Madhive media trust status API
  slug: open-madhive-media-trust-status-api
- collection_type: open
  name: Madhive Metros API
  slug: open-madhive-metros-api
- collection_type: open
  name: Madhive modify advertiser API
  slug: open-madhive-modify-advertiser-api
- collection_type: open
  name: Madhive modify agency API
  slug: open-madhive-modify-agency-api
- collection_type: open
  name: Madhive modify campaign API
  slug: open-madhive-modify-campaign-api
- collection_type: open
  name: Madhive modify creative API
  slug: open-madhive-modify-creative-api
- collection_type: open
  name: Madhive modify creative line item API
  slug: open-madhive-modify-creative-line-item-api
- collection_type: open
  name: Madhive modify line item API
  slug: open-madhive-modify-line-item-api
- collection_type: open
  name: Madhive modify retargeting campaign API
  slug: open-madhive-modify-retargeting-campaign-api
- collection_type: open
  name: Madhive modify retargeting creative API
  slug: open-madhive-modify-retargeting-creative-api
- collection_type: open
  name: Madhive modify retargeting line item API
  slug: open-madhive-modify-retargeting-line-item-api
- collection_type: open
  name: Madhive modify retargeting tracking pixel API
  slug: open-madhive-modify-retargeting-tracking-pixel-api
- collection_type: open
  name: Madhive optimization templates API
  slug: open-madhive-optimization-templates-api
- collection_type: open
  name: Madhive Organizations API
  slug: open-madhive-organizations-api
- collection_type: open
  name: Madhive Pixel API
  slug: open-madhive-pixel-api
- collection_type: open
  name: Madhive publisher group API
  slug: open-madhive-publisher-group-api
- collection_type: open
  name: Madhive publisher group modification API
  slug: open-madhive-publisher-group-modification-api
- collection_type: open
  name: Madhive publisher group retrieval API
  slug: open-madhive-publisher-group-retrieval-api
- collection_type: open
  name: Madhive retargeting campaign API
  slug: open-madhive-retargeting-campaign-api
- collection_type: open
  name: Madhive retargeting creative API
  slug: open-madhive-retargeting-creative-api
- collection_type: open
  name: Madhive retargeting line item API
  slug: open-madhive-retargeting-line-item-api
- collection_type: open
  name: Madhive retargeting segment retrieval API
  slug: open-madhive-retargeting-segment-retrieval-api
- collection_type: open
  name: Madhive retargeting tracking pixel API
  slug: open-madhive-retargeting-tracking-pixel-api
- collection_type: open
  name: Madhive retrieve a campaign by its unique identifier API
  slug: open-madhive-retrieve-a-campaign-by-its-unique-identifier-api
- collection_type: open
  name: Madhive retrieve a line item by its unique identifier API
  slug: open-madhive-retrieve-a-line-item-by-its-unique-identifier-api
- collection_type: open
  name: Madhive Search Audiences API
  slug: open-madhive-search-audiences-api
- collection_type: open
  name: Madhive Segments API
  slug: open-madhive-segments-api
- collection_type: open
  name: Madhive Station API
  slug: open-madhive-station-api
- collection_type: open
  name: Madhive Update Audience API
  slug: open-madhive-update-audience-api
- collection_type: open
  name: Madhive update impression goal API
  slug: open-madhive-update-impression-goal-api
- collection_type: open
  name: Madhive update line item budget API
  slug: open-madhive-update-line-item-budget-api
- collection_type: open
  name: Madhive update line item start/end dates API
  slug: open-madhive-update-line-item-start-end-dates-api
common:
- group: other
  href: https://artifacts.apis.io/madhive/capabilities/madhive-capability-edges.yml
  title: MadHive Business Capability Map
  type: CapabilityMap
  url: capabilities/madhive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/madhive/agentic-access/madhive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/madhive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/madhive/security/madhive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/madhive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/madhive/scopes/madhive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/madhive-scopes.yml
- group: auth
  href: https://artifacts.apis.io/madhive/authentication/madhive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/madhive-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.madhive.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.madhive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.madhive.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.madhive.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.madhive.com/get-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.madhive.com/login
- group: operate
  title: ''
  type: FAQ
  url: https://developer.madhive.com/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://madhive.checkly-status-page.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.madhive.com/scheduled-updates
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.madhive.com/files/API_Terms_of_Use_Nov_21.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.madhive.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.madhive.com/insights
- group: company
  title: ''
  type: NewsRoom
  url: https://www.madhive.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MadHive
- group: auth
  title: ''
  type: Compliance
  url: https://www.madhive.com/insights/madhive-renews-soc-1-2-and-3
- group: operate
  title: ''
  type: Support
  url: https://developer.madhive.com/faq
- group: company
  title: ''
  type: Careers
  url: https://www.madhive.com/careers
- group: company
  title: ''
  type: About
  url: https://www.madhive.com/about-us
- group: agent
  href: https://artifacts.apis.io/madhive/well-known/madhive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/madhive-well-known.yml
- group: agent
  href: https://artifacts.apis.io/madhive/llms/madhive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/madhive-llms.txt
- group: design
  href: https://artifacts.apis.io/madhive/conventions/madhive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/madhive-conventions.yml
- group: design
  href: https://artifacts.apis.io/madhive/errors/madhive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/madhive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/madhive/lifecycle/madhive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/madhive-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.madhive.com/scheduled-updates
- group: operate
  href: https://artifacts.apis.io/madhive/rate-limits/madhive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/madhive-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/madhive/conformance/madhive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/madhive-conformance.yml
- group: operate
  href: https://artifacts.apis.io/madhive/changelog/madhive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/madhive-changelog.yml
- group: design
  href: https://artifacts.apis.io/madhive/data-model/madhive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/madhive-data-model.yml
- group: build
  href: https://artifacts.apis.io/madhive/examples/madhive-examples.yml
  title: ''
  type: Examples
  url: examples/madhive-examples.yml
- group: agent
  href: https://artifacts.apis.io/madhive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/madhive/overlays/madhive-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/madhive-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/madhive/overlays/madhive-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/madhive-mcp-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/madhive/terms/madhive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/madhive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/madhive/privacy/madhive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/madhive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/madhive/compliance/madhive-compliance.yml
  title: ''
  type: Attestations
  url: compliance/madhive-compliance.yml
- group: other
  href: https://artifacts.apis.io/madhive/eligibility/madhive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/madhive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/madhive/ai-preferences/madhive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/madhive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/madhive/data-license/madhive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/madhive-data-license.yml
created: '2026-08-04'
description: Madhive is a New York-based advertising technology company that operates a demand-side platform (DSP) and end-to-end software stack built for local and connected TV (CTV/OTT) advertising. Broadcasters, local media sellers, agencies and political advertisers use Madhive to plan campaigns, activate premium streaming and broadcast inventory, build cookieless audiences from first-party and offline data, manage creatives, and measure outcomes from a single unified DSP. Madhive publishes a public developer program at developer.madhive.com — an Apigee-fronted REST API covering campaigns, line items, advertisers, agencies, creatives, audiences, segments, retargeting, publishers, publisher groups, tracking pixels, products, metros and optimization templates — alongside a hosted Model Context Protocol (MCP) server that exposes the same campaign-management surface to AI assistants such as Claude and Gemini over JSON-RPC 2.0 with OAuth 2.0.
image: https://cdn.prod.website-files.com/66f4642913b966635efd9666/675750501cfd31ca8779c1a9_og%20image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api2.madhive.com over HTTP; 22 tools listed.
  name: MadHive MCP Server
  slug: madhive
modified: '2026-08-04'
name: MadHive
nav: Providers
network: true
overview: 'MadHive publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 66 APIs, including Ability to pause a campaign and all of its associated line items and creatives API, Ability to pause a line item API, Advertiser API, and 63 more. Tagged areas include Company, Advertising, AdTech, Connected TV, and CTV.


  The MadHive catalog on APIs.io includes 1 Spectral governance ruleset.


  MadHive''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, FAQ, changelog, and 36 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 5
  name: MadHive Rate Limits
  slug: madhive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: MadHive API Rules
  rule_count: 63
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 13
  slug: madhive-rules
scopes:
- name: MadHive Scopes
  scope_count: 0
  slug: madhive-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.37
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 15.7
    discoverability: 68.3
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 66
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/madhive/madhive-2026-08-07T171916.png
security:
- kind: authentication
  name: MadHive Authentication
  slug: madhive-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: MadHive Domain Security
  slug: madhive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Build a Madhive publisher group
  slug: madhive-build-a-publisher-group
  url: https://artifacts.apis.io/madhive/skills/madhive-build-a-publisher-group.md
- name: Build and attach a Madhive audience
  slug: madhive-build-an-audience
  url: https://artifacts.apis.io/madhive/skills/madhive-build-an-audience.md
- name: Launch a Madhive campaign
  slug: madhive-launch-a-campaign
  url: https://artifacts.apis.io/madhive/skills/madhive-launch-a-campaign.md
- name: Drive Madhive through its MCP server
  slug: madhive-mcp-agent
  url: https://artifacts.apis.io/madhive/skills/madhive-mcp-agent.md
- name: Pace, pause and reconcile Madhive delivery
  slug: madhive-pace-and-pause
  url: https://artifacts.apis.io/madhive/skills/madhive-pace-and-pause.md
slug: madhive
tags:
- Company
- Advertising
- AdTech
- Connected TV
- CTV
- OTT
- DSP
- Programmatic Advertising
- Media
- Marketing
- Audiences
- Campaign Management
- MCP
website: https://www.madhive.com/
---
