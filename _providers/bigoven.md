---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: BigOven Agentic Access
  operation_count: 66
  slug: bigoven-agentic-access
  summary_line: 66 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api2.bigoven.com
  baseurl_source: declared
  description: The Collection API from BigOven — 3 operation(s) for collection.
  name: BigOven Collection API
  slug: bigoven-collection-api
- baseURL: https://api2.bigoven.com
  baseurl_source: declared
  description: The GroceryList API from BigOven — 8 operation(s) for grocerylist.
  name: BigOven GroceryList API
  slug: bigoven-grocerylist-api
- baseURL: https://api2.bigoven.com
  baseurl_source: declared
  description: The Images API from BigOven — 6 operation(s) for images.
  name: BigOven Images API
  slug: bigoven-images-api
- baseURL: https://api2.bigoven.com
  baseurl_source: declared
  description: The Me API from BigOven — 6 operation(s) for me.
  name: BigOven Me API
  slug: bigoven-me-api
- baseURL: https://api2.bigoven.com
  baseurl_source: declared
  description: The Note API from BigOven — 3 operation(s) for note.
  name: BigOven Note API
  slug: bigoven-note-api
- baseURL: https://api2.bigoven.com
  baseurl_source: declared
  description: The Recipe API from BigOven — 21 operation(s) for recipe.
  name: BigOven Recipe API
  slug: bigoven-recipe-api
- baseURL: https://api2.bigoven.com
  baseurl_source: declared
  description: The Review API from BigOven — 6 operation(s) for review.
  name: BigOven Review API
  slug: bigoven-review-api
artifact_total: 177
collections:
- collection_type: open
  name: 1,000,000+ Recipe and Grocery List API (v2) Collection API
  slug: open-bigoven-collection-api
- collection_type: open
  name: 1,000,000+ Recipe and Grocery List API (v2) Collection GroceryList API
  slug: open-bigoven-grocerylist-api
- collection_type: open
  name: 1,000,000+ Recipe and Grocery List API (v2) Collection Images API
  slug: open-bigoven-images-api
- collection_type: open
  name: 1,000,000+ Recipe and Grocery List API (v2) Collection Me API
  slug: open-bigoven-me-api
- collection_type: open
  name: 1,000,000+ Recipe and Grocery List API (v2) Collection Note API
  slug: open-bigoven-note-api
- collection_type: open
  name: 1,000,000+ and Grocery List API (v2) Collection Recipe API
  slug: open-bigoven-recipe-api
common:
- group: design
  href: https://artifacts.apis.io/bigoven/rules/bigoven-rules.yml
  title: ''
  type: Spectral
  url: rules/bigoven-rules.yml
- group: design
  href: https://artifacts.apis.io/bigoven/rules/bigoven-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bigoven-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bigoven/json-ld/bigoven-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bigoven-context.jsonld
- group: design
  href: https://artifacts.apis.io/bigoven/vocabulary/bigoven-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bigoven-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bigoven/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bigoven/data-model/bigoven-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bigoven-data-model.yml
- group: design
  href: https://artifacts.apis.io/bigoven/errors/bigoven-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bigoven-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bigoven/conformance/bigoven-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bigoven-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bigoven/well-known/bigoven-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bigoven-well-known.yml
- group: other
  href: https://artifacts.apis.io/bigoven/hosts/bigoven-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bigoven-hosts.yml
- group: build
  href: https://artifacts.apis.io/bigoven/integrations/bigoven-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bigoven-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bigoven/vendors/bigoven-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bigoven-vendors.yml
- group: agent
  href: https://artifacts.apis.io/bigoven/agentic-access/bigoven-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bigoven-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bigoven/security/bigoven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigoven-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bigoven/authentication/bigoven-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bigoven-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigoven.com
- group: docs
  title: ''
  type: Documentation
  url: https://api2.bigoven.com/web/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/bigoven
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bigoven-com
- group: company
  title: ''
  type: Blog
  url: https://www.bigoven.com/article
- group: commercial
  title: ''
  type: Pricing
  url: https://api2.bigoven.com/web/documentation/feestructure
