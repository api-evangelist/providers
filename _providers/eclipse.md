---
access_model:
  confidence: high
  label: Free · anonymous public read access
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - openapi
  - pricing
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 1
  name: Eclipse Foundation Agentic Access
  operation_count: 309
  slug: eclipse-agentic-access
  summary_line: 309 operations · 87 acting · 1 human-in-the-loop
api_count: 19
apis:
- baseURL: https://marketplace.eclipse.org/api/p
  baseurl_source: declared
  description: The Eclipse Marketplace REST API API from Eclipse Foundation — 1 operation(s) for eclipse marketplace rest api.
  name: Eclipse Foundation Eclipse Marketplace REST API
  phrasing_intents:
  - id: listMarkets
    intent: List Eclipse Marketplace markets and categories
    question: Which Eclipse Marketplace markets exist and what categories do they have?
  phrasing_ops: 1
  slug: eclipse-eclipse-marketplace-rest-api-api
- baseURL: https://marketplace.eclipse.org/api/p
  baseurl_source: declared
  description: The Favorites API from Eclipse Foundation — 1 operation(s) for favorites.
  name: Eclipse Foundation Favorites API
  phrasing_intents:
  - id: getTopFavorites
    intent: List the most favorited marketplace listings
    question: Which Eclipse Marketplace listings are the most favorited right now?
  phrasing_ops: 1
  slug: eclipse-favorites-api
- baseURL: https://marketplace.eclipse.org/api/p
  baseurl_source: declared
  description: The Featured API from Eclipse Foundation — 1 operation(s) for featured.
  name: Eclipse Foundation Featured API
  phrasing_intents:
  - id: getFeatured
    intent: List featured Eclipse Marketplace listings
    question: Which Eclipse Marketplace listings are featured right now?
  phrasing_ops: 1
  slug: eclipse-featured-api
- baseURL: https://marketplace.eclipse.org/api/p
  baseurl_source: declared
  description: The Node API from Eclipse Foundation — 1 operation(s) for node.
  name: Eclipse Foundation Node API
  phrasing_intents:
  - id: getNode
    intent: Get a marketplace listing node
    question: How do I fetch the details of a single Eclipse Marketplace listing by its node ID?
  phrasing_ops: 1
  slug: eclipse-node-api
- baseURL: https://marketplace.eclipse.org/api/p
  baseurl_source: declared
  description: The Popular API from Eclipse Foundation — 1 operation(s) for popular.
  name: Eclipse Foundation Popular API
  phrasing_intents:
  - id: getTopPopular
    intent: List the most popular Eclipse Marketplace listings
    question: Which Eclipse Marketplace listings are the most popular right now?
  phrasing_ops: 1
  slug: eclipse-popular-api
- baseURL: https://marketplace.eclipse.org/api/p
  baseurl_source: declared
  description: The Recent API from Eclipse Foundation — 1 operation(s) for recent.
  name: Eclipse Foundation Recent API
  phrasing_intents:
  - id: getRecent
    intent: List recently updated marketplace listings
    question: Which Eclipse Marketplace listings were updated most recently?
  phrasing_ops: 1
  slug: eclipse-recent-api
- baseURL: https://marketplace.eclipse.org/api/p
  baseurl_source: declared
  description: The Search API from Eclipse Foundation — 1 operation(s) for search.
  name: Eclipse Foundation Search API
  phrasing_intents:
  - id: searchListings
    intent: Search Eclipse Marketplace listings
    question: How do I find Eclipse Marketplace listings for a given keyword?
  phrasing_ops: 1
  slug: eclipse-search-api
- baseURL: https://marketplace.eclipse.org/api/p
  baseurl_source: declared
  description: The Taxonomy API from Eclipse Foundation — 1 operation(s) for taxonomy.
  name: Eclipse Foundation Taxonomy API
  phrasing_intents:
  - id: getTaxonomyTerm
    intent: List nodes in a taxonomy term
    question: Which marketplace nodes belong to a given category term?
  phrasing_ops: 1
  slug: eclipse-taxonomy-api
- baseURL: https://api.eclipse.org/foundation/mailing-list
  baseurl_source: declared
  conformant_ops: 0
  description: REST API for Eclipse Foundation mailing list metadata and subscription records, authenticated against the auth.eclipse.org foundation realm.
  name: Eclipse Foundation Mailing List API
  phrasing_intents:
  - id: getAvailable
    intent: List mailing lists available to subscribe to
    question: Which Eclipse mailing lists can I subscribe to?
  - id: getByListName
    intent: Look up a mailing list by name
    question: What details are available for a mailing list with a given name?
  - id: getProjects
    intent: List mailing lists grouped by project
    question: Which mailing lists belong to each Eclipse project?
  - id: getProjectsAvailable
    intent: List mailing lists available per project
    question: Which mailing lists can I subscribe to for each project?
  - id: getProjectsByProjectID
    intent: List mailing lists for one project
    question: What mailing lists exist for a single project?
  - id: FetchMailingLists
    intent: Search the foundation mailing lists
    question: Can I search the Eclipse foundation mailing lists by keyword?
  - id: RetrieveMailingList
    intent: Get a mailing list
    question: How do I look up the details of a mailing list by its name?
  phrasing_ops: 7
  slug: mailing-lists-api
- baseURL: https://api.eclipse.org
  baseurl_source: declared
  description: REST API for Eclipse account profiles and user metadata, including the two-phase user deletion request flow the Foundation operates for data-protection erasure requests.
  name: Eclipse Profile API
  phrasing_intents:
  - id: getProfile
    intent: Get my user profile
    question: What profile data is available for the user I'm authenticated as?
  phrasing_ops: 1
  slug: profile-api
- baseURL: https://membership.eclipse.org/api
  baseurl_source: contract
  description: REST API for Eclipse working groups and special interest groups — participation levels, resources, participation agreements and committee membership.
  name: Eclipse Working Groups API
  phrasing_intents:
  - id: getOrganizationWorkingGroupRepresentatives
    intent: List an organization's working group reps
    question: Who represents our organization on each working group?
  - id: getWorkingGroups
    intent: Get a working group by ID
    question: Can I look up one working group by its unique ID?
  - id: getWorkingGroup
    intent: Get a working group by its document ID
    question: What are the details of the working group stored under a particular document ID?
  - id: getRoot
    intent: List working groups
    question: Which working groups are currently active?
  - id: getWorkingGroupByAlias
    intent: Get a working group by alias
    question: What are the details of a working group when I know its alias?
  - id: getWorkingGroupResourcesByAlias
    intent: Get a working group's resources
    question: What resources does a working group have?
  - id: getWorkingGroupLevelsByAlias
    intent: Get a working group's levels
    question: What levels does a working group have?
  - id: getWorkingGroupParticipationAgreementsByAlias
    intent: Get a working group's agreements
    question: Which participation agreements apply to a working group?
  phrasing_ops: 10
  slug: working-groups-api
- baseURL: https://api.eclipse.org/adopters
  baseurl_source: declared
  description: REST API listing the organisations that have declared adoption of an Eclipse Foundation project, per project or across the whole estate.
  name: Eclipse Project Adopters API
  phrasing_intents:
  - id: getProjects
    intent: List project adopters
    question: Which projects are adopters of the Eclipse Foundation?
  phrasing_ops: 1
  slug: project-adopters-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The admin-api API from Eclipse Foundation — 8 operation(s) for admin-api.
  name: Eclipse Foundation Admin API
  phrasing_intents:
  - id: forgetUser
    intent: Forget a user by auth ID
    question: How do I erase a user's identity from a publisher by their auth ID?
  - id: forgetUser_1
    intent: Erase a user in response to a data erasure request
    question: How do I honor a data erasure request for a user on a publisher?
  - id: revokeBulkPublishers
    intent: Revoke many publishers' contributions
    question: How do I revoke the contributions of several publishers at once?
  - id: editNamespaceMember
    intent: Change a namespace member's role
    question: How do I change a user's role in a namespace?
  - id: purgeExtension
    intent: Permanently purge an extension and its versions
    question: How do I permanently remove an extension and its versions from storage?
  - id: deleteExtension_2
    intent: Delete an extension or its versions
    question: How do I delete an extension or some of its versions?
  - id: getReportJson
    intent: Get the admin report for a month
    question: What did the admin report show for a given month and year?
  - id: getNamespaceMembers_1
    intent: List members of a namespace
    question: Who are the members of a namespace?
  phrasing_ops: 8
  slug: eclipse-admin-api-api
