---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band: agent-native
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GoFundMe Pro's single sign-on service, implemented against OpenID Connect, letting third-party apps register and log people in with their Classy/GoFundMe Pro account. Authorization endpoint at login.c
  name: Classy Login (OpenID Connect SSO)
  slug: classy-login-openid-connect-sso
- description: Payment and embedded-checkout service behind GoFundMe Pro donation and registration flows. Ships a JavaScript embedded-checkout library (classypay.js) that renders a hosted checkout form into a host p
  name: Classy Pay
  slug: classy-pay
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: An acknowledgement is a means of indicating that the member who made a transaction has been formally thanked. Every acknowledgement is made by the associated member, optionally on behalf of another fu
  name: GoFundMe Acknowledgement API
  phrasing_intents:
  - id: listAcknowledgements
    intent: List acknowledgements for a transaction
    question: Which donors have been acknowledged for a transaction?
  - id: createAcknowledgement
    intent: Acknowledge a donation to a transaction
    question: How do I acknowledge a donor's contribution to a transaction?
  phrasing_ops: 2
  slug: gofundme-acknowledgement-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: An activity is a record of an interaction with the GoFundMe Pro platform. Activity types include creating a new donation, creating a new fundraising page or team, adding a new team member, and more. A
  name: GoFundMe Activity API
  phrasing_intents:
  - id: listCampaignActivities
    intent: List a campaign's activity
    question: What has happened on a campaign over time?
  - id: listFundraisingPageActivities
    intent: List a fundraising page's activity
    question: What has been happening on a given fundraising page?
  - id: listFundraisingTeamActivities
    intent: List a fundraising team's activity
    question: What activity has a fundraising team been doing?
  - id: listOrganizationActivities
    intent: List an organization's activity
    question: What has an organization been doing across its pages?
  phrasing_ops: 4
  slug: gofundme-activity-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Annual Summary
  name: GoFundMe Annual Summary API
  phrasing_intents:
  - id: getOrganizationAsrBatch
    intent: Get an organization's annual summary batch
    question: Has my organization already generated annual summary reports for a year?
  - id: generateOrganizationAsrBatch
    intent: Generate annual summary reports for all supporters
    question: How do I generate summary reports for every supporter who gave in a year?
  - id: downloadBatchAsrPdf
    intent: Download a supporter's summary PDF from a batch
    question: Where do I get a supporter's summary PDF after the batch is done?
  - id: updateOrganizationAsrBatchSchedule
    intent: Reschedule or change the audience of a summary batch
    question: Can I change when an organization's summary batch goes out?
  - id: sendSupporterAnnualSummaryEmail
    intent: Send a supporter their summary email
    question: Can an admin send a single supporter their annual summary email?
  - id: generateSupporterAnnualSummary
    intent: Generate a supporter's summary report PDF
    question: How do I generate a summary report for one supporter?
  phrasing_ops: 6
  slug: gofundme-annual-summary-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: 'Answer objects represent an answer to a Question that is associated with an answerable_type (referenced by answerable_id and answerable_type), supported types include: fundraising_page, fundraising_te'
  name: GoFundMe Answer API
  phrasing_intents:
  - id: listFundraisingPageAnswers
    intent: List answers on a fundraising page
    question: What answers have been given to questions on a fundraising page?
  - id: createFundraisingPageAnswer
    intent: Answer a question on a fundraising page
    question: How do I answer a question asked on a fundraising page?
  - id: listFundraisingTeamAnswers
    intent: List answers on a fundraising team
    question: What answers have been given to questions on a fundraising team?
  - id: createFundraisingTeamAnswer
    intent: Answer a question on a fundraising team
    question: How do I answer a question asked on a fundraising team?
  - id: listOrganizationAnswers
    intent: List answers on an organization
    question: What answers have been given to questions on an organization?
  - id: listQuestionAnswers
    intent: List answers to a question
    question: Which answers have been given to a particular question?
  - id: listRegistrationAnswers
    intent: List answers on a registration
    question: What answers have been given to questions on a registration?
  - id: createRegistrationAnswer
    intent: Answer a question on a registration
    question: How do I answer a question on a registration?
  phrasing_ops: 9
  slug: gofundme-answer-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: An App represents a client that can interact with GoFundMe Pro API.
  name: GoFundMe API App API
  phrasing_intents:
  - id: fetchClientProfile
    intent: Show a client's profile
    question: What does a client's profile look like?
  phrasing_ops: 1
  slug: gofundme-api-app-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: 'An appeal set is a group of campaign specific appeals for social media. The current appeals that are supported include Facebook, Twitter, SMS, and Email. There is one set of appeals per campaign, and '
  name: GoFundMe Appeal Set API
  phrasing_intents:
  - id: fetchCampaignAppealSet
    intent: Get a campaign's appeal set
    question: What appeal set is a campaign using?
  - id: createCampaignAppealSet
    intent: Create an appeal set for a campaign
    question: How do I set up social appeals for a campaign?
  - id: fetchAppealSet
    intent: Get an appeal set by ID
    question: What text and video are in a particular appeal set?
  - id: updateAppealSet
    intent: Update an appeal set
    question: Can I change the text or video in an appeal set?
  phrasing_ops: 4
  slug: gofundme-appeal-set-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Organizations can have branding images and styles that will be applied to various areas of the GoFundMe Pro platform. Examples include changing the GoFundMe Pro logo to the organization logo, adding a
  name: GoFundMe Branding API
  phrasing_intents:
  - id: updateOrganizationBranding
    intent: Brand a GoFundMe organization
    question: How do I change the colors and fonts on a fundraiser organization's page?
  phrasing_ops: 1
  slug: gofundme-branding-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Brandkit
  name: GoFundMe Brandkit API
  phrasing_intents:
  - id: listBrandkitImages
    intent: List brandkit images
    question: Which brandkit images does my organization have?
  - id: uploadBrandkitImage
    intent: Upload images to the brandkit
    question: How do I add a logo or image to my organization's brandkit?
  - id: deleteBrandkitImage
    intent: Delete images from the brandkit
    question: How do I remove old images from my brandkit?
  - id: updateBrandkitImage
    intent: Update a brandkit image
    question: Can I rename a brandkit image?
  phrasing_ops: 4
  slug: gofundme-brandkit-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: The fundraising aspect of GoFundMe Pro takes place within Campaigns and Events. Use the campaign endpoint to retrieve information about a campaign by its unique ID.
  name: GoFundMe Campaign API
  phrasing_intents:
  - id: duplicateCampaign
    intent: Create a campaign from a template
    question: How do I duplicate an existing campaign as a new one?
  - id: fetchCampaign
    intent: Get a campaign's details
    question: What are the details of a specific campaign?
  - id: updateCampaign
    intent: Update a campaign
    question: How do I rename a fundraising campaign?
  - id: checkSlugAvailable
    intent: Check if a custom URL is available
    question: Is a custom URL already taken?
  - id: publishCampaign
    intent: Publish a campaign
    question: How do I go live with a campaign?
  - id: unpublishCampaign
    intent: Unpublish a campaign
    question: How do I take a campaign off the website?
  - id: deactivateCampaign
    intent: Deactivate a campaign
    question: How do I deactivate a campaign so it stops taking donations?
  - id: reactivateCampaign
    intent: Reactivate a campaign
    question: How do I bring a deactivated campaign back online?
  phrasing_ops: 9
  slug: gofundme-campaign-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Campaign Channel is an Integration channel association available for specific Campaign. Integration channels will be like Facebook, Double the Donation. Campign Channel have channel specific flags and
  name: GoFundMe Campaign Channel API
  phrasing_intents:
  - id: listCampaignChannels
    intent: List a campaign's channels
    question: Which channels are connected to a campaign?
  - id: createCampaignChannel
    intent: Create a channel on a campaign
    question: How do I add a new channel to a campaign?
  - id: updateCampaignChannel
    intent: Update a campaign channel
    question: Can I disable a channel on a campaign?
  phrasing_ops: 3
  slug: gofundme-campaign-channel-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A Credential Set is fundamentally a record that dictates what a user can do or access within a Campaign or Organization context in the API.
  name: GoFundMe Campaign Credential Set API
  phrasing_intents:
  - id: listCampaignCredentialSets
    intent: List credential sets for a campaign
    question: Which credential sets are attached to a campaign?
  - id: createCampaignCredentialSet
    intent: Add a credential set to a campaign
    question: How do I attach a credential set to a campaign?
  - id: fetchCampaignCredentialSet
    intent: Get a credential set
    question: What member is a credential set linked to?
  - id: deleteCampaignCredentialSet
    intent: Delete a credential set
    question: Can I remove a credential set from a campaign?
  phrasing_ops: 4
  slug: gofundme-campaign-credential-set-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A Campaign Series is a time series of campaigns.
  name: GoFundMe Campaign Series API
  phrasing_intents:
  - id: deleteCampaignSeries
    intent: Delete a campaign series and its relationships
    question: How do I delete a campaign series and everything tied to it?
  phrasing_ops: 1
  slug: gofundme-campaign-series-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A Campaign Series Iteration is one time span in a Campaign Series, e.g. '2024'
  name: GoFundMe Campaign Series Iteration API
  phrasing_intents:
  - id: updateCampaignSeriesIteration
    intent: Update a campaign series iteration
    question: Can I change the fundraising goal of a campaign series iteration?
  - id: deleteCampaignSeriesIteration
    intent: Delete a campaign series iteration
    question: Can I delete a campaign series iteration?
  - id: moveCampaignToCampaignSeriesIteration
    intent: Move a campaign to another series iteration
    question: Can I move a campaign from one series iteration to another?
  phrasing_ops: 3
  slug: gofundme-campaign-series-iteration-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Campaign Studio
  name: GoFundMe Campaign Studio API
  phrasing_intents:
  - id: 526e41d930109fdb804ed379c5d373c6
    intent: Get a campaign block's JavaScript customization
    question: What custom JavaScript is embedded in a campaign block?
  - id: 2ed3761e4bc48c4c1cf815df20fecbd7
    intent: Update a campaign block's JavaScript customization
    question: How do I change the embedded script in a campaign block?
  - id: 9a7ad31a4551cb43a41cd356ddc23e68
    intent: Create the first JavaScript customization for a block
    question: How do I add custom JavaScript to a campaign block for the first time?
  phrasing_ops: 3
  slug: gofundme-campaign-studio-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Channel Fundraising Entity will be used to store additional channel details for the fundraising entity. Where fundraising_entity_id is the ID of the associated fundraising entity and fundraising_entit
  name: GoFundMe Channel Fundraising Entity API
  phrasing_intents:
  - id: showChannelFundraisingEntity
    intent: Get a channel fundraising entity
    question: How do I look up a fundraising channel by its ID?
  - id: createChannelFundraisingEntity
    intent: Add a Facebook channel to a fundraising page
    question: How do I connect a Facebook fundraising channel to a page?
  phrasing_ops: 2
  slug: gofundme-channel-fundraising-entity-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Chariot
  name: GoFundMe Chariot API
  phrasing_intents:
  - id: 5287cfac33f2ece8e6279d2f73f4f081
    intent: Create a Chariot grant
    question: How do I create a Chariot grant for a nonprofit campaign?
  - id: 596c5b8cfa0ea0d1c97a7070481275d6
    intent: Get an organization's Chariot integration
    question: What Chariot integration details are set up for my organization?
  - id: dcd0d2ca7a6d61ec1ff4362d73f6e699
    intent: Connect an organization to Chariot
    question: How do I connect my nonprofit to Chariot?
  - id: 57eca9dca1c2479d1e46b9313f271cfc
    intent: Remove an organization's Chariot integration
    question: How do I disconnect my organization from Chariot?
  phrasing_ops: 4
  slug: gofundme-chariot-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A ClassySubscriptionPlan is a legacy method of specifying the GoFundMe Pro plan to which an organization is subscribed, which was associated with specific transaction rates and plan features. This has
  name: GoFundMe Classy Subscription Plan API
  phrasing_intents:
  - id: getSubscriptionPlanFeatures
    intent: Get a Classy subscription plan's features
    question: What features does a Classy subscription plan include?
  phrasing_ops: 1
  slug: gofundme-classy-subscription-plan-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Comments can also be made in response to Stories, Updates, or FeedItems made on a fundraising entity. Please note that these take a slightly different form from comments for activity records.
  name: GoFundMe Comment API
  phrasing_intents:
  - id: fetchComment
    intent: Get one comment
    question: Can I look up a single comment by its ID?
  - id: updateComment
    intent: Edit a comment
    question: Can I edit the text of a comment?
  - id: deleteComment
    intent: Delete a comment
    question: Can I delete a comment someone posted?
  - id: listFeedItemComments
    intent: List comments on a feed item
    question: What comments have been left on a feed item?
  - id: createFeedItemComment
    intent: Comment on a feed item
    question: Can I post a comment on a feed item?
  - id: listStoryComments
    intent: List comments on a story
    question: What comments have been left on a story?
  - id: createStoryComment
    intent: Comment on a story
    question: Can I post a comment on a story?
  - id: listUpdateComments
    intent: List comments on an update
    question: What comments have been left on an update?
  phrasing_ops: 9
  slug: gofundme-comment-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A credit adjustment represents against a debit or credit fundraising entity's fundraising total (aka total_raised). This adjustment represents credit specifically where funds are not captured. A simpl
  name: GoFundMe Credit Adjustment API
  phrasing_intents:
  - id: createCampaignCreditAdjustment
    intent: Adjust a campaign's credit balance
    question: How do I add or remove credit from a fundraising campaign?
  - id: createFundraisingPageCreditAdjustment
    intent: Adjust a fundraising page's credit balance
    question: How do I change the credit balance of a single fundraising page?
  - id: createFundraisingTeamCreditAdjustment
    intent: Adjust a fundraising team's credit balance
    question: How do I adjust the credit balance of a whole fundraising team?
  phrasing_ops: 3
  slug: gofundme-credit-adjustment-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: When a donation is dedicated to a specific individual, it can trigger a series of actions. An email message, crafted by the donor, is sent to the dedicatee. Use the dedication endpoint to create, retr
  name: GoFundMe Dedication API
  phrasing_intents:
  - id: fetchBillingDedication
    intent: Get a billing dedication
    question: How do I look up a billing dedication by ID?
  - id: updateBillingDedication
    intent: Update a billing dedication
    question: Can I change the honoree name on a billing dedication?
  - id: listOrganizationDedications
    intent: List dedications for an organization
    question: Which dedications have been made to an organization?
  - id: createTransactionDedication
    intent: Dedicate a donation to someone
    question: How do I dedicate a donation to a honoree?
  phrasing_ops: 4
  slug: gofundme-dedication-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A Designation refers to a specific cause the organization campaigns under. Multiple campaigns can benefit the designated project. Designations allow me to assign Campaigns that champion the same cause
  name: GoFundMe Designation API
  phrasing_intents:
  - id: fetchDesignation
    intent: Get a fundraising designation
    question: What is the goal and status of a specific fundraising designation?
  - id: updateDesignation
    intent: Update a fundraising designation
    question: How do I change the goal or end date of a fundraising designation?
  - id: deleteDesignation
    intent: Delete a fundraising designation
    question: Can I remove a fundraising designation from my organization?
  - id: listOrganizationDesignations
    intent: List an organization's fundraising designations
    question: Which fundraising designations does my organization have?
  - id: createOrganizationDesignation
    intent: Create a fundraising designation
    question: How do I set up a new fundraising designation for my organization?
  phrasing_ops: 5
  slug: gofundme-designation-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A Domain Slug is a value used to shorten a URL by referencing a domain and a fundraising entity.
  name: GoFundMe Domain Slug API
  phrasing_intents:
  - id: listCampaignDomainSlugs
    intent: List a campaign's custom domain slugs
    question: Which custom slugs are set up for a campaign?
  - id: createCampaignDomainSlug
    intent: Create a custom domain slug for a campaign
    question: How do I give a campaign its own short link?
  - id: fetchDomainSlug
    intent: Look up a custom domain slug
    question: What value and settings does a given slug have?
  - id: updateDomainSlug
    intent: Change a custom domain slug
    question: How do I change a campaign's slug value?
  - id: deleteDomainSlug
    intent: Delete a custom domain slug
    question: How do I remove a slug so it can be reused?
  - id: checkSlugAvailability
    intent: Check if a slug is taken
    question: Is a custom slug still available to use?
  - id: createFundraisingPageDomainSlug
    intent: Create a slug for a fundraising page
    question: How do I get a short link for a fundraising page?
  - id: listFundraisingTeamDomainSlugs
    intent: List a fundraising team's custom slugs
    question: Which slugs are set up for a fundraising team?
  phrasing_ops: 11
  slug: gofundme-domain-slug-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Donation matching occurs when a Sponsor - company or individual - agrees to match your campaign donations for a specific time period and/or up to a certain limit.
  name: GoFundMe Donation Matching Plan API
  phrasing_intents:
  - id: listCampaignDonationMatchingPlans
    intent: List matching plans for a campaign
    question: What matching plans are set up for a fundraiser?
  - id: createDonationMatchingPlan
    intent: Start a matching plan for a campaign
    question: How do I get a company to match donations to my fundraiser?
  - id: fetchDonationMatchingPlan
    intent: Get a matching plan
    question: What are the details of a matching plan?
  - id: updateDonationMatchingPlan
    intent: Update a matching plan
    question: Can I change the end date of an existing matching plan?
  phrasing_ops: 4
  slug: gofundme-donation-matching-plan-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: The Double the Donation API from GoFundMe — 2 operation(s) for double the donation.
  name: GoFundMe Double the Donation API
  phrasing_intents:
  - id: deleteDoubleTheDonation
    intent: Delete a Double the Donation account
    question: How do I remove the Double the Donation integration from an organization?
  - id: fetchOrganizationDoubleTheDonation
    intent: Get an organization's Double the Donation account
    question: Which public and private keys are set up for Double the Donation on an organization?
  - id: createOrganizationDoubleTheDonation
    intent: Set up Double the Donation for an organization
    question: How do I connect Double the Donation to an organization?
  phrasing_ops: 3
  slug: gofundme-double-the-donation-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Donors can send an eCard dedication along with their donation. Currently, a single campaign can support a maximum of 4 eCards. eCards are 600 pixels wide by 400 pixels tall and uploaded by the organiz
  name: GoFundMe E Card API
  phrasing_intents:
  - id: listEcards
    intent: List eCards for a campaign
    question: Which eCards have been sent for a campaign?
  - id: createEcard
    intent: Create an eCard for a campaign
    question: How do I send an eCard to a donor for a campaign?
  - id: fetchEcard
    intent: Get an eCard
    question: What image and order does a specific eCard have?
  - id: updateEcard
    intent: Update an eCard
    question: Can I change the image on an existing eCard?
  - id: deleteEcard
    intent: Delete an eCard
    question: How do I remove an eCard from a campaign?
  phrasing_ops: 5
  slug: gofundme-ecard-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Organization specific settings related to engagements such as email and SMS settings. We can set SMS numbers or email DNS, throttling etc.
  name: GoFundMe Engagement Settings API
  phrasing_intents:
  - id: fetchOrganizationEngagementSettings
    intent: Get an organization's engagement settings
    question: What email subdomain and SMS settings does a nonprofit have?
  - id: updateOrganizationEngagementSettings
    intent: Update an organization's engagement settings
    question: How do I change the email subdomain an organization uses for engagement?
  phrasing_ops: 2
  slug: gofundme-engagement-settings-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: 'An FAQ (short for Frequently Asked Question) is a means of answering common questions that donors or registrants may have when donating/registering for a campaign. These question/answer pairs will be '
  name: GoFundMe FAQ API
  phrasing_intents:
  - id: ListCampaignFAQs
    intent: List a campaign's FAQs
    question: What FAQs has a fundraiser posted on its page?
  - id: createFAQ
    intent: Add a FAQ to a campaign
    question: How do I add a frequently asked question to a fundraiser?
  - id: fetchFAQ
    intent: Get one FAQ
    question: What answer does a specific FAQ on a campaign have?
  - id: updateFAQ
    intent: Update a campaign FAQ
    question: Can I change the answer to an existing FAQ?
  - id: deleteFAQ
    intent: Delete a campaign FAQ
    question: How do I remove a FAQ from a fundraiser?
  phrasing_ops: 5
  slug: gofundme-faq-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A feed item is a representation of a message that populates the feed of a fundraising entity (i.e. the feed item’s “feedable”). Each feed item references an “agent” who performed an action, and may al
  name: GoFundMe Feed Item API
  phrasing_intents:
  - id: listCampaignFeedItems
    intent: List a campaign's feed items
    question: What comments have been posted on a campaign's feed?
  - id: createCampaignFeedItem
    intent: Comment on a campaign's feed
    question: How do I post a comment on a campaign's feed?
  - id: listCampaignFeedItemsScoped
    intent: List a campaign's feed items
    question: How do I see all posts and updates from a specific campaign?
  - id: fetchFeedItem
    intent: Get a feed item
    question: How do I read one comment from a campaign's feed?
  - id: updateFeedItem
    intent: Edit a feed item
    question: How do I edit a comment on a campaign's feed?
  - id: deleteFeedItem
    intent: Delete a feed item
    question: How do I remove a comment from a campaign's feed?
  - id: listFundraisingPageFeedItems
    intent: List a fundraising page's feed items
    question: What comments have been posted on a fundraising page's feed?
  - id: createFundraisingPageFeedItem
    intent: Comment on a fundraising page's feed
    question: How do I post a comment on a fundraising page's feed?
  phrasing_ops: 13
  slug: gofundme-feed-item-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A fundraising page is a means for an individual fundraiser to raise funds for a specific peer-to-peer campaign. Like other fundraising entities, each page allows for the creation of an associated stor
  name: GoFundMe Fundraising Page API
  phrasing_intents:
  - id: listCampaignFundraisingPages
    intent: List fundraising pages for a campaign
    question: What fundraising pages exist under a campaign?
  - id: createCampaignFundraisingPage
    intent: Create a fundraising page under a campaign
    question: How do I create a new fundraising page for a campaign?
  - id: fetchFundraisingPageFitnessMetrics
    intent: Get fitness metrics for a fundraising page
    question: How far along is a P2P challenge fundraiser?
  - id: fetchFundraisingPage
    intent: Get a fundraising page
    question: What are the details of one fundraising page?
  - id: updateFundraisingPage
    intent: Update a fundraising page
    question: How do I change the goal or intro text of a fundraising page?
  - id: deleteFundraisingPage
    intent: Delete a fundraising page
    question: How do I delete a fundraising page?
  - id: fetchFundraisingPageMoments
    intent: Get a fundraiser's moment answers
    question: What moment did a fundraiser pick and what did they answer?
  - id: fetchFundraisingPageOverview
    intent: Get fundraising page transaction aggregates
    question: How much has a fundraising page raised over a date range?
  phrasing_ops: 12
  slug: gofundme-fundraising-page-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Transfer Fundraising Page to another Member, Campaign or Fundraising Team.
  name: GoFundMe Fundraising Page Transfer API
  phrasing_intents:
  - id: createFundraisingPageTransfer
    intent: Transfer a fundraising page
    question: How do I move a fundraising page to another campaign?
  phrasing_ops: 1
  slug: gofundme-fundraising-page-transfer-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Represents a group of donors consisting of a team lead fundraising together to reach a fundraising goal.
  name: GoFundMe Fundraising Team API
  phrasing_intents:
  - id: listCampaignFundraisingTeams
    intent: List fundraising teams on a campaign
    question: Which fundraising teams are set up for a campaign?
  - id: createCampaignFundraisingTeam
    intent: Create a fundraising team on a campaign
    question: How do I set up a new fundraising team under a campaign?
  - id: fetchFundraisingTeam
    intent: Get a fundraising team
    question: What are the details of one fundraising team?
  - id: updateFundraisingTeam
    intent: Update a fundraising team
    question: How do I change a fundraising team's goal or description?
  - id: deleteFundraisingTeam
    intent: Delete a fundraising team
    question: How do I remove a fundraising team?
  - id: listSubteams
    intent: List sub-teams of a fundraising team
    question: Which sub-teams belong to a fundraising team?
  - id: fetchFundraisingTeamOverview
    intent: Get fundraising team transaction aggregates
    question: How much has a fundraising team raised over a date range?
  - id: listMemberFundraisingTeams
    intent: List fundraising teams a member belongs to
    question: Which fundraising teams is a member part of?
  phrasing_ops: 10
  slug: gofundme-fundraising-team-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: The Fundraising Team Policy represents a settings policy that can be applied to a Fundraising Team (parent, or sub-team). Fundraising Team Policy attributes will effect the behavior of the Team and al
  name: GoFundMe Fundraising Team Policy API
  phrasing_intents:
  - id: fetchFundraisingTeamPolicy
    intent: Get a fundraising team policy
    question: What does a particular fundraising team policy allow?
  - id: updateFundraisingTeamPolicy
    intent: Update a fundraising team policy
    question: How do I stop sub-teams from joining a fundraising team?
  - id: listOrganizationFundraisingTeamPolicies
    intent: List an organization's fundraising team policies
    question: Which fundraising team policies exist for my organization?
  phrasing_ops: 3
  slug: gofundme-fundraising-team-policy-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Transfer a Fundraising Team within its Campaign/subteam infrastructure. This is done by specifying the team's direct parent, making it either a direct team for its Campaign or a subteam for another te
  name: GoFundMe Fundraising Team Transfer API
  phrasing_intents:
  - id: transferFundraisingTeam
    intent: Transfer a fundraising team
    question: How do I move a fundraising team to another team or campaign?
  phrasing_ops: 1
  slug: gofundme-fundraising-team-transfer-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: GFM NPO Page
  name: GoFundMe GFM NPO Page API
  phrasing_intents:
  - id: updateNpoPage
    intent: Update a nonprofit's profile page
    question: How do I change the mission statement on a nonprofit's GoFundMe page?
  - id: updateCharitySettings
    intent: Update a charity's community and SEO settings
    question: Can I opt a charity out of marketplace discovery?
  - id: updateCharityIncludeDefaultPhotos
    intent: Include or exclude default photos on a charity page
    question: How do I stop default photos from appearing on a charity's page?
  - id: updateCharityNpoProfileOptIn
    intent: Opt a charity into the redesigned NPO profile
    question: How do I opt a charity into the redesigned NPO profile experience?
  - id: updateGfmProStatus
    intent: Update a charity's GFM Pro account status
    question: How do I change a charity's GFM Pro account status?
  - id: updateCharityFundraiserPhotoStatus
    intent: Approve or reject a charity fundraiser photo
    question: How do I approve a fundraiser photo uploaded by a charity?
  - id: uploadGfmNpoImage
    intent: Upload an image to a charity's NPO page
    question: How do I upload a logo to a charity's NPO page?
  - id: downloadFundraisersReport
    intent: Download a charity's fundraisers report
    question: Where can I download the most recent fundraisers report for a charity?
  phrasing_ops: 9
  slug: gofundme-gfm-npo-page-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A hard credit transfer is a means of transferring a hard credit (i.e. transaction) between fundraising entities associated with the same organization.
  name: GoFundMe Hard Credit Transfer API
  phrasing_intents:
  - id: createHardCreditTransfer
    intent: Re-attributed a transaction to a new fundraiser
    question: How do I move a transaction to a different fundraising entity?
  phrasing_ops: 1
  slug: gofundme-hard-credit-transfer-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A like is a small show of approval for its associated 'likeable' entity. At the moment, the API allows Stories, Updates, FeedItems, and Comments to be 'likeable'.
  name: GoFundMe Like API
  phrasing_intents:
  - id: listFeedItemLikes
    intent: List likes on a feed item
    question: Who has liked a particular post on a campaign?
  - id: createFeedItemLike
    intent: Like a feed item
    question: How do I like a post on a campaign?
  - id: deleteLike
    intent: Remove a like
    question: How do I take back a like I gave?
  - id: listStoryLikes
    intent: List likes on a story
    question: Who has liked a story?
  - id: createStoryLike
    intent: Like a story
    question: How do I like a story?
  - id: listUpdateLikes
    intent: List likes on an update
    question: Who has liked a campaign update?
  - id: createUpdateLike
    intent: Like an update
    question: How do I like a campaign update?
  phrasing_ops: 7
  slug: gofundme-like-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A matched transaction can be created when a normal transaction may be matched with a future transaction. This might occur in the case of an employer match, a sponsor pledge, or some other form of matc
  name: GoFundMe Matched Transaction API
  phrasing_intents:
  - id: fetchMatchedTransaction
    intent: Get a matched transaction
    question: How do I look up a matched transaction by its ID?
  phrasing_ops: 1
  slug: gofundme-matched-transaction-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: 'A Member can be registered by directly having their attributes submitted (first_name, last_name, email_address, ...), or from their facebook account. To register a user from their Facebook account, a '
  name: GoFundMe Member API
  phrasing_intents:
  - id: listMemberOrganizations
    intent: List organizations a member administers
    question: Which organizations does a Pro member administer?
  - id: listMemberCampaigns
    intent: List campaigns a member administers
    question: Which campaigns does a Pro member administer?
  - id: fetchMemberMe
    intent: Get the current member's profile
    question: What profile details are available for the signed-in member?
  - id: fetchMemberUserInfo
    intent: Get the member's OpenID user info
    question: What OpenID-compatible user info is available for the member?
  phrasing_ops: 4
  slug: gofundme-member-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Represents an organization account. An organization's `currency_code` is used for Passport functionality. `currency_code` dictates the currency code that is used to normalize all of the organization's
  name: GoFundMe Organization API
  phrasing_intents:
  - id: getOrganizationAsrBatch
    intent: Get an organization's annual summary batch
    question: Has my organization already generated its annual summary report for a year?
  - id: generateOrganizationAsrBatch
    intent: Generate annual summary PDFs for supporters
    question: How do I generate PDFs of annual summaries for all my supporters?
  - id: downloadBatchAsrPdf
    intent: Download a supporter's summary PDF from a batch
    question: Where do I get a supporter's annual summary PDF once the batch is done?
  - id: updateOrganizationAsrBatchSchedule
    intent: Reschedule or change the audience of an ASR batch
    question: Can I change when my annual summary batch runs?
  - id: sendSupporterAnnualSummaryEmail
    intent: Send one supporter their annual summary email
    question: Can an admin send a supporter their annual summary email without a batch?
  - id: listApiAppOrganizations
    intent: List organizations for an API app
    question: Which organizations are connected to my API app?
  phrasing_ops: 6
  slug: gofundme-organization-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: An organization channel is a method of configuring an integration between an organization and a third-party event service (e.g. Facebook).
  name: GoFundMe Organization Channel API
  phrasing_intents:
  - id: listOrganizationChannel
    intent: List an organization's channels
    question: Which channels does an organization have set up?
  - id: disableOrganizationChannel
    intent: Disable an organization channel
    question: How do I turn off a channel for an organization?
  phrasing_ops: 2
  slug: gofundme-organization-channel-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Organization Consumer Mappings
  name: GoFundMe Organization Consumer Mappings API
  phrasing_intents:
  - id: createOrganizationConsumerMapping
    intent: Map a charity to a consumer charity ID
    question: How do I link a charity to a consumer charity ID?
  - id: getOrganizationConsumerMapping
    intent: Look up a charity consumer mapping
    question: Which organization is a given consumer charity ID mapped to?
  - id: updateOrganizationConsumerMapping
    intent: Update a charity consumer mapping
    question: Can I change the organization behind an existing charity mapping?
  - id: deleteOrganizationConsumerMapping
    intent: Delete a charity consumer mapping
    question: How do I unlink a charity from a consumer charity ID?
  - id: setOrganizationConsumerMappingAsPrimary
    intent: Make a charity mapping the primary
    question: How do I make one charity mapping the primary for its consumer charity ID?
  phrasing_ops: 5
  slug: gofundme-organization-consumer-mappings-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A Credential Set is fundamentally a record that dictates what a user can do or access within a Campaign or Organization context in the API.
  name: GoFundMe Organization Credential Set API
  phrasing_intents:
  - id: listOrganizationCredentialSets
    intent: List credential sets for an organization
    question: Which credential sets exist for my organization?
  - id: createOrganizationCredentialSet
    intent: Create a credential set for an organization
    question: How do I create a credential set for my organization?
  - id: fetchOrganizationCredentialSet
    intent: Get an organization credential set
    question: What access does a specific credential set grant?
  - id: updateOrganizationCredentialSet
    intent: Update an organization credential set
    question: Can I change who has campaign manager access on an existing credential set?
  - id: deleteOrganizationCredentialSet
    intent: Delete an organization credential set
    question: How do I remove a credential set from my organization?
  phrasing_ops: 5
  slug: gofundme-organization-credential-set-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: The Organization Notification API from GoFundMe — 2 operation(s) for organization notification.
  name: GoFundMe Organization Notification API
  phrasing_intents:
  - id: listOrganizationNotifications
    intent: List an organization's notifications
    question: Which notifications has my organization received?
  - id: createOrganizationNotification
    intent: Create an organization notification
    question: How do I set up email notifications for my organization?
  - id: fetchOrganizationNotification
    intent: Get one organization notification
    question: What does a specific organization notification say?
  - id: updateOrganizationNotification
    intent: Update an organization notification
    question: How do I turn off a notification I no longer need?
  - id: deleteOrganizationNotification
    intent: Delete an organization notification
    question: How do I remove a notification from my organization?
  phrasing_ops: 5
  slug: gofundme-organization-notification-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Organizations
  name: GoFundMe Organizations API
  phrasing_intents:
  - id: 596c5b8cfa0ea0d1c97a7070481275d6
    intent: Get an organization's Chariot integration
    question: What Chariot integration does my nonprofit have set up?
  - id: dcd0d2ca7a6d61ec1ff4362d73f6e699
    intent: Create a Chariot integration for an organization
    question: How do I connect my nonprofit's bank account to Chariot?
  - id: 57eca9dca1c2479d1e46b9313f271cfc
    intent: Remove an organization's Chariot integration
    question: How do I disconnect Chariot from my nonprofit?
  - id: downloadFundraisersReport
    intent: Download the fundraisers report
    question: Can I download a CSV of my organization's fundraisers?
  - id: downloadDonationsReport
    intent: Download the donations report
    question: Can I download a CSV of my organization's donations?
  phrasing_ops: 5
  slug: gofundme-organizations-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Payouts will provide transactions of PayPal and Stripe.
  name: GoFundMe Payouts API
  phrasing_intents:
  - id: fetchPaypalStripePayouts
    intent: Get PayPal or Stripe payouts for a date
    question: What PayPal payouts went out to creators on a given date?
  phrasing_ops: 1
  slug: gofundme-payouts-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A promo code record represents a shareable string that can be used to apply a discount to the purchase of one or more configured ticket types for a specified campaign. The code can specify either a pe
  name: GoFundMe Promo Code API
  phrasing_intents:
  - id: listCampaignPromoCodes
    intent: List promo codes for a campaign
    question: Which promo codes have been created for a campaign?
  - id: createCampaignPromoCode
    intent: Create a promo code for a campaign
    question: How do I give a discount to people buying tickets for a campaign?
  - id: fetchPromoCode
    intent: Get a promo code
    question: What are the settings of a specific promo code?
  - id: updatePromoCode
    intent: Update a promo code
    question: Can I change the discount amount on a promo code?
  - id: listTicketTypesPromoCodes
    intent: List promo codes for a ticket type
    question: Which promo codes apply to a particular ticket type?
  phrasing_ops: 5
  slug: gofundme-promo-code-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A promo code configuration record indicates that its associated promo code can be applied to purchases of the associated ticket type.
  name: GoFundMe Promo Code Configuration API
  phrasing_intents:
  - id: listPromoCodeConfigurations
    intent: List promo code configurations for a promo code
    question: Which promo code configurations are set up for a particular promo code?
  - id: createPromoCodeConfiguration
    intent: Create a promo code configuration
    question: How do I attach a ticket type to a promo code?
  - id: deletePromoCodeConfiguration
    intent: Delete a promo code configuration
    question: Can I remove a promo code configuration?
  - id: listTicketTypePromoCodeConfigurations
    intent: List promo code configurations for a ticket type
    question: Which promo codes are configured for a ticket type?
  phrasing_ops: 4
  slug: gofundme-promo-code-configuration-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Questions are set up by organizations learn more about their supporters and fundraisers. These questions appear as a supporter signs up to fundraise or when making a donation.
  name: GoFundMe Question API
  phrasing_intents:
  - id: listCampaignQuestions
    intent: List a campaign's questions
    question: What questions have donors been asked on a campaign?
  - id: createCampaignQuestion
    intent: Add a question to a campaign
    question: How do I ask donors a question before they give?
  - id: listOrganizationQuestions
    intent: List an organization's questions
    question: What questions does my organization use across its campaigns?
  - id: fetchQuestion
    intent: Get a question
    question: What label and type does a particular question have?
  - id: updateQuestion
    intent: Update a question
    question: How do I change the label of an existing question?
  - id: deleteQuestion
    intent: Delete a question
    question: How do I remove a question from a campaign?
  phrasing_ops: 6
  slug: gofundme-question-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: 'A Recurring Donation Plan is a record of a user''s intent to provide recurring donations towards a campaign or fundraising page. The record itself contains the provided billing address and identifying '
  name: GoFundMe Recurring Donation Plan API
  phrasing_intents:
  - id: listCampaignRecurringDonationPlans
    intent: List a campaign's recurring donation plans
    question: What recurring donation plans are set up for a campaign?
  - id: listMemberRecurringDonationPlans
    intent: List a member's recurring donation plans
    question: Which recurring donation plans does a member have set up?
  - id: listOrganizationRecurringDonationPlans
    intent: List an organization's recurring donation plans
    question: What recurring donation plans exist for an organization?
  - id: fetchRecurringDonationPlan
    intent: Get a recurring donation plan
    question: How do I look up one recurring donation plan?
  phrasing_ops: 4
  slug: gofundme-recurring-donation-plan-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A Recurring Donation Plan History is a history record of Recurring Donation Plan.
  name: GoFundMe Recurring Donation Plan History API
  phrasing_intents:
  - id: listRecurringDonationPlanHistory
    intent: List a recurring donation plan's history
    question: What has happened on a recurring donation plan over time?
  - id: listOrganizationRecurringDonationPlanHistory
    intent: List all recurring donation histories for an organization
    question: Which recurring donation plans has an organization run?
  phrasing_ops: 2
  slug: gofundme-recurring-donation-plan-history-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Registration records show information pertaining to event attendance, either through a ticket purchase or basic registration.
  name: GoFundMe Registration API
  phrasing_intents:
  - id: listCampaignRegistrations
    intent: List registrations for a campaign
    question: Who has registered for a particular campaign?
  - id: listOrganizationRegistrations
    intent: List registrations for an organization
    question: Which registrants belong to a given organization?
  - id: fetchRegistration
    intent: Get a registration
    question: What are the details of one registration?
  - id: updateRegistration
    intent: Update a registration
    question: How do I change a registrant's phone number or address?
  - id: listTransactionsRegistrations
    intent: List registrations for a transaction
    question: Which registrations paid for a given transaction?
  phrasing_ops: 5
  slug: gofundme-registration-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Reports
  name: GoFundMe Reports API
  phrasing_intents:
  - id: downloadFundraisersReport
    intent: Download the fundraisers report
    question: How do I download the latest fundraisers report for my nonprofit?
  - id: downloadDonationsReport
    intent: Download the donations report
    question: How do I download the latest donations report for my nonprofit?
  phrasing_ops: 2
  slug: gofundme-reports-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Restrict countries to have restricted usage of GoFundMe Pro such as for GDPR
  name: GoFundMe Restricted Country API
  phrasing_intents:
  - id: listOrganizationRestrictedCountries
    intent: List countries blacklisted for an organization
    question: Which countries are blacklisted for my organization?
  phrasing_ops: 1
  slug: gofundme-restricted-country-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Organizations and Campaigns have roles that can be assigned to Members.
  name: GoFundMe Role API
  phrasing_intents:
  - id: listCampaignRoles
    intent: List roles available to a campaign
    question: Which roles can be assigned to a campaign?
  - id: listMemberRoles
    intent: List roles available to a member
    question: Which roles can be assigned to a member?
  - id: listOrganizationRoles
    intent: List roles available to an organization
    question: Which roles can be assigned to an organization?
  phrasing_ops: 3
  slug: gofundme-role-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Social Video
  name: GoFundMe Social Video API
  phrasing_intents:
  - id: createStudioCampaignSocialVideo
    intent: Create a social video for a campaign
    question: How do I generate a social video for my GoFundMe campaign?
  - id: getStudioCampaignSocialVideo
    intent: Get a social video for a studio campaign
    question: How do I get the social video a studio campaign uses for a persona?
  - id: updateStudioCampaignSocialVideoStatus
    intent: Enable or disable a campaign's social video
    question: Can I turn off the social video for a persona on my campaign?
  - id: getSocialVideoByEntity
    intent: Check a social video for an entity
    question: What's the status of the social video for a given entity?
  phrasing_ops: 4
  slug: gofundme-social-video-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Soft credits serve to allocate credit from part or all of the funds raised for a fundraising entity to any of its associated entities. For example, a transaction made against a fundraising team can be
  name: GoFundMe Soft Credit API
  phrasing_intents:
  - id: listCampaignSoftCredits
    intent: List soft credits on a campaign
    question: Which donors have given soft credits to a campaign?
  - id: listFundraisingPageSoftCredits
    intent: List soft credits on a fundraising page
    question: Which people have made soft credits on a charity fundraising page?
  - id: listFundraisingTeamSoftCredits
    intent: List soft credits for a fundraising team
    question: Which supporters have been given soft credits on a fundraising team?
  phrasing_ops: 3
  slug: gofundme-softcredit-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Some Organizations have multiple marketing channels to support their cause. Source Tracking Codes are internal codes GoFundMe Pro uses to identify which marketing channel a Supporter passed through.
  name: GoFundMe Source Tracking Codes API
  phrasing_intents:
  - id: listCampaignSourceTrackingCodes
    intent: List a campaign's source tracking codes
    question: Which source tracking codes are set up for a fundraising campaign?
  - id: listOrganizationSourceTrackingCodes
    intent: List an organization's source tracking codes
    question: What source tracking codes does an organization manage?
  phrasing_ops: 2
  slug: gofundme-source-tracking-codes-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Notification settings are for sending email notifications for different scopes as Organization and Campaign. Based on settings, email notification will be sent for Transactions, Fundraising Pages or T
  name: GoFundMe Staff Notification Setting API
  phrasing_intents:
  - id: listCampaignStaffNotificationSettings
    intent: Get a campaign's staff notification settings
    question: Which email notifications are turned on for a campaign?
  - id: createCampaignStaffNotificationSetting
    intent: Turn on staff notifications for a campaign
    question: How do I get staff emails when a supporter files a chargeback on a campaign?
  - id: listOrganizationStaffNotificationSettings
    intent: Get an organization's staff notification settings
    question: What staff email notifications are configured for my organization?
  - id: createOrganizationStaffNotificationSetting
    intent: Turn on staff notifications for an organization
    question: How do I get staff emails when a supporter creates a fundraising page for my organization?
  phrasing_ops: 4
  slug: gofundme-staff-notification-setting-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A type of post meant for display on a fundraising entity's page. This allows an administrator for the fundraising entity to present an appeal for donations or registrations to page visitors in a uniqu
  name: GoFundMe Story API
  phrasing_intents:
  - id: listCampaignStories
    intent: List a campaign's stories
    question: What stories have been posted on a campaign?
  - id: listFundraisingPageStories
    intent: List a fundraising page's stories
    question: What stories has a fundraiser posted on their page?
  - id: createFundraisingPageStory
    intent: Post a story on a fundraising page
    question: How do I post an update on a fundraising page?
  - id: listFundraisingTeamStories
    intent: List a fundraising team's stories
    question: What stories has a fundraising team posted so far?
  - id: createFundraisingTeamStory
    intent: Post a story on a fundraising team
    question: How do I post an update on a fundraising team?
  - id: updateStory
    intent: Edit a story
    question: How do I edit a story that was already posted?
  - id: deleteStory
    intent: Delete a story
    question: How do I remove a story from a campaign?
  phrasing_ops: 7
  slug: gofundme-story-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Studio Campaign
  name: GoFundMe Studio Campaign API
  phrasing_intents:
  - id: createStudioCampaignSocialVideo
    intent: Create a social video for a campaign
    question: How do I generate a social video for my campaign?
  - id: getStudioCampaignSocialVideo
    intent: Get a campaign's social video
    question: How do I fetch the social video a campaign uses for a given persona?
  - id: updateStudioCampaignSocialVideoStatus
    intent: Enable/disable a campaign's social video
    question: How do I turn a campaign's social video on or off?
  phrasing_ops: 3
  slug: gofundme-studio-campaign-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A donor profile that’s owned by the organization. When an organization makes an update to a supporter, it will not affect member profile.
  name: GoFundMe Supporter API
  phrasing_intents:
  - id: sendSupporterAnnualSummaryEmail
    intent: Send a supporter an annual summary email
    question: How do I send a supporter their annual summary email?
  - id: generateSupporterAnnualSummary
    intent: Generate a supporter's annual summary PDF
    question: Can I download a supporter's annual summary as a PDF?
  - id: listCampaignSupporters
    intent: List supporters of a campaign
    question: Who has supported a particular campaign?
  - id: listOrganizationSupporters
    intent: List supporters of an organization
    question: Which supporters belong to an organization?
  - id: createOrganizationSupporter
    intent: Add a supporter to an organization
    question: How do I add a new supporter to an organization?
  - id: listAsrMessages
    intent: List annual summary emails sent to a supporter
    question: Has an annual summary email been sent to a supporter?
  - id: showSupporterForAuthedMember
    intent: Get my supporter record in an organization
    question: What supporter record do I have in my organization?
  - id: fetchSupporter
    intent: Get a supporter by ID
    question: Can I look up a supporter by their ID?
  phrasing_ops: 11
  slug: gofundme-supporter-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Supporters
  name: GoFundMe Supporters API
  phrasing_intents:
  - id: listFundraisingPageDonors
    intent: List all donations to a fundraising page
    question: Who has donated to a fundraising page, including anonymous and offline donors?
  - id: listFundraisingPageDonorEmails
    intent: List unique donor email addresses
    question: Which supporters of a fundraising page gave me an email address?
  - id: listFundraisingPagePastDonors
    intent: List past donors to a fundraising page
    question: Which supporters have given to other pages in my organization?
  - id: listFundraisingTeamDonors
    intent: List donations made to a fundraising team
    question: Which supporters donated to a fundraising team, with each supporter counted once per donation?
  - id: listFundraisingTeamPastDonors
    intent: List past supporters of a fundraising team
    question: Who has supported the fundraising team before, with each supporter listed once?
  phrasing_ops: 5
  slug: gofundme-supporters-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: It is a Campaign Theme which is used to set Theme properties like pages (landing, donation, thank you, etc) and styles for the Theme.
  name: GoFundMe Theme API
  phrasing_intents:
  - id: updateTheme
    intent: Update a campaign theme
    question: How do I change the colors and layout of an existing campaign theme?
  - id: createTheme
    intent: Create a campaign theme
    question: How do I create a custom theme for a campaign?
  phrasing_ops: 2
  slug: gofundme-theme-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A Ticket Type defines the available ticket(s) for a ticketed Campaign. For example, ‘General Admission’ or ‘VIP’ * This defines what types of tickets are available. It is NOT an instance of a specific
  name: GoFundMe Ticket Type API
  phrasing_intents:
  - id: listCampaignTicketTypes
    intent: List ticket types for a campaign
    question: Which ticket types are available for a fundraiser campaign?
  - id: createTicketType
    intent: Create a ticket type for a campaign
    question: How do I add a new ticket type to a fundraiser campaign?
  - id: listOrganizationTicketTypes
    intent: List ticket types across an organization
    question: What ticket types exist across all campaigns in an organization?
  - id: listPromoCodeTicketTypes
    intent: List ticket types tied to a promo code
    question: Which ticket types can supporters buy with a given promo code?
  - id: fetchTicketType
    intent: Get a ticket type
    question: How do I look up one ticket type by its ID?
  - id: updateTicketType
    intent: Update a ticket type
    question: Can I change the price or quantity of an existing ticket type?
  phrasing_ops: 6
  slug: gofundme-ticket-type-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: 'Transactions have three types of attributes relating to Passport: raw, charged, and normalized. Raw attributes reflect the donor/purchaser''s intent when creating the Transaction. The only attribute di'
  name: GoFundMe Transaction API
  phrasing_intents:
  - id: fetchTransaction
    intent: Get a donation transaction
    question: How do I look up one donation transaction by its ID?
  - id: updateTransaction
    intent: Update a donation transaction
    question: Can I change the billing address on a transaction that already went through?
  - id: listCampaignTransactions
    intent: List a campaign's donation transactions
    question: Which donations has a campaign received so far?
  - id: createCampaignTransaction
    intent: Record an offline donation
    question: How do I record a cash donation made in person for a campaign?
  - id: listOrganizationTransactions
    intent: List an organization's transactions
    question: What transactions has my organization received overall?
  - id: listRecurringDonationPlanTransactions
    intent: List a recurring donation plan's transactions
    question: Which donations has a recurring donation plan collected?
  - id: reprocessRecurringDonationPlanTransaction
    intent: Reprocess a recurring donation
    question: How do I retry a failed recurring donation?
  - id: updateReprocessAttemptInfo
    intent: Update a reprocessing attempt
    question: How do I record the outcome of a failed recurring donation reprocess?
  phrasing_ops: 8
  slug: gofundme-transaction-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Transaction Items describe the specific donations, tickets, registrations (and more) that could make up a Transaction. Some transactions will only have a single Transaction Item, but others may have m
  name: GoFundMe Transaction Item API
  phrasing_intents:
  - id: listTransactionItems
    intent: List a transaction's items
    question: What items make up a particular transaction?
  - id: listOrganizationTransactionItems
    intent: List an organization's transaction items
    question: Which transaction items belong to an organization?
  phrasing_ops: 2
  slug: gofundme-transaction-item-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: Transaction receipts record any instance when a specific transaction is produced for a donation.
  name: GoFundMe Transaction Receipt API
  phrasing_intents:
  - id: listTransactionReceipts
    intent: List receipts for a transaction
    question: What receipts have been issued for a transaction?
  phrasing_ops: 1
  slug: gofundme-transaction-receipt-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: A type of post meant for display on a fundraising entity's page. This allows and administrator for the fundraising entity to provide donors or registrants with information about the progress of the ca
  name: GoFundMe Update API
  phrasing_intents:
  - id: listCampaignUpdates
    intent: List a campaign's progress updates
    question: What progress updates has a fundraiser posted on their campaign?
  - id: listFundraisingPageUpdates
    intent: List a fundraising page's updates
    question: What updates has a fundraiser posted on their fundraising page?
  - id: createFundraisingPageUpdate
    intent: Post a progress update on a fundraising page
    question: How do I post a progress update on a fundraiser's page?
  - id: listFundraisingTeamUpdates
    intent: List a fundraising team's updates
    question: How does the team dashboard show progress updates?
  - id: createFundraisingTeamUpdate
    intent: Post a progress update on a fundraising team
    question: How do I post a progress update on a fundraising team?
  - id: fetchUpdate
    intent: Get a progress update
    question: What does a specific progress update say?
  - id: updateUpdate
    intent: Edit a progress update
    question: How do I edit a progress update a fundraiser posted?
  - id: deleteUpdate
    intent: Delete a progress update
    question: How do I remove a progress update from a fundraiser's page?
  phrasing_ops: 8
  slug: gofundme-update-api
