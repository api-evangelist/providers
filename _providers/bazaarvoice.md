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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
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
    pagination_ratio: paginated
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
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Bazaarvoice Agentic Access
  operation_count: 79
  slug: bazaarvoice-agentic-access
  summary_line: 79 operations · 26 acting
api_count: 12
apis:
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Answers API from Bazaarvoice — 1 operation(s) for answers.
  name: Bazaarvoice Answers API
  phrasing_intents:
  - id: getQuestionsUsingPOSTAndQuestionId
    intent: List answers to a question
    question: How do I get all the answers to a specific question?
  - id: GetAnswer
    intent: Preview an answer submission
    question: Can I preview an answer before submitting it?
  - id: SubmitAnswer
    intent: Submit an answer to a question
    question: How do I submit an answer to a question on a product page?
  phrasing_ops: 3
  slug: bazaarvoice-answers-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Clients API from Bazaarvoice — 1 operation(s) for clients.
  name: Bazaarvoice Clients API
  phrasing_intents:
  - id: getStructuredDataV2
    intent: Fetch structured data for a product
    question: How do I get JSON-LD structured data for a product on my site?
  - id: getClientsByClientIdUgc
    intent: Fetch JSON-LD structured data for a product
    question: How do I get the structured data for one product on a client site?
  phrasing_ops: 2
  slug: bazaarvoice-clients-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Contributor API from Bazaarvoice — 3 operation(s) for contributor.
  name: Bazaarvoice Contributor API
  phrasing_intents:
  - id: clientGetSingularContributor
    intent: Look up a contributor by external ID
    question: How do I find one contributor's profile using their external ID?
  - id: contributorLookaheadSearch
    intent: Suggest contributors by name
    question: Can I suggest contributors as a user types a name?
  - id: getSingularContributor
    intent: Look up a contributor by external ID
    question: How do I fetch a contributor's profile by external ID?
  - id: searchContributors
    intent: Search contributors
    question: How do I search contributors matching a name?
  phrasing_ops: 4
  slug: bazaarvoice-contributor-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Lookahead API from Bazaarvoice — 1 operation(s) for lookahead.
  name: Bazaarvoice Lookahead API
  phrasing_intents:
  - id: catalogLookaheadSearch
    intent: Look ahead to products as users type
    question: How do I suggest products while a shopper types a search term?
  phrasing_ops: 1
  slug: bazaarvoice-lookahead-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Questions API from Bazaarvoice — 4 operation(s) for questions.
  name: Bazaarvoice Questions API
  phrasing_intents:
  - id: getQuestionById
    intent: Get a question by legacy internal ID
    question: How do I fetch a single question when I only have its legacy internal ID?
  - id: getQuestionByIdAndClientId
    intent: Get a question by legacy internal ID and client ID
    question: How do I look up a question when I know both the client ID and the legacy internal ID?
  - id: searchQuestionsUsingPOST
    intent: Search questions with a POST body
    question: How do I search questions using the POST questions endpoint with a body of filters?
  - id: searchQuestionsUsingPOSTAndClientId
    intent: Search product questions
    question: Can I search questions asked about products on my site?
  - id: GetQuestion
    intent: Preview a question submission
    question: Can I preview a question before submitting it?
  - id: SubmitQuestion
    intent: Submit a question
    question: How do I submit a question from my server?
  phrasing_ops: 6
  slug: bazaarvoice-questions-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: Search for reviews
  name: Bazaarvoice Reviews API
  phrasing_intents:
  - id: getReviewById
    intent: Get a review by legacy ID
    question: How do I fetch one review when I only have its legacy internal ID?
  - id: getReviewByIdAndClientId
    intent: Get a review by legacy ID for a client
    question: How do I fetch a review using its legacy ID and the client ID in the path?
  - id: searchReviewsUsingPOST
    intent: Search reviews with a POST body
    question: How do I search reviews with a POST body and a client ID header?
  - id: searchReviewsUsingPOSTAndClientId
    intent: Search a client's reviews
    question: How do I find reviews posted by customers about products?
  phrasing_ops: 4
  slug: bazaarvoice-reviews-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Authenticateuser API from Bazaarvoice — 1 operation(s) for authenticateuser.
  name: Bazaarvoice Authenticateuser API
  phrasing_intents:
  - id: AuthenticateUser
    intent: Authenticate a user with a token
    question: How do I authenticate a user with the token from their email?
  phrasing_ops: 1
  slug: bazaarvoice-authenticateuser-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Author API from Bazaarvoice — 2 operation(s) for author.
  name: Bazaarvoice Author API
  phrasing_intents:
  - id: getAuthorRelationship
    intent: Get the author of a client response
    question: Who wrote a client response, using its response guid?
  - id: getAuthor
    intent: Get the author of a client response
    question: Can I get the author of a client response by its guid?
  phrasing_ops: 2
  slug: bazaarvoice-author-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Client Response API from Bazaarvoice — 3 operation(s) for client response.
  name: Bazaarvoice Client Response API
  phrasing_intents:
  - id: countResponsesForReviews
    intent: Count client responses for reviews
    question: How many client responses exist for a batch of reviews?
  - id: getClientResponse
    intent: Get a client response
    question: How do I read one client response by its ID?
  - id: deleteClientResponse
    intent: Delete a client response
    question: How do I delete a client response a customer submitted?
  - id: updateClientResponse
    intent: Update a client response
    question: How do I edit an existing client response?
  - id: getClientResponseForReview
    intent: Get client responses for a review
    question: Which client responses have been submitted for a particular review?
  - id: createClientResponseForReview
    intent: Submit a client response to a review
    question: How do I respond as a brand to a customer review?
  phrasing_ops: 6
  slug: bazaarvoice-client-response-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Comments API from Bazaarvoice — 1 operation(s) for comments.
  name: Bazaarvoice Comments API
  phrasing_intents:
  - id: GetComment
    intent: Preview a comment form for a review
    question: How do I preview the comment form for a review before the reviewer posts?
  - id: SubmitComment
    intent: Submit a review comment
    question: How do I post a comment on a review?
  phrasing_ops: 2
  slug: bazaarvoice-comments-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  conformant_ops: 0
  description: The default API from Bazaarvoice — 8 operation(s) for default.
  name: Bazaarvoice Default API
  phrasing_intents:
  - id: getDataReviewsJson
    intent: List product reviews
    question: How do I show customer reviews for a product?
  - id: getDataReviewcommentsJson
    intent: List comments on reviews
    question: How do I show the comments left on a product's reviews?
  - id: getDataQuestionsJson
    intent: List product questions
    question: How do I show the questions customers have asked about a product?
  - id: getDataAnswersJson
    intent: List answers to product questions
    question: How do I show the answers given to questions about a product?
  - id: getDataAuthorsJson
    intent: List review, question and answer authors
    question: Who are the customers who have written reviews, questions and answers?
  - id: getDataProductsJson
    intent: List products
    question: How do I get details about a product or all products for a passkey?
  - id: getDataCategoriesJson
    intent: List product categories
    question: What product categories exist for a passkey?
  - id: getDataStatisticsJson
    intent: Get review and question statistics
    question: How many reviews and questions does a product have?
  phrasing_ops: 8
  slug: bazaarvoice-default-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The expressions API from Bazaarvoice — 1 operation(s) for expressions.
  name: Bazaarvoice Expressions API
  phrasing_intents:
  - id: getFeatureExpressions
    intent: Get sentiment expressions for a product feature
    question: What positive and negative expressions are people using for a feature of a product?
  phrasing_ops: 1
  slug: bazaarvoice-expressions-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Facebook API from Bazaarvoice — 4 operation(s) for facebook.
  name: Bazaarvoice Facebook API
  phrasing_intents:
  - id: getV1FacebookMedia
    intent: List a user's Facebook media
    question: How do I pull a user's Facebook photos and videos into my app?
  - id: getV1FacebookAlbums
    intent: List a user's Facebook albums
    question: Which albums has a user uploaded media to on Facebook?
  - id: getV1FacebookAlbumsByAlbumIdMedia
    intent: List media in a Facebook album
    question: How do I get the photos inside one Facebook album?
  - id: getV1FacebookAuthByAccessTokenValidation
    intent: Validate a Facebook access token
    question: Is a given Facebook OAuth token still valid?
  phrasing_ops: 4
  slug: bazaarvoice-facebook-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The features API from Bazaarvoice — 3 operation(s) for features.
  name: Bazaarvoice Features API
  phrasing_intents:
  - id: getTopFeatureQuotes
    intent: Get the best and worst features of a product
    question: What are the top-rated and worst features of a product?
  - id: getSummarisedFeaturesWithQuotes
    intent: Get quotes for one feature
    question: Can I see the quotes that mention a specific feature?
  - id: getAllFeaturesForProduct
    intent: List all features of a product
    question: What features does a product have?
  phrasing_ops: 3
  slug: bazaarvoice-features-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Feedback API from Bazaarvoice — 2 operation(s) for feedback.
  name: Bazaarvoice Feedback API
  phrasing_intents:
  - id: SubmitFeedback
    intent: Submit feedback on content
    question: How do I report a review as inappropriate?
  - id: DsaFeedabackUrl
    intent: Generate a DSA feedback form URL
    question: How do I get a form URL for users to report content?
  phrasing_ops: 2
  slug: bazaarvoice-feedback-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Instagram API from Bazaarvoice — 3 operation(s) for instagram.
  name: Bazaarvoice Instagram API
  phrasing_intents:
  - id: getV1InstagramMedia
    intent: List Instagram media for the user
    question: How do I pull my Instagram photos into the platform?
  - id: getV1InstagramAuthByAccessTokenValidation
    intent: Validate an Instagram access token
    question: Is this Instagram token still valid?
  - id: getV1InstagramAuthByCodeExchange
    intent: Exchange an Instagram auth code for a token
    question: How do I turn an Instagram auth code into a long-life token?
  phrasing_ops: 3
  slug: bazaarvoice-instagram-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Media API from Bazaarvoice — 4 operation(s) for media.
  name: Bazaarvoice Media API
  phrasing_intents:
  - id: getV1MediaByDataSourceId
    intent: List media items for a data source
    question: How do I pull all the media items from one of my data sources?
  - id: getV1MediaByDataSourceIdItemsByItemId
    intent: Get one media item
    question: How do I fetch a single media item by its ID?
  - id: getV1MediaByDataSourceIdItemsByItemIdRecommendations
    intent: Get media recommendations for an item
    question: How do I show similar media items to a product photo?
  - id: getV1MediaByDataSourceIdImagesTop
    intent: Get the top media image for a data source
    question: What is the top-rated image for a data source?
  phrasing_ops: 4
  slug: bazaarvoice-media-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Meta API from Bazaarvoice — 1 operation(s) for meta.
  name: Bazaarvoice Meta API
  phrasing_intents:
  - id: getApiV1Version
    intent: Get the server version
    question: Which version of the media server is running?
  phrasing_ops: 1
  slug: bazaarvoice-meta-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: Enables clients to manage end-user subscriptions to email notifications.
  name: Bazaarvoice Notifications/{client}/subscriptions API
  phrasing_intents:
  - id: fetchOptInByPage
    intent: List emails subscribed to an email type
    question: Which email addresses have opted in to a particular notification type?
  - id: fetchOptOutByPage
    intent: List emails unsubscribed from an email type
    question: Which email addresses have opted out of a notification type?
  - id: subscribe
    intent: Subscribe an email to a notification type
    question: How do I add an email address to the opt-in list for a notification type?
  - id: unsubscribe
    intent: Unsubscribe an email from a notification type
    question: How do I remove an email address from a notification type?
  phrasing_ops: 4
  slug: bazaarvoice-notifications-client-subscriptions-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The ProgressiveSubmit API from Bazaarvoice — 2 operation(s) for progressivesubmit.
  name: Bazaarvoice Progressive Submit API
  phrasing_intents:
  - id: postDataInitiateSubmitJson
    intent: Get product info to start a review form
    question: How do I load product details to set up a review submission form?
  - id: postDataProgressiveSubmitJson
    intent: Submit review form fields progressively
    question: Can I save a review form step by step and continue later?
  phrasing_ops: 2
  slug: bazaarvoice-progressivesubmit-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The quotes API from Bazaarvoice — 1 operation(s) for quotes.
  name: Bazaarvoice Quotes API
  phrasing_intents:
  - id: getProductQuotes
    intent: Get top positive quotes for a product
    question: What are the most positive quotes from customers about a product?
  phrasing_ops: 1
  slug: bazaarvoice-quotes-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Report API from Bazaarvoice — 1 operation(s) for report.
  name: Bazaarvoice Report API
  phrasing_intents:
  - id: postV1MediaReportByDataSourceIdItemsByItemId
    intent: Report a media item
    question: How do I report an image or video a visitor posted?
  phrasing_ops: 1
  slug: bazaarvoice-report-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Review API from Bazaarvoice — 2 operation(s) for review.
  name: Bazaarvoice Review API
  phrasing_intents:
  - id: getReview
    intent: Get the review behind a client response
    question: What does the shopper's review say that a client response was written against?
  - id: getReviewRelationship
    intent: Get the review relationship for a client response
    question: Which review is a client response related to, using the relationship endpoint?
  phrasing_ops: 2
  slug: bazaarvoice-review-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Step 1 API from Bazaarvoice — 2 operation(s) for step 1.
  name: Bazaarvoice Step 1 API
  phrasing_intents:
  - id: requestmanifestfilelist
    intent: Get the DCE manifest file list
    question: Where are the manifest files for the displayable content export?
  - id: getPsiV1Data
    intent: Get the PSI manifest file list
    question: Where are the manifest files for the product sentiment export?
  phrasing_ops: 2
  slug: bazaarvoice-step-1-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Structured Data API from Bazaarvoice — 1 operation(s) for structured data.
  name: Bazaarvoice Structured Data API
  phrasing_intents:
  - id: getV1StructuredDataContent
    intent: Get Schema.org structured data for galleries
    question: How do I get structured data for several galleries at once?
  phrasing_ops: 1
  slug: bazaarvoice-structured-data-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Submitreview API from Bazaarvoice — 1 operation(s) for submitreview.
  name: Bazaarvoice Submitreview API
  phrasing_intents:
  - id: GetReviewPreview
    intent: Preview a review form for a product
    question: How do I preview the review form for a product before submitting?
  - id: SubmitReview
    intent: Submit a review for a product
    question: How do I submit a customer review for a product?
  phrasing_ops: 2
  slug: bazaarvoice-submitreview-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Transactions API from Bazaarvoice — 3 operation(s) for transactions.
  name: Bazaarvoice Transactions API
  phrasing_intents:
  - id: ingestTransaction
    intent: Record a single customer transaction
    question: How do I record one customer's purchase so review requests are sent?
  - id: ingestBulkTransaction
    intent: Record many customer transactions at once
    question: Can I submit a batch of customer transactions in one request?
  - id: invalidateTransaction
    intent: Invalidate a transaction
    question: Can I cancel a review request for a transaction that was recorded by mistake?
  phrasing_ops: 3
  slug: bazaarvoice-transactions-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Upload API from Bazaarvoice — 3 operation(s) for upload.
  name: Bazaarvoice Upload API
  phrasing_intents:
  - id: postV1UploadByDataSourceId
    intent: Upload a media item to a data source
    question: How do I upload a photo or video to a data source?
  - id: postV1UploadByDataSourceIdSubmit
    intent: Submit uploaded content for a data source
    question: How do I submit media I've already uploaded to a data source?
  - id: getV1UploadByDataSourceIdVideoStatusByVideoId
    intent: Check a video's transcode job status
    question: Has my uploaded video finished transcoding?
  phrasing_ops: 3
  slug: bazaarvoice-upload-api
