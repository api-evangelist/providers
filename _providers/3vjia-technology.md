---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 34.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 3D秀
  name: 3vjia Technology 3D Show API
  phrasing_intents:
  - id: apiV1NjvrStsGetSign
    intent: Get an OSS upload signature
    question: How do I get a temporary signature to upload a file to OSS?
  - id: apiV1VrlayoutCheckingReBuildHouse
    intent: Check and rebuild a 2D floor plan from a photo
    question: How do I validate a scanned floor plan image and get a 2D layout back?
  - id: apiV1VrlayoutCreateLayoutAndFinishDraw
    intent: Submit a finished floor plan
    question: How do I submit a scanned house plan and get a 2D layout generated?
  - id: apiV1VrlayoutGetPlatformAndPersonalLayoutInfo
    intent: Find a house plan by area, city or room type
    question: What house plans are available in a given city for a certain room type?
  phrasing_ops: 4
  slug: 3vjia-technology-3d-show-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 三维家AI
  name: 3vjia Technology 3vjia AI API
  phrasing_intents:
  - id: apiV1AiImageCreateImage
    intent: Generate an image from a prompt with a model
    question: How do I generate an image from a text prompt with one of the AI image models?
  - id: apiV1AiImageRenderCreateImage
    intent: Render an image from a base image and prompt
    question: How do I render a new image starting from an existing one?
  - id: apiV1AiModelCreate
    intent: Generate a 3D model from an image or text
    question: How do I generate a 3D model from a product image?
  - id: apiV1AiModelResult
    intent: Get the result of a 3D model generation task
    question: Has my 3D model generation finished?
  - id: apiV1Aigc2d3dNatural
    intent: Render a 2D image into a 3D scene
    question: How do I turn a 2D render into a 3D scene with a prompt?
  - id: apiV1AigcFillCleanRoom
    intent: Fill a room in an existing image (old renovation)
    question: How do I fill in a room in an existing photo for a renovation?
  - id: apiV1AigcFillRoom
    intent: Fill a room from a blank image (毛坯变装)
    question: Can I fill a blank room image with furniture using a prompt?
  - id: apiV1AigcFillRoomPro
    intent: Fill a room with a space model
    question: How do I fill a room using a space model ID?
  phrasing_ops: 37
  slug: 3vjia-technology-3vjia-ai-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 账号模块
  name: 3vjia Technology Accounts API
  phrasing_intents:
  - id: apiShopDeleteDeptAndShopRelation
    intent: Unbind shops from departments in bulk
    question: How do I unlink several shops from their departments at once?
  - id: apiV1AccountbindingBindAccount
    intent: Bind an enterprise user to a 3vjia account
    question: How do I link a user from my enterprise system to a 3vjia account?
  - id: apiV1AccountbindingGetAccountBindingRelation
    intent: Look up enterprise-to-3vjia account bindings
    question: Which enterprise user is tied to a particular 3vjia login name?
  - id: apiV1AccountbindingGetCurrentAppBindingRelationPage
    intent: List account binding relationships
    question: What account binding relationships exist between my enterprise system and 3vjia?
  - id: apiV1AccountbindingUnBindAccount
    intent: Unbind an enterprise user from a 3vjia account
    question: How do I unlink an enterprise user from a 3vjia account?
  - id: apiV1DepartmentCreateDept
    intent: Add a department
    question: How do I add a new department in 3vjia?
  - id: apiV1DepartmentDeleteDept
    intent: Delete a department
    question: How do I delete a department that still has accounts or sub-departments?
  - id: apiV1DepartmentGetDept
    intent: Get a department's details
    question: What are the details of a single department?
  phrasing_ops: 24
  slug: 3vjia-technology-accounts-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: AIMES系统
  name: 3vjia Technology AIMES API
  phrasing_intents:
  - id: apiAfterOrderOpGetAfterAaleOrderById
    intent: Get a return order by its sub-ID
    question: How do I look up a return order using its sub-order ID?
  - id: apiCustCustomerOpPage
    intent: Page through customers
    question: How do I page through customers in the Aimes system?
  - id: apiFactoryBatchOpGetBoards
    intent: Get board usage for a factory batch
    question: How many large boards did a factory batch use?
  - id: apiFactoryBatchOpGetFactoryBatchFileList
    intent: List optimization files for a factory batch
    question: Where are the optimization files for a factory batch?
  - id: apiFactoryOrderOpBatchRedistributionOp
    intent: Reassign factory orders
    question: How do I reassign several factory orders to a different person?
  - id: apiFactoryOrderOpBatchReturnFactoryOrderByShopOrder
    intent: Return factory orders by sales order
    question: How do I return factory orders linked to a sales order?
  - id: apiFactoryOrderOpBatchSplitOrderConfirm
    intent: Confirm batched order splits
    question: How do I confirm several orders have been split?
  - id: apiFactoryOrderOpBatchUpFactoryPayStatus
    intent: Update factory payment status
    question: How do I mark factory orders as paid or partially paid?
  phrasing_ops: 69
  slug: 3vjia-technology-aimes-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 资产管理
  name: 3vjia Technology Asset Management API
  phrasing_intents:
  - id: apiV1UserLimitBatchAllocateUserLimit
    intent: Batch allocate user limits
    question: How do I give several users or shops a service package at once?
  - id: apiV1UserLimitPageBaseUserLimitByCondition
    intent: List unexpired service packages
    question: Which service packages are still valid for a user?
  phrasing_ops: 2
  slug: 3vjia-technology-asset-management-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 登录授权
  name: 3vjia Technology Authorization API
  phrasing_intents:
  - id: commonApiJoinAuthAuthorize
    intent: Get an authorization code for login
    question: How do I get an authorization code for a user logging in to the platform?
  phrasing_ops: 1
  slug: 3vjia-technology-authorization-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: CAD模块
  name: 3vjia Technology CAD API
  phrasing_intents:
  - id: webExportarchiveList
    intent: List CAD export archives
    question: Which CAD export archives were saved for a scheme?
  phrasing_ops: 1
  slug: 3vjia-technology-cad-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 创点系统
  name: 3vjia Technology Chuangdian API
  phrasing_intents:
  - id: apiV1ComputeAccountQuantityStatistics
    intent: Get a user's own创点 balance
    question: How many创点 does a particular user have?
  - id: apiV1ComputeAccountDetailAllocatablePage
    intent: List accounts that can receive创点
    question: Which accounts are eligible to receive创点?
  - id: apiV1ComputeConsumeRecordListByRecordTransactionIds
    intent: Look up创点 consumption by transaction ID
    question: How do I find创点 consumption records by their transaction IDs?
  - id: apiV1ComputeConsumeRecordPageDetail
    intent: List创点 consumption records
    question: Which users spent创点 on my account?
  - id: apiV1ComputeDistributeRecordDistributeBatch
    intent: Distribute创点 to an account
    question: How do I give创点 to a user or shop?
  - id: apiV1ComputeDistributeRecordPageDetail
    intent: List创点 distribution records
    question: Who has been given创点 and when?
  - id: apiV1ComputePersonalConsumeStatistics
    intent: Get创点 consumption for a list of users
    question: How much创点 have a set of users spent?
  - id: apiV1ComputeTenantQuantityStatistics
    intent: Get the whole organization's创点 total
    question: What is the total创点 balance across the whole organization?
  phrasing_ops: 8
  slug: 3vjia-technology-chuangdian-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 通用服务
  name: 3vjia Technology Common Services API
  phrasing_intents:
  - id: apiV1OpenCommonGetBySharedKey
    intent: Get a shared panorama by key
    question: How do I fetch a shared panorama using the share key from the design app?
  - id: apiV1QueueokGet
    intent: Get a panorama by its id
    question: Can I fetch a panorama by its id from the queue service?
  - id: apiV1SchemePanoramaListPanoramaPageByOpenId
    intent: List a user's panoramic scheme images
    question: Which panoramic views has this user uploaded?
  - id: apiV1UserPageRoleByCondition
    intent: List expiring enterprise service roles
    question: Which enterprise service roles are expiring soon?
  phrasing_ops: 4
  slug: 3vjia-technology-common-services-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 专属服务
  name: 3vjia Technology Dedicated Services API
  phrasing_intents:
  - id: apiBuildingRoommodelV1Predict
    intent: Identify a room layout from a photo
    question: How do I get a room layout identified from a photo?
  - id: apiBuildingRoommodelV1ScalePoint
    intent: Get scale ruler coordinates from a photo
    question: How do I get the scale ruler coordinates from a photo?
  - id: apiCalculationQuotesolutionSyncsaleprice
    intent: Sync a sales price to a quote solution
    question: How do I sync a sale price back into a quote solution?
  - id: apiCasaprodesignProjectAdd
    intent: Add a design project
    question: How do I add a new project to the design platform?
  - id: apiCasaprodesignProjectGetByProjectId
    intent: Get a design project by ID
    question: How do I look up one project by its ID?
  - id: apiCasaprodesignProjectListByExternalUserId
    intent: List design projects for a user
    question: Which projects does a user have in the design platform?
  - id: apiCasaprodesignProjectRemoveByProjectIds
    intent: Delete design projects
    question: How do I delete several projects at once?
  - id: apiCasaprodesignProjectUpdate
    intent: Update a design project
    question: How do I change the address or name of an existing project?
  phrasing_ops: 63
  slug: 3vjia-technology-dedicated-services-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 方案模块
  name: 3vjia Technology Design Schemes API
  phrasing_intents:
  - id: apiSchemecategoryUpdateSchemeCategory
    intent: Edit a scheme category
    question: How do I rename or move an existing scheme category?
  - id: apiTaggroupPage
    intent: List tag groups and their tags
    question: What tag groups exist and which tags belong to each?
  - id: apiV1GoodsGetAllPage
    intent: List all scheme island product schemes
    question: Which product schemes are available in the scheme island?
  - id: apiV1GoodsGetHomePage
    intent: List product schemes on the scheme island home page
    question: What product schemes are featured on the scheme island home page?
  - id: apiV1AdminSchemeDelete
    intent: Delete product schemes
    question: How do I permanently delete product schemes?
  - id: apiV1AiSchemeProjectListByPage
    intent: List AI scheme projects
    question: Which AI-generated scheme projects exist?
  - id: apiV1DesignschemeCopyScheme
    intent: Copy a product scheme
    question: How do I duplicate a product scheme?
  - id: apiV1DesignschemeslandGetFilterDictionary
    intent: Get the scheme island filter dictionary
    question: What filters can I use to search scheme island product schemes?
  phrasing_ops: 19
  slug: 3vjia-technology-design-schemes-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: DMS系统
  name: 3vjia Technology DMS API
  phrasing_intents:
  - id: apiV1DmsCustomerCreateCustomer
    intent: Create a customer
    question: How do I add a new customer to the DMS?
  - id: apiV1DmsCustomerDeleteCustomer
    intent: Delete customers
    question: How do I delete customers from the DMS?
  - id: apiV1DmsCustomerEditCustomer
    intent: Edit a customer
    question: How do I change a customer's phone number?
  - id: apiV1DmsCustomerGetCustomerList
    intent: Find customers by ID
    question: How do I look up a customer by their ID?
  - id: apiV1DmsCustomerGetCustomerPage
    intent: List customers with pagination
    question: How do I page through customers?
  - id: apiV1DmsOrderCreateProduceOrder2
    intent: Create a production order
    question: How do I create a production order from a sales order?
  - id: apiV1DmsOrderDeleteProduceOrder
    intent: Delete production orders
    question: How do I delete production orders?
  - id: apiV1DmsOrderEditProduceOrder
    intent: Edit a production order
    question: How do I change a production order's name or room?
  phrasing_ops: 32
  slug: 3vjia-technology-dms-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 梦想家
  name: 3vjia Technology Dreamer API
  phrasing_intents:
  - id: apiChatV1Conversation
    intent: Chat with a Dreamer bot
    question: How do I chat with a Dreamer bot and keep the conversation context?
  - id: apiChatV1JournalGetById
    intent: Get a chat session's details
    question: How do I retrieve the details of a chat session by its ID?
  - id: apiV1PublicServiceApiGetAssetAppDetailByPage
    intent: List asset apps in a category library
    question: Which asset applications are in a given category library?
  phrasing_ops: 3
  slug: 3vjia-technology-dreamer-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 楼盘户型
  name: 3vjia Technology Floor Plans API
  phrasing_intents:
  - id: apiV1BuildingGetProvinceAndCityList
    intent: List provinces and cities
    question: Which province and city codes can I search buildings by?
  - id: apiV1BuildingGetBuildingList
    intent: Search buildings by keyword
    question: How do I find buildings by keyword in a city?
  - id: apiV1BuildingroomAdd
    intent: Add a building floor plan
    question: How do I add a new floor plan for a building?
  - id: apiV1BuildingroomAddBatch
    intent: Batch add building floor plans
    question: Can I add many floor plans for a building in one request?
  - id: apiV1BuildingroomCadReadDwg
    intent: Parse a CAD floor plan
    question: How do I extract a floor plan from a DWG or DXF file?
  - id: apiV1BuildingroomCheckHouse
    intent: Check a floor plan for errors
    question: How do I validate a floor plan before adding it?
  - id: apiV1BuildingroomGetBuildingRoomById
    intent: Get a floor plan by its ID
    question: How do I look up one floor plan by its ID?
  - id: apiV1BuildingroomGetRoomContentById
    intent: Get a floor plan's structure data
    question: How do I get the wall and room structure of a floor plan?
  phrasing_ops: 13
  slug: 3vjia-technology-floor-plans-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 轻设计
  name: 3vjia Technology Light Design API
  phrasing_intents:
  - id: apiAiDrawImageResultListByPage
    intent: List AI-generated room renderings
    question: Which AI-generated renderings were created for a layout scheme?
  - id: apiKgmaterialPageKgMagerial
    intent: List materials linked to a rule or series
    question: What materials are associated with a particular design rule?
  - id: apiLayoutCabinetCustomMaterialListByPage
    intent: List cabinet custom material replacements
    question: Which materials have been set as custom replacements for cabinets?
  - id: apiLayoutCabinetCustomMaterialListCategoryByMaterialIds
    intent: Find categories for material replacement pairs
    question: Which categories cover the materials I replaced in cabinets?
  - id: apiLayoutSchemeAdminListByPage
    intent: List enterprise layout schemes (admin)
    question: Which layout schemes belong to our company?
  - id: apiMetaTenantMaterialListByPage
    intent: List a company's custom 3D model materials
    question: What custom 3D model materials has my company uploaded?
  - id: apiModelocMaterialCategoryListByPage
    intent: List model location material categories
    question: What categories exist for a given model location?
  - id: apiRuleseedschemePageRelatedScheme
    intent: List seed schemes linked to a rule
    question: Which seed schemes are linked to a design rule?
  phrasing_ops: 16
  slug: 3vjia-technology-light-design-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: MOS系统
  name: 3vjia Technology MOS API
  phrasing_intents:
  - id: apiV1ManufacturingConfirmDisOrder
    intent: Confirm a split order
    question: How do I confirm a split order in the factory system?
  - id: apiV1ManufacturingCreateOrderBatch
    intent: Create a production batch
    question: How do I generate a production batch for several orders?
  - id: apiV1ManufacturingGetBatchOrderList
    intent: List orders in a batch
    question: Which orders belong to a given batch?
  - id: apiV1ManufacturingGetBatchProductionXml
    intent: Get a batch's production XML
    question: How do I download the production XML for a batch?
  - id: apiV1ManufacturingGetFactorySupplementOrderListByPage
    intent: List factory补单
    question: How do I page through the factory补单?
  - id: apiV1ManufacturingGetManufacturingOrderPartList
    intent: List a production order's parts
    question: What parts make up a production order?
  - id: apiV1ManufacturingGetOrder
    intent: Get a production order's details
    question: How do I look up a production order by its number?
  - id: apiV1ManufacturingGetOrder3dFileUrl
    intent: Get a production order's 3D file URL
    question: How do I get a link to open a production order's 3D design?
  phrasing_ops: 35
  slug: 3vjia-technology-mos-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 产品模块
  name: 3vjia Technology Products API
  phrasing_intents:
  - id: apiV1ChannelAdminEmployeeChannelsAdd
    intent: Add several channels to one employee
    question: How do I give a single employee access to multiple channels?
  - id: apiV1ChannelAdminEmployeeChannelsDel
    intent: Remove several channels from one employee
    question: How do I revoke several channels from one employee?
  - id: apiV1DesignmaterialGetByIds
    intent: Get design materials by ID
    question: How do I fetch several design materials by their IDs?
  - id: apiV1DesignmaterialGetByIdsIncludeDel
    intent: Get design materials by ID including deleted ones
    question: Can I fetch design materials by ID while including the deleted ones?
  - id: apiV1LineOssGetUploadToken
    intent: Get an upload token for a line file
    question: How do I get a signed upload token for a CAD line file?
  - id: apiV1MaterialDeleteMaterial
    intent: Delete a design material
    question: How do I delete a design material?
  - id: apiV1MaterialListByPage
    intent: List design materials
    question: How do I page through my design materials?
  - id: apiV1MaterialReceiveOuterMaterialContent
    intent: Receive an external model file
    question: How do I import a model file from a third-party source?
  phrasing_ops: 43
  slug: 3vjia-technology-products-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 报价模块
  name: 3vjia Technology Quotation API
  phrasing_intents:
  - id: apiV1OpenInterfaceGetCustomReportTemplate
    intent: Get a custom quotation report template
    question: How do I fetch a custom quotation report template for a solution?
  - id: apiV1QuotationGetSchemeQuotationXml
    intent: Get XML for a scheme's custom modules
    question: Can I get only the XML for the custom modules of a scheme?
  - id: apiV1QuotationQueryQuoteSchemeResult
    intent: Get a scheme quotation calculation result
    question: How do I fetch the result of a scheme quotation calculation?
  - id: apiV1QuotationQuoteScheme
    intent: Calculate a scheme quotation
    question: Can I calculate a quotation for a scheme?
  - id: apiV1QuoteCalculationQuoteFileResult
    intent: Get a quotation file URL
    question: How do I get a downloadable URL for a quotation file?
  - id: apiV1QuoteCalculationQuoteJsonResult
    intent: Get quotation data as JSON
    question: Can I get the quotation result as JSON?
  - id: apiV1QuoteQuoteXmlBizCustomQuoteExcelUrl
    intent: Get a custom quotation Excel URL (deprecated)
    question: Is there an older endpoint for getting a custom quotation Excel URL?
  phrasing_ops: 7
  slug: 3vjia-technology-quotation-api