- baseURL: https://pro.gofundme.com/api/2.0
  baseurl_source: declared
  description: 'A record indicating one of the possible currencies that an organization is allowing for fundraising and transactions. If no such records exist for an organization, it is assumed that the organization '
  name: GoFundMe Whitelisted Currency API
  phrasing_intents:
  - id: listOrganizationWhitelistedCurrencies
    intent: List whitelisted currencies for an organization
    question: Which currencies are whitelisted for my organization?
  - id: createWhitelistedCurrency
    intent: Whitelist a currency for an organization
    question: How do I allow a new currency on my organization's campaigns?
  - id: fetchWhitelistedCurrency
    intent: Get a whitelisted currency
    question: What are the details of a specific whitelisted currency?
  - id: deleteWhitelistedCurrency
    intent: Remove a whitelisted currency
    question: How do I stop a currency from being whitelisted?
  phrasing_ops: 4
  slug: gofundme-whitelisted-currency-api
- baseURL: https://login.classy.org
  baseurl_source: declared
  description: MagicLink
  name: GoFundMe Magic Link API
  phrasing_intents:
  - id: a8ae5c40769c7673b17b5abbc5e48ab7
    intent: Create a batch of magic links
    question: How do I generate many magic links in one batch?
  - id: c68f6111a6e1841596da2c5a55369411
    intent: Check a magic-link batch's status
    question: Has my magic-link batch finished minting?
  phrasing_ops: 2
  slug: gofundme-magic-link-api