- baseURL: https://newsroom.eclipse.org
  baseurl_source: contract
  conformant_ops: 0
  description: The Ads API from Eclipse Foundation — 1 operation(s) for ads.
  name: Eclipse Foundation Ads API
  phrasing_intents:
  - id: postApiAds
    intent: Show random ads and record an impression
    question: How do I get a random ad for a given format and publish target?
  - id: getApiAds
    intent: List ads
    question: Which ads are published to a given channel?
  phrasing_ops: 2
  slug: eclipse-ads-api
- baseURL: https://api.eclipse.org/foundation/info
  baseurl_source: contract
  description: Eclipse Foundation board members
  name: Eclipse Foundation Board Members API
  phrasing_intents:
  - id: getBoardMembers
    intent: List the board of directors
    question: Who sits on the Eclipse Foundation board of directors?
  phrasing_ops: 1
  slug: eclipse-board-members-api
- baseURL: https://marketplace.eclipse.org
  baseurl_source: declared
  description: The Catalogs API from Eclipse Foundation — 1 operation(s) for catalogs.
  name: Eclipse Foundation Catalogs API
  phrasing_intents:
  - id: getCatalogs
    intent: List the catalogs available to MPC
    question: Which catalogs can I browse in the Eclipse Marketplace Client?
  phrasing_ops: 1
  slug: eclipse-catalogs-api
- baseURL: http://api.eclipse.org/geoip
  baseurl_source: contract
  description: The Cities API from Eclipse Foundation — 1 operation(s) for cities.
  name: Eclipse Foundation Cities API
  phrasing_intents:
  - id: getCitiesByIpAddr
    intent: Look up the city for an IP address
    question: Which city and country is an IP address located in?
  phrasing_ops: 1
  slug: eclipse-cities-api
- baseURL: https://api.eclipse.org/foundation/paperwork
  baseurl_source: contract
  description: The Committer Paperwork API API from Eclipse Foundation — 3 operation(s) for committer paperwork api.
  name: Eclipse Foundation Committer Paperwork API
  phrasing_intents:
  - id: postByUsername
    intent: Create committer paperwork
    question: How do I submit paperwork for a new committer?
  - id: getByUsernameById
    intent: Get committer paperwork
    question: What are the details of a specific paperwork entry?
  - id: postByUsernameById
    intent: Update committer paperwork
    question: How do I update an existing paperwork entry?
  - id: deleteByUsernameById
    intent: Delete committer paperwork
    question: Can I remove a paperwork entry?
  phrasing_ops: 4
  slug: eclipse-committer-paperwork-api-api
- baseURL: https://api.eclipse.org/git
  baseurl_source: contract
  description: Definitions in relation to contributions tracked through ECA validation
  name: Eclipse Foundation Contributions API
  phrasing_intents:
  - id: getLatestContributionForUser
    intent: Get a user's latest ECA contribution
    question: When was the most recent contribution validated for a developer?
  phrasing_ops: 1
  slug: eclipse-contributions-api
- baseURL: http://api.eclipse.org/geoip
  baseurl_source: contract
  description: The Countries API from Eclipse Foundation — 1 operation(s) for countries.
  name: Eclipse Foundation Countries API
  phrasing_intents:
  - id: getCountriesByIpAddr
    intent: Look up the country for an IP address
    question: Which country does a given IP address originate from?
  phrasing_ops: 1
  slug: eclipse-countries-api
- baseURL: https://api.eclipse.org/foundation/info
  baseurl_source: contract
  conformant_ops: 1
  description: The CVE API from Eclipse Foundation — 3 operation(s) for cve.
  name: Eclipse Foundation CVE API
  phrasing_intents:
  - id: CveList
    intent: List public CVE data
    question: What public CVEs are known to Eclipse?
  - id: Cve
    intent: Get one CVE entry
    question: What does a single CVE entry contain?
  - id: getCveRSSFeed
    intent: Get the CVE RSS feed
    question: Is there an RSS feed of public CVEs?
  phrasing_ops: 3
  slug: eclipse-cve-api
- baseURL: https://api.eclipse.org
  baseurl_source: contract
  description: Download files and release information.
  name: Eclipse Foundation Download API
  phrasing_intents:
  - id: RetrieveFile
    intent: Get a download file
    question: How do I get the download URL for a file?
  - id: Release
    intent: List downloads for a release type
    question: Where can I download the latest Eclipse release?
  phrasing_ops: 2
  slug: eclipse-download-api
- baseURL: https://api.eclipse.org/git
  baseurl_source: contract
  description: Definitions in relation to the validation of Git commits through ECA signage
  name: Eclipse Foundation ECA Validation API
  phrasing_intents:
  - id: validate
    intent: Validate commits for a merge request
    question: How do I check whether the commits in a merge request pass the Eclipse Contributor Agreement checks?
  - id: getCommitValidation
    intent: Get ECA validation status for a merge request
    question: What did the ECA validation say about my merge request?
  - id: getCommitValidationUI
    intent: Get ECA validation status as HTML
    question: Can I see the ECA validation results in a browser-friendly HTML page?
  - id: getUserStatus
    intent: Check whether a user has signed an ECA
    question: Has a particular committer signed the Eclipse Contributor Agreement?
  phrasing_ops: 4
  slug: eclipse-eca-validation-api
- baseURL: https://api.eclipse.org
  baseurl_source: contract
  description: The Eclipse User Storage Service (USS) allows Eclipse projects to store user-specific project information on the Eclipse Foundation servers. The goal is to make it easy for our projects to offer a bet
  name: Eclipse Foundation Eclipse USS API
  phrasing_intents:
  - id: FetchBlobs
    intent: List a user's USS blobs
    question: Which USS blobs does a user have stored?
  - id: SearchBlobs
    intent: Get a user's USS blob
    question: How do I read one USS blob for a user?
  - id: DeleteBlobs
    intent: Delete a user's USS blob
    question: How do I delete a USS blob a user no longer needs?
  - id: Update/createBlobs
    intent: Save a user's USS blob
    question: How do I save a USS blob for a user?
  phrasing_ops: 4
  slug: eclipse-eclipse-uss-api
- baseURL: https://newsroom.eclipse.org
  baseurl_source: contract
  conformant_ops: 0
  description: The Editions API from Eclipse Foundation — 1 operation(s) for editions.
  name: Eclipse Foundation Editions API
  phrasing_intents:
  - id: FetchEditions
    intent: List newsroom editions
    question: Which editions are available in the newsroom?
  phrasing_ops: 1
  slug: eclipse-editions-api
- baseURL: https://membership.eclipse.org/application_api
  baseurl_source: contract
  description: The Email API from Eclipse Foundation — 1 operation(s) for email.
  name: Eclipse Foundation Email API
  phrasing_intents:
  - id: getEmailOptoutByIdByTransactionId
    intent: Opt out an email address from further emails
    question: How do I stop a contact from receiving further emails?
  phrasing_ops: 1
  slug: eclipse-email-api
- baseURL: https://newsroom.eclipse.org
  baseurl_source: contract
  conformant_ops: 0
  description: The Events API from Eclipse Foundation — 1 operation(s) for events.
  name: Eclipse Foundation Events API
  phrasing_intents:
  - id: getApiEvents
    intent: List newsroom events
    question: Which events are published to a given target?
  phrasing_ops: 1
  slug: eclipse-events-api