- baseURL: https://open-gateway.3vjia.com
  baseurl_source: declared
  description: 玄尺AI
  name: 3vjia Technology Xuanchi AI API
  phrasing_intents:
  - id: apiRenderAiCreationFeeCalculation
    intent: Estimate AI creation credits needed
    question: How many创点 does generating a render cost?
  - id: apiRenderAiRoomDesign
    intent: Generate an AI room design from images
    question: Can I get an AI-generated room design from my photos?
  - id: apiRenderBackgroundPaint
    intent: Retouch a background with a mask
    question: Can I repaint a background in a photo with a mask?
  - id: apiRenderBricksChange
    intent: Replace tiles or bricks in a render
    question: Can I swap the tiles or bricks in a kitchen render?
  - id: apiRenderChangeMaterial
    intent: Replace a material on a product
    question: Can I change the material of a product in a render?
  - id: apiRenderCheckProductWhiteBg
    intent: Check if a product image has a white background
    question: Is my product image a white background photo?
  - id: apiRenderComfyCommon
    intent: Fill a room with furniture (space-filling 3.0)
    question: Can I fill a room with furniture using the space-filling 3.0 model?
  - id: apiRenderComfyTextureChangeV2
    intent: Replace wall paint with a product (v2)
    question: Can I replace a wall's paint with a product using the v2 wall paint model?
  phrasing_ops: 48
  slug: 3vjia-technology-xuanchi-ai-api