artifact_total: 156
asyncapis:
- description: ''
  name: Gofundme Webhooks
  slug: gofundme-webhooks
collections:
- collection_type: open
  name: GoFundMe Pro Acknowledgement API
  slug: open-gofundme-acknowledgement-api
- collection_type: open
  name: GoFundMe Pro Activity API
  slug: open-gofundme-activity-api
- collection_type: open
  name: GoFundMe Pro Annual Summary API
  slug: open-gofundme-annual-summary-api
- collection_type: open
  name: GoFundMe Pro Answer API
  slug: open-gofundme-answer-api
- collection_type: open
  name: GoFundMe Pro API App API
  slug: open-gofundme-api-app-api
- collection_type: open
  name: GoFundMe Pro Appeal Set API
  slug: open-gofundme-appeal-set-api
- collection_type: open
  name: GoFundMe Pro Branding API
  slug: open-gofundme-branding-api
- collection_type: open
  name: GoFundMe Pro Brandkit API
  slug: open-gofundme-brandkit-api
- collection_type: open
  name: GoFundMe Pro Campaign API
  slug: open-gofundme-campaign-api
- collection_type: open
  name: GoFundMe Pro Campaign Channel API
  slug: open-gofundme-campaign-channel-api
- collection_type: open
  name: GoFundMe Pro Campaign Credential Set API
  slug: open-gofundme-campaign-credential-set-api