- group: other
  title: ''
  type: X
  url: https://x.com/bigoven
- group: commercial
  href: https://artifacts.apis.io/bigoven/plans/bigoven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bigoven-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bigoven/rate-limits/bigoven-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bigoven-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bigoven/finops/bigoven-finops.yml
  title: ''
  type: FinOps
  url: finops/bigoven-finops.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigoven.com/site/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bigoven.com/site/terms
created: '2026-06-13'
description: BigOven is a recipe and meal planning platform providing access to over 1,000,000 recipes via a REST API. Developers can search recipes, retrieve nutritional information, manage cloud-based grocery lists, and build diet and meal planning features. The API is offered by Aisle Ahead, Inc. and supports commercial food, nutrition, diet, and grocery applications.
examples:
- key_count: 7
  name: Collection_Collections
  slug: Collection_Collections
- key_count: 7
  name: Collection_Getcollection
  slug: Collection_GetCollection
- key_count: 7
  name: Collection_Getcollectionmeta
  slug: Collection_GetCollectionMeta
- key_count: 8
  name: Grocerylist_Addrecipe
  slug: GroceryList_AddRecipe
- key_count: 7
  name: Grocerylist_Delete
  slug: GroceryList_Delete
- key_count: 7
  name: Grocerylist_Deleteitembyguid
  slug: GroceryList_DeleteItemByGuid
- key_count: 8
  name: Grocerylist_Department
  slug: GroceryList_Department
- key_count: 7
  name: Grocerylist_Get
  slug: GroceryList_Get
- key_count: 8
  name: Grocerylist_Grocerylistitemguid
  slug: GroceryList_GroceryListItemGuid
- key_count: 7
  name: Grocerylist_Grocerylistremovemarkeditems
  slug: GroceryList_GroceryListRemoveMarkedItems
- key_count: 8
  name: Grocerylist_Post
  slug: GroceryList_Post
- key_count: 8
  name: Grocerylist_Postgrocerylistsync
  slug: GroceryList_PostGroceryListSync
- key_count: 7
  name: Images_Get
  slug: Images_Get
- key_count: 7
  name: Images_Getpendingbyuser
  slug: Images_GetPendingByUser
- key_count: 7
  name: Images_Getrecipephotos
  slug: Images_GetRecipePhotos
- key_count: 7
  name: Images_Getscanimages
  slug: Images_GetScanImages
- key_count: 7
  name: Images_Uploadrecipeimage
  slug: Images_UploadRecipeImage
- key_count: 7
  name: Images_Uploaduseravatar
  slug: Images_UploadUserAvatar
- key_count: 7
  name: Me_Getoptions
  slug: Me_GetOptions
- key_count: 7
  name: Me_Index
  slug: Me_Index
- key_count: 8
  name: Me_Putme
  slug: Me_PutMe
- key_count: 8
  name: Me_Putmepersonal
  slug: Me_PutMePersonal
- key_count: 8
  name: Me_Putmepreferences
  slug: Me_PutMePreferences
- key_count: 7
  name: Me_Skinny
  slug: Me_Skinny
- key_count: 7
  name: Note_Delete
  slug: Note_Delete
- key_count: 7
  name: Note_Get
  slug: Note_Get
- key_count: 7
  name: Note_Getnotes
  slug: Note_GetNotes
- key_count: 8
  name: Note_Post
  slug: Note_Post
- key_count: 8
  name: Note_Put
  slug: Note_Put
- key_count: 7
  name: Recipe_Autocomplete
  slug: Recipe_AutoComplete
- key_count: 7
  name: Recipe_Autocompleteallrecipes
  slug: Recipe_AutoCompleteAllRecipes
- key_count: 7
  name: Recipe_Autocompletemyrecipes
  slug: Recipe_AutoCompleteMyRecipes
- key_count: 7
  name: Recipe_Categories
  slug: Recipe_Categories
- key_count: 7
  name: Recipe_Delete
  slug: Recipe_Delete
- key_count: 8
  name: Recipe_Feedback
  slug: Recipe_Feedback
