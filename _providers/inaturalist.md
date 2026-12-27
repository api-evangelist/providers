---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: iNaturalist Agentic Access
  operation_count: 105
  slug: inaturalist-agentic-access
  summary_line: 105 operations · 51 acting
api_count: 1
apis:
- description: The next-generation iNaturalist API (v2) currently in development, designed to eventually replace v0 and v1 endpoints. Provides access to observation data with improved performance and response format
  name: iNaturalist API v2
  slug: inaturalist-api-v2
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Create, delete, and vote
  name: iNaturalist Annotations API
  slug: inaturalist-annotations-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Create, update, and delete
  name: iNaturalist Comments API
  slug: inaturalist-comments-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Search and fetch
  name: iNaturalist Controlled Terms API
  slug: inaturalist-controlled-terms-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Create, update, and delete flags
  name: iNaturalist Flags API
  slug: inaturalist-flags-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Create, update, and delete
  name: iNaturalist Identifications API
  slug: inaturalist-identifications-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Create, fetch, delete
  name: iNaturalist Messages API
  slug: inaturalist-messages-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Create, update, and delete
  name: iNaturalist Observation Field Values API
  slug: inaturalist-observation-field-values-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Create and delete
  name: iNaturalist Observation Photos API
  slug: inaturalist-observation-photos-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Map observation search results
  name: iNaturalist Observation Tiles API
  slug: inaturalist-observation-tiles-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: CRUD, search, faving, quality metrics, stats, and more
  name: iNaturalist Observations API
  slug: inaturalist-observations-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: The Photos API from iNaturalist — 1 operation(s) for photos.
  name: iNaturalist Photos API
  slug: inaturalist-photos-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Search and fetch
  name: iNaturalist Places API
  slug: inaturalist-places-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Place geometry and taxon range tiles
  name: iNaturalist Polygon Tiles API
  slug: inaturalist-polygon-tiles-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Fetch site and project posts
  name: iNaturalist Posts API
  slug: inaturalist-posts-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Create, update, and delete
  name: iNaturalist Project Observations API
  slug: inaturalist-project-observations-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Search and fetch projects and members
  name: iNaturalist Projects API
  slug: inaturalist-projects-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Site search
  name: iNaturalist Search API
  slug: inaturalist-search-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Search and fetch
  name: iNaturalist Taxa API
  slug: inaturalist-taxa-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: Fetch and update
  name: iNaturalist Users API
  slug: inaturalist-users-api
- baseURL: https://api.inaturalist.org/v1
  baseurl_source: declared
  description: JSON for observation tiles
  name: iNaturalist UTFGrid API
  slug: inaturalist-utfgrid-api
artifact_total: 224
collections:
- collection_type: open
  name: iNaturalist Annotations API
  slug: open-inaturalist-annotations-api
- collection_type: open
  name: iNaturalist Annotations Comments API
  slug: open-inaturalist-comments-api
- collection_type: open
  name: iNaturalist Annotations Controlled Terms API
  slug: open-inaturalist-controlled-terms-api
- collection_type: open
  name: iNaturalist Annotations Flags API
  slug: open-inaturalist-flags-api
- collection_type: open
  name: iNaturalist Annotations Identifications API
  slug: open-inaturalist-identifications-api
- collection_type: open
  name: iNaturalist Annotations Messages API
  slug: open-inaturalist-messages-api
- collection_type: open
  name: iNaturalist Annotations Observation Field Values API
  slug: open-inaturalist-observation-field-values-api
- collection_type: open
  name: iNaturalist Annotations Observation Photos API
  slug: open-inaturalist-observation-photos-api
- collection_type: open
  name: iNaturalist Annotations Observation Tiles API
  slug: open-inaturalist-observation-tiles-api
- collection_type: open
  name: iNaturalist Annotations Observations API
  slug: open-inaturalist-observations-api
- collection_type: open
  name: iNaturalist Annotations Photos API
  slug: open-inaturalist-photos-api
- collection_type: open
  name: iNaturalist Annotations Places API
  slug: open-inaturalist-places-api
- collection_type: open
  name: iNaturalist Annotations Polygon Tiles API
  slug: open-inaturalist-polygon-tiles-api
- collection_type: open
  name: iNaturalist Annotations Posts API
  slug: open-inaturalist-posts-api
- collection_type: open
  name: iNaturalist Annotations Project Observations API
  slug: open-inaturalist-project-observations-api
- collection_type: open
  name: iNaturalist Annotations Projects API
  slug: open-inaturalist-projects-api