- collection_type: open
  name: GoFundMe Pro Campaign Series API
  slug: open-gofundme-campaign-series-api
- collection_type: open
  name: GoFundMe Pro Campaign Series Iteration API
  slug: open-gofundme-campaign-series-iteration-api
- collection_type: open
  name: GoFundMe Pro Campaign Studio API
  slug: open-gofundme-campaign-studio-api
- collection_type: open
  name: GoFundMe Pro Channel Fundraising Entity API
  slug: open-gofundme-channel-fundraising-entity-api
- collection_type: open
  name: GoFundMe Pro Chariot API
  slug: open-gofundme-chariot-api
- collection_type: open
  name: GoFundMe Pro Classy Subscription Plan API
  slug: open-gofundme-classy-subscription-plan-api
- collection_type: open
  name: GoFundMe Pro Comment API
  slug: open-gofundme-comment-api
- collection_type: open
  name: GoFundMe Pro Credit Adjustment API
  slug: open-gofundme-credit-adjustment-api
- collection_type: open
  name: GoFundMe Pro Dedication API
  slug: open-gofundme-dedication-api
- collection_type: open
  name: GoFundMe Pro Designation API
  slug: open-gofundme-designation-api
- collection_type: open
  name: GoFundMe Pro Domain Slug API
  slug: open-gofundme-domain-slug-api