- key_count: 7
  name: Recipe_Get
  slug: Recipe_Get
- key_count: 7
  name: Recipe_Getactiverecipe
  slug: Recipe_GetActiveRecipe
- key_count: 7
  name: Recipe_Getrandomrecipe
  slug: Recipe_GetRandomRecipe
- key_count: 7
  name: Recipe_Getrecipewithsteps
  slug: Recipe_GetRecipeWithSteps
- key_count: 7
  name: Recipe_Getstep
  slug: Recipe_GetStep
- key_count: 7
  name: Recipe_Getstepnumber
  slug: Recipe_GetStepNumber
- key_count: 7
  name: Recipe_Getsteps
  slug: Recipe_GetSteps
- key_count: 7
  name: Recipe_Getv2
  slug: Recipe_GetV2
- key_count: 7
  name: Recipe_Post
  slug: Recipe_Post
- key_count: 7
  name: Recipe_Put
  slug: Recipe_Put
- key_count: 7
  name: Recipe_Raves
  slug: Recipe_Raves
- key_count: 7
  name: Recipe_Recentviews
  slug: Recipe_RecentViews
- key_count: 7
  name: Recipe_Recipesearch
  slug: Recipe_RecipeSearch
- key_count: 7
  name: Recipe_Recipesearchrandom
  slug: Recipe_RecipeSearchRandom
- key_count: 7
  name: Recipe_Related
  slug: Recipe_Related
- key_count: 6
  name: Recipe_Scan
  slug: Recipe_Scan
- key_count: 7
  name: Recipe_Zaprecipe
  slug: Recipe_ZapRecipe
- key_count: 7
  name: Review_Delete
  slug: Review_Delete
- key_count: 7
  name: Review_Deletereply
  slug: Review_DeleteReply
- key_count: 7
  name: Review_Get
  slug: Review_Get
- key_count: 7
  name: Review_Getreplies
  slug: Review_GetReplies
- key_count: 7
  name: Review_Getreviews
  slug: Review_GetReviews
- key_count: 7
  name: Review_Post
  slug: Review_Post
- key_count: 7
  name: Review_Postreply
  slug: Review_PostReply
- key_count: 7
  name: Review_Put
  slug: Review_Put
- key_count: 8
  name: Review_Putlegacy
  slug: Review_PutLegacy
- key_count: 7
  name: Review_Putreply
  slug: Review_PutReply
- key_count: 7
  name: Get  Recipe Recipeid Review
  slug: get--recipe-recipeId-review
- key_count: 7
  name: Get  Recipe Review Reviewid
  slug: get--recipe-review-reviewId
- key_count: 8
  name: Post  Grocerylist Item
  slug: post--grocerylist-item
- key_count: 8
  name: Put  Me Profile
  slug: put--me-profile
finops:
- has_sources: false
  method: generated
  name: BigOven Finops
  primary_unit: ''
  service_category: ''
  slug: bigoven-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bigoven.png
json_schemas:
- name: API2.Controllers.WebAPI.GroceryListController.DepartmentModel
  property_count: 1
  slug: api2.controllers.webapi.grocerylistcontroller.departmentmodel
- name: API2.Controllers.WebAPI.GroceryListController.PostGroceryListAddLineRequest
  property_count: 1
  slug: api2.controllers.webapi.grocerylistcontroller.postgrocerylistaddlinerequest
- name: API2.Controllers.WebAPI.GroceryListController.PostGroceryListRecipeRequest
  property_count: 3
  slug: api2.controllers.webapi.grocerylistcontroller.postgrocerylistreciperequest
- name: API2.Controllers.WebAPI.GroceryListController.PostGroceryListSyncRequest
  property_count: 2
  slug: api2.controllers.webapi.grocerylistcontroller.postgrocerylistsyncrequest
- name: API2.Controllers.WebAPI.GroceryListController.PostToGroceryListRecipeRequest
  property_count: 5
  slug: api2.controllers.webapi.grocerylistcontroller.posttogrocerylistreciperequest