- collection_type: open
  name: iNaturalist Annotations Search API
  slug: open-inaturalist-search-api
- collection_type: open
  name: iNaturalist Annotations Taxa API
  slug: open-inaturalist-taxa-api
- collection_type: open
  name: iNaturalist Annotations Users API
  slug: open-inaturalist-users-api
- collection_type: open
  name: iNaturalist Annotations UTFGrid API
  slug: open-inaturalist-utfgrid-api
common:
- group: commercial
  href: https://artifacts.apis.io/inaturalist/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/inaturalist/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inaturalist/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.inaturalist.org/
- group: agent
  href: https://artifacts.apis.io/inaturalist/agentic-access/inaturalist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inaturalist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/inaturalist/security/inaturalist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inaturalist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inaturalist/authentication/inaturalist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inaturalist-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.inaturalist.org/pages/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.inaturalist.org/pages/api+reference
- group: operate
  title: ''
  type: Forums
  url: https://forum.inaturalist.org
- group: build
  title: ''
  type: GitHub
  url: https://github.com/inaturalist
- group: company
  title: ''
  type: Blog
  url: https://www.inaturalist.org/blog
- group: operate
  title: ''
  type: Help
  url: https://help.inaturalist.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inaturalist.org/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inaturalist.org/pages/privacy
- group: other
  title: ''
  type: RecommendedPractices
  url: https://www.inaturalist.org/pages/api+recommended+practices
- group: start
  title: ''
  type: Login
  url: https://www.inaturalist.org/login
- group: start
  title: ''
  type: Signup
  url: https://www.inaturalist.org/signup
- group: auth
  title: ''
  type: OAuthApplications
  url: https://www.inaturalist.org/oauth/applications/new
- group: operate
  title: ''
  type: Status
  url: https://status.inaturalist.org
created: '2026-06-13'
description: iNaturalist is a nature observation platform and citizen science network that connects people to nature through biodiversity observation and identification. The iNaturalist API provides programmatic access to over 200 million wildlife observations, species identifications, taxon data, and biodiversity records contributed by citizen scientists worldwide. The API supports reading and writing observations, taxa lookups, identifications, places, projects, and user data across v0, v1, and v2 endpoints.
examples:
- key_count: 6
  name: Delete Annotations Id
  slug: delete-annotations-id
- key_count: 6
  name: Delete Comments Id
  slug: delete-comments-id
- key_count: 6
  name: Delete Flags Id
  slug: delete-flags-id
- key_count: 6
  name: Delete Identifications Id
  slug: delete-identifications-id
- key_count: 6
  name: Delete Messages Id
  slug: delete-messages-id
- key_count: 6
  name: Delete Observation_Field_Values Id
  slug: delete-observation_field_values-id
- key_count: 6
  name: Delete Observation_Photos Id
  slug: delete-observation_photos-id
- key_count: 6
  name: Delete Observations Id Quality Metric
  slug: delete-observations-id-quality-metric
- key_count: 6
  name: Delete Observations Id Review
  slug: delete-observations-id-review
- key_count: 6
  name: Delete Observations Id Unfave
  slug: delete-observations-id-unfave
- key_count: 6
  name: Delete Observations Id
  slug: delete-observations-id
- key_count: 6
  name: Delete Posts Id
  slug: delete-posts-id
- key_count: 6
  name: Delete Project_Observations Id
  slug: delete-project_observations-id
- key_count: 6
  name: Delete Projects Id Leave
  slug: delete-projects-id-leave
- key_count: 6
  name: Delete Projects Id Remove
  slug: delete-projects-id-remove
- key_count: 6
  name: Delete Users Id Mute
  slug: delete-users-id-mute
- key_count: 6
  name: Delete Votes Unvote Annotation Id
  slug: delete-votes-unvote-annotation-id
- key_count: 6
  name: Delete Votes Unvote Observation Id
  slug: delete-votes-unvote-observation-id
- key_count: 6
  name: Get Colored_Heatmap Zoom X Y.Grid.Json
  slug: get-colored_heatmap-zoom-x-y.grid.json
- key_count: 6
  name: Get Colored_Heatmap Zoom X Y.Png
  slug: get-colored_heatmap-zoom-x-y.png
- key_count: 6
  name: Get Controlled_Terms For_Taxon
  slug: get-controlled_terms-for_taxon
- key_count: 6
  name: Get Controlled_Terms
  slug: get-controlled_terms
- key_count: 6
  name: Get Grid Zoom X Y.Grid.Json
  slug: get-grid-zoom-x-y.grid.json