- collection_type: open
  name: GoFundMe Pro Donation Matching Plan API
  slug: open-gofundme-donation-matching-plan-api
- collection_type: open
  name: GoFundMe Pro Double the Donation API
  slug: open-gofundme-double-the-donation-api
- collection_type: open
  name: GoFundMe Pro E Card API
  slug: open-gofundme-ecard-api
- collection_type: open
  name: GoFundMe Pro Engagement Settings API
  slug: open-gofundme-engagement-settings-api
- collection_type: open
  name: GoFundMe Pro FAQ API
  slug: open-gofundme-faq-api
- collection_type: open
  name: GoFundMe Pro Feed Item API
  slug: open-gofundme-feed-item-api
- collection_type: open
  name: GoFundMe Pro Fundraising Page API
  slug: open-gofundme-fundraising-page-api
- collection_type: open
  name: GoFundMe Pro Fundraising Page Transfer API
  slug: open-gofundme-fundraising-page-transfer-api
- collection_type: open
  name: GoFundMe Pro Fundraising Team API
  slug: open-gofundme-fundraising-team-api
- collection_type: open
  name: GoFundMe Pro Fundraising Team Policy API
  slug: open-gofundme-fundraising-team-policy-api
- collection_type: open
  name: GoFundMe Pro Fundraising Team Transfer API
  slug: open-gofundme-fundraising-team-transfer-api