- name: API2.Controllers.WebAPI.GroceryListController.UpdateItemByGuidRequest
  property_count: 7
  slug: api2.controllers.webapi.grocerylistcontroller.updateitembyguidrequest
- name: API2.Controllers.WebAPI.ImagesController.RecipePhotosResponse
  property_count: 2
  slug: api2.controllers.webapi.imagescontroller.recipephotosresponse
- name: API2.Controllers.WebAPI.MeController.EatingStyle
  property_count: 1
  slug: api2.controllers.webapi.mecontroller.eatingstyle
- name: API2.Controllers.WebAPI.MeController.Option
  property_count: 2
  slug: api2.controllers.webapi.mecontroller.option
- name: API2.Controllers.WebAPI.MeController.PreferenceOptions
  property_count: 1
  slug: api2.controllers.webapi.mecontroller.preferenceoptions
- name: API2.Controllers.WebAPI.NoteController.NoteRequest
  property_count: 10
  slug: api2.controllers.webapi.notecontroller.noterequest
- name: API2.Controllers.WebAPI.ReviewController.PostReplyReq
  property_count: 1
  slug: api2.controllers.webapi.reviewcontroller.postreplyreq
- name: API2.Controllers.WebAPI.ReviewController.ReviewRequest
  property_count: 5
  slug: api2.controllers.webapi.reviewcontroller.reviewrequest
- name: API2.Controllers.WebAPI.ReviewController.ReviewRequestLegacy
  property_count: 7
  slug: api2.controllers.webapi.reviewcontroller.reviewrequestlegacy
- name: API2.GroceryListDepartmentResult
  property_count: 2
  slug: api2.grocerylistdepartmentresult
- name: API2.Models.Accounting
  property_count: 4
  slug: api2.models.accounting
- name: API2.Models.BigOvenUser
  property_count: 6
  slug: api2.models.bigovenuser
- name: API2.Models.Counts
  property_count: 6
  slug: api2.models.counts
- name: API2.Models.Location
  property_count: 3
  slug: api2.models.location
- name: API2.Models.Personal
  property_count: 2
  slug: api2.models.personal
- name: API2.Models.Preference
  property_count: 1
  slug: api2.models.preference
- name: API2.Models.Profile
  property_count: 10
  slug: api2.models.profile
- name: API2.Models.Recipes.FeedbackDTO
  property_count: 1
  slug: api2.models.recipes.feedbackdto
- name: API2.Models.Recipes.RecipeResponse
  property_count: 47
  slug: api2.models.recipes.reciperesponse
- name: API2.Models.Recipes.RecipeVideoResponse
  property_count: 4
  slug: api2.models.recipes.recipevideoresponse
- name: API2.Result
  property_count: 3
  slug: api2.result
- name: API2.Controllers.WebAPI.GroceryListController.PostGroceryListRecipeRequest
  property_count: 3
  slug: bigoven-api2-controllers-web-api-grocery-list-controller-post-grocery-list-recipe-request
- name: API2.Controllers.WebAPI.GroceryListController.PostGroceryListSyncRequest
  property_count: 2
  slug: bigoven-api2-controllers-web-api-grocery-list-controller-post-grocery-list-sync-request
- name: API2.Controllers.WebAPI.GroceryListController.PostToGroceryListRecipeRequest
  property_count: 5
  slug: bigoven-api2-controllers-web-api-grocery-list-controller-post-to-grocery-list-recipe-request
- name: API2.Controllers.WebAPI.GroceryListController.UpdateItemByGuidRequest
  property_count: 7
  slug: bigoven-api2-controllers-web-api-grocery-list-controller-update-item-by-guid-request
- name: API2.Controllers.WebAPI.ImagesController.RecipePhotosResponse
  property_count: 2
  slug: bigoven-api2-controllers-web-api-images-controller-recipe-photos-response
- name: API2.Controllers.WebAPI.MeController.PreferenceOptions
  property_count: 1
  slug: bigoven-api2-controllers-web-api-me-controller-preference-options
- name: API2.Controllers.WebAPI.NoteController.NoteRequest
  property_count: 10
  slug: bigoven-api2-controllers-web-api-note-controller-note-request