- baseURL: https://newsroom.eclipse.org
  baseurl_source: contract
  description: The Featured Story API from Eclipse Foundation — 1 operation(s) for featured story.
  name: Eclipse Foundation Featured Story API
  phrasing_intents:
  - id: getApiFeaturedStory
    intent: List featured stories
    question: Which stories are featured on the newsroom?
  phrasing_ops: 1
  slug: eclipse-featured-story-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The file-decision-api API from Eclipse Foundation — 4 operation(s) for file-decision-api.
  name: Eclipse Foundation File Decision API
  phrasing_intents:
  - id: makeFileDecisions
    intent: Allow or block files
    question: How do I block a file from being used in my Eclipse environment?
  - id: deleteFileDecisions
    intent: Remove file decisions
    question: How do I clear a file decision so it is no longer enforced?
  - id: getFiles
    intent: List files with admin decisions
    question: Which files have been decided on by an admin?
  - id: getFileDecision
    intent: Get one file decision
    question: What decision was made on a specific file?
  - id: getFileDecisionCounts
    intent: Count files by decision
    question: How many files were decided on in total?
  phrasing_ops: 5
  slug: eclipse-file-decision-api-api
- baseURL: https://api.eclipse.org/download
  baseurl_source: contract
  description: Definitions in relation to retrieval of mailing lists
  name: Eclipse Foundation Files API
  phrasing_intents:
  - id: getFileByFileId
    intent: Get a file by its ID
    question: How do I download a file from the Eclipse Foundation using its file ID?
  phrasing_ops: 1
  slug: eclipse-files-api
- baseURL: https://membership.eclipse.org/application_api
  baseurl_source: contract
  description: Definitions related to membership form designated contacts
  name: Eclipse Foundation Form Contacts API
  phrasing_intents:
  - id: getFormByIdContacts
    intent: List contacts on a membership form
    question: Who are the contacts tracked on a membership form?
  - id: postFormByIdContacts
    intent: Add or update a contact on a form
    question: How do I add a new contact to a membership form?
  - id: getFormByIdContactsByContactID
    intent: Get a contact on a membership form
    question: Who is on a membership form's contact list?
  - id: putFormByIdContactsByContactID
    intent: Update a contact on a membership form
    question: How do I change an existing contact's email on a form?
  - id: deleteFormByIdContactsByContactID
    intent: Remove a contact from a membership form
    question: How do I take a contact off a membership form?
  phrasing_ops: 5
  slug: eclipse-form-contacts-api
- baseURL: https://membership.eclipse.org/application_api
  baseurl_source: contract
  description: Definitions related to membership form organizations
  name: Eclipse Foundation Form Organizations API
  phrasing_intents:
  - id: getFormByIdOrganizations
    intent: List organizations tracked on a form
    question: Which organizations have been tracked on a membership form?
  - id: postFormByIdOrganizations
    intent: Track an organization on a form
    question: How do I add an organization's details to a membership form?
  - id: putFormByIdOrganizationsByOrgID
    intent: Update an organization on a form
    question: Can I change the details of an organization already tracked on a form?
  - id: deleteFormByIdOrganizationsByOrgID
    intent: Remove an organization from a form
    question: How do I remove an organization from a membership form?
  phrasing_ops: 4
  slug: eclipse-form-organizations-api
- baseURL: https://membership.eclipse.org/application_api
  baseurl_source: contract
  description: Definitions related to membership form working group targets
  name: Eclipse Foundation Form Working Groups API
  phrasing_intents:
  - id: getFormByIdWorkingGroups
    intent: List a membership form's working groups
    question: Which working groups are tracked on a membership form?
  - id: postFormByIdWorkingGroups
    intent: Add a working group to a membership form
    question: How do I assign a working group to a membership form?
  - id: getFormByIdWorkingGroupsByWorkingGroupID
    intent: Get one working group on a membership form
    question: What participation level does a form's working group have?
  - id: putFormByIdWorkingGroupsByWorkingGroupID
    intent: Update a working group on a membership form
    question: How do I change the participation level of a working group on a form?
  - id: deleteFormByIdWorkingGroupsByWorkingGroupID
    intent: Remove a working group from a membership form
    question: How do I stop tracking a working group on a form?
  phrasing_ops: 5
  slug: eclipse-form-working-groups-api
- baseURL: https://api.eclipse.org
  baseurl_source: contract
  description: Eclipse Forums are available through this resource.
  name: Eclipse Foundation Forums API
  phrasing_intents:
  - id: FetchCategories
    intent: List forums categories
    question: What categories exist on the Eclipse Forums website?
  - id: RetrieveCategory
    intent: Get a forums category
    question: How do I look up one forum category by its id?
  - id: FetchForums
    intent: List forums in a category
    question: Which forums belong to a particular category?
  - id: RetrieveForum
    intent: Get a forum and its topics
    question: How do I see the topics in one forum?
  - id: FetchTopics
    intent: List topics in a forum
    question: What topics are in a particular forum?
  - id: RetrieveTopic
    intent: Get a topic
    question: How do I look up one topic by its id?
  - id: FetchPosts
    intent: List posts in a topic
    question: What posts are in a particular topic?
  - id: RetrievePost
    intent: Get a post
    question: How do I look up one post by its id?
  phrasing_ops: 9
  slug: eclipse-forums-api
- baseURL: https://projects.eclipse.org
  baseurl_source: contract
  conformant_ops: 0
  description: GitHub repository index for Eclipse projects.
  name: Eclipse Foundation Git Hub API
  phrasing_intents:
  - id: FetchGithubRepos
    intent: List GitHub repos for all projects
    question: Which GitHub repositories are used by every Eclipse project?
  - id: FetchGithubReposByProject
    intent: Get a project's GitHub repositories
    question: What GitHub repositories does a specific Eclipse project use?
  phrasing_ops: 2
  slug: eclipse-github-api
- baseURL: https://api.eclipse.org/foundation/hellosign
  baseurl_source: contract
  description: The Hellosign Event Callbacks API from Eclipse Foundation — 1 operation(s) for hellosign event callbacks.
  name: Eclipse Foundation Hellosign Event Callbacks API
  phrasing_intents:
  - id: hellosignRequestEventsCallback
    intent: Receive Hellosign signature request updates
    question: Where do I register a callback for Hellosign signature request changes?
  phrasing_ops: 1
  slug: eclipse-hellosign-event-callbacks-api
- baseURL: https://api.eclipse.org/foundation/hellosign
  baseurl_source: contract
  description: The Hellosign Signature Request API from Eclipse Foundation — 4 operation(s) for hellosign signature request.
  name: Eclipse Foundation Hellosign Signature Request API
  phrasing_intents:
  - id: getAllHellosignRequests
    intent: List Hellosign signature requests
    question: Which Hellosign signature requests have I created through the API?
  - id: createNewHellosignRequests
    intent: Request signatures on a template
    question: How do I send a template out for signature?
  - id: getHellosignRequestById
    intent: Get a Hellosign signature request
    question: What is the status of a signature request I created?
  - id: getHellosignRequestDocumentById
    intent: Download a signed document
    question: How do I download the signed version of a document?
  - id: getTemplates
    intent: List signature templates
    question: What templates can I use to send documents for signature?
  phrasing_ops: 5
  slug: eclipse-hellosign-signature-request-api
- baseURL: https://membership.eclipse.org/api
  baseurl_source: contract
  description: Definitions related to collaborations with regard to organizations
  name: Eclipse Foundation Industry Collaboration Organizations API
  phrasing_intents:
  - id: getInterestGroupOrganizations
    intent: List organizations in an interest group
    question: Which organizations participate in a given interest group?
  - id: getSpecialInterestGroupOrganizations
    intent: List organizations in a Special Interest Group
    question: Which member organizations participate in a Special Interest Group?
  phrasing_ops: 2
  slug: eclipse-industry-collaboration-organizations-api
- baseURL: https://api.eclipse.org/git
  baseurl_source: contract
  description: Endpoints related to binding to external Git services through a webhook
  name: Eclipse Foundation Integration Webhooks API
  phrasing_intents:
  - id: processGithubWebhook
    intent: Process incoming GitHub pull request events
    question: How does Eclipse validate incoming GitHub pull request webhooks?
  - id: revalidateWebhookRequest
    intent: Revalidate a GitLab webhook request
    question: How do I confirm a GitLab webhook request is genuine?
  - id: processGitlabHook
    intent: Process incoming GitLab system hooks
    question: How do I process a GitLab project creation or rename hook?
  phrasing_ops: 3
  slug: eclipse-integration-webhooks-api