- baseURL: https://api.bazaarvoice.com
  baseurl_source: declared
  description: The Uploadphoto API from Bazaarvoice — 1 operation(s) for uploadphoto.
  name: Bazaarvoice Uploadphoto API
  phrasing_intents:
  - id: UploadPhoto
    intent: Upload a photo for a review, question or answer
    question: How do I attach a photo to a review or answer?
  phrasing_ops: 1
  slug: bazaarvoice-uploadphoto-api
artifact_total: 65
collections:
- collection_type: postman
  name: Bazaarvoice Notifications Subscriptions API
  slug: postman-bazaarvoice-notifications-subscriptions-api
- collection_type: postman
  name: Bazaarvoice Privacy API
  slug: postman-bazaarvoice-privacy-api
- collection_type: postman
  name: Bazaarvoice Response API
  slug: postman-bazaarvoice-response-api
- collection_type: open
  name: Bazaarvoice Content Search Answers API
  slug: open-bazaarvoice-answers-api
- collection_type: open
  name: SEO
  slug: open-bazaarvoice-authentic-discovery
- collection_type: open
  name: Bazaarvoice Content Search Answers Clients API
  slug: open-bazaarvoice-clients-api
- collection_type: open
  name: Bazaarvoice Content Search Answers Contributor API
  slug: open-bazaarvoice-contributor-api