- name: API2.Controllers.WebAPI.ReviewController.ReviewRequestLegacy
  property_count: 7
  slug: bigoven-api2-controllers-web-api-review-controller-review-request-legacy
- name: API2.Models.BigOvenUser
  property_count: 6
  slug: bigoven-api2-models-big-oven-user
- name: API2.Models.Personal
  property_count: 2
  slug: bigoven-api2-models-personal
- name: API2.Models.Preference
  property_count: 1
  slug: bigoven-api2-models-preference
- name: API2.Models.Profile
  property_count: 10
  slug: bigoven-api2-models-profile
- name: API2.Models.Recipes.RecipeResponse
  property_count: 47
  slug: bigoven-api2-models-recipes-recipe-response
- name: BigOven.Model.API.Image
  property_count: 14
  slug: bigoven-big-oven-model-api-image
- name: BigOven.Model.API.RecipeNoteList
  property_count: 2
  slug: bigoven-big-oven-model-api-recipe-note-list
- name: BigOven.Model.API.RecipeNote
  property_count: 10
  slug: bigoven-big-oven-model-api-recipe-note
- name: BigOven.Model.API.Recipe
  property_count: 45
  slug: bigoven-big-oven-model-api-recipe
- name: BigOven.Model.API.Reply
  property_count: 6
  slug: bigoven-big-oven-model-api-reply
- name: BigOven.Model.API.Review
  property_count: 14
  slug: bigoven-big-oven-model-api-review
- name: BigOven.Model.API2.CollectionInfo
  property_count: 11
  slug: bigoven-big-oven-model-api2-collection-info
- name: BigOven.Model.API2.GroceryList
  property_count: 4
  slug: bigoven-big-oven-model-api2-grocery-list
- name: BigOven.Model.API2.RecipeNote
  property_count: 10
  slug: bigoven-big-oven-model-api2-recipe-note
- name: BigOven.Model.API2.Recipe
  property_count: 46
  slug: bigoven-big-oven-model-api2-recipe
- name: BigOven.Model.API2.RecipeSearchResult
  property_count: 3
  slug: bigoven-big-oven-model-api2-recipe-search-result
- name: BigOven.Model.RecipeCategory
  property_count: 7
  slug: bigoven-big-oven-model-recipe-category
- name: BigOven.Model.RecipeInfoTiny
  property_count: 5
  slug: bigoven-big-oven-model-recipe-info-tiny
- name: BigOven.Model.ShoppingListLine
  property_count: 19
  slug: bigoven-big-oven-model-shopping-list-line
- name: System.Object
  property_count: 0
  slug: bigoven-system-object
- name: BigOven.Model.API.Grocery.GroceryList
  property_count: 4
  slug: bigoven.model.api.grocery.grocerylist
- name: BigOven.Model.API.Grocery.Item
  property_count: 13
  slug: bigoven.model.api.grocery.item
- name: BigOven.Model.API.Image
  property_count: 14
  slug: bigoven.model.api.image
- name: BigOven.Model.API.Ingredient
  property_count: 14
  slug: bigoven.model.api.ingredient
- name: BigOven.Model.API.IngredientInfo
  property_count: 4
  slug: bigoven.model.api.ingredientinfo
- name: BigOven.Model.API.NutritionInfo
  property_count: 23
  slug: bigoven.model.api.nutritioninfo
- name: BigOven.Model.API.Recipe
  property_count: 45
  slug: bigoven.model.api.recipe
- name: BigOven.Model.API.RecipeInfo
  property_count: 24
  slug: bigoven.model.api.recipeinfo
- name: BigOven.Model.API.RecipeNote
  property_count: 10
  slug: bigoven.model.api.recipenote
- name: BigOven.Model.API.RecipeNoteList
  property_count: 2
  slug: bigoven.model.api.recipenotelist
- name: BigOven.Model.API.Reply
  property_count: 6
  slug: bigoven.model.api.reply
- name: BigOven.Model.API.Review
  property_count: 14
  slug: bigoven.model.api.review