- key_count: 6
  name: Get Grid Zoom X Y.Png
  slug: get-grid-zoom-x-y.png
- key_count: 6
  name: Get Heatmap Zoom X Y.Grid.Json
  slug: get-heatmap-zoom-x-y.grid.json
- key_count: 6
  name: Get Heatmap Zoom X Y.Png
  slug: get-heatmap-zoom-x-y.png
- key_count: 6
  name: Get Identifications Categories
  slug: get-identifications-categories
- key_count: 6
  name: Get Identifications Id
  slug: get-identifications-id
- key_count: 6
  name: Get Identifications Identifiers
  slug: get-identifications-identifiers
- key_count: 6
  name: Get Identifications Observers
  slug: get-identifications-observers
- key_count: 6
  name: Get Identifications Recent_Taxa
  slug: get-identifications-recent_taxa
- key_count: 6
  name: Get Identifications Similar_Species
  slug: get-identifications-similar_species
- key_count: 6
  name: Get Identifications Species_Counts
  slug: get-identifications-species_counts
- key_count: 6
  name: Get Identifications
  slug: get-identifications
- key_count: 6
  name: Get Messages Id
  slug: get-messages-id
- key_count: 6
  name: Get Messages Unread
  slug: get-messages-unread
- key_count: 6
  name: Get Messages
  slug: get-messages
- key_count: 6
  name: Get Observations Deleted
  slug: get-observations-deleted
- key_count: 6
  name: Get Observations Histogram
  slug: get-observations-histogram
- key_count: 6
  name: Get Observations Id Subscriptions
  slug: get-observations-id-subscriptions
- key_count: 6
  name: Get Observations Id Taxon_Summary
  slug: get-observations-id-taxon_summary
- key_count: 6
  name: Get Observations Id
  slug: get-observations-id
- key_count: 6
  name: Get Observations Identifiers
  slug: get-observations-identifiers
- key_count: 6
  name: Get Observations Observers
  slug: get-observations-observers
- key_count: 6
  name: Get Observations Popular_Field_Values
  slug: get-observations-popular_field_values
- key_count: 6
  name: Get Observations Species_Counts
  slug: get-observations-species_counts
- key_count: 6
  name: Get Observations Updates
  slug: get-observations-updates
- key_count: 6
  name: Get Observations
  slug: get-observations
- key_count: 6
  name: Get Places Autocomplete
  slug: get-places-autocomplete
- key_count: 6
  name: Get Places Id
  slug: get-places-id
- key_count: 6
  name: Get Places Nearby
  slug: get-places-nearby
- key_count: 6
  name: Get Places Place_Id Zoom X Y.Png
  slug: get-places-place_id-zoom-x-y.png
- key_count: 6
  name: Get Points Zoom X Y.Grid.Json
  slug: get-points-zoom-x-y.grid.json
- key_count: 6
  name: Get Points Zoom X Y.Png
  slug: get-points-zoom-x-y.png
- key_count: 6
  name: Get Posts For_User
  slug: get-posts-for_user
- key_count: 6
  name: Get Posts
  slug: get-posts
- key_count: 6
  name: Get Projects Autocomplete
  slug: get-projects-autocomplete
- key_count: 6
  name: Get Projects Id Members
  slug: get-projects-id-members
- key_count: 6
  name: Get Projects Id Membership
  slug: get-projects-id-membership
- key_count: 6
  name: Get Projects Id Subscriptions
  slug: get-projects-id-subscriptions
- key_count: 6
  name: Get Projects Id
  slug: get-projects-id
- key_count: 6
  name: Get Projects
  slug: get-projects
- key_count: 6
  name: Get Search
  slug: get-search
- key_count: 6
  name: Get Taxa Autocomplete
  slug: get-taxa-autocomplete
- key_count: 6
  name: Get Taxa Id
  slug: get-taxa-id
- key_count: 6
  name: Get Taxa
  slug: get-taxa
- key_count: 6
  name: Get Taxon_Places Taxon_Id Zoom X Y.Png
  slug: get-taxon_places-taxon_id-zoom-x-y.png
- key_count: 6
  name: Get Taxon_Ranges Taxon_Id Zoom X Y.Png
  slug: get-taxon_ranges-taxon_id-zoom-x-y.png
- key_count: 6
  name: Get Users Autocomplete
  slug: get-users-autocomplete
- key_count: 6
  name: Get Users Id Projects
  slug: get-users-id-projects
- key_count: 6
  name: Get Users Id
  slug: get-users-id
- key_count: 6
  name: Get Users Me
  slug: get-users-me