- baseURL: https://projects.eclipse.org
  baseurl_source: contract
  conformant_ops: 0
  description: Eclipse Interest Groups (IGs) facilitated by the Eclipse Foundation.
  name: Eclipse Foundation Interest Groups API
  phrasing_intents:
  - id: FetchInterestGroups
    intent: List Eclipse interest groups
    question: Which Eclipse interest groups exist?
  - id: RetrieveAnInterestGroup
    intent: Get an interest group
    question: What are the details of one interest group?
  phrasing_ops: 2
  slug: eclipse-interest-groups-api
- baseURL: https://marketplace.eclipse.org
  baseurl_source: declared
  description: The Listings API from Eclipse Foundation — 9 operation(s) for listings.
  name: Eclipse Foundation Listings API
  phrasing_intents:
  - id: getListingForMarketCategory
    intent: List listings in a market category
    question: Which Eclipse Marketplace listings are in a given category and market?
  - id: getSingleListing
    intent: Get a listing by title
    question: How do I look up an Eclipse Marketplace listing by its title?
  - id: getSingleListingByNodeId
    intent: Get a listing by node ID
    question: How do I fetch a marketplace listing when I only have its node ID?
  - id: getListingSearchResults
    intent: Search marketplace listings
    question: How do I search the Eclipse Marketplace for a plugin by keyword?
  - id: getFeaturedListings
    intent: List featured marketplace listings
    question: What is currently featured on the Eclipse Marketplace?
  - id: getFeaturedListingsBySection
    intent: List featured listings in a category or market
    question: Which listings are featured in a specific category or market?
  - id: getRecentlyUpdatedListings
    intent: List recently added or updated listings
    question: What's new on the Eclipse Marketplace?
  - id: getMostFavoritedListings
    intent: List the most favorited marketplace listings
    question: Which marketplace listings are the most favorited?
  phrasing_ops: 9
  slug: eclipse-listings-api
- baseURL: https://api.eclipse.org
  baseurl_source: contract
  description: The Eclipse MarketPlace is a place to discover, share, and install relevant Eclipse plugins and solutions. Think of it like an app store for Eclipse solutions.
  name: Eclipse Foundation Marketplace Favorites API
  phrasing_intents:
  - id: SearchFavorites
    intent: List my Eclipse Marketplace favorites
    question: Which Eclipse Marketplace plugins have I favorited?
  - id: RetrieveFavorites
    intent: Get favorites for a Marketplace listing
    question: Who else has favorited a particular Eclipse Marketplace plugin?
  - id: AddFavorite
    intent: Favorite a Marketplace listing
    question: How do I add an Eclipse Marketplace plugin to my favorites?
  - id: RemoveFavorite
    intent: Remove a Marketplace favorite
    question: Can I take a plugin off my favorites?
  - id: RandomFavorites
    intent: Get random Marketplace favorites
    question: Can I see a random selection of Eclipse Marketplace favorites?
  - id: RenameFavoriteList
    intent: Rename my favorite list
    question: Can I give my favorite list a custom name?
  phrasing_ops: 6
  slug: eclipse-marketplace-favorites-api
- baseURL: https://marketplace.eclipse.org
  baseurl_source: declared
  description: The Markets API from Eclipse Foundation — 1 operation(s) for markets.
  name: Eclipse Foundation Markets API
  phrasing_intents:
  - id: getMarketsWithCategories
    intent: List markets and their categories
    question: Which markets exist and how many listings are in each category?
  phrasing_ops: 1
  slug: eclipse-markets-api
- baseURL: https://membership.eclipse.org/application_api
  baseurl_source: contract
  description: Definitions related to membership form data in the database
  name: Eclipse Foundation Membership form API
  phrasing_intents:
  - id: getForm
    intent: List membership forms
    question: Which membership forms have been submitted to the Eclipse Foundation?
  - id: postForm
    intent: Submit a membership form
    question: How do I submit a new membership form for my organization?
  - id: getFormById
    intent: Get a membership form
    question: What membership level and VAT number are on a specific form?
  - id: putFormById
    intent: Update a membership form
    question: Can I change the membership level on a form I already submitted?
  - id: deleteFormById
    intent: Delete a membership form
    question: Can I remove a membership form I submitted by mistake?
  - id: postFormByIdComplete
    intent: Submit a membership form
    question: How do I submit a finalized membership form to the membership team?
  - id: getFormByIdByTransactionId
    intent: Validate a membership form
    question: Has a membership form been confirmed or rejected?
  phrasing_ops: 7
  slug: eclipse-membership-form-api
- baseURL: https://membership.eclipse.org/application_api
  baseurl_source: contract
  description: The Membership forms API from Eclipse Foundation — 1 operation(s) for membership forms.
  name: Eclipse Foundation Membership forms API
  phrasing_intents:
  - id: getFormStateByState
    intent: Download a membership form report
    question: Can I export all membership forms that are still in progress?
  phrasing_ops: 1
  slug: eclipse-membership-forms-api
- baseURL: https://newsroom.eclipse.org
  baseurl_source: contract
  conformant_ops: 0
  description: The News API from Eclipse Foundation — 1 operation(s) for news.
  name: Eclipse Foundation News API
  phrasing_intents:
  - id: getApiNews
    intent: List news items
    question: What news items are published on the Eclipse newsroom?
  phrasing_ops: 1
  slug: eclipse-news-api
- baseURL: https://membership.eclipse.org/api
  baseurl_source: contract
  description: Definitions related to Eclipse Foundation organization committer/contributor activity
  name: Eclipse Foundation Organization Activity API
  phrasing_intents:
  - id: getOrganizationCommitterActivity
    intent: Get an organization's committer activity
    question: How active have an organization's committers been over a period?
  - id: getOrganizationCommitterActivityForYear
    intent: Get yearly activity of an organization's committers
    question: What was the yearly commit activity for an organization's committers?
  - id: getOrganizationActivity
    intent: Get organization activity for a period
    question: What has the organization as a whole been doing over a given period?
  - id: getOrganizationActivityOverview
    intent: Get an organization's activity overview
    question: Can I get a quick overview of an organization's activity for a period?
  - id: getOrganizationActivityForYear
    intent: Get an organization's yearly activity
    question: What did a member organization do across an entire year?
  phrasing_ops: 5
  slug: eclipse-organization-activity-api
- baseURL: https://membership.eclipse.org/api
  baseurl_source: contract
  description: Definitions related to Eclipse Foundation organization contacts
  name: Eclipse Foundation Organization Contacts API
  phrasing_intents:
  - id: getOrganizationContacts
    intent: List contacts for an organization
    question: Who are the contacts listed for my organization?
  - id: getOrganizationContactRelations
    intent: List a contact's relations in an organization
    question: What roles does a specific contact hold in an organization?
  - id: requestOrganizationContactRemoval
    intent: Request removal of a contact from an organization
    question: How do I remove a contact from my organization?
  - id: getOrganizationContactRelation
    intent: Get one relation for a contact in an organization
    question: Is a contact listed as a particular role in an organization?
  - id: updateOrganizationContactRelation
    intent: Update a contact's relation in an organization
    question: How do I change a contact's role in an organization?
  - id: removeOrganizationContactRelation
    intent: Remove one relation from a contact
    question: How do I drop a single role from a contact?
  - id: getOrganizationRepresentatives
    intent: List an organization's representatives
    question: Who are the representatives of my organization?
  phrasing_ops: 7
  slug: eclipse-organization-contacts-api
- baseURL: https://membership.eclipse.org/api
  baseurl_source: contract
  description: Definitions related to Eclipse Foundation organization products
  name: Eclipse Foundation Organization Products API
  phrasing_intents:
  - id: getOrganizationProducts
    intent: List products linked to an organization
    question: Which products are linked to a given organization?
  - id: createOrganizationProduct
    intent: Link a product to an organization
    question: How do I link a product to an organization?
  - id: getOrganizationProduct
    intent: Get one product linked to an organization
    question: What does a single product link for an organization look like?
  - id: updateOrganizationProduct
    intent: Update a product linked to an organization
    question: How do I change the details of a product linked to an organization?
  - id: deleteOrganizationProduct
    intent: Remove a product linked to an organization
    question: How do I unlink a product from an organization?
  phrasing_ops: 5
  slug: eclipse-organization-products-api