- collection_type: open
  name: GoFundMe Pro GFM NPO Page API
  slug: open-gofundme-gfm-npo-page-api
- collection_type: open
  name: GoFundMe Pro Hard Credit Transfer API
  slug: open-gofundme-hard-credit-transfer-api
- collection_type: open
  name: GoFundMe Pro Like API
  slug: open-gofundme-like-api
- collection_type: open
  name: GoFundMe Pro Magic Link API
  slug: open-gofundme-magiclink-api
- collection_type: open
  name: GoFundMe Pro Matched Transaction API
  slug: open-gofundme-matched-transaction-api
- collection_type: open
  name: GoFundMe Pro Member API
  slug: open-gofundme-member-api
- collection_type: open
  name: GoFundMe Pro Organization API
  slug: open-gofundme-organization-api
- collection_type: open
  name: GoFundMe Pro Organization Channel API
  slug: open-gofundme-organization-channel-api
- collection_type: open
  name: GoFundMe Pro Organization Consumer Mappings API
  slug: open-gofundme-organization-consumer-mappings-api
- collection_type: open
  name: GoFundMe Pro Organization Credential Set API
  slug: open-gofundme-organization-credential-set-api
- collection_type: open
  name: GoFundMe Pro Organization Notification API
  slug: open-gofundme-organization-notification-api