- name: BigOven.Model.API.UserInfo
  property_count: 13
  slug: bigoven.model.api.userinfo
- name: BigOven.Model.API.UserInfoTiny
  property_count: 5
  slug: bigoven.model.api.userinfotiny
- name: BigOven.Model.API2.CollectionInfo
  property_count: 11
  slug: bigoven.model.api2.collectioninfo
- name: BigOven.Model.API2.GroceryList
  property_count: 4
  slug: bigoven.model.api2.grocerylist
- name: BigOven.Model.API2.Photo
  property_count: 7
  slug: bigoven.model.api2.photo
- name: BigOven.Model.API2.Recipe
  property_count: 46
  slug: bigoven.model.api2.recipe
- name: BigOven.Model.API2.RecipeInfox
  property_count: 18
  slug: bigoven.model.api2.recipeinfox
- name: BigOven.Model.API2.RecipeNote
  property_count: 10
  slug: bigoven.model.api2.recipenote
- name: BigOven.Model.API2.RecipeSearchResult
  property_count: 3
  slug: bigoven.model.api2.recipesearchresult
- name: BigOven.Model.API2.UserInfoTinyx
  property_count: 5
  slug: bigoven.model.api2.userinfotinyx
- name: BigOven.Model.InstructionStep
  property_count: 3
  slug: bigoven.model.instructionstep
- name: BigOven.Model.RecipeCategory
  property_count: 7
  slug: bigoven.model.recipecategory
- name: BigOven.Model.RecipeInfoDateTuple2
  property_count: 2
  slug: bigoven.model.recipeinfodatetuple2
- name: BigOven.Model.RecipeInfoReviewTuple2
  property_count: 2
  slug: bigoven.model.recipeinforeviewtuple2
- name: BigOven.Model.RecipeInfoTiny
  property_count: 5
  slug: bigoven.model.recipeinfotiny
- name: BigOven.Model.ShoppingListLine
  property_count: 19
  slug: bigoven.model.shoppinglistline
- name: BigOven.Result
  property_count: 3
  slug: bigoven.result
- name: System.Object
  property_count: 0
  slug: system.object
jsonld:
- class_count: 55
  name: Bigoven Context
  property_count: 219
  slug: bigoven-context
- class_count: 0
  name: Bigoven Context
  property_count: 0
  slug: bigoven
layout: provider
modified: '2026-06-13'
name: BigOven
nav: Providers
network: true
overview: 'BigOven publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Collection API, GroceryList API, Images API, and 4 more. Tagged areas include Recipes, Meal Planning, Grocery Lists, Nutrition, and Food.


  The BigOven catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  BigOven''s developer surface includes authentication, documentation, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: BigOven Plans Pricing
  plan_count: 5
  slug: bigoven-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: BigOven Rate Limits
  slug: bigoven-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BigOven — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bigoven-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: BigOven API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 3
  slug: bigoven-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.18
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.1
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 13.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bigoven/bigoven-2026-06-20T173235.png
security:
- kind: authentication
  name: BigOven Authentication
  slug: bigoven-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: BigOven Domain Security
  slug: bigoven-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: bigoven-grocerylist-build
  slug: bigoven-grocerylist-build
  url: https://artifacts.apis.io/bigoven/skills/bigoven-grocerylist-build.md
- name: bigoven-note-create-and-retrieve
  slug: bigoven-note-create-and-retrieve
  url: https://artifacts.apis.io/bigoven/skills/bigoven-note-create-and-retrieve.md
- name: bigoven-recipe-search-and-fetch-steps
  slug: bigoven-recipe-search-and-fetch-steps
  url: https://artifacts.apis.io/bigoven/skills/bigoven-recipe-search-and-fetch-steps.md
- name: bigoven-upload-recipe-image
  slug: bigoven-upload-recipe-image
  url: https://artifacts.apis.io/bigoven/skills/bigoven-upload-recipe-image.md
slug: bigoven
tags:
- Recipes
- Meal Planning
- Grocery Lists
- Nutrition
- Food
- Cooking
website: https://www.bigoven.com
---