- baseURL: https://membership.eclipse.org/api
  baseurl_source: contract
  conformant_ops: 2
  description: Definitions related to Eclipse Foundation organizations
  name: Eclipse Foundation Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List all member organizations
    question: Which organizations are members of the Eclipse Foundation?
  - id: listOrganizationsSlim
    intent: List member organizations with minimal data
    question: Can I get just the essential fields for each member organization?
  - id: getOrganization
    intent: Get a member organization
    question: What details are stored for one organization?
  - id: updateOrganization
    intent: Update an organization's description or URL
    question: Can I change the description or company URL of an organization?
  - id: getOrganizationCBI
    intent: Get an organization's CBI information
    question: What CBI information is stored for an organization?
  - id: updateOrganizationLogos
    intent: Upload or update an organization's logo
    question: How do I upload a new logo for an organization?
  - id: deleteOrganizationLogo
    intent: Remove an organization's logo
    question: How do I remove an organization's logo?
  - id: getOrganizationProjects
    intent: List projects an organization is involved in
    question: Which projects is an organization a member of?
  phrasing_ops: 12
  slug: eclipse-organizations-api
- baseURL: https://membership.eclipse.org/api
  baseurl_source: contract
  description: Definitions related to Eclipse Foundation projects entities in relation to organizations
  name: Eclipse Foundation Projects API
  phrasing_intents:
  - id: getProjectOrganizations
    intent: List organizations participating in a project
    question: Which organizations are active in a particular Eclipse project?
  - id: getProjectsByProjectId
    intent: List adopters of a project
    question: Who has adopted a specific Eclipse project?
  - id: FetchProjects
    intent: List Eclipse projects
    question: What projects exist in the Eclipse Foundation?
  - id: RetrieveAProject
    intent: Get information about a project
    question: What are the details of a specific Eclipse project?
  - id: FetchProjectReleases
    intent: List a project's releases
    question: What releases has a project had?
  - id: FetchProjectReviews
    intent: List reviews of a project
    question: What reviews have been left on a project?
  phrasing_ops: 6
  slug: eclipse-projects-api
- baseURL: https://projects.eclipse.org
  baseurl_source: contract
  description: Eclipse project proposals submitted for community review.
  name: Eclipse Foundation Proposals API
  phrasing_intents:
  - id: FetchProposals
    intent: List Eclipse project proposals
    question: What Eclipse proposals are currently in progress?
  - id: RetrieveAProposal
    intent: Get one Eclipse proposal
    question: How do I look up a single Eclipse proposal by its node ID?
  phrasing_ops: 2
  slug: eclipse-proposals-api
- baseURL: https://api.eclipse.org/foundation/paperwork
  baseurl_source: contract
  description: The Provisioning API from Eclipse Foundation — 1 operation(s) for provisioning.
  name: Eclipse Foundation Provisioning API
  phrasing_intents:
  - id: postByUsernameProvisioningById
    intent: Start committer provisioning on a project
    question: How do I start committer provisioning for a user on a specific project?
  phrasing_ops: 1
  slug: eclipse-provisioning-api
- baseURL: https://api.eclipse.org/openvsx
  baseurl_source: contract
  description: The Publisher Agreement API from Eclipse Foundation — 2 operation(s) for publisher agreement.
  name: Eclipse Foundation Publisher Agreement API
  phrasing_intents:
  - id: getPublisherAgreement
    intent: Read my open-vsx.org publisher agreement
    question: What does the open-vsx.org publisher agreement say for me?
  - id: postPublisherAgreement
    intent: Sign the open-vsx.org publisher agreement
    question: How do I agree to the open-vsx.org publisher agreement?
  - id: getPublisherAgreementByEfUsername
    intent: Read another user's publisher agreement
    question: Can I read the publisher agreement of a fellow developer?
  - id: deletePublisherAgreementByEfUsername
    intent: Delete another user's publisher agreement
    question: Can I remove someone's publisher agreement?
  phrasing_ops: 4
  slug: eclipse-publisher-agreement-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The rate-limit-api API from Eclipse Foundation — 13 operation(s) for rate-limit-api.
  name: Eclipse Foundation Rate Limit API
  phrasing_intents:
  - id: updateTier
    intent: Update a rate limit tier
    question: How do I change the limits on an existing rate limit tier?
  - id: deleteTier
    intent: Delete a rate limit tier
    question: How do I remove a rate limit tier?
  - id: getCustomer
    intent: Get a rate limit customer
    question: What are the details of a customer's rate limit settings?
  - id: updateCustomer
    intent: Update a rate limit customer
    question: How do I change a customer's rate limit settings?
  - id: deleteCustomer
    intent: Delete a rate limit customer
    question: How do I remove a customer from rate limiting?
  - id: createTier
    intent: Create a rate limit tier
    question: How do I create a new rate limit tier?
  - id: getRateLimitTokens
    intent: List a customer's rate limit tokens
    question: Which rate limit tokens does a customer have?
  - id: createRateLimitToken
    intent: Issue a rate limit token
    question: How do I issue a new rate limit token to a customer?
  phrasing_ops: 17
  slug: eclipse-rate-limit-api-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The registry-api API from Eclipse Foundation — 25 operation(s) for registry-api.
  name: Eclipse Foundation Registry API
  phrasing_intents:
  - id: deleteExtension_1
    intent: Delete an extension or its versions
    question: How do I delete an extension I no longer publish?
  - id: publish
    intent: Publish an extension by uploading a vsix
    question: How do I publish a new extension to the registry?
  - id: createNamespace
    intent: Create a namespace
    question: How do I create a namespace for my extensions?
  - id: getQuery
    intent: Search extensions by query
    question: Which extensions are published for a given target platform?
  - id: postQuery
    intent: Search extensions with a POST body
    question: Can I send a POST body to search extensions instead of query parameters?
  - id: publish_1
    intent: Publish an extension vsix file
    question: How do I publish the vsix file of a VS Code extension?
  - id: createNamespace_1
    intent: Create a namespace via the registry endpoint
    question: How do I create a namespace through the registry API?
  - id: getNamespace
    intent: Get a namespace's metadata
    question: What metadata is stored for a namespace?
  phrasing_ops: 27
  slug: eclipse-registry-api-api
- baseURL: https://api.eclipse.org/download
  baseurl_source: contract
  description: Definitions in relation to retrieval of mailing lists
  name: Eclipse Foundation Releases API
  phrasing_intents:
  - id: getReleaseByReleaseType
    intent: Get a release by type and name
    question: How do I look up a specific Eclipse release by its type and name?
  - id: getReleasesActive
    intent: List active Eclipse releases
    question: Which Eclipse releases are currently active?
  - id: getReleasesByReleaseTypeByReleaseName
    intent: List versions of a release
    question: What versions are available for a given Eclipse release?
  - id: getReleasesByReleaseTypeByReleaseNameByReleaseVersion
    intent: Get one release version
    question: How do I fetch a specific version of an Eclipse release?
  phrasing_ops: 4
  slug: eclipse-releases-api
- baseURL: https://api.eclipse.org/git
  baseurl_source: contract
  description: Reports on metadata associated with Git systems managed by the Eclipse Foundation
  name: Eclipse Foundation Reports API
  phrasing_intents:
  - id: getPrivateProjectEvents
    intent: Report private GitLab projects
    question: Which private GitLab projects were created in a date range?
  phrasing_ops: 1
  slug: eclipse-reports-api
- baseURL: https://newsroom.eclipse.org
  baseurl_source: contract
  description: The Resources API from Eclipse Foundation — 1 operation(s) for resources.
  name: Eclipse Foundation Resources API
  phrasing_intents:
  - id: getApiResources
    intent: List newsroom resources
    question: Which resources are available for my newsroom?
  phrasing_ops: 1
  slug: eclipse-resources-api