- collection_type: open
  name: GoFundMe Pro Organizations API
  slug: open-gofundme-organizations-api
- collection_type: open
  name: GoFundMe Pro Payouts API
  slug: open-gofundme-payouts-api
- collection_type: open
  name: GoFundMe Pro Promo Code API
  slug: open-gofundme-promo-code-api
- collection_type: open
  name: GoFundMe Pro Promo Code Configuration API
  slug: open-gofundme-promo-code-configuration-api
- collection_type: open
  name: GoFundMe Pro Question API
  slug: open-gofundme-question-api
- collection_type: open
  name: GoFundMe Pro Recurring Donation Plan API
  slug: open-gofundme-recurring-donation-plan-api
- collection_type: open
  name: GoFundMe Pro Recurring Donation Plan History API
  slug: open-gofundme-recurring-donation-plan-history-api
- collection_type: open
  name: GoFundMe Pro Registration API
  slug: open-gofundme-registration-api
- collection_type: open
  name: GoFundMe Pro Reports API
  slug: open-gofundme-reports-api
- collection_type: open
  name: GoFundMe Pro Restricted Country API
  slug: open-gofundme-restricted-country-api
- collection_type: open
  name: GoFundMe Pro Role API
  slug: open-gofundme-role-api
- collection_type: open
  name: GoFundMe Pro Social Video API
  slug: open-gofundme-social-video-api