- collection_type: open
  name: Conversations Display API
  slug: open-bazaarvoice-conversations-display
- collection_type: open
  name: Conversation Submission API
  slug: open-bazaarvoice-conversations-submission
- collection_type: open
  name: Step 1
  slug: open-bazaarvoice-displayable-content-export
- collection_type: open
  name: Bazaarvoice Content Search Answers Lookahead API
  slug: open-bazaarvoice-lookahead-api
- collection_type: open
  name: Notifications Subscriptions API
  slug: open-bazaarvoice-notifications-subscriptions
- collection_type: open
  name: Step 1
  slug: open-bazaarvoice-product-sentiment-export
- collection_type: open
  name: Product Sentiment API
  slug: open-bazaarvoice-product-sentiment
- collection_type: open
  name: Bazaarvoice Content Search Answers Questions API
  slug: open-bazaarvoice-questions-api
- collection_type: open
  name: Count Client Response
  slug: open-bazaarvoice-response-count
- collection_type: open
  name: Response API
  slug: open-bazaarvoice-response
- collection_type: open
  name: Media API
  slug: open-bazaarvoice-social-commerce-media
- collection_type: open
  name: Transactions API
  slug: open-bazaarvoice-transactions
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bazaarvoice.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.bazaarvoice.com/
- group: other
  href: https://artifacts.apis.io/bazaarvoice/capabilities/bazaarvoice-capability-edges.yml
  title: Bazaarvoice Business Capability Map
  type: CapabilityMap
  url: capabilities/bazaarvoice-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-conversations-display-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-conversations-display-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-conversations-submission-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-conversations-submission-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-response-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-response-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-response-count-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-response-count-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-notifications-subscriptions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-notifications-subscriptions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-transactions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-transactions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-product-sentiment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-product-sentiment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-social-commerce-media-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-social-commerce-media-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-authentic-discovery-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-authentic-discovery-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-displayable-content-export-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-displayable-content-export-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-product-sentiment-export-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-product-sentiment-export-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bazaarvoice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bazaarvoice.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bazaarvoice.com/conversations-api/reference/v5.4
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bazaarvoice.com/v1.0-ConversationsAPI/docs/home
- group: operate
  title: ''
  type: Support
  url: https://developer.bazaarvoice.com/conversations-api/getting-help