- baseURL: https://api.eclipse.org/foundation/paperwork
  baseurl_source: contract
  description: The Retire API from Eclipse Foundation — 1 operation(s) for retire.
  name: Eclipse Foundation Retire API
  phrasing_intents:
  - id: postByUsernameRetire
    intent: Retire a committer's paperwork
    question: How do I retire a committer's paperwork for a user?
  phrasing_ops: 1
  slug: eclipse-retire-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The scan-api API from Eclipse Foundation — 6 operation(s) for scan-api.
  name: Eclipse Foundation Scan API
  phrasing_intents:
  - id: retryFailedScannerJobs
    intent: Retry failed jobs in a scan
    question: How do I re-run the failed jobs of a scan that failed?
  - id: makeScanDecisions
    intent: Apply a security decision to quarantined scans
    question: How do I allow or block several quarantined extension scans at once?
  - id: getAllScans
    intent: List extension scans
    question: Which extension scans are still running or failed?
  - id: getScan
    intent: Get one extension scan
    question: What did a specific extension scan find?
  - id: getScanFilterOptions
    intent: Get filter options for extension scans
    question: Which publishers, namespaces and validation types can I filter scans by?
  - id: getScanCounts
    intent: Get counts of extension scans
    question: How many extension scans were started in a date range?
  phrasing_ops: 6
  slug: eclipse-scan-api-api
- baseURL: https://projects.eclipse.org
  baseurl_source: contract
  description: Eclipse simultaneous release trains (e.g. the annual Eclipse IDE release).
  name: Eclipse Foundation Simultaneous Releases API
  phrasing_intents:
  - id: FetchSimultaneousReleases
    intent: List simultaneous releases
    question: What simultaneous releases are available?
  - id: RetrieveSimultaneousRelease
    intent: Get a simultaneous release
    question: What is the status of a specific simultaneous release?
  phrasing_ops: 2
  slug: eclipse-simultaneous-releases-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The sitemap-controller API from Eclipse Foundation — 1 operation(s) for sitemap-controller.
  name: Eclipse Foundation Sitemap Controller API
  phrasing_intents:
  - id: getSitemap
    intent: Get the site's sitemap
    question: Where is the site's sitemap file?
  phrasing_ops: 1
  slug: eclipse-sitemap-controller-api
- baseURL: https://api.eclipse.org/foundation/info
  baseurl_source: contract
  description: The Slack Webhook API from Eclipse Foundation — 2 operation(s) for slack webhook.
  name: Eclipse Foundation Slack Webhook API
  phrasing_intents:
  - id: slackMembershipWebhook
    intent: Search Slack members by org name
    question: How do I find a Slack user by searching their organization name?
  - id: SlackProfileWebhook
    intent: Look up a Slack user profile
    question: How do I get a Slack user's profile by email or username?
  phrasing_ops: 2
  slug: eclipse-slack-webhook-api
- baseURL: https://api.eclipse.org/working-groups
  baseurl_source: contract
  description: The Special Interest Groups API from Eclipse Foundation — 3 operation(s) for special interest groups.
  name: Eclipse Foundation Special Interest Groups API
  phrasing_intents:
  - id: getSpecialInterestGroupsByWorkingGroup
    intent: List a working group's special interest groups
    question: Which special interest groups belong to a particular working group?
  - id: getSpecialInterestGroups
    intent: List all special interest groups
    question: What special interest groups exist across the whole Eclipse Foundation?
  - id: getSpecialInterestGroupByAlias
    intent: Get a special interest group
    question: How do I look up one special interest group by its alias?
  phrasing_ops: 3
  slug: eclipse-special-interest-groups-api
- baseURL: https://newsroom.eclipse.org
  baseurl_source: contract
  description: The Sponsorship Campaigns API from Eclipse Foundation — 2 operation(s) for sponsorship campaigns.
  name: Eclipse Foundation Sponsorship Campaigns API
  phrasing_intents:
  - id: FetchSponsorshipCampaigns
    intent: List sponsorship campaigns
    question: Which sponsorship campaigns are published?
  - id: FetchSponsorshipCampaign
    intent: Get a sponsorship campaign
    question: How do I look up one sponsorship campaign by node ID?
  phrasing_ops: 2
  slug: eclipse-sponsorship-campaigns-api
- baseURL: http://api.eclipse.org/geoip
  baseurl_source: contract
  description: The Subnets API from Eclipse Foundation — 1 operation(s) for subnets.
  name: Eclipse Foundation Subnets API
  phrasing_intents:
  - id: getSubnetsByIpvByIsoCountry
    intent: Get IP ranges for a country
    question: Which IP ranges belong to a given country code?
  phrasing_ops: 1
  slug: eclipse-subnets-api
- baseURL: https://membership.eclipse.org/api
  baseurl_source: contract
  description: Definitions related to Eclipse Foundation relation code entities
  name: Eclipse Foundation System relations API
  phrasing_intents:
  - id: getRelations
    intent: List system relations
    question: Which system relations exist in the membership portal?
  phrasing_ops: 1
  slug: eclipse-system-relations-api
- baseURL: https://api.eclipse.org/foundation/info
  baseurl_source: contract
  description: Eclipse Foundation Trademarks
  name: Eclipse Foundation Trademarks API
  phrasing_intents:
  - id: getTrademarks
    intent: List public Eclipse trademarks
    question: Which trademarks does the Eclipse Foundation hold?
  - id: getTrademarksByCategory
    intent: List trademarks in a category
    question: What trademarks belong to a particular category?
  phrasing_ops: 2
  slug: eclipse-trademarks-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The user-api API from Eclipse Foundation — 19 operation(s) for user-api.
  name: Eclipse Foundation User API
  phrasing_intents:
  - id: deleteAccessToken
    intent: Revoke an access token
    question: How do I revoke an access token I no longer need?
  - id: createAccessToken
    intent: Create an access token
    question: How do I generate a new access token for my user?
  - id: signPublisherAgreement
    intent: Sign the publisher agreement
    question: How do I accept the Eclipse publisher agreement?
  - id: setNamespaceMember
    intent: Add or change a namespace member
    question: How do I add a collaborator to a namespace?
  - id: updateNamespaceDetails
    intent: Update a namespace's details
    question: How do I change a namespace's display name or website?
  - id: updateNamespaceDetailsLogo
    intent: Upload a namespace logo
    question: How do I upload a logo for my namespace?
  - id: deleteExtension
    intent: Delete an extension
    question: How do I delete an extension I no longer publish?
  - id: getUserData
    intent: Get my user profile
    question: What profile data is stored for my user?
  phrasing_ops: 19
  slug: eclipse-user-api-api
- baseURL: https://api.eclipse.org
  baseurl_source: contract
  description: User delete request processing
  name: Eclipse Foundation User Delete Request API
  phrasing_intents:
  - id: CreateDeleteRequests
    intent: Request deletion of a user profile
    question: How do I start the deletion of a user's Eclipse profile?
  - id: RetrieveDeleteRequests
    intent: List user profile deletion requests
    question: Which user profile deletion requests have been submitted?
  - id: RetrieveFinalStageDeleteRequests
    intent: List deletion requests ready for accounts.e.o
    question: Which user deletion requests are ready to be processed by accounts.e.o?
  - id: RetrieveDeleteRequest
    intent: Get a user deletion request
    question: What's the status of a specific user deletion request?
  - id: UpdateDeleteRequest
    intent: Update a user deletion request
    question: Can I change the status of a user deletion request?
  - id: DeleteDeleteRequest
    intent: Delete a user deletion request
    question: Can I cancel a user deletion request before it's processed?
  phrasing_ops: 6
  slug: eclipse-user-delete-request-api
- baseURL: https://membership.eclipse.org/application_api
  baseurl_source: contract
  description: The User Info API from Eclipse Foundation — 1 operation(s) for user info.
  name: Eclipse Foundation User Info API
  phrasing_intents:
  - id: getUserinfo
    intent: Get the logged-in user's profile
    question: Which Eclipse user is my token authenticated as?
  phrasing_ops: 1
  slug: eclipse-user-info-api
- baseURL: https://api.eclipse.org
  baseurl_source: contract
  description: Additional user metadata
  name: Eclipse Foundation User Metadata API
  phrasing_intents:
  - id: RetrieveEca
    intent: Check a user's ECA status
    question: Is a particular developer on an Eclipse Foundation Employee Contribution Agreement?
  - id: getUserEmploymentHistory
    intent: List a user's employment history
    question: What companies has a developer worked for?
  - id: RetrieveMailingList
    intent: List a user's mailing-list subscriptions
    question: Which mailing lists is a developer subscribed to?
  - id: RetrieveProjects
    intent: List a user's projects
    question: Which projects is a developer involved in?
  phrasing_ops: 4
  slug: eclipse-user-metadata-api