artifact_total: 33
asyncapis:
- description: ''
  name: 3Vjia Technology Webhooks
  slug: 3vjia-technology-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/3vjia-technology/scopes/3vjia-technology-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/3vjia-technology-scopes.yml
- group: other
  href: https://artifacts.apis.io/3vjia-technology/capabilities/3vjia-technology-capability-edges.yml
  title: 3vjia Technology Business Capability Map
  type: CapabilityMap
  url: capabilities/3vjia-technology-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/3vjia-technology/overlays/3vjia-technology-open-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/3vjia-technology-open-platform-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/3vjia-technology/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.3vjia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.3vjia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.3vjia.com/v1/document
- group: docs
  title: ''
  type: APIReference
  url: https://dev.3vjia.com/v1/document
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.3vjia.com/v1/document?apiId=d39aed16895f4f4bb88df99d38f93fb3
- group: start
  title: ''
  type: SignUp
  url: https://dev.3vjia.com/manage/my-app/developer
- group: start
  title: ''
  type: Login
  url: https://admin.3vjia.com/
- group: operate
  title: ''
  type: Support
  url: https://www.3vjia.com/helpcenter
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.3vjia.com/helpcenter
- group: company
  title: ''
  type: Blog
  url: https://www.3vjia.com/tag
- group: commercial
  title: ''
  type: Pricing
  url: https://mall.3vjia.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3vj-fcontent.3vjia.com/agreement/2e6ef94b22b34d9db98e4ac9c28965eb.html