- group: company
  title: ''
  type: Blog
  url: https://blog.developer.bazaarvoice.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bazaarvoice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bazaarvoice.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bazaarvoice.com/legal/terms-of-use/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bazaarvoice.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bazaarvoice.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.bazaarvoice.com/v1.0-ConversationsAPI/docs/upgrade-guide
- group: auth
  href: https://artifacts.apis.io/bazaarvoice/authentication/bazaarvoice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bazaarvoice-authentication.yml
- group: build
  href: https://artifacts.apis.io/bazaarvoice/packages/bazaarvoice-packages.yml
  title: ''
  type: Packages
  url: packages/bazaarvoice-packages.yml
- group: build
  href: https://artifacts.apis.io/bazaarvoice/packages/bazaarvoice-packages.yml
  title: ''
  type: SDKs
  url: packages/bazaarvoice-packages.yml
- group: agent
  href: https://artifacts.apis.io/bazaarvoice/mcp/bazaarvoice-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bazaarvoice-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bazaarvoice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bazaarvoice/agentic-access/bazaarvoice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bazaarvoice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bazaarvoice/security/bazaarvoice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bazaarvoice-domain-security.yml
- group: design
  href: https://artifacts.apis.io/bazaarvoice/conventions/bazaarvoice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bazaarvoice-conventions.yml