- baseURL: https://api.eclipse.org
  baseurl_source: contract
  description: Profile data for a user
  name: Eclipse Foundation User Profile API
  phrasing_intents:
  - id: UserSearch
    intent: Search a user profile by email, name or uid
    question: How do I look up an Eclipse Foundation user by email address?
  - id: RetrieveUserEf
    intent: Get a user profile by EF username
    question: How do I get the profile of a user from their Eclipse Foundation username?
  - id: RetrieveUserGh
    intent: Get a user profile by GitHub handle
    question: How do I look up an Eclipse Foundation user by their GitHub handle?
  - id: clearCacheForUser
    intent: Clear a user's profile cache
    question: How do I clear the cached profile data for a user?
  phrasing_ops: 4
  slug: eclipse-user-profile-api
- baseURL: https://api.eclipse.org
  baseurl_source: contract
  description: User information is available trought this resource. Some private information, is included when authenticated through OAuth with the `profile` scope.
  name: Eclipse Foundation User Profiles API
  phrasing_intents:
  - id: CurrentUser
    intent: Get my own profile
    question: What profile information is stored for the user I am logged in as?
  - id: RetrieveUser
    intent: Get another user's profile
    question: How do I look up the profile of a fellow Eclipse committer by username?
  - id: SearchForAUser
    intent: Find a user by ID, name or email
    question: How do I find an Eclipse user when I only have their user ID or email?
  - id: ForumPosts
    intent: List a user's forum posts
    question: How many forum posts has a particular Eclipse committer made?
  - id: ProjectRelationship
    intent: List a user's project affiliations
    question: Which Eclipse projects is a given user affiliated with?
  - id: GerritReviewCount
    intent: Get a user's Gerrit review count
    question: How many Gerrit reviews has a user cast?
  - id: MailingListSubscriptions
    intent: List a user's mailing list subscriptions
    question: Which mailing lists is a user subscribed to?
  phrasing_ops: 7
  slug: eclipse-user-profiles-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The vs-code-api API from Eclipse Foundation — 6 operation(s) for vs-code-api.
  name: Eclipse Foundation Vs Code API
  phrasing_intents:
  - id: extensionQueryAsGet
    intent: Search extensions by keyword
    question: How do I find VS Code extensions matching a keyword?
  - id: extensionQuery
    intent: Search extensions with filters
    question: Can I filter extensions by category or rating?
  - id: browse
    intent: Browse an extension package
    question: How do I browse the files inside an extension package?
  - id: getItemUrl
    intent: Get a gallery extension item
    question: How do I get the gallery item for an extension by its name?
  - id: getLatest
    intent: Get the latest version of an extension
    question: What is the latest version of an extension?
  - id: download
    intent: Download an extension package
    question: How do I download a VS Code extension package?
  - id: getAsset
    intent: Get an extension asset
    question: How do I fetch a specific asset from an extension package?
  phrasing_ops: 7
  slug: eclipse-vs-code-api-api
- baseURL: https://membership.eclipse.org/application_api
  baseurl_source: contract
  description: The Working Group Application API from Eclipse Foundation — 3 operation(s) for working group application.
  name: Eclipse Foundation Working Group Application API
  phrasing_intents:
  - id: getApplications
    intent: List working group applications
    question: Which working group applications have been submitted?
  - id: createApplication
    intent: Submit a working group application
    question: How do I apply to start a new working group?
  - id: getSingleApplication
    intent: Get one working group application
    question: What are the details of a specific working group application?
  - id: updateApplication
    intent: Update a working group application
    question: Can I change the contacts on a working group application?
  - id: workingGroupApplicationComplete
    intent: Complete a working group application
    question: How do I mark a working group application as complete?
  phrasing_ops: 5
  slug: eclipse-working-group-application-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The consistency-api API from Eclipse Foundation — 4 operation(s) for consistency-api.
  name: Eclipse Foundation Consistency API
  phrasing_intents:
  - id: fixAll
    intent: Fix all findings of a consistency check
    question: How do I clean up every inconsistency flagged by one consistency check at once?
  - id: fixOne
    intent: Fix one finding of a consistency check
    question: How do I fix a single inconsistent entity without touching the others?
  - id: listChecks
    intent: List registered consistency checks
    question: Which consistency checks are registered in Eclipse?
  - id: findings
    intent: List current findings of a consistency check
    question: What inconsistencies does a consistency check currently find?
  phrasing_ops: 4
  slug: eclipse-consistency-api-api
- baseURL: https://open-vsx.org
  baseurl_source: contract
  description: The trusted-publishing-api API from Eclipse Foundation — 5 operation(s) for trusted-publishing-api.
  name: Eclipse Foundation Trusted Publishing API
  phrasing_intents:
  - id: deleteTrustedPublisher
    intent: Remove a trusted publisher
    question: How do I remove a publisher I trusted from my namespace?
  - id: createTrustedPublisher
    intent: Trust a new publisher
    question: How do I trust a new publisher to publish extensions in my namespace?
  - id: requestPublishToken
    intent: Request a trusted publish token
    question: How do I get a token to publish trusted extensions?
  - id: getTrustedPublishers
    intent: List trusted publishers
    question: Which publishers are trusted in my namespace?
  - id: getTrustedPublishingStatus
    intent: Check trusted publishing status
    question: Is trusted publishing enabled for my namespace?
  phrasing_ops: 5
  slug: eclipse-trusted-publishing-api-api
artifact_total: 103
asyncapis:
- description: ''
  name: Eclipse Webhooks
  slug: eclipse-webhooks
collections:
- collection_type: open
  name: Eclipse Marketplace REST Eclipse Marketplace REST API API
  slug: open-eclipse-eclipse-marketplace-rest-api-api
- collection_type: open
  name: Eclipse Marketplace REST Eclipse Marketplace REST API Favorites API
  slug: open-eclipse-favorites-api
- collection_type: open
  name: Eclipse Marketplace REST Eclipse Marketplace REST API Featured API
  slug: open-eclipse-featured-api
- collection_type: open
  name: Eclipse Marketplace REST Eclipse Marketplace REST API Node API
  slug: open-eclipse-node-api
- collection_type: open
  name: Eclipse Marketplace REST Eclipse Marketplace REST API Popular API
  slug: open-eclipse-popular-api
- collection_type: open
  name: Eclipse Marketplace REST Eclipse Marketplace REST API Recent API
  slug: open-eclipse-recent-api
- collection_type: open
  name: Eclipse Marketplace REST Eclipse Marketplace REST API Search API
  slug: open-eclipse-search-api
- collection_type: open
  name: Eclipse Marketplace REST Eclipse Marketplace REST API Taxonomy API
  slug: open-eclipse-taxonomy-api
- collection_type: open
  name: Eclipse Marketplace REST API
  slug: open-eclipse
common:
- group: other
  href: https://artifacts.apis.io/eclipse/capabilities/eclipse-capability-edges.yml
  title: Eclipse Foundation Business Capability Map
  type: CapabilityMap
  url: capabilities/eclipse-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-marketplace-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-marketplace-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-restful-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-restful-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-projects-pmi-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-projects-pmi-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/eclipse/skills/eclipse-discover-projects.md
  title: ''
  type: AgentSkill
  url: skills/eclipse-discover-projects.md
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-open-vsx-registry-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-open-vsx-registry-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/eclipse/skills/eclipse-search-open-vsx.md
  title: ''
  type: AgentSkill
  url: skills/eclipse-search-open-vsx.md
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-newsroom-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-newsroom-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-downloads-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-downloads-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-geoip-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-geoip-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-git-eca-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-git-eca-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/eclipse/skills/eclipse-check-contributor-agreement.md
  title: ''
  type: AgentSkill
  url: skills/eclipse-check-contributor-agreement.md
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-info-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-info-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-committer-paperwork-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-committer-paperwork-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-hellosign-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-hellosign-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-membership-portal-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-membership-portal-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-membership-application-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-membership-application-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eclipse/overlays/eclipse-openvsx-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eclipse-openvsx-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/eclipse/scopes/eclipse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eclipse-scopes.yml
- group: auth
  href: https://artifacts.apis.io/eclipse/authentication/eclipse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eclipse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.eclipse.org/