- group: operate
  href: https://artifacts.apis.io/3vjia-technology/changelog/3vjia-technology-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/3vjia-technology-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/3vjia-technology/plans/3vjia-technology-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/3vjia-technology-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/3vjia-technology/rate-limits/3vjia-technology-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/3vjia-technology-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/3vjia-technology/packages/3vjia-technology-packages.yml
  title: ''
  type: Packages
  url: packages/3vjia-technology-packages.yml
- group: design
  href: https://artifacts.apis.io/3vjia-technology/conformance/3vjia-technology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/3vjia-technology-conformance.yml
- group: design
  href: https://artifacts.apis.io/3vjia-technology/lifecycle/3vjia-technology-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/3vjia-technology-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/3vjia-technology/security/3vjia-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3vjia-technology-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/3vjia-technology/llms/3vjia-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3vjia-technology-llms.txt
- group: design
  href: https://artifacts.apis.io/3vjia-technology/components/3vjia-technology-components.yml
  title: ''
  type: Components
  url: components/3vjia-technology-components.yml
- group: other
  href: https://artifacts.apis.io/3vjia-technology/privacy/3vjia-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3vjia-technology-privacy-policy.yml
created: '2026-09-05'
description: 3vjia Technology (Guangdong Sanweijia Information Technology Co., Ltd. / 三维家, international brand AiHouse) is a Guangzhou-based home-furnishing industrial-software company founded in 2013 that runs a cloud 3D design and manufacturing platform for the interior-decoration and custom-furniture industry. Its products span 3D cloud design, AI Dream Home (AI梦想家), AI Light Design (AI轻设计), CAD and rendering engines, the DMS order-splitting system, the MOS/MCS manufacturing execution systems and the AIMES manufacturing platform, joining design, quotation, order placement, splitting and factory production into one chain. It operates a public Open Platform (dev.3vjia.com) whose gateway open-gateway.3vjia.com exposes 429 documented POST operations covering accounts and SSO, design schemes, product/material libraries, quotation, orders, production batches, floor plans and generative AI, authenticated with OAuth 2.0 client credentials issued against graph.3vjia.com.
finops:
- has_sources: true
  method: derived
  name: 3vjia Technology Finops
  primary_unit: 渲染券
  service_category: ''
  slug: 3vjia-technology-finops
  template: false
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-09-05'
name: 3vjia Technology
nav: Providers
network: true
overview: '3vjia Technology publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including 3D Show API, 3vjia AI API, Accounts API, and 16 more. Tagged areas include Company, 3D Design, Home Furnishings, Interior Design, and Manufacturing.


  The 3vjia Technology catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  3vjia Technology''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: 3vjia Technology Plans Pricing
  plan_count: 15
  slug: 3vjia-technology-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: 3vjia Technology Rate Limits
  slug: 3vjia-technology-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: 3vjia Technology API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 4
  slug: 3vjia-technology-rules