- group: design
  href: https://artifacts.apis.io/bazaarvoice/errors/bazaarvoice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bazaarvoice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bazaarvoice/lifecycle/bazaarvoice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bazaarvoice-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bazaarvoice/changelog/bazaarvoice-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bazaarvoice-changelog.yml
- group: operate
  href: https://artifacts.apis.io/bazaarvoice/rate-limits/bazaarvoice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bazaarvoice-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bazaarvoice/conformance/bazaarvoice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bazaarvoice-conformance.yml
- group: design
  href: https://artifacts.apis.io/bazaarvoice/data-model/bazaarvoice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bazaarvoice-data-model.yml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/overlays/bazaarvoice-content-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bazaarvoice-content-search-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bazaarvoice/llms/bazaarvoice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bazaarvoice-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://www.bazaarvoice.com/legal/vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/bazaarvoice/security/bazaarvoice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bazaarvoice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bazaarvoice/security/bazaarvoice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bazaarvoice-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bazaarvoice.com/company/trust/security/
- group: start
  href: https://artifacts.apis.io/bazaarvoice/sandbox/bazaarvoice-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bazaarvoice-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bazaarvoice/components/bazaarvoice-components.yml
  title: ''
  type: Components
  url: components/bazaarvoice-components.yml
- group: commercial
  href: https://artifacts.apis.io/bazaarvoice/plans/bazaarvoice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bazaarvoice-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/bazaarvoice/postman/_index.yml
  title: ''
  type: Postman
  url: postman/_index.yml