- group: agent
  href: https://artifacts.apis.io/eclipse/agentic-access/eclipse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eclipse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eclipse/security/eclipse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eclipse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eclipse/security/eclipse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eclipse-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eclipse-foundation
- group: start
  title: ''
  type: Portal
  url: https://www.eclipse.org/
- group: docs
  title: ''
  type: API Documentation Index
  url: https://webdev.eclipse.org/docs/api/
- group: company
  title: ''
  type: Blog
  url: https://blogs.eclipse.org/
- group: company
  title: ''
  type: News
  url: https://newsroom.eclipse.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eclipse
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eclipse.org/legal/termsofuse.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eclipse.org/legal/privacy.php
- group: commercial
  title: ''
  type: License
  url: https://www.eclipse.org/legal/epl-2.0/
- group: build
  href: https://artifacts.apis.io/eclipse/packages/eclipse-packages.yml
  title: ''
  type: Packages
  url: packages/eclipse-packages.yml
- group: build
  href: https://artifacts.apis.io/eclipse/packages/eclipse-packages.yml
  title: ''
  type: SDKs
  url: packages/eclipse-packages.yml
- group: build
  href: https://artifacts.apis.io/eclipse/cli/eclipse-cli.yml
  title: ''
  type: CLI
  url: cli/eclipse-cli.yml
- group: design
  href: https://artifacts.apis.io/eclipse/components/eclipse-components.yml
  title: ''
  type: Components
  url: components/eclipse-components.yml
- group: agent
  href: https://artifacts.apis.io/eclipse/well-known/eclipse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eclipse-well-known.yml
- group: auth
  href: https://artifacts.apis.io/eclipse/well-known/eclipse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eclipse-security.txt
- group: agent
  href: https://artifacts.apis.io/eclipse/llms/eclipse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eclipse-llms.txt
- group: design
  href: https://artifacts.apis.io/eclipse/conformance/eclipse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eclipse-conformance.yml
- group: design
  href: https://artifacts.apis.io/eclipse/errors/eclipse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eclipse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eclipse/lifecycle/eclipse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eclipse-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eclipse.org
- group: operate
  href: https://artifacts.apis.io/eclipse/lifecycle/eclipse-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/eclipse-lifecycle.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.eclipse.org/auth/realms/foundation/.well-known/openid-configuration
- group: auth
  title: ''
  type: Security
  url: https://www.eclipse.org/security/policy/
- group: design
  href: https://artifacts.apis.io/eclipse/conventions/eclipse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eclipse-conventions.yml
- group: design
  href: https://artifacts.apis.io/eclipse/conventions/eclipse-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eclipse-conventions.yml
- group: operate
  href: https://artifacts.apis.io/eclipse/changelog/eclipse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eclipse-changelog.yml
- group: design
  href: https://artifacts.apis.io/eclipse/data-model/eclipse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eclipse-data-model.yml
- group: design
  href: https://artifacts.apis.io/eclipse/asyncapi/eclipse-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eclipse-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/eclipse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/eclipse/plans/eclipse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eclipse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eclipse/rate-limits/eclipse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eclipse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eclipse/finops/eclipse-finops.yml
  title: ''
  type: FinOps
  url: finops/eclipse-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://webdev.eclipse.org/docs/api/
- group: docs
  title: ''
  type: Documentation
  url: https://webdev.eclipse.org/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://webdev.eclipse.org/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.eclipse.org/projects/handbook/
- group: operate
  title: ''
  type: Support
  url: https://www.eclipse.org/org/foundation/contact.php
- group: start
  title: ''
  type: SignUp
  url: https://accounts.eclipse.org/user/register
- group: start
  title: ''
  type: Login
  url: https://accounts.eclipse.org/user/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eclipse.org/membership/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/eclipse-openvsx/openvsx
- group: commercial
  href: https://artifacts.apis.io/eclipse/terms/eclipse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eclipse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eclipse/privacy/eclipse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eclipse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eclipse/eligibility/eclipse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eclipse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eclipse/data-license/eclipse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eclipse-data-license.yml
created: '2024-01-01'
description: 'The Eclipse Foundation is a non-profit (Belgian AISBL) that provides a global community of individuals and organizations with a mature, scalable and business-friendly environment for open source software collaboration and innovation. It is also a substantial API provider in its own right: it publishes 294 REST operations across 18 first-party OpenAPI specifications, covering Eclipse project and release metadata (Projects PMI), the Eclipse Marketplace, the Eclipse Newsroom, Foundation downloads and GeoIP, Eclipse Contributor Agreement validation, committer paperwork and document signing, mailing lists, member organizations and working groups, Eclipse account profiles, and the Eclipse Open VSX Registry — the vendor-neutral marketplace for VS Code-compatible extensions, which also implements the Microsoft VS Code Extension Gallery wire protocol. Read access across the entire surface is anonymous, unmetered and free; writes authenticate against Keycloak OpenID Connect on auth.eclipse.org
  or, for Open VSX publishing, a personal access token.'
finops:
- has_sources: true
  method: derived
  name: Eclipse Foundation Finops
  primary_unit: organisation
  service_category: ''
  slug: eclipse-finops
  template: false
image: https://www.eclipse.org/eclipse.org-common/themes/solstice/public/images/logo/eclipse-foundation-grey-orange.svg
layout: provider
modified: '2026-09-16'
name: Eclipse Foundation
nav: Providers
network: true
overview: 'Eclipse Foundation publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 79 APIs, including Eclipse Marketplace REST API, Favorites API, Featured API, and 76 more. Tagged areas include Eclipse Foundation, Foundations, Open Source, Standards, and Developer Tools.


  The Eclipse Foundation catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Eclipse Foundation''s developer surface includes authentication, developer portal, engineering blog, product news, CLI, changelog, documentation, and 62 more developer resources.'
plans:
- name: Eclipse Foundation Plans Pricing
  plan_count: 4
  slug: eclipse-plans-pricing
- name: Eclipse Foundation Price Estimates
  plan_count: 0
  slug: eclipse-price-estimates
random_paper: 21
rate_limits:
- limit_count: 0
  name: Eclipse Foundation Rate Limits
  slug: eclipse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Eclipse Foundation API Rules
  rule_count: 56
  severity_counts:
    error: 34
    hint: 0
    info: 5
    warn: 17
  slug: eclipse-rules
scopes:
- name: Eclipse Foundation Scopes
  scope_count: 11
  slug: eclipse-scopes
  summary_line: 11 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 70.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.61
  coverage:
    artifact_dirs: 42
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 56.7
    developer_ergonomics: 73.8
    discoverability: 91.1
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 12.7
      total: 79
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/eclipse/eclipse-2026-06-20T180424.png
security:
- kind: authentication
  name: Eclipse Foundation Authentication
  slug: eclipse-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Eclipse Foundation Domain Security
  slug: eclipse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eclipse Foundation Vulnerability Disclosure
  slug: eclipse-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: eclipse-check-contributor-agreement
  slug: eclipse-check-contributor-agreement
  url: https://artifacts.apis.io/eclipse/skills/eclipse-check-contributor-agreement.md
- name: eclipse-discover-projects
  slug: eclipse-discover-projects
  url: https://artifacts.apis.io/eclipse/skills/eclipse-discover-projects.md
- name: eclipse-publish-to-open-vsx
  slug: eclipse-publish-to-open-vsx
  url: https://artifacts.apis.io/eclipse/skills/eclipse-publish-to-open-vsx.md
- name: eclipse-search-open-vsx
  slug: eclipse-search-open-vsx
  url: https://artifacts.apis.io/eclipse/skills/eclipse-search-open-vsx.md
slug: eclipse
tags:
- Eclipse Foundation
- Foundations
- Open Source
- Standards
- Developer Tools
- Extensions
- Marketplace
- Registry
- Governance
- Java
- IDE
- Project-Metadata
website: https://www.eclipse.org/
---