- collection_type: open
  name: GoFundMe Pro Soft Credit API
  slug: open-gofundme-softcredit-api
- collection_type: open
  name: GoFundMe Pro Source Tracking Codes API
  slug: open-gofundme-source-tracking-codes-api
- collection_type: open
  name: GoFundMe Pro Staff Notification Setting API
  slug: open-gofundme-staff-notification-setting-api
- collection_type: open
  name: GoFundMe Pro Story API
  slug: open-gofundme-story-api
- collection_type: open
  name: GoFundMe Pro Studio Campaign API
  slug: open-gofundme-studio-campaign-api
- collection_type: open
  name: GoFundMe Pro Supporter API
  slug: open-gofundme-supporter-api
- collection_type: open
  name: GoFundMe Pro Supporters API
  slug: open-gofundme-supporters-api
- collection_type: open
  name: GoFundMe Pro Theme API
  slug: open-gofundme-theme-api
- collection_type: open
  name: GoFundMe Pro Ticket Type API
  slug: open-gofundme-ticket-type-api
- collection_type: open
  name: GoFundMe Pro Transaction API
  slug: open-gofundme-transaction-api
- collection_type: open
  name: GoFundMe Pro Transaction Item API
  slug: open-gofundme-transaction-item-api
- collection_type: open
  name: GoFundMe Pro Transaction Receipt API
  slug: open-gofundme-transaction-receipt-api
- collection_type: open
  name: GoFundMe Pro Update API
  slug: open-gofundme-update-api
- collection_type: open
  name: GoFundMe Pro Whitelisted Currency API
  slug: open-gofundme-whitelisted-currency-api
common:
- group: operate
  href: https://artifacts.apis.io/gofundme/rate-limits/gofundme-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gofundme-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gofundme/plans/gofundme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gofundme-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gofundme/capabilities/gofundme-capability-edges.yml
  title: GoFundMe Business Capability Map
  type: CapabilityMap
  url: capabilities/gofundme-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gofundme/overlays/gofundme-pro-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gofundme-pro-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/gofundme/security/gofundme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gofundme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gofundme.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gofundme.com/pro/overview/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gofundme.com/pro/overview/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.gofundme.com/pro/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.gofundme.com/pro/overview/get-started
- group: operate
  title: ''
  type: Support
  url: https://prosupport.gofundme.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://prosupport.gofundme.com/hc/en-us/sections/35654895701787-API-and-partner-apps
- group: company
  title: ''
  type: Blog
  url: https://pro.gofundme.com/c/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/classy-org
- group: commercial
  title: ''
  type: Pricing
  url: https://pro.gofundme.com/c/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://developers.gofundme.com/pro/overview/request-access
- group: start
  title: ''
  type: Login
  url: https://www.classy.org/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pro.gofundme.com/c/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pro.gofundme.com/c/legal/privacy-notice/
- group: build
  title: ''
  type: Postman
  url: https://github.com/classy-org/postman-collections
- group: operate
  title: ''
  type: StatusPage
  url: https://status.classy.org
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.gofundme.com/pro/reference/deprecation
- group: auth
  title: ''
  type: Security
  url: https://www.gofundme.com/c/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.gofundme.com/c/security
- group: auth
  href: https://artifacts.apis.io/gofundme/security/gofundme-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gofundme-trust-center.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://prosupport.gofundme.com/hc/en-us/articles/37726683210267-Release-notes
- group: operate
  href: https://artifacts.apis.io/gofundme/changelog/gofundme-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gofundme-changelog.yml
- group: build
  href: https://artifacts.apis.io/gofundme/packages/gofundme-packages.yml
  title: ''
  type: Packages
  url: packages/gofundme-packages.yml
- group: build
  href: https://artifacts.apis.io/gofundme/packages/gofundme-packages.yml
  title: ''
  type: SDKs
  url: packages/gofundme-packages.yml
- group: agent
  href: https://artifacts.apis.io/gofundme/well-known/gofundme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gofundme-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gofundme/well-known/gofundme-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gofundme-security.txt
- group: auth
  href: https://artifacts.apis.io/gofundme/security/gofundme-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gofundme-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gofundme/lifecycle/gofundme-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gofundme-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gofundme/conformance/gofundme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gofundme-conformance.yml
- group: design
  href: https://artifacts.apis.io/gofundme/asyncapi/gofundme-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gofundme-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/gofundme/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gofundme/mcp/gofundme-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gofundme-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gofundme/llms/gofundme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gofundme-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gofundme/terms/gofundme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gofundme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gofundme/privacy/gofundme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gofundme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gofundme/eligibility/gofundme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gofundme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gofundme/ai-preferences/gofundme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gofundme-ai-preferences.yml
created: '2026-08-04'
description: 'GoFundMe is the world''s largest social fundraising platform, operating both the consumer crowdfunding site at gofundme.com and GoFundMe Pro (formerly Classy, acquired in 2022) — the enterprise fundraising suite nonprofits use for donation pages, peer-to-peer campaigns, recurring giving, ticketed events and Giving Cart checkout. The developer surface is GoFundMe Pro: a REST API (v2.0) documented with a public OpenAPI 3.0 definition covering campaigns, transactions, supporters, fundraising pages and teams, recurring donation plans, designations, promo codes, payouts and reporting; OAuth2 client-credentials and member tokens; Svix-powered webhooks for supporter, transaction and recurring-plan events; a Classy Login OpenID Connect single-sign-on service; and Classy Pay embedded checkout. The consumer gofundme.com product publishes no public API.'
finops:
- has_sources: true
  method: derived
  name: GoFundMe Finops
  primary_unit: ''
  service_category: ''
  slug: gofundme-finops
  template: true
image: https://pro.gofundme.com/wp-content/uploads/2025/04/social-share-gfm-pro.png
layout: provider
modified: '2026-08-04'
name: GoFundMe
nav: Providers
network: true
overview: 'GoFundMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 72 APIs, including Acknowledgement API, Activity API, Annual Summary API, and 69 more. Tagged areas include Fundraising, Non-Profit, Crowdfunding, Donations, and Payments.


  The GoFundMe catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  GoFundMe''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: GoFundMe Plans Pricing
  plan_count: 1
  slug: gofundme-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: GoFundMe Rate Limits
  slug: gofundme-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: GoFundMe API Rules
  rule_count: 63
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 17
  slug: gofundme-rules
scopes:
- name: GoFundMe Scopes
  scope_count: 2
  slug: gofundme-scopes
  summary_line: 2 scopes · clientCredentials/password
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.24
      facet: regulatory
      mean: 19.5
      score: 47.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.9
  coverage:
    artifact_dirs: 41
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 61.1
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 70
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/gofundme/gofundme-2026-08-07T165756.png
security:
- kind: authentication
  name: GoFundMe Authentication
  slug: gofundme-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: GoFundMe Domain Security
  slug: gofundme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GoFundMe Vulnerability Disclosure
  slug: gofundme-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: GoFundMe Trust Center
  slug: gofundme-trust-center
  summary_line: PCI DSS, NIST Cybersecurity Framework, ISO 27001
skill_count: 4
skills:
- name: Read GoFundMe Pro campaign progress and build a leaderboard
  slug: gofundme-campaign-progress-and-leaderboard
  url: https://artifacts.apis.io/gofundme/skills/gofundme-campaign-progress-and-leaderboard.md
- name: Monitor and reconcile GoFundMe Pro recurring giving
  slug: gofundme-manage-recurring-giving
  url: https://artifacts.apis.io/gofundme/skills/gofundme-manage-recurring-giving.md
- name: Record offline donations against a GoFundMe Pro campaign
  slug: gofundme-record-offline-donations
  url: https://artifacts.apis.io/gofundme/skills/gofundme-record-offline-donations.md
- name: Sync GoFundMe Pro transactions and supporters into a CRM
  slug: gofundme-sync-transactions-to-crm
  url: https://artifacts.apis.io/gofundme/skills/gofundme-sync-transactions-to-crm.md
slug: gofundme
tags:
- Fundraising
- Non-Profit
- Crowdfunding
- Donations
- Payments
- Peer-to-Peer Fundraising
- Recurring Giving
- Event
- Philanthropy
- Social Impact
- CRM
- Webhook
website: https://www.gofundme.com
---