- group: start
  title: ''
  type: Login
  url: https://portal.bazaarvoice.com
- group: operate
  title: Bazaarvoice Support Center
  type: Support
  url: https://support.bazaarvoice.com/
- group: agent
  href: https://artifacts.apis.io/bazaarvoice/llms/_index.yml
  title: Per-product llms.txt set (13 documents)
  type: LLMsTxt
  url: llms/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bazaarvoice/terms/bazaarvoice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bazaarvoice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/privacy/bazaarvoice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bazaarvoice-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/bazaarvoice/deprecation/bazaarvoice-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/bazaarvoice-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/compliance/bazaarvoice-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bazaarvoice-compliance.yml
- group: other
  href: https://artifacts.apis.io/bazaarvoice/eligibility/bazaarvoice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bazaarvoice-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bazaarvoice/data-license/bazaarvoice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bazaarvoice-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bazaarvoice/qtype
created: '2026-07-17'
description: 'Bazaarvoice operates a retail and brand user-generated-content network that collects, moderates, syndicates and now makes machine-discoverable the ratings, reviews, questions and answers, and visual content published across thousands of brand and retailer sites. Its developer portal publishes twelve product sections and eleven distinct OpenAPI documents: the Conversations Display and Conversations Submission APIs for retrieving and posting UGC, the V2.0 Content Search API, the Response API for brand replies, the Transactions API for scheduling review requests, the Product Sentiment API for NLP-derived feature insight, the Notifications Subscriptions and Privacy APIs, the Social Commerce Display API for visual UGC, bulk Displayable Content and Product Sentiment exports, and the Authentic Discovery API, which returns Schema.org JSON-LD so AI crawlers that do not run JavaScript can read a product''s reviews. Authentication varies by product - a Portal-managed passkey (Bv-Passkey
  header or Passkey query parameter), HTTP bearer tokens from 2-legged or 3-legged OAuth2, or an X-Curalate-Api-Key header on the acquired Curalate social-commerce platform. Bazaarvoice serves a real llms.txt on every documentation section, publishes first-party Postman collections and iOS, Android, SEO, Magento and Salesforce Commerce SDKs on GitHub, and is ISO/IEC 27001 certified with a HackerOne vulnerability disclosure policy.'