scopes:
- name: 3vjia Technology Scopes
  scope_count: 0
  slug: 3vjia-technology-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.65
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 57.2
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 51.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/3vjia-technology/3vjia-technology-2026-10-11T092101.png
security:
- kind: authentication
  name: 3vjia Technology Authentication
  slug: 3vjia-technology-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: 3vjia Technology Domain Security
  slug: 3vjia-technology-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: 3vjia Technology Vulnerability Disclosure
  slug: 3vjia-technology-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: 3vjia Technology Trust Center
  slug: 3vjia-technology-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: 3vjia-ai-generation
  slug: 3vjia-technology-ai-generation
  url: https://artifacts.apis.io/3vjia-technology/skills/3vjia-technology-ai-generation.md
- name: 3vjia-authenticate
  slug: 3vjia-technology-authenticate
  url: https://artifacts.apis.io/3vjia-technology/skills/3vjia-technology-authenticate.md
- name: 3vjia-order-to-production
  slug: 3vjia-technology-order-to-production
  url: https://artifacts.apis.io/3vjia-technology/skills/3vjia-technology-order-to-production.md
- name: 3vjia-run-quotation
  slug: 3vjia-technology-quotation
  url: https://artifacts.apis.io/3vjia-technology/skills/3vjia-technology-quotation.md
slug: 3vjia-technology
tags:
- Company
- 3D Design
- Home Furnishings
- Interior Design
- Manufacturing
- Custom Furniture
- CAD
- Rendering
- Artificial Intelligence
- Software-as-a-Service
- China
- Open Platform
website: https://www.3vjia.com/
---