- key_count: 6
  name: Post Annotations
  slug: post-annotations
- key_count: 6
  name: Post Comments
  slug: post-comments
- key_count: 6
  name: Post Flags
  slug: post-flags
- key_count: 6
  name: Post Identifications
  slug: post-identifications
- key_count: 6
  name: Post Messages
  slug: post-messages
- key_count: 6
  name: Post Observation_Field_Values
  slug: post-observation_field_values
- key_count: 6
  name: Post Observation_Photos
  slug: post-observation_photos
- key_count: 6
  name: Post Observations Id Fave
  slug: post-observations-id-fave
- key_count: 6
  name: Post Observations Id Quality Metric
  slug: post-observations-id-quality-metric
- key_count: 6
  name: Post Observations Id Review
  slug: post-observations-id-review
- key_count: 6
  name: Post Observations
  slug: post-observations
- key_count: 6
  name: Post Photos
  slug: post-photos
- key_count: 6
  name: Post Posts
  slug: post-posts
- key_count: 6
  name: Post Project_Observations
  slug: post-project_observations
- key_count: 6
  name: Post Projects Id Add
  slug: post-projects-id-add
- key_count: 6
  name: Post Projects Id Join
  slug: post-projects-id-join
- key_count: 6
  name: Post Subscriptions Observation Id Subscribe
  slug: post-subscriptions-observation-id-subscribe
- key_count: 6
  name: Post Subscriptions Project Id Subscribe
  slug: post-subscriptions-project-id-subscribe
- key_count: 6
  name: Post Users Id Mute
  slug: post-users-id-mute
- key_count: 6
  name: Post Users Resend_Confirmation
  slug: post-users-resend_confirmation
- key_count: 6
  name: Post Votes Vote Annotation Id
  slug: post-votes-vote-annotation-id
- key_count: 6
  name: Post Votes Vote Observation Id
  slug: post-votes-vote-observation-id
- key_count: 6
  name: Put Comments Id
  slug: put-comments-id
- key_count: 6
  name: Put Flags Id
  slug: put-flags-id
- key_count: 6
  name: Put Identifications Id
  slug: put-identifications-id
- key_count: 6
  name: Put Observation_Field_Values Id
  slug: put-observation_field_values-id
- key_count: 6
  name: Put Observation_Photos Id
  slug: put-observation_photos-id
- key_count: 6
  name: Put Observations Id Viewed_Updates
  slug: put-observations-id-viewed_updates
- key_count: 6
  name: Put Observations Id
  slug: put-observations-id
- key_count: 6
  name: Put Posts Id
  slug: put-posts-id
- key_count: 6
  name: Put Project_Observations Id
  slug: put-project_observations-id
- key_count: 6
  name: Put Users Id
  slug: put-users-id
- key_count: 6
  name: Put Users Update_Session
  slug: put-users-update_session
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://static.inaturalist.org/sites/1-logo.svg
json_schemas:
- name: Annotation
  property_count: 8
  slug: annotation
- name: AutocompleteTaxon
  property_count: 3
  slug: autocompletetaxon
- name: BaseResponse
  property_count: 3
  slug: baseresponse
- name: Color
  property_count: 2
  slug: color
- name: Comment
  property_count: 9
  slug: comment
- name: ConservationStatus
  property_count: 3
  slug: conservationstatus
- name: CorePlace
  property_count: 3
  slug: coreplace
- name: CoreTaxon
  property_count: 8
  slug: coretaxon
- name: DateDetails
  property_count: 6
  slug: datedetails
- name: Error
  property_count: 2
  slug: error
- name: EstablishmentMeans
  property_count: 2
  slug: establishmentmeans
- name: Fave
  property_count: 4
  slug: fave
- name: FieldValue
  property_count: 2
  slug: fieldvalue
- name: Flag
  property_count: 6
  slug: flag
- name: Identification
  property_count: 21
  slug: identification
- name: IdentificationsResponse
  property_count: 1
  slug: identificationsresponse
- name: Message
  property_count: 9
  slug: message
- name: MessagesResponse
  property_count: 1
  slug: messagesresponse
- name: ModeratorAction
  property_count: 6
  slug: moderatoraction
- name: NearbyPlacesResponse
  property_count: 1
  slug: nearbyplacesresponse
- name: NonOwnerIdentification
  property_count: 5
  slug: nonowneridentification
- name: Observation
  property_count: 74
  slug: observation
- name: ObservationPhoto
  property_count: 4
  slug: observationphoto