finops:
- has_sources: true
  method: derived
  name: Bazaarvoice Finops
  primary_unit: ''
  service_category: ''
  slug: bazaarvoice-finops
  template: true
image: https://github.com/bazaarvoice.png
layout: provider
modified: '2026-10-06'
name: Bazaarvoice
nav: Providers
network: true
overview: 'Bazaarvoice publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Answers API, Clients API, Contributor API, and 26 more. Tagged areas include BazaarVoice, Company, Reviews, Ratings, and User Generated Content.


  The Bazaarvoice catalog on APIs.io includes 1 Spectral governance ruleset.


  Bazaarvoice''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 53 more developer resources.'
plans:
- name: Bazaarvoice Plans Pricing
  plan_count: 6
  slug: bazaarvoice-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Bazaarvoice Rate Limits
  slug: bazaarvoice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Bazaarvoice API Rules
  rule_count: 59
  severity_counts:
    error: 39
    hint: 0
    info: 8
    warn: 12
  slug: bazaarvoice-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.52
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 50.7
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bazaarvoice/bazaarvoice-2026-07-25T202455.png
security:
- kind: authentication
  name: Bazaarvoice Authentication
  slug: bazaarvoice-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: Bazaarvoice Domain Security
  slug: bazaarvoice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bazaarvoice Vulnerability Disclosure
  slug: bazaarvoice-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Bazaarvoice Trust Center
  slug: bazaarvoice-trust-center
  summary_line: ISO/IEC 27001:2013, CSA CAIQ, GDPR, CCPA
skill_count: 8
skills:
- name: Make UGC visible to AI crawlers with Authentic Discovery
  slug: bazaarvoice-authentic-discovery-jsonld
  url: https://artifacts.apis.io/bazaarvoice/skills/bazaarvoice-authentic-discovery-jsonld.md
- name: Send purchase transactions to trigger review requests
  slug: bazaarvoice-ingest-transactions
  url: https://artifacts.apis.io/bazaarvoice/skills/bazaarvoice-ingest-transactions.md
- name: Manage email notification opt-in and opt-out lists
  slug: bazaarvoice-notification-subscriptions
  url: https://artifacts.apis.io/bazaarvoice/skills/bazaarvoice-notification-subscriptions.md
- name: Read AI product-sentiment features and quotes
  slug: bazaarvoice-product-sentiment
  url: https://artifacts.apis.io/bazaarvoice/skills/bazaarvoice-product-sentiment.md
- name: Respond to reviews as a brand
  slug: bazaarvoice-respond-to-reviews
  url: https://artifacts.apis.io/bazaarvoice/skills/bazaarvoice-respond-to-reviews.md
- name: Search Bazaarvoice UGC (reviews and questions)
  slug: bazaarvoice-search-ugc
  url: https://artifacts.apis.io/bazaarvoice/skills/bazaarvoice-search-ugc.md
- name: Fetch Bazaarvoice structured data for SEO
  slug: bazaarvoice-structured-data-seo
  url: https://artifacts.apis.io/bazaarvoice/skills/bazaarvoice-structured-data-seo.md
- name: Submit a review to Bazaarvoice
  slug: bazaarvoice-submit-review
  url: https://artifacts.apis.io/bazaarvoice/skills/bazaarvoice-submit-review.md
slug: bazaarvoice
tags:
- BazaarVoice
- Company
- Reviews
- Ratings
- User Generated Content
- Retail
- E-Commerce
- Product Reviews
- Syndication
- Social Commerce
- SEO
website: https://www.bazaarvoice.com/
---