- name: ObservationsObserversResponse
  property_count: 1
  slug: observationsobserversresponse
- name: ObservationsResponse
  property_count: 1
  slug: observationsresponse
- name: ObservationsShowResponse
  property_count: 1
  slug: observationsshowresponse
- name: ObservationTaxon
  property_count: 8
  slug: observationtaxon
- name: Outlink
  property_count: 3
  slug: outlink
- name: Photo
  property_count: 4
  slug: photo
- name: PlacesResponse
  property_count: 1
  slug: placesresponse
- name: PointGeoJson
  property_count: 2
  slug: pointgeojson
- name: PolygonGeoJson
  property_count: 2
  slug: polygongeojson
- name: PostAnnotation
  property_count: 1
  slug: postannotation
- name: PostComment
  property_count: 1
  slug: postcomment
- name: PostFlag
  property_count: 2
  slug: postflag
- name: PostIdentification
  property_count: 1
  slug: postidentification
- name: PostMessage
  property_count: 1
  slug: postmessage
- name: PostObservation
  property_count: 1
  slug: postobservation
- name: PostObservationFieldValue
  property_count: 1
  slug: postobservationfieldvalue
- name: PostObservationPhoto
  property_count: 1
  slug: postobservationphoto
- name: PostObservationVote
  property_count: 2
  slug: postobservationvote
- name: PostPost
  property_count: 2
  slug: postpost
- name: PostProjectAdd
  property_count: 1
  slug: postprojectadd
- name: PostProjectObservation
  property_count: 2
  slug: postprojectobservation
- name: PostQuality
  property_count: 1
  slug: postquality
- name: PostUser
  property_count: 2
  slug: postuser
- name: PostUserUpdateSession
  property_count: 11
  slug: postuserupdatesession
- name: PostVote
  property_count: 1
  slug: postvote
- name: Project
  property_count: 4
  slug: project
- name: ProjectMember
  property_count: 8
  slug: projectmember
- name: ProjectMembersResponse
  property_count: 1
  slug: projectmembersresponse
- name: ProjectObservation
  property_count: 6
  slug: projectobservation
- name: ProjectsResponse
  property_count: 1
  slug: projectsresponse
- name: PutFlag
  property_count: 1
  slug: putflag
- name: QualityMetric
  property_count: 4
  slug: qualitymetric
- name: RawConservationStatus
  property_count: 6
  slug: rawconservationstatus
- name: ShowObservation
  property_count: 2
  slug: showobservation
- name: ShowPlace
  property_count: 7
  slug: showplace
- name: ShowTaxon
  property_count: 8
  slug: showtaxon
- name: Sound
  property_count: 8
  slug: sound
- name: SpeciesCountsResponse
  property_count: 1
  slug: speciescountsresponse
- name: TaxaAutocompleteResponse
  property_count: 1
  slug: taxaautocompleteresponse
- name: TaxaShowResponse
  property_count: 1
  slug: taxashowresponse
- name: TaxonConservationStatus
  property_count: 1
  slug: taxonconservationstatus
- name: TaxonPhoto
  property_count: 2
  slug: taxonphoto
- name: UpdateProjectObservation
  property_count: 1
  slug: updateprojectobservation
- name: User
  property_count: 15
  slug: user
- name: UserCountsResponse
  property_count: 1
  slug: usercountsresponse
- name: UTFGridResponse
  property_count: 3
  slug: utfgridresponse
- name: Vote
  property_count: 5
  slug: vote
jsonld:
- class_count: 20
  name: Api Context
  property_count: 0
  slug: api
layout: provider
modified: '2026-06-13'
name: iNaturalist
nav: Providers
network: true
overview: 'iNaturalist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Annotations API, Comments API, Controlled Terms API, and 18 more. Tagged areas include Biodiversity, Nature, Citizen Science, Wildlife, and Observations.


  The iNaturalist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iNaturalist''s developer surface includes authentication, developer portal, documentation, GitHub presence, engineering blog, signup flow, status page, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 0
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: iNaturalist — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: inaturalist-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.2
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
    base: 38.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.18
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 57.6
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 20
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inaturalist/inaturalist-2026-06-20T183309.png
security:
- kind: authentication
  name: iNaturalist Authentication
  slug: inaturalist-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: iNaturalist Domain Security
  slug: inaturalist-domain-security
  summary_line: TLSv1.3 · DMARC
slug: inaturalist
tags:
- Biodiversity
- Nature
- Citizen Science
- Wildlife
- Observations
- Taxa
- Ecology
website: https://www.inaturalist.org/
---
