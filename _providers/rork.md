---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 477
  human_in_the_loop: 0
  name: Rork Agentic Access
  operation_count: 1318
  slug: rork-agentic-access
  summary_line: 1318 operations · 477 acting
api_count: 1
apis:
- description: Model Context Protocol (MCP) provides search and retrieval tools for the Rork site.
  name: Rork MCP
  slug: rork-mcp
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AccessibilityDeclarations API from Rork — 2 operation(s) for accessibilitydeclarations.
  name: Rork Accessibility Declarations API
  phrasing_intents:
  - id: accessibilityDeclarations_createInstance
    intent: Create an accessibility declaration
    question: How do I add an accessibility declaration for a new app version?
  - id: accessibilityDeclarations_getInstance
    intent: Get an accessibility declaration
    question: What does my app's accessibility declaration say?
  - id: accessibilityDeclarations_updateInstance
    intent: Update an accessibility declaration
    question: How do I change an existing accessibility declaration?
  - id: accessibilityDeclarations_deleteInstance
    intent: Delete an accessibility declaration
    question: How do I remove an accessibility declaration?
  phrasing_ops: 4
  slug: rork-accessibilitydeclarations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Actors API from Rork — 2 operation(s) for actors.
  name: Rork Actors API
  phrasing_intents:
  - id: actors_getCollection
    intent: List actors
    question: How do I list the actors available in App Store Connect?
  - id: actors_getInstance
    intent: Get an actor
    question: How do I look up one actor by ID?
  phrasing_ops: 2
  slug: rork-actors-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AgeRatingDeclarations API from Rork — 1 operation(s) for ageratingdeclarations.
  name: Rork Age Rating Declarations API
  phrasing_intents:
  - id: ageRatingDeclarations_updateInstance
    intent: Update an age rating declaration
    question: How do I change an age rating declaration for a review?
  phrasing_ops: 1
  slug: rork-ageratingdeclarations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AlternativeDistributionDomains API from Rork — 2 operation(s) for alternativedistributiondomains.
  name: Rork Alternative Distribution Domains API
  phrasing_intents:
  - id: alternativeDistributionDomains_getCollection
    intent: List alternative distribution domains
    question: Which alternative distribution domains are registered for my account?
  - id: alternativeDistributionDomains_createInstance
    intent: Register an alternative distribution domain
    question: How do I register a new alternative distribution domain for my account?
  - id: alternativeDistributionDomains_getInstance
    intent: Get an alternative distribution domain
    question: What are the details of one alternative distribution domain?
  - id: alternativeDistributionDomains_deleteInstance
    intent: Remove an alternative distribution domain
    question: How do I remove an alternative distribution domain I no longer use?
  phrasing_ops: 4
  slug: rork-alternativedistributiondomains-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AlternativeDistributionKeys API from Rork — 2 operation(s) for alternativedistributionkeys.
  name: Rork Alternative Distribution Keys API
  phrasing_intents:
  - id: alternativeDistributionKeys_getCollection
    intent: List alternative distribution keys
    question: Which alternative distribution keys exist for my apps?
  - id: alternativeDistributionKeys_createInstance
    intent: Create an alternative distribution key
    question: How do I add a new alternative distribution key?
  - id: alternativeDistributionKeys_getInstance
    intent: Get an alternative distribution key
    question: How do I look up one alternative distribution key?
  - id: alternativeDistributionKeys_deleteInstance
    intent: Delete an alternative distribution key
    question: How do I remove an alternative distribution key?
  phrasing_ops: 4
  slug: rork-alternativedistributionkeys-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AlternativeDistributionPackageDeltas API from Rork — 1 operation(s) for alternativedistributionpackagedeltas.
  name: Rork Alternative Distribution Package Deltas API
  phrasing_intents:
  - id: alternativeDistributionPackageDeltas_getInstance
    intent: Get an alternative distribution package delta
    question: How do I look up one alternative distribution package delta?
  phrasing_ops: 1
  slug: rork-alternativedistributionpackagedeltas-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AlternativeDistributionPackages API from Rork — 4 operation(s) for alternativedistributionpackages.
  name: Rork Alternative Distribution Packages API
  phrasing_intents:
  - id: alternativeDistributionPackages_createInstance
    intent: Create an alternative distribution package
    question: How do I create an alternative distribution package for my app?
  - id: alternativeDistributionPackages_getInstance
    intent: Get an alternative distribution package
    question: What are the details of a particular alternative distribution package?
  - id: alternativeDistributionPackages_versions_getToManyRelationship
    intent: List version IDs of an alternative distribution package
    question: Can I get just the version IDs for an alternative distribution package?
  - id: alternativeDistributionPackages_versions_getToManyRelated
    intent: List versions of an alternative distribution package
    question: What versions exist for an alternative distribution package?
  phrasing_ops: 4
  slug: rork-alternativedistributionpackages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AlternativeDistributionPackageVariants API from Rork — 1 operation(s) for alternativedistributionpackagevariants.
  name: Rork Alternative Distribution Package Variants API
  phrasing_intents:
  - id: alternativeDistributionPackageVariants_getInstance
    intent: Get an alternative distribution package variant
    question: How do I look up one alternative distribution package variant?
  phrasing_ops: 1
  slug: rork-alternativedistributionpackagevariants-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AlternativeDistributionPackageVersions API from Rork — 5 operation(s) for alternativedistributionpackageversions.
  name: Rork Alternative Distribution Package Versions API
  phrasing_intents:
  - id: alternativeDistributionPackageVersions_getInstance
    intent: Get an alternative distribution package version
    question: What are the details of one alternative distribution package version?
  - id: alternativeDistributionPackageVersions_deltas_getToManyRelationship
    intent: Get delta IDs for a package version
    question: Which delta IDs belong to a package version?
  - id: alternativeDistributionPackageVersions_deltas_getToManyRelated
    intent: List deltas of a package version
    question: What deltas make up a package version?
  - id: alternativeDistributionPackageVersions_variants_getToManyRelationship
    intent: Get variant IDs for a package version
    question: Which variant IDs belong to a package version?
  - id: alternativeDistributionPackageVersions_variants_getToManyRelated
    intent: List variants of a package version
    question: What variants make up a package version?
  phrasing_ops: 5
  slug: rork-alternativedistributionpackageversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AnalyticsReportInstances API from Rork — 3 operation(s) for analyticsreportinstances.
  name: Rork Analytics Report Instances API
  phrasing_intents:
  - id: analyticsReportInstances_getInstance
    intent: Get an analytics report instance
    question: How do I fetch one analytics report instance by ID?
  - id: analyticsReportInstances_segments_getToManyRelationship
    intent: List segment IDs of a report instance
    question: Can I get just the segment IDs for a report instance without the full segment records?
  - id: analyticsReportInstances_segments_getToManyRelated
    intent: List the segments of a report instance
    question: How do I get the actual segment records for a report instance?
  phrasing_ops: 3
  slug: rork-analyticsreportinstances-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AnalyticsReportRequests API from Rork — 4 operation(s) for analyticsreportrequests.
  name: Rork Analytics Report Requests API
  phrasing_intents:
  - id: analyticsReportRequests_createInstance
    intent: Request an analytics report
    question: How do I request a new analytics report for my app?
  - id: analyticsReportRequests_getInstance
    intent: Get an analytics report request
    question: What is the status of an analytics report request?
  - id: analyticsReportRequests_deleteInstance
    intent: Delete an analytics report request
    question: How do I cancel an analytics report request?
  - id: analyticsReportRequests_reports_getToManyRelationship
    intent: List report IDs for a report request
    question: Which report IDs belong to a report request?
  - id: analyticsReportRequests_reports_getToManyRelated
    intent: List reports for a report request
    question: What reports were generated for a report request?
  phrasing_ops: 5
  slug: rork-analyticsreportrequests-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AnalyticsReportSegments API from Rork — 1 operation(s) for analyticsreportsegments.
  name: Rork Analytics Report Segments API
  phrasing_intents:
  - id: analyticsReportSegments_getInstance
    intent: Get an analytics report segment
    question: How do I look up one analytics report segment by ID?
  phrasing_ops: 1
  slug: rork-analyticsreportsegments-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AndroidToIosAppMappingDetails API from Rork — 2 operation(s) for androidtoiosappmappingdetails.
  name: Rork Android To Ios App Mapping Details API
  phrasing_intents:
  - id: androidToIosAppMappingDetails_createInstance
    intent: Create an Android-to-iOS app mapping
    question: How do I map an Android app to its iOS equivalent in App Store Connect?
  - id: androidToIosAppMappingDetails_getInstance
    intent: Get an Android-to-iOS app mapping
    question: What iOS app does a given Android app map to?
  - id: androidToIosAppMappingDetails_updateInstance
    intent: Update an Android-to-iOS app mapping
    question: Can I change the iOS app an Android app maps to?
  - id: androidToIosAppMappingDetails_deleteInstance
    intent: Delete an Android-to-iOS app mapping
    question: How do I remove an Android app mapping?
  phrasing_ops: 4
  slug: rork-androidtoiosappmappingdetails-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppAssetLibraries API from Rork — 5 operation(s) for appassetlibraries.
  name: Rork App Asset Libraries API
  phrasing_intents:
  - id: appAssetLibraries_getInstance
    intent: Get an app asset library
    question: What are the details of an app asset library?
  - id: appAssetLibraries_images_getToManyRelationship
    intent: Count the image assets in a library
    question: How many image assets does an app asset library contain?
  - id: appAssetLibraries_images_getToManyRelated
    intent: List image assets in an app asset library
    question: Which images are in an app asset library?
  - id: appAssetLibraries_videos_getToManyRelationship
    intent: Count the video assets in a library
    question: How many video assets does an app asset library have?
  - id: appAssetLibraries_videos_getToManyRelated
    intent: List video assets in an app asset library
    question: Which videos are in an app asset library?
  phrasing_ops: 5
  slug: rork-appassetlibraries-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppAssetLibraryImages API from Rork — 4 operation(s) for appassetlibraryimages.
  name: Rork App Asset Library Images API
  phrasing_intents:
  - id: appAssetLibraryImages_createInstance
    intent: Add an image to the app asset library
    question: How do I upload an image for my app's asset library?
  - id: appAssetLibraryImages_getInstance
    intent: Get an app asset library image
    question: What are the details of one asset library image?
  - id: appAssetLibraryImages_updateInstance
    intent: Update an app asset library image
    question: Can I change the details of an existing asset library image?
  - id: appAssetLibraryImages_deleteInstance
    intent: Delete an app asset library image
    question: How do I remove an image from the app asset library?
  - id: appAssetLibraryImages_placements_getToManyRelationship
    intent: List placement IDs for an asset image
    question: Which placement IDs are linked to an asset library image?
  - id: appAssetLibraryImages_placements_getToManyRelated
    intent: List placements using an asset image
    question: Which placements use a particular asset library image?
  phrasing_ops: 6
  slug: rork-appassetlibraryimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppAssetLibraryPlacementOrderingRequests API from Rork — 1 operation(s) for appassetlibraryplacementorderingrequests.
  name: Rork App Asset Library Placement Ordering Requests API
  phrasing_intents:
  - id: appAssetLibraryPlacementOrderingRequests_createInstance
    intent: Request placement ordering for an app asset library
    question: How do I order placements for an app's asset library?
  phrasing_ops: 1
  slug: rork-appassetlibraryplacementorderingrequests-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppAssetLibraryPlacements API from Rork — 2 operation(s) for appassetlibraryplacements.
  name: Rork App Asset Library Placements API
  phrasing_intents:
  - id: appAssetLibraryPlacements_createInstance
    intent: Place an app asset in the library
    question: How do I put an app asset into the App Asset Library?
  - id: appAssetLibraryPlacements_getInstance
    intent: Get an app asset library placement
    question: What are the details of an app asset library placement?
  - id: appAssetLibraryPlacements_deleteInstance
    intent: Remove an app asset library placement
    question: How do I remove an asset from the App Asset Library?
  phrasing_ops: 3
  slug: rork-appassetlibraryplacements-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppAssetLibraryRefData API from Rork — 2 operation(s) for appassetlibraryrefdata.
  name: Rork App Asset Library Ref Data API
  phrasing_intents:
  - id: appAssetLibraryRefData_getCollection
    intent: List app asset library reference data
    question: What placement types and profile groups can I use for app assets?
  - id: appAssetLibraryRefData_getInstance
    intent: Get an app asset library reference data item
    question: What specs and features does a specific app asset library reference data item support?
  phrasing_ops: 2
  slug: rork-appassetlibraryrefdata-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppAssetLibraryVideos API from Rork — 4 operation(s) for appassetlibraryvideos.
  name: Rork App Asset Library Videos API
  phrasing_intents:
  - id: appAssetLibraryVideos_createInstance
    intent: Create an app asset library video
    question: How do I add a video to my app's asset library?
  - id: appAssetLibraryVideos_getInstance
    intent: Get an app asset library video
    question: What are the details of a specific app asset library video?
  - id: appAssetLibraryVideos_updateInstance
    intent: Update an app asset library video
    question: Can I change the details of an app asset library video?
  - id: appAssetLibraryVideos_deleteInstance
    intent: Delete an app asset library video
    question: How do I remove a video from my app's asset library?
  - id: appAssetLibraryVideos_placements_getToManyRelationship
    intent: List placement IDs for an app asset library video
    question: Which placement IDs reference a given app asset library video?
  - id: appAssetLibraryVideos_placements_getToManyRelated
    intent: List placements using an app asset library video
    question: Which placements use a particular app asset library video?
  phrasing_ops: 6
  slug: rork-appassetlibraryvideos-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppAvailabilities API from Rork — 4 operation(s) for appavailabilities.
  name: Rork App Availabilities API
  phrasing_intents:
  - id: appAvailabilitiesV2_createInstance
    intent: Create an app availability
    question: How do I set when an app becomes available in a territory?
  - id: appAvailabilitiesV2_getInstance
    intent: Get an app availability
    question: When is a given app available in each territory?
  - id: appAvailabilitiesV2_territoryAvailabilities_getToManyRelationship
    intent: List territory availability IDs for an app
    question: Which territory availability IDs belong to an app?
  - id: appAvailabilitiesV2_territoryAvailabilities_getToManyRelated
    intent: List territory availabilities for an app
    question: What territories is an app available in and when?
  phrasing_ops: 4
  slug: rork-appavailabilities-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppClipAdvancedExperienceImages API from Rork — 2 operation(s) for appclipadvancedexperienceimages.
  name: Rork App Clip Advanced Experience Images API
  phrasing_intents:
  - id: appClipAdvancedExperienceImages_createInstance
    intent: Create an App Clip advanced experience image
    question: How do I upload an image for an App Clip's advanced experience?
  - id: appClipAdvancedExperienceImages_getInstance
    intent: Get an App Clip advanced experience image
    question: What image is set for an App Clip's advanced experience?
  - id: appClipAdvancedExperienceImages_updateInstance
    intent: Update an App Clip advanced experience image
    question: How do I change the image on an App Clip's advanced experience?
  phrasing_ops: 3
  slug: rork-appclipadvancedexperienceimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppClipAdvancedExperiences API from Rork — 2 operation(s) for appclipadvancedexperiences.
  name: Rork App Clip Advanced Experiences API
  phrasing_intents:
  - id: appClipAdvancedExperiences_createInstance
    intent: Create an App Clip advanced experience
    question: How do I create an advanced experience for my App Clip?
  - id: appClipAdvancedExperiences_getInstance
    intent: Get an App Clip advanced experience
    question: What does a specific App Clip advanced experience contain?
  - id: appClipAdvancedExperiences_updateInstance
    intent: Update an App Clip advanced experience
    question: How do I change an existing App Clip advanced experience?
  phrasing_ops: 3
  slug: rork-appclipadvancedexperiences-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppClipAppStoreReviewDetails API from Rork — 2 operation(s) for appclipappstorereviewdetails.
  name: Rork App Clip App Store Review Details API
  phrasing_intents:
  - id: appClipAppStoreReviewDetails_createInstance
    intent: Create app clip review details
    question: How do I add review details for an App Clip?
  - id: appClipAppStoreReviewDetails_getInstance
    intent: Get app clip review details
    question: What review details are set for my App Clip?
  - id: appClipAppStoreReviewDetails_updateInstance
    intent: Update app clip review details
    question: How do I change the review details on an App Clip?
  phrasing_ops: 3
  slug: rork-appclipappstorereviewdetails-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppClipDefaultExperienceLocalizations API from Rork — 4 operation(s) for appclipdefaultexperiencelocalizations.
  name: Rork App Clip Default Experience Localizations API
  phrasing_intents:
  - id: appClipDefaultExperienceLocalizations_createInstance
    intent: Create an app clip default experience localization
    question: How do I localize the default experience text for an app clip?
  - id: appClipDefaultExperienceLocalizations_getInstance
    intent: Get an app clip default experience localization
    question: What default experience text is set for an app clip localization?
  - id: appClipDefaultExperienceLocalizations_updateInstance
    intent: Update an app clip default experience localization
    question: Can I change the default experience text of an app clip localization?
  - id: appClipDefaultExperienceLocalizations_deleteInstance
    intent: Delete an app clip default experience localization
    question: How do I remove a localized default experience from an app clip?
  - id: appClipDefaultExperienceLocalizations_appClipHeaderImage_getToOneRelationship
    intent: Get the header image ID of an app clip localization
    question: Which header image ID is linked to an app clip default experience localization?
  - id: appClipDefaultExperienceLocalizations_appClipHeaderImage_getToOneRelated
    intent: Get the header image of an app clip localization
    question: What header image is used in an app clip default experience localization?
  phrasing_ops: 6
  slug: rork-appclipdefaultexperiencelocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppClipDefaultExperiences API from Rork — 8 operation(s) for appclipdefaultexperiences.
  name: Rork App Clip Default Experiences API
  phrasing_intents:
  - id: appClipDefaultExperiences_createInstance
    intent: Create an app clip default experience
    question: How do I create an app clip default experience for my app?
  - id: appClipDefaultExperiences_getInstance
    intent: Get an app clip default experience
    question: What app clip default experience is configured for my app?
  - id: appClipDefaultExperiences_updateInstance
    intent: Update an app clip default experience
    question: How do I change the default experience of an app clip?
  - id: appClipDefaultExperiences_deleteInstance
    intent: Delete an app clip default experience
    question: How do I remove an app clip default experience?
  - id: appClipDefaultExperiences_appClipAppStoreReviewDetail_getToOneRelationship
    intent: Get the review detail link of a default experience
    question: Which App Review detail record is linked to my app clip default experience?
  - id: appClipDefaultExperiences_appClipAppStoreReviewDetail_getToOneRelated
    intent: Get the review detail of a default experience
    question: What review detail is attached to my app clip default experience?
  - id: appClipDefaultExperiences_appClipDefaultExperienceLocalizations_getToManyRelationship
    intent: Get the default experience locales of a default experience
    question: Which locales are configured for my app clip default experience?
  - id: appClipDefaultExperiences_appClipDefaultExperienceLocalizations_getToManyRelated
    intent: Get the default experience locales of a default experience
    question: What default experience localizations exist for my app clip default experience?
  phrasing_ops: 11
  slug: rork-appclipdefaultexperiences-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppClipHeaderImages API from Rork — 2 operation(s) for appclipheaderimages.
  name: Rork App Clip Header Images API
  phrasing_intents:
  - id: appClipHeaderImages_createInstance
    intent: Create an app clip header image
    question: How do I upload a header image for an app clip experience?
  - id: appClipHeaderImages_getInstance
    intent: Get an app clip header image
    question: What does a particular app clip header image contain?
  - id: appClipHeaderImages_updateInstance
    intent: Update an app clip header image
    question: Can I change an existing app clip header image?
  - id: appClipHeaderImages_deleteInstance
    intent: Delete an app clip header image
    question: How do I remove a header image from an app clip experience?
  phrasing_ops: 4
  slug: rork-appclipheaderimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppClips API from Rork — 5 operation(s) for appclips.
  name: Rork App Clips API
  phrasing_intents:
  - id: appClips_getInstance
    intent: Get an App Clip
    question: What is the default experience of an App Clip?
  - id: appClips_appClipAdvancedExperiences_getToManyRelationship
    intent: List IDs of an App Clip's advanced experiences
    question: Can I get only the IDs of the advanced experiences for an App Clip?
  - id: appClips_appClipAdvancedExperiences_getToManyRelated
    intent: List an App Clip's advanced experiences
    question: What advanced experiences are configured for an App Clip?
  - id: appClips_appClipDefaultExperiences_getToManyRelationship
    intent: List IDs of an App Clip's default experiences
    question: Can I get only the IDs of the default experiences for an App Clip?
  - id: appClips_appClipDefaultExperiences_getToManyRelated
    intent: List an App Clip's default experiences
    question: What default experiences are configured for an App Clip?
  phrasing_ops: 5
  slug: rork-appclips-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppCustomProductPageLocalizations API from Rork — 10 operation(s) for appcustomproductpagelocalizations.
  name: Rork App Custom Product Page Localizations API
  phrasing_intents:
  - id: appCustomProductPageLocalizations_createInstance
    intent: Create a custom product page localization
    question: How do I localize a product page for a new app version?
  - id: appCustomProductPageLocalizations_getInstance
    intent: Get a custom product page localization
    question: What does a custom product page localization contain?
  - id: appCustomProductPageLocalizations_updateInstance
    intent: Update a custom product page localization
    question: Can I change the text on a localized product page?
  - id: appCustomProductPageLocalizations_deleteInstance
    intent: Delete a custom product page localization
    question: How do I remove a localized product page?
  - id: appCustomProductPageLocalizations_appPreviewSets_getToManyRelationship
    intent: List preview set IDs for a product page localization
    question: Which preview sets are linked to a product page localization?
  - id: appCustomProductPageLocalizations_appPreviewSets_getToManyRelated
    intent: List previews on a product page localization
    question: What previews are shown on a localized product page?
  - id: appCustomProductPageLocalizations_appScreenshotSets_getToManyRelationship
    intent: List screenshot set IDs for a product page localization
    question: Which screenshot sets are linked to a product page localization?
  - id: appCustomProductPageLocalizations_appScreenshotSets_getToManyRelated
    intent: List screenshots on a product page localization
    question: What screenshots are shown on a localized product page?
  phrasing_ops: 14
  slug: rork-appcustomproductpagelocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppCustomProductPages API from Rork — 4 operation(s) for appcustomproductpages.
  name: Rork App Custom Product Pages API
  phrasing_intents:
  - id: appCustomProductPages_createInstance
    intent: Create an app custom product page
    question: How do I create a custom product page for an app?
  - id: appCustomProductPages_getInstance
    intent: Get an app custom product page
    question: What app and version details does a custom product page have?
  - id: appCustomProductPages_updateInstance
    intent: Update an app custom product page
    question: How do I edit an existing custom product page?
  - id: appCustomProductPages_deleteInstance
    intent: Delete an app custom product page
    question: How do I delete a custom product page?
  - id: appCustomProductPages_appCustomProductPageVersions_getToManyRelationship
    intent: List version IDs of a product page
    question: Which version IDs belong to a custom product page?
  - id: appCustomProductPages_appCustomProductPageVersions_getToManyRelated
    intent: List app versions on a product page
    question: What app versions are published on a custom product page?
  phrasing_ops: 6
  slug: rork-appcustomproductpages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppCustomProductPageVersions API from Rork — 4 operation(s) for appcustomproductpageversions.
  name: Rork App Custom Product Page Versions API
  phrasing_intents:
  - id: appCustomProductPageVersions_createInstance
    intent: Create a custom product page version
    question: How do I create a localized version of my app's product page?
  - id: appCustomProductPageVersions_getInstance
    intent: Get a custom product page version
    question: What are the details of a custom product page version?
  - id: appCustomProductPageVersions_updateInstance
    intent: Update a custom product page version
    question: How do I edit an existing product page version?
  - id: appCustomProductPageVersions_appCustomProductPageLocalizations_getToManyRelationship
    intent: List IDs of a product page version's locales
    question: Which locales are available for a product page version?
  - id: appCustomProductPageVersions_appCustomProductPageLocalizations_getToManyRelated
    intent: List a product page version's locales
    question: What localized text does a product page version have?
  phrasing_ops: 5
  slug: rork-appcustomproductpageversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppEncryptionDeclarationDocuments API from Rork — 2 operation(s) for appencryptiondeclarationdocuments.
  name: Rork App Encryption Declaration Documents API
  phrasing_intents:
  - id: appEncryptionDeclarationDocuments_createInstance
    intent: Create an app encryption declaration document
    question: How do I submit an encryption declaration for an app?
  - id: appEncryptionDeclarationDocuments_getInstance
    intent: Get an app encryption declaration document
    question: What does an app's encryption declaration document contain?
  - id: appEncryptionDeclarationDocuments_updateInstance
    intent: Update an app encryption declaration document
    question: Can I edit an existing app encryption declaration document?
  phrasing_ops: 3
  slug: rork-appencryptiondeclarationdocuments-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppEncryptionDeclarations API from Rork — 7 operation(s) for appencryptiondeclarations.
  name: Rork App Encryption Declarations API
  phrasing_intents:
  - id: appEncryptionDeclarations_getCollection
    intent: List encryption declarations
    question: Which apps have encryption declarations filed?
  - id: appEncryptionDeclarations_createInstance
    intent: File an encryption declaration
    question: How do I declare encryption in an app for export compliance?
  - id: appEncryptionDeclarations_getInstance
    intent: Get an encryption declaration
    question: What encryption declaration was filed for a given app?
  - id: appEncryptionDeclarations_app_getToOneRelationship
    intent: Get the app linked to an encryption declaration
    question: Which app does an encryption declaration belong to?
  - id: appEncryptionDeclarations_app_getToOneRelated
    intent: Get an app’s encryption declaration
    question: Which app is an encryption declaration linked to?
  - id: appEncryptionDeclarations_appEncryptionDeclarationDocument_getToOneRelationship
    intent: Get the declaration document of an encryption declaration
    question: Which declaration document is attached to an encryption declaration?
  - id: appEncryptionDeclarations_appEncryptionDeclarationDocument_getToOneRelated
    intent: Get an app's encryption declaration document
    question: Where is the declaration document for an encryption declaration?
  - id: appEncryptionDeclarations_builds_createToManyRelationship
    intent: Attach builds to an encryption declaration
    question: How do I attach builds to an encryption declaration?
  phrasing_ops: 8
  slug: rork-appencryptiondeclarations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppEventLocalizations API from Rork — 8 operation(s) for appeventlocalizations.
  name: Rork App Event Localizations API
  phrasing_intents:
  - id: appEventLocalizations_createInstance
    intent: Create an app event localization
    question: How do I create a localized version of an app event for a new region?
  - id: appEventLocalizations_getInstance
    intent: Get an app event localization
    question: What are the details of one app event localization?
  - id: appEventLocalizations_updateInstance
    intent: Update an app event localization
    question: Can I edit an existing app event localization?
  - id: appEventLocalizations_deleteInstance
    intent: Delete an app event localization
    question: How do I remove a localized app event entry?
  - id: appEventLocalizations_appEventScreenshots_getToManyRelationship
    intent: List screenshot IDs for an app event localization
    question: Which screenshot IDs are attached to an app event localization?
  - id: appEventLocalizations_appEventScreenshots_getToManyRelated
    intent: List screenshots for an app event localization
    question: What screenshots are attached to an app event localization?
  - id: appEventLocalizations_appEventVideoClips_getToManyRelationship
    intent: List video clip IDs for an app event localization
    question: Which video clip IDs are linked to an app event localization?
  - id: appEventLocalizations_appEventVideoClips_getToManyRelated
    intent: List video clips for an app event localization
    question: What video clips are attached to an app event localization?
  phrasing_ops: 10
  slug: rork-appeventlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppEventScreenshots API from Rork — 2 operation(s) for appeventscreenshots.
  name: Rork App Event Screenshots API
  phrasing_intents:
  - id: appEventScreenshots_createInstance
    intent: Upload a screenshot for an app event
    question: How do I upload a screenshot for an app event?
  - id: appEventScreenshots_getInstance
    intent: Get an app event screenshot
    question: What are the details of one app event screenshot?
  - id: appEventScreenshots_updateInstance
    intent: Update an app event screenshot
    question: Can I edit an existing app event screenshot?
  - id: appEventScreenshots_deleteInstance
    intent: Delete an app event screenshot
    question: How do I remove an app event screenshot?
  phrasing_ops: 4
  slug: rork-appeventscreenshots-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppEventVideoClips API from Rork — 2 operation(s) for appeventvideoclips.
  name: Rork App Event Video Clips API
  phrasing_intents:
  - id: appEventVideoClips_createInstance
    intent: Create an app event video clip
    question: How do I upload a video clip for an App Store Connect event?
  - id: appEventVideoClips_getInstance
    intent: Get an app event video clip
    question: What video clip is attached to an App Store Connect event?
  - id: appEventVideoClips_updateInstance
    intent: Update an app event video clip
    question: Can I replace the video clip on an App Store Connect event?
  - id: appEventVideoClips_deleteInstance
    intent: Delete an app event video clip
    question: How do I remove a video clip from an App Store Connect event?
  phrasing_ops: 4
  slug: rork-appeventvideoclips-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppInfoLocalizations API from Rork — 2 operation(s) for appinfolocalizations.
  name: Rork App Info Localizations API
  phrasing_intents:
  - id: appInfoLocalizations_createInstance
    intent: Create an app info localization
    question: How do I add a localized description to an app's info?
  - id: appInfoLocalizations_getInstance
    intent: Get an app info localization
    question: What description and keywords are set for a language localization?
  - id: appInfoLocalizations_updateInstance
    intent: Update an app info localization
    question: How do I change the localized description of an app?
  - id: appInfoLocalizations_deleteInstance
    intent: Delete an app info localization
    question: How do I remove a localized description from an app?
  phrasing_ops: 4
  slug: rork-appinfolocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppInfos API from Rork — 19 operation(s) for appinfos.
  name: Rork App Infos API
  phrasing_intents:
  - id: appInfos_getInstance
    intent: Get an app's info record
    question: What are the primary and secondary categories of an app?
  - id: appInfos_updateInstance
    intent: Update an app's info record
    question: How do I change an app's primary category?
  - id: appInfos_ageRatingDeclaration_getToOneRelationship
    intent: Get an app's age rating declaration ID
    question: Which age rating declaration does an app point to?
  - id: appInfos_ageRatingDeclaration_getToOneRelated
    intent: Get an app's age rating declaration
    question: What age rating does an app have in each territory?
  - id: appInfos_appInfoLocalizations_getToManyRelationship
    intent: List an app's localization IDs
    question: Which app info localizations does an app have?
  - id: appInfos_appInfoLocalizations_getToManyRelated
    intent: Get an app's localized info
    question: What localized name and description does an app have in each language?
  - id: appInfos_primaryCategory_getToOneRelationship
    intent: Get an app's primary category ID
    question: Which primary category does an app point to?
  - id: appInfos_primaryCategory_getToOneRelated
    intent: Get an app's primary category
    question: What is the primary category of an app?
  phrasing_ops: 20
  slug: rork-appinfos-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppPreviewSets API from Rork — 4 operation(s) for apppreviewsets.
  name: Rork App Preview Sets API
  phrasing_intents:
  - id: appPreviewSets_createInstance
    intent: Create an app preview set
    question: How do I create a set of app previews for a version?
  - id: appPreviewSets_getInstance
    intent: Get an app preview set
    question: What previews are in a preview set?
  - id: appPreviewSets_deleteInstance
    intent: Delete an app preview set
    question: How do I remove an app preview set?
  - id: appPreviewSets_appPreviews_getToManyRelationship
    intent: List preview IDs in a set
    question: Which preview IDs belong to a preview set?
  - id: appPreviewSets_appPreviews_replaceToManyRelationship
    intent: Replace the previews in a set
    question: How do I replace all previews in a preview set?
  - id: appPreviewSets_appPreviews_getToManyRelated
    intent: List the app previews in a set
    question: What app previews are in a given app preview set?
  phrasing_ops: 6
  slug: rork-apppreviewsets-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppPricePoints API from Rork — 3 operation(s) for apppricepoints.
  name: Rork App Price Points API
  phrasing_intents:
  - id: appPricePointsV3_getInstance
    intent: Get an app price point
    question: What price point does a given app use in a territory?
  - id: appPricePointsV3_equalizations_getToManyRelationship
    intent: List equalization IDs for a price point
    question: Which equalization IDs are attached to a price point?
  - id: appPricePointsV3_equalizations_getToManyRelated
    intent: List equalized price points for a price point
    question: Which price points are equalized to a given price point?
  phrasing_ops: 3
  slug: rork-apppricepoints-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppPriceSchedules API from Rork — 8 operation(s) for apppriceschedules.
  name: Rork App Price Schedules API
  phrasing_intents:
  - id: appPriceSchedules_createInstance
    intent: Create an app price schedule
    question: How do I set up a new price schedule for my app?
  - id: appPriceSchedules_getInstance
    intent: Get an app price schedule
    question: What territories and apps are on a given price schedule?
  - id: appPriceSchedules_automaticPrices_getToManyRelationship
    intent: List IDs of automatic prices on a schedule
    question: Which automatic price records belong to a price schedule?
  - id: appPriceSchedules_automaticPrices_getToManyRelated
    intent: List automatic prices on a schedule
    question: What automatic prices are set on a price schedule?
  - id: appPriceSchedules_baseTerritory_getToOneRelationship
    intent: Get the base territory ID of a schedule
    question: Which territory is the base territory of a price schedule?
  - id: appPriceSchedules_baseTerritory_getToOneRelated
    intent: Get an app price schedule's base territory
    question: Which country is the base territory for an app price schedule?
  - id: appPriceSchedules_manualPrices_getToManyRelationship
    intent: List IDs of manual prices on a schedule
    question: Which manual price records belong to a price schedule?
  - id: appPriceSchedules_manualPrices_getToManyRelated
    intent: List manual prices on a schedule
    question: What manual prices are set on a price schedule?
  phrasing_ops: 8
  slug: rork-apppriceschedules-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Apps API from Rork — 87 operation(s) for apps.
  name: Rork Apps API
  phrasing_intents:
  - id: apps_getCollection
    intent: List apps
    question: Which apps do I have in App Store Connect?
  - id: apps_getInstance
    intent: Get an app
    question: What are the details of one app?
  - id: apps_updateInstance
    intent: Update an app
    question: How do I update an app's metadata?
  - id: apps_accessibilityDeclarations_getToManyRelationship
    intent: List an app's accessibility declaration IDs
    question: Which accessibility declarations are attached to an app?
  - id: apps_accessibilityDeclarations_getToManyRelated
    intent: List an app's accessibility declarations
    question: What accessibility declarations does an app have?
  - id: apps_alternativeDistributionKey_getToOneRelationship
    intent: Get an app's alternative distribution key ID
    question: Which alternative distribution key ID is attached to an app?
  - id: apps_alternativeDistributionKey_getToOneRelated
    intent: Get an app's alternative distribution key
    question: Where is the alternative distribution key for an app?
  - id: apps_analyticsReportRequests_getToManyRelationship
    intent: List an app's analytics report request IDs
    question: Which analytics report requests exist for an app?
  phrasing_ops: 89
  slug: rork-apps-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppScreenshots API from Rork — 2 operation(s) for appscreenshots.
  name: Rork App Screenshots API
  phrasing_intents:
  - id: appScreenshots_createInstance
    intent: Create an app screenshot
    question: How do I upload a new app screenshot for a version?
  - id: appScreenshots_getInstance
    intent: Get an app screenshot
    question: What does a specific app screenshot contain?
  - id: appScreenshots_updateInstance
    intent: Update an app screenshot
    question: How do I edit an existing app screenshot?
  - id: appScreenshots_deleteInstance
    intent: Delete an app screenshot
    question: How do I remove an app screenshot?
  phrasing_ops: 4
  slug: rork-appscreenshots-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppScreenshotSets API from Rork — 4 operation(s) for appscreenshotsets.
  name: Rork App Screenshot Sets API
  phrasing_intents:
  - id: appScreenshotSets_createInstance
    intent: Create an app screenshot set
    question: How do I create a new set of screenshots for an app version?
  - id: appScreenshotSets_getInstance
    intent: Get an app screenshot set
    question: What screenshots are in a particular screenshot set?
  - id: appScreenshotSets_deleteInstance
    intent: Delete an app screenshot set
    question: How do I remove a screenshot set I no longer need?
  - id: appScreenshotSets_appScreenshots_getToManyRelationship
    intent: List screenshot IDs in a set
    question: Which screenshot IDs belong to a screenshot set?
  - id: appScreenshotSets_appScreenshots_replaceToManyRelationship
    intent: Replace the screenshots in a set
    question: How do I swap all the screenshots in a set at once?
  - id: appScreenshotSets_appScreenshots_getToManyRelated
    intent: List the screenshots in a set
    question: What actual screenshots are in a screenshot set?
  phrasing_ops: 6
  slug: rork-appscreenshotsets-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreReviewAttachments API from Rork — 2 operation(s) for appstorereviewattachments.
  name: Rork App Store Review Attachments API
  phrasing_intents:
  - id: appStoreReviewAttachments_createInstance
    intent: Attach a file to an app review
    question: How do I submit a screenshot or video to Apple's App Review?
  - id: appStoreReviewAttachments_getInstance
    intent: Get an app review attachment
    question: What file was attached to an app review?
  - id: appStoreReviewAttachments_updateInstance
    intent: Update an app review attachment
    question: Can I replace an existing app review attachment?
  - id: appStoreReviewAttachments_deleteInstance
    intent: Remove an app review attachment
    question: How do I remove a file from an app review?
  phrasing_ops: 4
  slug: rork-appstorereviewattachments-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreReviewDetails API from Rork — 4 operation(s) for appstorereviewdetails.
  name: Rork App Store Review Details API
  phrasing_intents:
  - id: appStoreReviewDetails_createInstance
    intent: Create app review details
    question: How do I add review details for an App Store review?
  - id: appStoreReviewDetails_getInstance
    intent: Get app review details
    question: What review details have I submitted for my app?
  - id: appStoreReviewDetails_updateInstance
    intent: Update app review details
    question: How do I edit the review details I submitted?
  - id: appStoreReviewDetails_appStoreReviewAttachments_getToManyRelationship
    intent: List attachment IDs for review details
    question: Which review attachments are linked to my app review details?
  - id: appStoreReviewDetails_appStoreReviewAttachments_getToManyRelated
    intent: List review attachments for details
    question: What review attachments are attached to my app review details?
  phrasing_ops: 5
  slug: rork-appstorereviewdetails-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersionExperiments API from Rork — 8 operation(s) for appstoreversionexperiments.
  name: Rork App Store Version Experiments API
  phrasing_intents:
  - id: appStoreVersionExperimentsV2_createInstance
    intent: Create an app version experiment (v2)
    question: How do I create an A/B test of app store version variants with the v2 API?
  - id: appStoreVersionExperimentsV2_getInstance
    intent: Get an app version experiment (v2)
    question: What are the settings of an app version experiment?
  - id: appStoreVersionExperimentsV2_updateInstance
    intent: Update an app version experiment (v2)
    question: Can I change an existing app version experiment?
  - id: appStoreVersionExperimentsV2_deleteInstance
    intent: Delete an app version experiment (v2)
    question: How do I delete an app version experiment?
  - id: appStoreVersionExperiments_createInstance
    intent: Create an app version experiment (v1)
    question: How do I create an app version experiment with the v1 API?
  - id: appStoreVersionExperiments_getInstance
    intent: Get an app version experiment (v1)
    question: What are the settings of an app version experiment?
  - id: appStoreVersionExperiments_updateInstance
    intent: Update an app version experiment (v1)
    question: Can I change an existing app version experiment?
  - id: appStoreVersionExperiments_deleteInstance
    intent: Delete an app version experiment (v1)
    question: How do I delete an app version experiment?
  phrasing_ops: 12
  slug: rork-appstoreversionexperiments-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersionExperimentTreatmentLocalizations API from Rork — 8 operation(s) for appstoreversionexperimenttreatmentlocalizations.
  name: Rork App Store Version Experiment Treatment Localizations API
  phrasing_intents:
  - id: appStoreVersionExperimentTreatmentLocalizations_createInstance
    intent: Create an experiment treatment localization
    question: How do I add a localized title and description to an A/B test treatment?
  - id: appStoreVersionExperimentTreatmentLocalizations_getInstance
    intent: Get an experiment treatment localization
    question: What title and description does an A/B test treatment have in a given language?
  - id: appStoreVersionExperimentTreatmentLocalizations_deleteInstance
    intent: Delete an experiment treatment localization
    question: How do I remove a localized description from an A/B test treatment?
  - id: appStoreVersionExperimentTreatmentLocalizations_appPreviewSets_getToManyRelationship
    intent: List preview set ids for a treatment localization
    question: Which preview sets are attached to an A/B test treatment localization?
  - id: appStoreVersionExperimentTreatmentLocalizations_appPreviewSets_getToManyRelated
    intent: List previews for a treatment localization
    question: What preview videos are attached to an A/B test treatment localization?
  - id: appStoreVersionExperimentTreatmentLocalizations_appScreenshotSets_getToManyRelationship
    intent: List screenshot set ids for a treatment localization
    question: Which screenshot sets are attached to an A/B test treatment localization?
  - id: appStoreVersionExperimentTreatmentLocalizations_appScreenshotSets_getToManyRelated
    intent: List screenshots for a treatment localization
    question: What screenshots are attached to an A/B test treatment localization?
  - id: appStoreVersionExperimentTreatmentLocalizations_placements_getToManyRelationship
    intent: List placement ids for a treatment localization
    question: Which placements are attached to an A/B test treatment localization?
  phrasing_ops: 9
  slug: rork-appstoreversionexperimenttreatmentlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersionExperimentTreatments API from Rork — 4 operation(s) for appstoreversionexperimenttreatments.
  name: Rork App Store Version Experiment Treatments API
  phrasing_intents:
  - id: appStoreVersionExperimentTreatments_createInstance
    intent: Create an app version experiment treatment
    question: How do I add a treatment to an app version experiment?
  - id: appStoreVersionExperimentTreatments_getInstance
    intent: Get an app version experiment treatment
    question: What are the settings of one app version experiment treatment?
  - id: appStoreVersionExperimentTreatments_updateInstance
    intent: Update an app version experiment treatment
    question: Can I change the settings of an existing app version experiment treatment?
  - id: appStoreVersionExperimentTreatments_deleteInstance
    intent: Delete an app version experiment treatment
    question: How do I remove a treatment from an app version experiment?
  - id: appStoreVersionExperimentTreatments_appStoreVersionExperimentTreatmentLocalizations_getToManyRelationship
    intent: List treatment localization IDs
    question: Which localization IDs belong to an app version experiment treatment?
  - id: appStoreVersionExperimentTreatments_appStoreVersionExperimentTreatmentLocalizations_getToManyRelated
    intent: List app version experiment treatment locales
    question: What locale-specific text does each treatment use?
  phrasing_ops: 6
  slug: rork-appstoreversionexperimenttreatments-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersionLocalizations API from Rork — 10 operation(s) for appstoreversionlocalizations.
  name: Rork App Store Version Localizations API
  phrasing_intents:
  - id: appStoreVersionLocalizations_createInstance
    intent: Create a version localization
    question: How do I create a localized version of an app version for a new language?
  - id: appStoreVersionLocalizations_getInstance
    intent: Get an app version localization
    question: What are the details of one app version localization?
  - id: appStoreVersionLocalizations_updateInstance
    intent: Update an app version localization
    question: Can I change the metadata of an existing app version localization?
  - id: appStoreVersionLocalizations_deleteInstance
    intent: Delete an app version localization
    question: How do I remove a localized version of an app version?
  - id: appStoreVersionLocalizations_appPreviewSets_getToManyRelationship
    intent: List preview set IDs for a version localization
    question: Which preview set IDs are linked to an app version localization?
  - id: appStoreVersionLocalizations_appPreviewSets_getToManyRelated
    intent: List preview sets for a version localization
    question: What preview sets are attached to an app version localization?
  - id: appStoreVersionLocalizations_appScreenshotSets_getToManyRelationship
    intent: List screenshot set IDs for a version localization
    question: Which screenshot set IDs are linked to an app version localization?
  - id: appStoreVersionLocalizations_appScreenshotSets_getToManyRelated
    intent: List screenshot sets for a version localization
    question: What screenshot sets are attached to an app version localization?
  phrasing_ops: 14
  slug: rork-appstoreversionlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersionPhasedReleases API from Rork — 2 operation(s) for appstoreversionphasedreleases.
  name: Rork App Store Version Phased Releases API
  phrasing_intents:
  - id: appStoreVersionPhasedReleases_createInstance
    intent: Create a phased rollout for an app version
    question: How do I roll out a new app version to a percentage of users?
  - id: appStoreVersionPhasedReleases_updateInstance
    intent: Update a phased release
    question: How do I change the rollout percentage of a phased release?
  - id: appStoreVersionPhasedReleases_deleteInstance
    intent: Delete a phased release
    question: How do I remove a phased rollout?
  phrasing_ops: 3
  slug: rork-appstoreversionphasedreleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersionPromotions API from Rork — 1 operation(s) for appstoreversionpromotions.
  name: Rork App Store Version Promotions API
  phrasing_intents:
  - id: appStoreVersionPromotions_createInstance
    intent: Promote an app version to a store
    question: How do I promote a new version of my app to the App Store?
  phrasing_ops: 1
  slug: rork-appstoreversionpromotions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersionReleaseRequests API from Rork — 1 operation(s) for appstoreversionreleaserequests.
  name: Rork App Store Version Release Requests API
  phrasing_intents:
  - id: appStoreVersionReleaseRequests_createInstance
    intent: Request a version release
    question: How do I request a new App Store version release?
  phrasing_ops: 1
  slug: rork-appstoreversionreleaserequests-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersions API from Rork — 26 operation(s) for appstoreversions.
  name: Rork App Store Versions API
  phrasing_intents:
  - id: appStoreVersions_createInstance
    intent: Create an app store version
    question: How do I create a new version of my app for the App Store?
  - id: appStoreVersions_getInstance
    intent: Get an app store version
    question: What are the details of a specific app store version?
  - id: appStoreVersions_updateInstance
    intent: Update an app store version
    question: How do I change the metadata of an existing app version?
  - id: appStoreVersions_deleteInstance
    intent: Delete an app store version
    question: How do I remove an old app store version?
  - id: appStoreVersions_alternativeDistributionPackage_getToOneRelationship
    intent: Get an app version's alternative package ID
    question: Which alternative distribution package is linked to an app version?
  - id: appStoreVersions_alternativeDistributionPackage_getToOneRelated
    intent: Get an app version's alternative package
    question: What alternative distribution package is attached to an app version?
  - id: appStoreVersions_appClipDefaultExperience_getToOneRelationship
    intent: Get an app version's app clip experience ID
    question: Which app clip default experience is linked to an app version?
  - id: appStoreVersions_appClipDefaultExperience_updateToOneRelationship
    intent: Link an app clip experience to an app version
    question: How do I attach an app clip experience to an app version?
  phrasing_ops: 30
  slug: rork-appstoreversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppStoreVersionSubmissions API from Rork — 1 operation(s) for appstoreversionsubmissions.
  name: Rork App Store Version Submissions API
  phrasing_intents:
  - id: appStoreVersionSubmissions_deleteInstance
    intent: Delete an App Store version submission
    question: How do I withdraw an App Store version submission before review?
  phrasing_ops: 1
  slug: rork-appstoreversionsubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The AppTags API from Rork — 3 operation(s) for apptags.
  name: Rork App Tags API
  phrasing_intents:
  - id: appTags_updateInstance
    intent: Update an app tag
    question: How do I change the name or settings of an app tag?
  - id: appTags_territories_getToManyRelationship
    intent: List territory IDs an app tag applies to
    question: Which territories is an app tag assigned to, by ID?
  - id: appTags_territories_getToManyRelated
    intent: List territories an app tag applies to
    question: What country or region names does an app tag cover?
  phrasing_ops: 3
  slug: rork-apptags-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BackgroundAssets API from Rork — 4 operation(s) for backgroundassets.
  name: Rork Background Assets API
  phrasing_intents:
  - id: backgroundAssets_createInstance
    intent: Create a background asset
    question: How do I upload a background image for an app?
  - id: backgroundAssets_getInstance
    intent: Get a background asset
    question: What are the details of a background asset?
  - id: backgroundAssets_updateInstance
    intent: Update a background asset
    question: How do I change an existing background asset?
  - id: backgroundAssets_versions_getToManyRelationship
    intent: List version IDs of a background asset
    question: Which version IDs belong to a background asset?
  - id: backgroundAssets_versions_getToManyRelated
    intent: List versions of a background asset
    question: What background asset versions exist for an app?
  phrasing_ops: 5
  slug: rork-backgroundassets-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BackgroundAssetUploadFiles API from Rork — 2 operation(s) for backgroundassetuploadfiles.
  name: Rork Background Asset Upload Files API
  phrasing_intents:
  - id: backgroundAssetUploadFiles_createInstance
    intent: Upload a background asset file
    question: How do I upload a background image file for an app?
  - id: backgroundAssetUploadFiles_getInstance
    intent: Get a background asset upload file
    question: What status does a background asset upload file have?
  - id: backgroundAssetUploadFiles_updateInstance
    intent: Update a background asset upload file
    question: Can I change the file of an existing background asset upload?
  phrasing_ops: 3
  slug: rork-backgroundassetuploadfiles-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BackgroundAssetVersionAppStoreReleases API from Rork — 1 operation(s) for backgroundassetversionappstorereleases.
  name: Rork Background Asset Version App Store Releases API
  phrasing_intents:
  - id: backgroundAssetVersionAppStoreReleases_getInstance
    intent: Get an app store release of a background asset version
    question: Which app store release is a background asset version part of?
  phrasing_ops: 1
  slug: rork-backgroundassetversionappstorereleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BackgroundAssetVersionExternalBetaReleases API from Rork — 1 operation(s) for backgroundassetversionexternalbetareleases.
  name: Rork Background Asset Version External Beta Releases API
  phrasing_intents:
  - id: backgroundAssetVersionExternalBetaReleases_getInstance
    intent: Get an external beta release of a background asset version
    question: Has the external beta release for a background asset version been approved?
  phrasing_ops: 1
  slug: rork-backgroundassetversionexternalbetareleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BackgroundAssetVersionInternalBetaReleases API from Rork — 1 operation(s) for backgroundassetversioninternalbetareleases.
  name: Rork Background Asset Version Internal Beta Releases API
  phrasing_intents:
  - id: backgroundAssetVersionInternalBetaReleases_getInstance
    intent: Get an internal beta release of a background asset version
    question: Has an internal beta release been created for a background asset version?
  phrasing_ops: 1
  slug: rork-backgroundassetversioninternalbetareleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BackgroundAssetVersions API from Rork — 4 operation(s) for backgroundassetversions.
  name: Rork Background Asset Versions API
  phrasing_intents:
  - id: backgroundAssetVersions_createInstance
    intent: Create a background asset version
    question: How do I create a background asset version for an app?
  - id: backgroundAssetVersions_getInstance
    intent: Get a background asset version
    question: What upload files are attached to a background asset version?
  - id: backgroundAssetVersions_backgroundAssetUploadFiles_getToManyRelationship
    intent: List upload file IDs for a background asset version
    question: Which upload file IDs belong to a background asset version?
  - id: backgroundAssetVersions_backgroundAssetUploadFiles_getToManyRelated
    intent: List upload files for a background asset version
    question: What upload files make up a background asset version?
  phrasing_ops: 4
  slug: rork-backgroundassetversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaAppClipInvocationLocalizations API from Rork — 2 operation(s) for betaappclipinvocationlocalizations.
  name: Rork Beta App Clip Invocation Localizations API
  phrasing_intents:
  - id: betaAppClipInvocationLocalizations_createInstance
    intent: Create a beta app clip invocation localization
    question: How do I add a localized description for a beta app clip invocation?
  - id: betaAppClipInvocationLocalizations_updateInstance
    intent: Update a beta app clip invocation localization
    question: How do I change the localized text of an invocation?
  - id: betaAppClipInvocationLocalizations_deleteInstance
    intent: Delete a beta app clip invocation localization
    question: How do I remove a localized invocation description?
  phrasing_ops: 3
  slug: rork-betaappclipinvocationlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaAppClipInvocations API from Rork — 2 operation(s) for betaappclipinvocations.
  name: Rork Beta App Clip Invocations API
  phrasing_intents:
  - id: betaAppClipInvocations_createInstance
    intent: Create a beta app clip invocation
    question: How do I record a user's invocation of my app clip in TestFlight?
  - id: betaAppClipInvocations_getInstance
    intent: Get a beta app clip invocation
    question: How do I look up one beta app clip invocation?
  - id: betaAppClipInvocations_updateInstance
    intent: Update a beta app clip invocation
    question: How do I update a beta app clip invocation?
  - id: betaAppClipInvocations_deleteInstance
    intent: Delete a beta app clip invocation
    question: How do I delete a beta app clip invocation?
  phrasing_ops: 4
  slug: rork-betaappclipinvocations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaAppLocalizations API from Rork — 4 operation(s) for betaapplocalizations.
  name: Rork Beta App Localizations API
  phrasing_intents:
  - id: betaAppLocalizations_getCollection
    intent: List beta app localizations
    question: Which languages are available for my app's beta localization?
  - id: betaAppLocalizations_createInstance
    intent: Create a beta app localization
    question: How do I add a localized description to my app's beta?
  - id: betaAppLocalizations_getInstance
    intent: Get a beta app localization
    question: What locale and status does a specific beta localization have?
  - id: betaAppLocalizations_updateInstance
    intent: Update a beta app localization
    question: Can I change the description of an existing beta localization?
  - id: betaAppLocalizations_deleteInstance
    intent: Delete a beta app localization
    question: Can I remove a beta localization I no longer need?
  - id: betaAppLocalizations_app_getToOneRelationship
    intent: Get the app ID of a beta localization
    question: Which app ID does a beta localization belong to?
  - id: betaAppLocalizations_app_getToOneRelated
    intent: Get the full app record for a beta localization
    question: Which app does a given beta localization belong to, with its details?
  phrasing_ops: 7
  slug: rork-betaapplocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaAppReviewDetails API from Rork — 4 operation(s) for betaappreviewdetails.
  name: Rork Beta App Review Details API
  phrasing_intents:
  - id: betaAppReviewDetails_getCollection
    intent: List beta review details for an app
    question: What review details have been set up for a beta version of my app?
  - id: betaAppReviewDetails_getInstance
    intent: Get one beta review detail record
    question: What review notes and contact details are on file for a beta review?
  - id: betaAppReviewDetails_updateInstance
    intent: Update beta review details
    question: How do I change the review notes or contact email on a beta review?
  - id: betaAppReviewDetails_app_getToOneRelationship
    intent: Get the app ID behind beta review details
    question: Which app ID is a beta review detail linked to?
  - id: betaAppReviewDetails_app_getToOneRelated
    intent: Get the app for beta review details
    question: What app record is a beta review detail attached to?
  phrasing_ops: 5
  slug: rork-betaappreviewdetails-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaAppReviewSubmissions API from Rork — 4 operation(s) for betaappreviewsubmissions.
  name: Rork Beta App Review Submissions API
  phrasing_intents:
  - id: betaAppReviewSubmissions_getCollection
    intent: List beta review submissions for a build
    question: Which builds are currently under beta review?
  - id: betaAppReviewSubmissions_createInstance
    intent: Submit a build for beta review
    question: How do I send a new build to testers for beta review?
  - id: betaAppReviewSubmissions_getInstance
    intent: Get a beta review submission
    question: What is the current state of a beta review submission?
  - id: betaAppReviewSubmissions_build_getToOneRelationship
    intent: Get the build ID behind a beta review submission
    question: Which build ID is a beta review submission tied to?
  - id: betaAppReviewSubmissions_build_getToOneRelated
    intent: Get the build a beta review submission was submitted with
    question: Which build was my beta review submission submitted against?
  phrasing_ops: 5
  slug: rork-betaappreviewsubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaBuildLocalizations API from Rork — 4 operation(s) for betabuildlocalizations.
  name: Rork Beta Build Localizations API
  phrasing_intents:
  - id: betaBuildLocalizations_getCollection
    intent: List beta build localizations
    question: Which languages have localized beta builds?
  - id: betaBuildLocalizations_createInstance
    intent: Localize a beta build
    question: How do I add a localized version of a beta build?
  - id: betaBuildLocalizations_getInstance
    intent: Get a beta build localization
    question: What language and status does a beta build localization have?
  - id: betaBuildLocalizations_updateInstance
    intent: Update a beta build localization
    question: Can I change the language of an existing beta build localization?
  - id: betaBuildLocalizations_deleteInstance
    intent: Delete a beta build localization
    question: Can I remove a localized beta build?
  - id: betaBuildLocalizations_build_getToOneRelationship
    intent: Get the build ID behind a localization
    question: Which build ID is behind a beta build localization?
  - id: betaBuildLocalizations_build_getToOneRelated
    intent: Get the localized build
    question: What does the localized build look like for a beta build localization?
  phrasing_ops: 7
  slug: rork-betabuildlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaCrashLogs API from Rork — 1 operation(s) for betacrashlogs.
  name: Rork Beta Crash Logs API
  phrasing_intents:
  - id: betaCrashLogs_getInstance
    intent: Get a beta crash log
    question: Can I fetch the crash logs for a specific beta build?
  phrasing_ops: 1
  slug: rork-betacrashlogs-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaFeedbackCrashSubmissions API from Rork — 3 operation(s) for betafeedbackcrashsubmissions.
  name: Rork Beta Feedback Crash Submissions API
  phrasing_intents:
  - id: betaFeedbackCrashSubmissions_getInstance
    intent: Get a beta crash submission
    question: How do I read a crash report submitted by a tester?
  - id: betaFeedbackCrashSubmissions_deleteInstance
    intent: Delete a beta crash submission
    question: How do I remove a crash report from beta feedback?
  - id: betaFeedbackCrashSubmissions_crashLog_getToOneRelationship
    intent: Get a crash submission's crash log link
    question: Which crash log is attached to a crash submission?
  - id: betaFeedbackCrashSubmissions_crashLog_getToOneRelated
    intent: Download a crash submission's crash log
    question: How do I download the crash log attached to a crash report?
  phrasing_ops: 4
  slug: rork-betafeedbackcrashsubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaFeedbackScreenshotSubmissions API from Rork — 1 operation(s) for betafeedbackscreenshotsubmissions.
  name: Rork Beta Feedback Screenshot Submissions API
  phrasing_intents:
  - id: betaFeedbackScreenshotSubmissions_getInstance
    intent: Get a beta feedback screenshot submission
    question: How do I see a beta tester's screenshot submission?
  - id: betaFeedbackScreenshotSubmissions_deleteInstance
    intent: Delete a beta feedback screenshot submission
    question: How do I remove a beta tester's screenshot submission?
  phrasing_ops: 2
  slug: rork-betafeedbackscreenshotsubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaGroups API from Rork — 14 operation(s) for betagroups.
  name: Rork Beta Groups API
  phrasing_intents:
  - id: betaGroups_getCollection
    intent: List beta test groups
    question: Which internal beta groups have public links enabled?
  - id: betaGroups_createInstance
    intent: Create a beta group
    question: How do I create a new internal beta group?
  - id: betaGroups_getInstance
    intent: Get a beta group
    question: What builds and testers are in a given beta group?
  - id: betaGroups_updateInstance
    intent: Update a beta group
    question: Can I change the builds in an existing beta group?
  - id: betaGroups_deleteInstance
    intent: Delete a beta group
    question: How do I delete a beta group?
  - id: betaGroups_app_getToOneRelationship
    intent: Get a beta group's app ID
    question: Which app ID is a beta group attached to?
  - id: betaGroups_app_getToOneRelated
    intent: Get a beta group's app
    question: What app details are attached to a beta group?
  - id: betaGroups_betaRecruitmentCriteria_getToOneRelationship
    intent: Get a beta group's recruitment criteria ID
    question: Which recruitment criteria ID does a beta group use?
  phrasing_ops: 21
  slug: rork-betagroups-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaLicenseAgreements API from Rork — 4 operation(s) for betalicenseagreements.
  name: Rork Beta License Agreements API
  phrasing_intents:
  - id: betaLicenseAgreements_getCollection
    intent: List beta license agreements
    question: Which apps have beta license agreements?
  - id: betaLicenseAgreements_getInstance
    intent: Get a beta license agreement
    question: What does a specific beta license agreement contain?
  - id: betaLicenseAgreements_updateInstance
    intent: Update a beta license agreement
    question: Can I change the terms of an existing beta license agreement?
  - id: betaLicenseAgreements_app_getToOneRelationship
    intent: Get the app ID behind a beta license agreement
    question: Which app ID is a beta license agreement tied to?
  - id: betaLicenseAgreements_app_getToOneRelated
    intent: Get full app details for a beta license agreement
    question: What are the full app details behind a given beta license agreement?
  phrasing_ops: 5
  slug: rork-betalicenseagreements-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaRecruitmentCriteria API from Rork — 2 operation(s) for betarecruitmentcriteria.
  name: Rork Beta Recruitment Criteria API
  phrasing_intents:
  - id: betaRecruitmentCriteria_createInstance
    intent: Create a beta recruitment criterion
    question: How do I define a new set of criteria for recruiting beta testers?
  - id: betaRecruitmentCriteria_updateInstance
    intent: Update a beta recruitment criterion
    question: How do I change a criterion used to recruit testers?
  - id: betaRecruitmentCriteria_deleteInstance
    intent: Delete a beta recruitment criterion
    question: How do I remove a beta recruitment criterion?
  phrasing_ops: 3
  slug: rork-betarecruitmentcriteria-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaRecruitmentCriterionOptions API from Rork — 1 operation(s) for betarecruitmentcriterionoptions.
  name: Rork Beta Recruitment Criterion Options API
  phrasing_intents:
  - id: betaRecruitmentCriterionOptions_getCollection
    intent: List beta recruitment criterion options
    question: What options can I choose from when recruiting beta testers?
  phrasing_ops: 1
  slug: rork-betarecruitmentcriterionoptions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BetaTesterInvitations API from Rork — 1 operation(s) for betatesterinvitations.
  name: Rork Beta Tester Invitations API
  phrasing_intents:
  - id: betaTesterInvitations_createInstance
    intent: Invite a beta tester to a build
    question: How do I invite a tester to a specific build?
  phrasing_ops: 1
  slug: rork-betatesterinvitations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BuildBetaDetails API from Rork — 4 operation(s) for buildbetadetails.
  name: Rork Build Beta Details API
  phrasing_intents:
  - id: buildBetaDetails_getCollection
    intent: List beta test details
    question: Which builds are in a beta test?
  - id: buildBetaDetails_getInstance
    intent: Get a beta test detail
    question: What are the details of one beta test?
  - id: buildBetaDetails_updateInstance
    intent: Update a beta test detail
    question: Can I update the details of a beta test?
  - id: buildBetaDetails_build_getToOneRelationship
    intent: Get the build behind a beta detail
    question: Which build does a beta detail point to?
  - id: buildBetaDetails_build_getToOneRelated
    intent: Get the build behind a beta detail
    question: What build is a beta detail attached to?
  phrasing_ops: 5
  slug: rork-buildbetadetails-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BuildBetaNotifications API from Rork — 1 operation(s) for buildbetanotifications.
  name: Rork Build Beta Notifications API
  phrasing_intents:
  - id: buildBetaNotifications_createInstance
    intent: Notify on a build beta
    question: How do I get notified when a build beta is ready?
  phrasing_ops: 1
  slug: rork-buildbetanotifications-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BuildBundles API from Rork — 8 operation(s) for buildbundles.
  name: Rork Build Bundles API
  phrasing_intents:
  - id: buildBundles_appClipDomainCacheStatus_getToOneRelationship
    intent: Get the app clip domain cache status link
    question: Which app clip domain cache status link belongs to a build bundle?
  - id: buildBundles_appClipDomainCacheStatus_getToOneRelated
    intent: Check an app clip domain cache status
    question: Has the app clip domain cache for a build passed its verification check?
  - id: buildBundles_appClipDomainDebugStatus_getToOneRelationship
    intent: Get the app clip domain debug status link
    question: Which app clip domain debug status link belongs to a build bundle?
  - id: buildBundles_appClipDomainDebugStatus_getToOneRelated
    intent: Check an app clip domain debug status
    question: Is the debug version of a build's app clip domain ready?
  - id: buildBundles_betaAppClipInvocations_getToManyRelationship
    intent: Get the beta app clip invocation links
    question: Which beta app clip invocation links belong to a build bundle?
  - id: buildBundles_betaAppClipInvocations_getToManyRelated
    intent: Get the beta app clip invocations
    question: Which beta app clip invocations were made for a build bundle?
  - id: buildBundles_buildBundleFileSizes_getToManyRelationship
    intent: Get the build bundle file size links
    question: Which build bundle file size links belong to a build bundle?
  - id: buildBundles_buildBundleFileSizes_getToManyRelated
    intent: Get the build bundle file sizes
    question: How big are the files in a build bundle?
  phrasing_ops: 8
  slug: rork-buildbundles-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Builds API from Rork — 25 operation(s) for builds.
  name: Rork Builds API
  phrasing_intents:
  - id: builds_getCollection
    intent: List app store builds
    question: Which builds are waiting for review in App Store Connect?
  - id: builds_getInstance
    intent: Get an app store build
    question: What is the processing state of one build?
  - id: builds_updateInstance
    intent: Update an app store build
    question: Can I change the processing state of a build?
  - id: builds_app_getToOneRelationship
    intent: Get a build's app relationship
    question: Which app does a build belong to?
  - id: builds_app_getToOneRelated
    intent: Get a build's app
    question: What is the app name and bundle ID for a build?
  - id: builds_appEncryptionDeclaration_getToOneRelationship
    intent: Get a build's encryption declaration relationship
    question: Which encryption declaration does a build reference?
  - id: builds_appEncryptionDeclaration_updateToOneRelationship
    intent: Link a build to an encryption declaration
    question: How do I attach an encryption declaration to a build?
  - id: builds_appEncryptionDeclaration_getToOneRelated
    intent: Get a build's encryption declaration
    question: What encryption declaration is attached to a build?
  phrasing_ops: 30
  slug: rork-builds-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BuildUploadFiles API from Rork — 2 operation(s) for builduploadfiles.
  name: Rork Build Upload Files API
  phrasing_intents:
  - id: buildUploadFiles_createInstance
    intent: Upload a file for a build
    question: How do I upload a file for an App Store Connect build?
  - id: buildUploadFiles_getInstance
    intent: Get a build upload file
    question: What file was uploaded for a build?
  - id: buildUploadFiles_updateInstance
    intent: Update a build upload file
    question: Can I change a file already uploaded for a build?
  phrasing_ops: 3
  slug: rork-builduploadfiles-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BuildUploads API from Rork — 4 operation(s) for builduploads.
  name: Rork Build Uploads API
  phrasing_intents:
  - id: buildUploads_createInstance
    intent: Upload an app build for processing
    question: How do I upload a new build so App Store Connect can process it?
  - id: buildUploads_getInstance
    intent: Get a build upload record
    question: What status is a build upload in, and which files does it include?
  - id: buildUploads_deleteInstance
    intent: Delete a build upload
    question: Can I remove a build upload I no longer need?
  - id: buildUploads_buildUploadFiles_getToManyRelationship
    intent: List IDs of files in a build upload
    question: Which file IDs are attached to a build upload?
  - id: buildUploads_buildUploadFiles_getToManyRelated
    intent: List files in a build upload
    question: What files are attached to a build upload?
  phrasing_ops: 5
  slug: rork-builduploads-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BundleIdCapabilities API from Rork — 2 operation(s) for bundleidcapabilities.
  name: Rork Bundle ID Capabilities API
  phrasing_intents:
  - id: bundleIdCapabilities_createInstance
    intent: Enable a capability on a bundle ID
    question: How do I turn on push notifications for an app's bundle ID?
  - id: bundleIdCapabilities_updateInstance
    intent: Update a bundle ID capability
    question: How do I change the settings of a capability on a bundle ID?
  - id: bundleIdCapabilities_deleteInstance
    intent: Remove a capability from a bundle ID
    question: How do I remove a capability from a bundle ID?
  phrasing_ops: 3
  slug: rork-bundleidcapabilities-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The BundleIds API from Rork — 8 operation(s) for bundleids.
  name: Rork Bundle IDs API
  phrasing_intents:
  - id: bundleIds_getCollection
    intent: List bundle IDs
    question: Which bundle IDs do I have registered for my apps?
  - id: bundleIds_createInstance
    intent: Create a bundle ID
    question: How do I register a new bundle ID for an app?
  - id: bundleIds_getInstance
    intent: Get a bundle ID
    question: What are the details of one bundle ID?
  - id: bundleIds_updateInstance
    intent: Update a bundle ID
    question: Can I change the details of an existing bundle ID?
  - id: bundleIds_deleteInstance
    intent: Delete a bundle ID
    question: How do I remove a bundle ID I no longer use?
  - id: bundleIds_app_getToOneRelationship
    intent: Get the app a bundle ID belongs to
    question: Which app is a given bundle ID registered for?
  - id: bundleIds_app_getToOneRelated
    intent: Get the app a bundle ID belongs to
    question: Which app is a given bundle ID registered to?
  - id: bundleIds_bundleIdCapabilities_getToManyRelationship
    intent: List capability IDs linked to a bundle ID
    question: Which capability IDs are attached to a bundle ID?
  phrasing_ops: 11
  slug: rork-bundleids-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Certificates API from Rork — 4 operation(s) for certificates.
  name: Rork Certificates API
  phrasing_intents:
  - id: certificates_getCollection
    intent: List push certificates
    question: Which push certificates are registered for my pass type?
  - id: certificates_createInstance
    intent: Create a push certificate
    question: How do I register a new push certificate for pass type push notifications?
  - id: certificates_getInstance
    intent: Get a push certificate
    question: What type and serial number does a given push certificate have?
  - id: certificates_updateInstance
    intent: Update a push certificate
    question: Can I rotate the push certificate on a pass type?
  - id: certificates_deleteInstance
    intent: Delete a push certificate
    question: How do I remove a push certificate I no longer use?
  - id: certificates_passTypeId_getToOneRelationship
    intent: Get the pass type ID of a certificate
    question: Which pass type ID does a push certificate belong to?
  - id: certificates_passTypeId_getToOneRelated
    intent: Get the pass type of a certificate
    question: What pass type is a push certificate registered for?
  phrasing_ops: 7
  slug: rork-certificates-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiArtifacts API from Rork — 1 operation(s) for ciartifacts.
  name: Rork Ci Artifacts API
  phrasing_intents:
  - id: ciArtifacts_getInstance
    intent: Get an Xcode Cloud build artifact
    question: How do I download an Xcode Cloud build artifact?
  phrasing_ops: 1
  slug: rork-ciartifacts-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiBuildActions API from Rork — 9 operation(s) for cibuildactions.
  name: Rork Ci Build Actions API
  phrasing_intents:
  - id: ciBuildActions_getInstance
    intent: Get a CI build action
    question: What does a specific CI build action record contain?
  - id: ciBuildActions_artifacts_getToManyRelationship
    intent: List artifact IDs for a build action
    question: Which artifact IDs are attached to a build action?
  - id: ciBuildActions_artifacts_getToManyRelated
    intent: List artifacts attached to a build action
    question: What artifacts were produced by a CI build action?
  - id: ciBuildActions_buildRun_getToOneRelationship
    intent: Get the build run ID for a build action
    question: Which build run ID is linked to a CI build action?
  - id: ciBuildActions_buildRun_getToOneRelated
    intent: Get the build run for a build action
    question: How do I get the test run details triggered by a build action?
  - id: ciBuildActions_issues_getToManyRelationship
    intent: List issue IDs for a build action
    question: Which issue IDs are linked to a CI build action?
  - id: ciBuildActions_issues_getToManyRelated
    intent: List issues for a build action
    question: What issues were found during a CI build action?
  - id: ciBuildActions_testResults_getToManyRelationship
    intent: List test result IDs for a build action
    question: Which test result IDs are attached to a CI build action?
  phrasing_ops: 9
  slug: rork-cibuildactions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiBuildRuns API from Rork — 6 operation(s) for cibuildruns.
  name: Rork Ci Build Runs API
  phrasing_intents:
  - id: ciBuildRuns_createInstance
    intent: Start a new Xcode Cloud build run
    question: How do I kick off a new Xcode Cloud build run?
  - id: ciBuildRuns_getInstance
    intent: Get an Xcode Cloud build run
    question: What is the status of a particular Xcode Cloud build run?
  - id: ciBuildRuns_actions_getToManyRelationship
    intent: List IDs of actions for a build run
    question: Which build actions belong to a build run, without their full records?
  - id: ciBuildRuns_actions_getToManyRelated
    intent: List actions for a build run
    question: What actions ran as part of a build run?
  - id: ciBuildRuns_builds_getToManyRelationship
    intent: List IDs of builds for a build run
    question: Which build IDs were produced by a build run?
  - id: ciBuildRuns_builds_getToManyRelated
    intent: List builds for a build run
    question: Which builds were created by a build run?
  phrasing_ops: 6
  slug: rork-cibuildruns-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiIssues API from Rork — 1 operation(s) for ciissues.
  name: Rork Ci Issues API
  phrasing_intents:
  - id: ciIssues_getInstance
    intent: Get a CI issue
    question: What's the status of a specific CI issue?
  phrasing_ops: 1
  slug: rork-ciissues-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiMacOsVersions API from Rork — 4 operation(s) for cimacosversions.
  name: Rork Ci Mac Os Versions API
  phrasing_intents:
  - id: ciMacOsVersions_getCollection
    intent: List Xcode version compatibility for macOS
    question: Which Xcode versions can I use with each macOS version for Xcode Cloud?
  - id: ciMacOsVersions_getInstance
    intent: Get one macOS compatibility entry
    question: Which macOS version does a given Xcode version compatibility entry describe?
  - id: ciMacOsVersions_xcodeVersions_getToManyRelationship
    intent: List Xcode version IDs for a macOS compatibility entry
    question: Which Xcode version IDs are linked to a macOS compatibility entry?
  - id: ciMacOsVersions_xcodeVersions_getToManyRelated
    intent: List Xcode versions for a macOS compatibility entry
    question: What Xcode versions can I use with a given macOS version?
  phrasing_ops: 4
  slug: rork-cimacosversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiProducts API from Rork — 12 operation(s) for ciproducts.
  name: Rork Ci Products API
  phrasing_intents:
  - id: ciProducts_getCollection
    intent: List continuous integration products
    question: Which continuous integration products are set up in my account?
  - id: ciProducts_getInstance
    intent: Get a continuous integration product
    question: What are the details of one continuous integration product?
  - id: ciProducts_deleteInstance
    intent: Delete a continuous integration product
    question: How do I delete a continuous integration product?
  - id: ciProducts_additionalRepositories_getToManyRelationship
    intent: List IDs of additional repositories for a CI product
    question: Which additional repositories are linked to a continuous integration product?
  - id: ciProducts_additionalRepositories_getToManyRelated
    intent: List additional repositories for a CI product
    question: What additional source control repositories are attached to a CI product?
  - id: ciProducts_app_getToOneRelationship
    intent: Get the app ID linked to a CI product
    question: Which app is a continuous integration product tied to?
  - id: ciProducts_app_getToOneRelated
    intent: Get the app behind a CI product
    question: What app does a continuous integration product belong to?
  - id: ciProducts_buildRuns_getToManyRelationship
    intent: List IDs of build runs for a CI product
    question: Which build runs have been run on a continuous integration product?
  phrasing_ops: 13
  slug: rork-ciproducts-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiTestResults API from Rork — 1 operation(s) for citestresults.
  name: Rork Ci Test Results API
  phrasing_intents:
  - id: ciTestResults_getInstance
    intent: Get a CI test result
    question: How do I fetch the result of a specific test run?
  phrasing_ops: 1
  slug: rork-citestresults-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiWorkflows API from Rork — 6 operation(s) for ciworkflows.
  name: Rork Ci Workflows API
  phrasing_intents:
  - id: ciWorkflows_createInstance
    intent: Create an Xcode Cloud workflow
    question: How do I create an Xcode Cloud workflow to build my app?
  - id: ciWorkflows_getInstance
    intent: Get an Xcode Cloud workflow
    question: What Xcode Cloud workflow is configured for a product?
  - id: ciWorkflows_updateInstance
    intent: Update an Xcode Cloud workflow
    question: Can I change the product or repository on an existing Xcode Cloud workflow?
  - id: ciWorkflows_deleteInstance
    intent: Delete an Xcode Cloud workflow
    question: How do I delete an Xcode Cloud workflow?
  - id: ciWorkflows_buildRuns_getToManyRelationship
    intent: List build run IDs for a workflow
    question: Which build run IDs belong to an Xcode Cloud workflow?
  - id: ciWorkflows_buildRuns_getToManyRelated
    intent: List builds run by a workflow
    question: Which builds did an Xcode Cloud workflow run?
  - id: ciWorkflows_repository_getToOneRelationship
    intent: Get the repository ID of a workflow
    question: Which repository ID is an Xcode Cloud workflow linked to?
  - id: ciWorkflows_repository_getToOneRelated
    intent: Get the repository tied to a CiWorkflow
    question: Which code repository is a particular ci workflow tied to?
  phrasing_ops: 8
  slug: rork-ciworkflows-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CiXcodeVersions API from Rork — 4 operation(s) for cixcodeversions.
  name: Rork Ci Xcode Versions API
  phrasing_intents:
  - id: ciXcodeVersions_getCollection
    intent: List Xcode versions for the cloud
    question: Which Xcode versions can I use in Xcode Cloud?
  - id: ciXcodeVersions_getInstance
    intent: Get one Xcode version
    question: What is the latest Xcode version available?
  - id: ciXcodeVersions_macOsVersions_getToManyRelationship
    intent: List Xcode version IDs for macOS versions
    question: Which macOS versions can a given Xcode version run?
  - id: ciXcodeVersions_macOsVersions_getToManyRelated
    intent: List macOS versions an Xcode version supports
    question: What macOS versions does a particular Xcode version support?
  phrasing_ops: 4
  slug: rork-cixcodeversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CustomerReviewResponses API from Rork — 2 operation(s) for customerreviewresponses.
  name: Rork Customer Review Responses API
  phrasing_intents:
  - id: customerReviewResponses_createInstance
    intent: Respond to a customer review
    question: How do I reply to a customer's review on the App Store?
  - id: customerReviewResponses_getInstance
    intent: Get a customer review response
    question: What did I write in a customer review response?
  - id: customerReviewResponses_deleteInstance
    intent: Delete a customer review response
    question: Can I delete a review response I posted?
  phrasing_ops: 3
  slug: rork-customerreviewresponses-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The CustomerReviews API from Rork — 3 operation(s) for customerreviews.
  name: Rork Customer Reviews API
  phrasing_intents:
  - id: customerReviews_getInstance
    intent: Get a customer review
    question: How do I read a customer review left on my app?
  - id: customerReviews_response_getToOneRelationship
    intent: Get the response link for a review
    question: Where is the link to the response on a customer review?
  - id: customerReviews_response_getToOneRelated
    intent: Get the response on a customer review
    question: How do I read the developer's response to a customer review?
  phrasing_ops: 3
  slug: rork-customerreviews-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Devices API from Rork — 2 operation(s) for devices.
  name: Rork Devices API
  phrasing_intents:
  - id: devices_getCollection
    intent: List devices
    question: Which devices are registered for my App Store Connect account?
  - id: devices_createInstance
    intent: Register a device
    question: How do I register a new device for ad hoc distribution?
  - id: devices_getInstance
    intent: Get a device
    question: What are the details of one registered device?
  - id: devices_updateInstance
    intent: Update a device
    question: Can I change the name or status of a registered device?
  phrasing_ops: 4
  slug: rork-devices-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The DiagnosticSignatures API from Rork — 1 operation(s) for diagnosticsignatures.
  name: Rork Diagnostic Signatures API
  phrasing_intents:
  - id: diagnosticSignatures_logs_getToManyRelated
    intent: List logs for a diagnostic signature
    question: Where can I see the logs attached to a diagnostic signature?
  phrasing_ops: 1
  slug: rork-diagnosticsignatures-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The EndAppAvailabilityPreOrders API from Rork — 1 operation(s) for endappavailabilitypreorders.
  name: Rork End App Availability Pre Orders API
  phrasing_intents:
  - id: endAppAvailabilityPreOrders_createInstance
    intent: End pre-orders for app availability
    question: How do I end pre-orders for an app's availability?
  phrasing_ops: 1
  slug: rork-endappavailabilitypreorders-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The EndUserLicenseAgreements API from Rork — 4 operation(s) for enduserlicenseagreements.
  name: Rork End User License Agreements API
  phrasing_intents:
  - id: endUserLicenseAgreements_createInstance
    intent: Create an end user license agreement
    question: How do I add a new EULA to an app?
  - id: endUserLicenseAgreements_getInstance
    intent: Get an end user license agreement
    question: What territories does an app's EULA cover?
  - id: endUserLicenseAgreements_updateInstance
    intent: Update an end user license agreement
    question: Can I change the text of an existing EULA?
  - id: endUserLicenseAgreements_deleteInstance
    intent: Delete an end user license agreement
    question: Can I remove an EULA from an app?
  - id: endUserLicenseAgreements_territories_getToManyRelationship
    intent: List territory IDs on an EULA
    question: Which territory IDs are attached to an EULA?
  - id: endUserLicenseAgreements_territories_getToManyRelated
    intent: List territories covered by an EULA
    question: Which countries does an app's EULA apply to?
  phrasing_ops: 6
  slug: rork-enduserlicenseagreements-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The FinanceReports API from Rork — 1 operation(s) for financereports.
  name: Rork Finance Reports API
  phrasing_intents:
  - id: financeReports_getCollection
    intent: Get a finance report for a region
    question: Can I pull the finance report for a region on a specific date?
  phrasing_ops: 1
  slug: rork-financereports-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterAchievementImages API from Rork — 4 operation(s) for gamecenterachievementimages.
  name: Rork Game Center Achievement Images API
  phrasing_intents:
  - id: gameCenterAchievementImages_createInstance
    intent: Create a Game Center achievement image (v1)
    question: How do I upload an image for a Game Center achievement with the v1 API?
  - id: gameCenterAchievementImages_getInstance
    intent: Get a Game Center achievement image (v1)
    question: How do I fetch one Game Center achievement image with the v1 API?
  - id: gameCenterAchievementImages_updateInstance
    intent: Update a Game Center achievement image (v1)
    question: How do I change an existing Game Center achievement image with the v1 API?
  - id: gameCenterAchievementImages_deleteInstance
    intent: Delete a Game Center achievement image (v1)
    question: How do I remove an achievement image with the v1 API?
  - id: gameCenterAchievementImagesV2_createInstance
    intent: Create a Game Center achievement image (v2)
    question: How do I upload an image for a Game Center achievement with the v2 API?
  - id: gameCenterAchievementImagesV2_getInstance
    intent: Get a Game Center achievement image (v2)
    question: How do I fetch one Game Center achievement image with the v2 API?
  - id: gameCenterAchievementImagesV2_updateInstance
    intent: Update a Game Center achievement image (v2)
    question: How do I change an existing Game Center achievement image with the v2 API?
  - id: gameCenterAchievementImagesV2_deleteInstance
    intent: Delete a Game Center achievement image (v2)
    question: How do I remove an achievement image with the v2 API?
  phrasing_ops: 8
  slug: rork-gamecenterachievementimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterAchievementLocalizations API from Rork — 10 operation(s) for gamecenterachievementlocalizations.
  name: Rork Game Center Achievement Localizations API
  phrasing_intents:
  - id: gameCenterAchievementLocalizationsV2_createInstance
    intent: Create a Game Center achievement localization (v2)
    question: How do I add a localized name and description for a Game Center achievement in the v2 API?
  - id: gameCenterAchievementLocalizationsV2_getInstance
    intent: Get a Game Center achievement localization (v2)
    question: How do I read one localized achievement description from the v2 API?
  - id: gameCenterAchievementLocalizationsV2_updateInstance
    intent: Update a Game Center achievement localization (v2)
    question: How do I change the localized name of a Game Center achievement with the v2 API?
  - id: gameCenterAchievementLocalizationsV2_deleteInstance
    intent: Delete a Game Center achievement localization (v2)
    question: How do I remove a localized achievement description in the v2 API?
  - id: gameCenterAchievementLocalizations_createInstance
    intent: Create a Game Center achievement localization (v1)
    question: How do I create a localized achievement description in the v1 API?
  - id: gameCenterAchievementLocalizations_getInstance
    intent: Get a Game Center achievement localization (v1)
    question: How do I read one localized achievement description from the v1 API?
  - id: gameCenterAchievementLocalizations_updateInstance
    intent: Update a Game Center achievement localization (v1)
    question: How do I change the localized name of a Game Center achievement with the v1 API?
  - id: gameCenterAchievementLocalizations_deleteInstance
    intent: Delete a Game Center achievement localization (v1)
    question: How do I remove a localized achievement description in the v1 API?
  phrasing_ops: 14
  slug: rork-gamecenterachievementlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterAchievementReleases API from Rork — 2 operation(s) for gamecenterachievementreleases.
  name: Rork Game Center Achievement Releases API
  phrasing_intents:
  - id: gameCenterAchievementReleases_createInstance
    intent: Release a Game Center achievement
    question: How do I release a new achievement to Game Center?
  - id: gameCenterAchievementReleases_getInstance
    intent: Get a Game Center achievement release
    question: What achievements are in a particular achievement release?
  - id: gameCenterAchievementReleases_deleteInstance
    intent: Delete a Game Center achievement release
    question: Can I delete an achievement release I no longer need?
  phrasing_ops: 3
  slug: rork-gamecenterachievementreleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterAchievements API from Rork — 14 operation(s) for gamecenterachievements.
  name: Rork Game Center Achievements API
  phrasing_intents:
  - id: gameCenterAchievementsV2_createInstance
    intent: Create a Game Center achievement (v2)
    question: How do I create a new Game Center achievement with the v2 API?
  - id: gameCenterAchievementsV2_getInstance
    intent: Get a Game Center achievement (v2)
    question: What are the details of a v2 Game Center achievement?
  - id: gameCenterAchievementsV2_updateInstance
    intent: Update a Game Center achievement (v2)
    question: How do I edit an existing v2 Game Center achievement?
  - id: gameCenterAchievementsV2_deleteInstance
    intent: Delete a Game Center achievement (v2)
    question: How do I delete a v2 Game Center achievement?
  - id: gameCenterAchievements_createInstance
    intent: Create a Game Center achievement (v1)
    question: How do I create a Game Center achievement with the v1 API?
  - id: gameCenterAchievements_getInstance
    intent: Get a Game Center achievement (v1)
    question: What are the details of a v1 Game Center achievement?
  - id: gameCenterAchievements_updateInstance
    intent: Update a Game Center achievement (v1)
    question: How do I edit an existing v1 Game Center achievement?
  - id: gameCenterAchievements_deleteInstance
    intent: Delete a Game Center achievement (v1)
    question: How do I delete a v1 Game Center achievement?
  phrasing_ops: 19
  slug: rork-gamecenterachievements-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterAchievementVersions API from Rork — 4 operation(s) for gamecenterachievementversions.
  name: Rork Game Center Achievement Versions API
  phrasing_intents:
  - id: gameCenterAchievementVersionsV2_createInstance
    intent: Create a Game Center achievement version
    question: How do I create a new version of a Game Center achievement?
  - id: gameCenterAchievementVersionsV2_getInstance
    intent: Get a Game Center achievement version
    question: What is the current version number of a Game Center achievement?
  - id: gameCenterAchievementVersionsV2_localizations_getToManyRelationship
    intent: List localization IDs for an achievement version
    question: Which localization IDs are attached to a Game Center achievement version?
  - id: gameCenterAchievementVersionsV2_localizations_getToManyRelated
    intent: Get localized strings for an achievement version
    question: How do I get the translated strings for a Game Center achievement version?
  phrasing_ops: 4
  slug: rork-gamecenterachievementversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterActivities API from Rork — 8 operation(s) for gamecenteractivities.
  name: Rork Game Center Activities API
  phrasing_intents:
  - id: gameCenterActivities_createInstance
    intent: Create a Game Center activity
    question: How do I create a new Game Center activity for a game?
  - id: gameCenterActivities_getInstance
    intent: Get a Game Center activity
    question: What are the details of a Game Center activity?
  - id: gameCenterActivities_updateInstance
    intent: Update a Game Center activity
    question: How do I update an existing Game Center activity?
  - id: gameCenterActivities_deleteInstance
    intent: Delete a Game Center activity
    question: How do I delete a Game Center activity?
  - id: gameCenterActivities_achievements_createToManyRelationship
    intent: Add achievements to a Game Center activity
    question: How do I add achievements to a Game Center activity?
  - id: gameCenterActivities_achievements_deleteToManyRelationship
    intent: Remove achievements from a Game Center activity
    question: How do I detach achievements from a Game Center activity?
  - id: gameCenterActivities_achievementsV2_createToManyRelationship
    intent: Add achievements V2 to a Game Center activity
    question: How do I add achievements V2 to a Game Center activity?
  - id: gameCenterActivities_achievementsV2_deleteToManyRelationship
    intent: Remove achievements V2 from a Game Center activity
    question: How do I detach achievements V2 from a Game Center activity?
  phrasing_ops: 14
  slug: rork-gamecenteractivities-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterActivityImages API from Rork — 2 operation(s) for gamecenteractivityimages.
  name: Rork Game Center Activity Images API
  phrasing_intents:
  - id: gameCenterActivityImages_createInstance
    intent: Create a Game Center activity image
    question: How do I upload an image for a Game Center activity?
  - id: gameCenterActivityImages_getInstance
    intent: Get a Game Center activity image
    question: What does a Game Center activity image record contain?
  - id: gameCenterActivityImages_updateInstance
    intent: Update a Game Center activity image
    question: Can I change the image on an existing Game Center activity image?
  - id: gameCenterActivityImages_deleteInstance
    intent: Delete a Game Center activity image
    question: How do I remove an activity image from a game?
  phrasing_ops: 4
  slug: rork-gamecenteractivityimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterActivityLocalizations API from Rork — 4 operation(s) for gamecenteractivitylocalizations.
  name: Rork Game Center Activity Localizations API
  phrasing_intents:
  - id: gameCenterActivityLocalizations_createInstance
    intent: Create a Game Center activity localization
    question: How do I add a localized name and description to a Game Center activity?
  - id: gameCenterActivityLocalizations_getInstance
    intent: Get a Game Center activity localization
    question: What name and description does a Game Center activity localization have?
  - id: gameCenterActivityLocalizations_updateInstance
    intent: Update a Game Center activity localization
    question: How do I change the localized name of a Game Center activity?
  - id: gameCenterActivityLocalizations_deleteInstance
    intent: Delete a Game Center activity localization
    question: Can I remove a localized name from a Game Center activity?
  - id: gameCenterActivityLocalizations_image_getToOneRelationship
    intent: Get the image link of an activity localization
    question: Which image ID is linked to a Game Center activity localization?
  - id: gameCenterActivityLocalizations_image_getToOneRelated
    intent: Get the full image record of an activity localization
    question: How do I download the full activity image details for a localized Game Center activity?
  phrasing_ops: 6
  slug: rork-gamecenteractivitylocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterActivityVersionReleases API from Rork — 2 operation(s) for gamecenteractivityversionreleases.
  name: Rork Game Center Activity Version Releases API
  phrasing_intents:
  - id: gameCenterActivityVersionReleases_createInstance
    intent: Release a Game Center activity version
    question: How do I publish a new version of a Game Center activity?
  - id: gameCenterActivityVersionReleases_getInstance
    intent: Get a Game Center activity version release
    question: What state is a Game Center activity version release in?
  - id: gameCenterActivityVersionReleases_deleteInstance
    intent: Delete a Game Center activity version release
    question: How do I remove a Game Center activity version release?
  phrasing_ops: 3
  slug: rork-gamecenteractivityversionreleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterActivityVersions API from Rork — 6 operation(s) for gamecenteractivityversions.
  name: Rork Game Center Activity Versions API
  phrasing_intents:
  - id: gameCenterActivityVersions_createInstance
    intent: Create a Game Center activity version
    question: How do I create a new version of a Game Center activity?
  - id: gameCenterActivityVersions_getInstance
    intent: Get a Game Center activity version
    question: What are the details of one Game Center activity version?
  - id: gameCenterActivityVersions_updateInstance
    intent: Update a Game Center activity version
    question: How do I change the details of an existing Game Center activity version?
  - id: gameCenterActivityVersions_defaultImage_getToOneRelationship
    intent: Get the default image ID of an activity version
    question: Which image ID is set as the default for an activity version?
  - id: gameCenterActivityVersions_defaultImage_getToOneRelated
    intent: Get the default image of an activity version
    question: What does the default image of an activity version look like?
  - id: gameCenterActivityVersions_localizations_getToManyRelationship
    intent: List localization IDs of an activity version
    question: Which localization IDs are attached to an activity version?
  - id: gameCenterActivityVersions_localizations_getToManyRelated
    intent: List the localizations of an activity version
    question: What languages are supported for an activity version?
  phrasing_ops: 7
  slug: rork-gamecenteractivityversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterAppVersions API from Rork — 6 operation(s) for gamecenterappversions.
  name: Rork Game Center App Versions API
  phrasing_intents:
  - id: gameCenterAppVersions_createInstance
    intent: Create a Game Center app version
    question: How do I register a new Game Center app version for an app?
  - id: gameCenterAppVersions_getInstance
    intent: Get a Game Center app version
    question: What App Store version does a Game Center app version point to?
  - id: gameCenterAppVersions_updateInstance
    intent: Update a Game Center app version
    question: Can I change the App Store version a Game Center app version points to?
  - id: gameCenterAppVersions_appStoreVersion_getToOneRelationship
    intent: Get the App Store version link of a Game Center app version
    question: Which App Store version ID is a Game Center app version linked to?
  - id: gameCenterAppVersions_appStoreVersion_getToOneRelated
    intent: Get the App Store version of a Game Center app version
    question: What App Store version details come with a Game Center app version?
  - id: gameCenterAppVersions_compatibilityVersions_getToManyRelationship
    intent: List compatibility versions of a game center app version
    question: Which game center app versions are compatible with a given app version?
  - id: gameCenterAppVersions_compatibilityVersions_createToManyRelationship
    intent: Add compatibility versions to a Game Center app version
    question: How do I make a Game Center app version compatible with a new device?
  - id: gameCenterAppVersions_compatibilityVersions_deleteToManyRelationship
    intent: Remove compatibility versions from a Game Center app version
    question: Can I drop a device from a Game Center app version's compatibility list?
  phrasing_ops: 9
  slug: rork-gamecenterappversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterChallengeImages API from Rork — 2 operation(s) for gamecenterchallengeimages.
  name: Rork Game Center Challenge Images API
  phrasing_intents:
  - id: gameCenterChallengeImages_createInstance
    intent: Create a challenge image
    question: How do I upload a challenge image for a Game Center challenge?
  - id: gameCenterChallengeImages_getInstance
    intent: Get a challenge image
    question: What does a challenge image look like?
  - id: gameCenterChallengeImages_updateInstance
    intent: Update a challenge image
    question: Can I replace an existing challenge image?
  - id: gameCenterChallengeImages_deleteInstance
    intent: Delete a challenge image
    question: How do I remove a challenge image?
  phrasing_ops: 4
  slug: rork-gamecenterchallengeimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterChallengeLocalizations API from Rork — 4 operation(s) for gamecenterchallengelocalizations.
  name: Rork Game Center Challenge Localizations API
  phrasing_intents:
  - id: gameCenterChallengeLocalizations_createInstance
    intent: Create a challenge localization
    question: How do I localize a Game Center challenge for a language?
  - id: gameCenterChallengeLocalizations_getInstance
    intent: Get a challenge localization
    question: What language and name does a challenge localization have?
  - id: gameCenterChallengeLocalizations_updateInstance
    intent: Update a challenge localization
    question: Can I change the localized name of a challenge?
  - id: gameCenterChallengeLocalizations_deleteInstance
    intent: Delete a challenge localization
    question: How do I remove a localized challenge for a language?
  - id: gameCenterChallengeLocalizations_image_getToOneRelationship
    intent: Get a challenge localization's image ID
    question: Which image ID is attached to a challenge localization?
  - id: gameCenterChallengeLocalizations_image_getToOneRelated
    intent: Get a challenge localization's image
    question: How do I download the image for a challenge localization?
  phrasing_ops: 6
  slug: rork-gamecenterchallengelocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterChallenges API from Rork — 6 operation(s) for gamecenterchallenges.
  name: Rork Game Center Challenges API
  phrasing_intents:
  - id: gameCenterChallenges_createInstance
    intent: Create a Game Center challenge
    question: How do I create a new challenge for my Game Center leaderboards?
  - id: gameCenterChallenges_getInstance
    intent: Get a Game Center challenge
    question: What leaderboard and versions does a challenge use?
  - id: gameCenterChallenges_updateInstance
    intent: Update a Game Center challenge
    question: How do I change the details of an existing challenge?
  - id: gameCenterChallenges_deleteInstance
    intent: Delete a Game Center challenge
    question: How do I remove a challenge from Game Center?
  - id: gameCenterChallenges_leaderboard_updateToOneRelationship
    intent: Assign a leaderboard to a challenge
    question: How do I attach a leaderboard to a challenge?
  - id: gameCenterChallenges_leaderboardV2_updateToOneRelationship
    intent: Relink a challenge to a V2 leaderboard
    question: How do I link a Game Center challenge to a V2 leaderboard?
  - id: gameCenterChallenges_versions_getToManyRelationship
    intent: List a challenge's version IDs
    question: Which version IDs belong to a challenge?
  - id: gameCenterChallenges_versions_getToManyRelated
    intent: List a challenge's versions
    question: What versions have been released for a challenge?
  phrasing_ops: 8
  slug: rork-gamecenterchallenges-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterChallengeVersionReleases API from Rork — 2 operation(s) for gamecenterchallengeversionreleases.
  name: Rork Game Center Challenge Version Releases API
  phrasing_intents:
  - id: gameCenterChallengeVersionReleases_createInstance
    intent: Release a challenge version
    question: How do I release a new version of a Game Center challenge?
  - id: gameCenterChallengeVersionReleases_getInstance
    intent: Get a challenge version release
    question: What is the status of a challenge version release?
  - id: gameCenterChallengeVersionReleases_deleteInstance
    intent: Delete a challenge version release
    question: Can I delete a challenge version release?
  phrasing_ops: 3
  slug: rork-gamecenterchallengeversionreleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterChallengeVersions API from Rork — 6 operation(s) for gamecenterchallengeversions.
  name: Rork Game Center Challenge Versions API
  phrasing_intents:
  - id: gameCenterChallengeVersions_createInstance
    intent: Create a challenge version
    question: How do I create a new version of a Game Center challenge?
  - id: gameCenterChallengeVersions_getInstance
    intent: Get a challenge version
    question: What are the details of a challenge version?
  - id: gameCenterChallengeVersions_defaultImage_getToOneRelationship
    intent: Get a challenge version's default image ID
    question: Which image ID is set as the default for a challenge version?
  - id: gameCenterChallengeVersions_defaultImage_getToOneRelated
    intent: Get a challenge version's default image
    question: What does the default image of a challenge version look like?
  - id: gameCenterChallengeVersions_localizations_getToManyRelationship
    intent: List a challenge version's localization IDs
    question: Which localization IDs belong to a challenge version?
  - id: gameCenterChallengeVersions_localizations_getToManyRelated
    intent: List a challenge version's localizations
    question: What localizations are available for a challenge version?
  phrasing_ops: 6
  slug: rork-gamecenterchallengeversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterDetailPlayers API from Rork — 1 operation(s) for gamecenterdetailplayers.
  name: Rork Game Center Detail Players API
  phrasing_intents:
  - id: gameCenterDetailPlayers_updateInstance
    intent: Update a Game Center detail player
    question: Can I update a player's Game Center detail record?
  phrasing_ops: 1
  slug: rork-gamecenterdetailplayers-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterDetails API from Rork — 37 operation(s) for gamecenterdetails.
  name: Rork Game Center Details API
  phrasing_intents:
  - id: gameCenterDetails_createInstance
    intent: Create a Game Center details record
    question: How do I set up Game Center for an app version with its achievements and leaderboards?
  - id: gameCenterDetails_getInstance
    intent: Get a Game Center details record
    question: What achievements and leaderboards are configured for a Game Center details record?
  - id: gameCenterDetails_updateInstance
    intent: Update a Game Center details record
    question: How do I change the Game Center settings for an app version?
  - id: gameCenterDetails_achievementReleases_getToManyRelationship
    intent: List achievement release IDs for Game Center details
    question: Which achievement release IDs belong to a Game Center details record?
  - id: gameCenterDetails_achievementReleases_getToManyRelated
    intent: List achievement releases for Game Center details
    question: Which achievement releases are configured on a Game Center details record?
  - id: gameCenterDetails_activityReleases_getToManyRelationship
    intent: List activity release IDs for Game Center details
    question: Which activity release IDs belong to a Game Center details record?
  - id: gameCenterDetails_activityReleases_getToManyRelated
    intent: List activity releases for Game Center details
    question: Which activity releases are configured on a Game Center details record?
  - id: gameCenterDetails_blockedPlayers_getToManyRelationship
    intent: List blocked player IDs for Game Center details
    question: Which player IDs are blocked on a Game Center details record?
  phrasing_ops: 44
  slug: rork-gamecenterdetails-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterEnabledVersions API from Rork — 2 operation(s) for gamecenterenabledversions.
  name: Rork Game Center Enabled Versions API
  phrasing_intents:
  - id: gameCenterEnabledVersions_compatibleVersions_getToManyRelationship
    intent: List compatible versions of a Game Center enabled version
    question: Which versions is a Game Center enabled version compatible with?
  - id: gameCenterEnabledVersions_compatibleVersions_createToManyRelationship
    intent: Add compatible versions to an enabled version
    question: How do I make a Game Center enabled version compatible with other versions?
  - id: gameCenterEnabledVersions_compatibleVersions_replaceToManyRelationship
    intent: Replace the compatible versions of an enabled version
    question: How do I set exactly which versions an enabled version is compatible with?
  - id: gameCenterEnabledVersions_compatibleVersions_deleteToManyRelationship
    intent: Remove compatible versions from an enabled version
    question: How do I stop a Game Center enabled version from being compatible with other versions?
  - id: gameCenterEnabledVersions_compatibleVersions_getToManyRelated
    intent: List compatible Game Center versions
    question: Which Game Center-compatible build versions exist for an app version?
  phrasing_ops: 5
  slug: rork-gamecenterenabledversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterGroups API from Rork — 20 operation(s) for gamecentergroups.
  name: Rork Game Center Groups API
  phrasing_intents:
  - id: gameCenterGroups_getCollection
    intent: List Game Center groups
    question: Which Game Center groups are set up for my game?
  - id: gameCenterGroups_createInstance
    intent: Create a Game Center group
    question: How do I create a new Game Center group for my game?
  - id: gameCenterGroups_getInstance
    intent: Get a Game Center group
    question: What leaderboards and achievements are in one Game Center group?
  - id: gameCenterGroups_updateInstance
    intent: Update a Game Center group
    question: Can I change the leaderboards or achievements in an existing Game Center group?
  - id: gameCenterGroups_deleteInstance
    intent: Delete a Game Center group
    question: How do I delete a Game Center group I no longer use?
  - id: gameCenterGroups_gameCenterAchievements_getToManyRelationship
    intent: Get the achievement IDs in a group
    question: Which achievement IDs are linked to a Game Center group?
  - id: gameCenterGroups_gameCenterAchievements_replaceToManyRelationship
    intent: Replace a group's achievements
    question: How do I replace all achievements in a Game Center group?
  - id: gameCenterGroups_gameCenterAchievements_getToManyRelated
    intent: List a group's achievements
    question: What achievements are in a Game Center group?
  phrasing_ops: 29
  slug: rork-gamecentergroups-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardEntrySubmissions API from Rork — 1 operation(s) for gamecenterleaderboardentrysubmissions.
  name: Rork Game Center Leaderboard Entry Submissions API
  phrasing_intents:
  - id: gameCenterLeaderboardEntrySubmissions_createInstance
    intent: Submit a leaderboard entry
    question: How do I submit a player's score to a Game Center leaderboard?
  phrasing_ops: 1
  slug: rork-gamecenterleaderboardentrysubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardImages API from Rork — 4 operation(s) for gamecenterleaderboardimages.
  name: Rork Game Center Leaderboard Images API
  phrasing_intents:
  - id: gameCenterLeaderboardImages_createInstance
    intent: Create a leaderboard image
    question: How do I upload a leaderboard image for my game?
  - id: gameCenterLeaderboardImages_getInstance
    intent: Get a leaderboard image
    question: What image is currently set for a leaderboard?
  - id: gameCenterLeaderboardImages_updateInstance
    intent: Update a leaderboard image
    question: Can I change the image on an existing leaderboard?
  - id: gameCenterLeaderboardImages_deleteInstance
    intent: Delete a leaderboard image
    question: How do I remove a leaderboard image?
  - id: gameCenterLeaderboardImagesV2_createInstance
    intent: Create a leaderboard image (v2)
    question: Is there a v2 endpoint for uploading leaderboard images?
  - id: gameCenterLeaderboardImagesV2_getInstance
    intent: Get a leaderboard image (v2)
    question: What does the v2 leaderboard image endpoint return?
  - id: gameCenterLeaderboardImagesV2_updateInstance
    intent: Update a leaderboard image (v2)
    question: Can I edit a leaderboard image with the v2 API?
  - id: gameCenterLeaderboardImagesV2_deleteInstance
    intent: Delete a leaderboard image (v2)
    question: Can I delete a leaderboard image with the v2 endpoint?
  phrasing_ops: 8
  slug: rork-gamecenterleaderboardimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardLocalizations API from Rork — 8 operation(s) for gamecenterleaderboardlocalizations.
  name: Rork Game Center Leaderboard Localizations API
  phrasing_intents:
  - id: gameCenterLeaderboardLocalizations_createInstance
    intent: Create a leaderboard localization (v1)
    question: How do I localize a Game Center leaderboard's name and description for a language?
  - id: gameCenterLeaderboardLocalizations_getInstance
    intent: Get a leaderboard localization (v1)
    question: What name and description does a leaderboard localization have?
  - id: gameCenterLeaderboardLocalizations_updateInstance
    intent: Update a leaderboard localization (v1)
    question: How do I change the localized name of a leaderboard?
  - id: gameCenterLeaderboardLocalizations_deleteInstance
    intent: Delete a leaderboard localization (v1)
    question: How do I remove a leaderboard localization?
  - id: gameCenterLeaderboardLocalizationsV2_createInstance
    intent: Create a leaderboard localization (v2)
    question: How do I create a leaderboard localization with the v2 API?
  - id: gameCenterLeaderboardLocalizationsV2_getInstance
    intent: Get a leaderboard localization (v2)
    question: What does a v2 leaderboard localization contain?
  - id: gameCenterLeaderboardLocalizationsV2_updateInstance
    intent: Update a leaderboard localization (v2)
    question: How do I edit the localized name of a leaderboard?
  - id: gameCenterLeaderboardLocalizationsV2_deleteInstance
    intent: Delete a leaderboard localization (v2)
    question: How do I delete a leaderboard localization with the v2 API?
  phrasing_ops: 12
  slug: rork-gamecenterleaderboardlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardReleases API from Rork — 2 operation(s) for gamecenterleaderboardreleases.
  name: Rork Game Center Leaderboard Releases API
  phrasing_intents:
  - id: gameCenterLeaderboardReleases_createInstance
    intent: Release a leaderboard for Game Center
    question: How do I release a leaderboard for my game on Game Center?
  - id: gameCenterLeaderboardReleases_getInstance
    intent: Get a leaderboard release
    question: What leaderboard and game does a leaderboard release point to?
  - id: gameCenterLeaderboardReleases_deleteInstance
    intent: Delete a leaderboard release
    question: How do I remove a leaderboard release I no longer need?
  phrasing_ops: 3
  slug: rork-gamecenterleaderboardreleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboards API from Rork — 18 operation(s) for gamecenterleaderboards.
  name: Rork Game Center Leaderboards API
  phrasing_intents:
  - id: gameCenterLeaderboards_createInstance
    intent: Create a Game Center leaderboard (v1)
    question: How do I create a new Game Center leaderboard with the v1 API?
  - id: gameCenterLeaderboards_getInstance
    intent: Get a Game Center leaderboard (v1)
    question: How do I look up a leaderboard's details with the v1 API?
  - id: gameCenterLeaderboards_updateInstance
    intent: Update a Game Center leaderboard (v1)
    question: How do I change an existing leaderboard's settings with the v1 API?
  - id: gameCenterLeaderboards_deleteInstance
    intent: Delete a Game Center leaderboard (v1)
    question: How do I delete a leaderboard I no longer use with the v1 API?
  - id: gameCenterLeaderboardsV2_createInstance
    intent: Create a Game Center leaderboard (v2)
    question: How do I create a leaderboard with the v2 API?
  - id: gameCenterLeaderboardsV2_getInstance
    intent: Get a Game Center leaderboard (v2)
    question: How do I fetch a leaderboard's details with the v2 API?
  - id: gameCenterLeaderboardsV2_updateInstance
    intent: Update a Game Center leaderboard (v2)
    question: How do I change an existing leaderboard's settings with the v2 API?
  - id: gameCenterLeaderboardsV2_deleteInstance
    intent: Delete a Game Center leaderboard (v2)
    question: How do I delete a leaderboard with the v2 API?
  phrasing_ops: 23
  slug: rork-gamecenterleaderboards-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardSetImages API from Rork — 4 operation(s) for gamecenterleaderboardsetimages.
  name: Rork Game Center Leaderboard Set Images API
  phrasing_intents:
  - id: gameCenterLeaderboardSetImages_createInstance
    intent: Create a leaderboard set image
    question: How do I upload a leaderboard set icon for Game Center?
  - id: gameCenterLeaderboardSetImages_getInstance
    intent: Get a leaderboard set image
    question: What image is set for a leaderboard set?
  - id: gameCenterLeaderboardSetImages_updateInstance
    intent: Update a leaderboard set image
    question: Can I replace the icon of a leaderboard set?
  - id: gameCenterLeaderboardSetImages_deleteInstance
    intent: Delete a leaderboard set image
    question: How do I remove a leaderboard set icon?
  - id: gameCenterLeaderboardSetImagesV2_createInstance
    intent: Create a leaderboard set image (v2)
    question: Is there a v2 endpoint for leaderboard set images?
  - id: gameCenterLeaderboardSetImagesV2_getInstance
    intent: Get a leaderboard set image (v2)
    question: Can I fetch a leaderboard set image with the v2 API?
  - id: gameCenterLeaderboardSetImagesV2_updateInstance
    intent: Update a leaderboard set image (v2)
    question: Can I update a leaderboard set icon with the v2 API?
  - id: gameCenterLeaderboardSetImagesV2_deleteInstance
    intent: Delete a leaderboard set image (v2)
    question: Can I delete a leaderboard set icon with the v2 API?
  phrasing_ops: 8
  slug: rork-gamecenterleaderboardsetimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardSetLocalizations API from Rork — 8 operation(s) for gamecenterleaderboardsetlocalizations.
  name: Rork Game Center Leaderboard Set Localizations API
  phrasing_intents:
  - id: gameCenterLeaderboardSetLocalizations_createInstance
    intent: Create a leaderboard set localization (v1)
    question: How do I localize a leaderboard set for a specific language in the v1 API?
  - id: gameCenterLeaderboardSetLocalizations_getInstance
    intent: Get a leaderboard set localization (v1)
    question: What language and text does a leaderboard set localization contain?
  - id: gameCenterLeaderboardSetLocalizations_updateInstance
    intent: Update a leaderboard set localization (v1)
    question: Can I change the localized text of a leaderboard set localization?
  - id: gameCenterLeaderboardSetLocalizations_deleteInstance
    intent: Delete a leaderboard set localization (v1)
    question: How do I remove a leaderboard set localization from a leaderboard set?
  - id: gameCenterLeaderboardSetLocalizationsV2_createInstance
    intent: Create a leaderboard set localization (v2)
    question: How do I create a leaderboard set localization in the v2 API?
  - id: gameCenterLeaderboardSetLocalizationsV2_getInstance
    intent: Get a leaderboard set localization (v2)
    question: What does a v2 leaderboard set localization contain?
  - id: gameCenterLeaderboardSetLocalizationsV2_updateInstance
    intent: Update a leaderboard set localization (v2)
    question: Can I edit the localized text of a v2 leaderboard set localization?
  - id: gameCenterLeaderboardSetLocalizationsV2_deleteInstance
    intent: Delete a leaderboard set localization (v2)
    question: How do I delete a leaderboard set localization in the v2 API?
  phrasing_ops: 12
  slug: rork-gamecenterleaderboardsetlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardSetMemberLocalizations API from Rork — 6 operation(s) for gamecenterleaderboardsetmemberlocalizations.
  name: Rork Game Center Leaderboard Set Member Localizations API
  phrasing_intents:
  - id: gameCenterLeaderboardSetMemberLocalizations_getCollection
    intent: List leaderboard set member localizations
    question: Which localized names are set for the members of a leaderboard set?
  - id: gameCenterLeaderboardSetMemberLocalizations_createInstance
    intent: Create a leaderboard set member localization
    question: How do I add a localized name for a member of a leaderboard set?
  - id: gameCenterLeaderboardSetMemberLocalizations_updateInstance
    intent: Update a leaderboard set member localization
    question: How do I change the localized name of a leaderboard set member?
  - id: gameCenterLeaderboardSetMemberLocalizations_deleteInstance
    intent: Delete a leaderboard set member localization
    question: How do I remove a localized member name from a leaderboard set?
  - id: gameCenterLeaderboardSetMemberLocalizations_gameCenterLeaderboard_getToOneRelationship
    intent: Get the leaderboard of a member localization
    question: Which leaderboard does a member localization belong to?
  - id: gameCenterLeaderboardSetMemberLocalizations_gameCenterLeaderboard_getToOneRelated
    intent: Get the leaderboard of a member localization
    question: What leaderboard is a member localization part of?
  - id: gameCenterLeaderboardSetMemberLocalizations_gameCenterLeaderboardSet_getToOneRelationship
    intent: Get the leaderboard set behind a localization
    question: Which leaderboard set does a leaderboard set localization belong to?
  - id: gameCenterLeaderboardSetMemberLocalizations_gameCenterLeaderboardSet_getToOneRelated
    intent: Get the leaderboard set behind a localization with its data
    question: What's in the full leaderboard set record for a localization?
  phrasing_ops: 8
  slug: rork-gamecenterleaderboardsetmemberlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardSetReleases API from Rork — 2 operation(s) for gamecenterleaderboardsetreleases.
  name: Rork Game Center Leaderboard Set Releases API
  phrasing_intents:
  - id: gameCenterLeaderboardSetReleases_createInstance
    intent: Release a leaderboard set to Game Center
    question: How do I publish a leaderboard set to Game Center?
  - id: gameCenterLeaderboardSetReleases_getInstance
    intent: Get a leaderboard set release
    question: What leaderboard set release is a given ID?
  - id: gameCenterLeaderboardSetReleases_deleteInstance
    intent: Delete a leaderboard set release
    question: How do I remove a leaderboard set release?
  phrasing_ops: 3
  slug: rork-gamecenterleaderboardsetreleases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardSets API from Rork — 16 operation(s) for gamecenterleaderboardsets.
  name: Rork Game Center Leaderboard Sets API
  phrasing_intents:
  - id: gameCenterLeaderboardSetsV2_createInstance
    intent: Create a Game Center leaderboard set (v2)
    question: How do I create a leaderboard set for my game in App Store Connect?
  - id: gameCenterLeaderboardSetsV2_getInstance
    intent: Get a Game Center leaderboard set (v2)
    question: How do I look up a leaderboard set by its ID?
  - id: gameCenterLeaderboardSetsV2_updateInstance
    intent: Update a Game Center leaderboard set (v2)
    question: How do I rename a leaderboard set?
  - id: gameCenterLeaderboardSetsV2_deleteInstance
    intent: Delete a Game Center leaderboard set (v2)
    question: How do I delete a leaderboard set?
  - id: gameCenterLeaderboardSets_createInstance
    intent: Create a Game Center leaderboard set (v1)
    question: How do I create a leaderboard set with the v1 API?
  - id: gameCenterLeaderboardSets_getInstance
    intent: Get a Game Center leaderboard set (v1)
    question: How do I fetch a leaderboard set by ID with the v1 API?
  - id: gameCenterLeaderboardSets_updateInstance
    intent: Update a Game Center leaderboard set (v1)
    question: How do I rename a leaderboard set with the v1 API?
  - id: gameCenterLeaderboardSets_deleteInstance
    intent: Delete a Game Center leaderboard set (v1)
    question: How do I delete a leaderboard set with the v1 API?
  phrasing_ops: 27
  slug: rork-gamecenterleaderboardsets-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardSetVersions API from Rork — 4 operation(s) for gamecenterleaderboardsetversions.
  name: Rork Game Center Leaderboard Set Versions API
  phrasing_intents:
  - id: gameCenterLeaderboardSetVersionsV2_createInstance
    intent: Create a leaderboard set version
    question: How do I create a version of a leaderboard set for Game Center?
  - id: gameCenterLeaderboardSetVersionsV2_getInstance
    intent: Get a leaderboard set version
    question: What are the details of a leaderboard set version?
  - id: gameCenterLeaderboardSetVersionsV2_localizations_getToManyRelationship
    intent: List localization IDs for a leaderboard set version
    question: Which localization IDs belong to a leaderboard set version?
  - id: gameCenterLeaderboardSetVersionsV2_localizations_getToManyRelated
    intent: List localizations of a leaderboard set version
    question: What localized names are set on a leaderboard set version?
  phrasing_ops: 4
  slug: rork-gamecenterleaderboardsetversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterLeaderboardVersions API from Rork — 4 operation(s) for gamecenterleaderboardversions.
  name: Rork Game Center Leaderboard Versions API
  phrasing_intents:
  - id: gameCenterLeaderboardVersionsV2_createInstance
    intent: Create a leaderboard version
    question: How do I create a new version of a Game Center leaderboard?
  - id: gameCenterLeaderboardVersionsV2_getInstance
    intent: Get a leaderboard version
    question: What is the current version of a leaderboard?
  - id: gameCenterLeaderboardVersionsV2_localizations_getToManyRelationship
    intent: List localization IDs for a leaderboard version
    question: Which localization IDs belong to a leaderboard version?
  - id: gameCenterLeaderboardVersionsV2_localizations_getToManyRelated
    intent: Get localizations of a leaderboard version
    question: How do I get the localized names of a leaderboard version?
  phrasing_ops: 4
  slug: rork-gamecenterleaderboardversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterMatchmakingQueues API from Rork — 7 operation(s) for gamecentermatchmakingqueues.
  name: Rork Game Center Matchmaking Queues API
  phrasing_intents:
  - id: gameCenterMatchmakingQueues_getCollection
    intent: List matchmaking queues
    question: Which matchmaking queues are set up for my Game Center matchmaker?
  - id: gameCenterMatchmakingQueues_createInstance
    intent: Create a matchmaking queue
    question: How do I create a new matchmaking queue for my matchmaker?
  - id: gameCenterMatchmakingQueues_getInstance
    intent: Get a matchmaking queue
    question: What rule set and settings does one matchmaking queue use?
  - id: gameCenterMatchmakingQueues_updateInstance
    intent: Update a matchmaking queue
    question: How do I change the settings of an existing matchmaking queue?
  - id: gameCenterMatchmakingQueues_deleteInstance
    intent: Delete a matchmaking queue
    question: Can I remove a matchmaking queue I no longer need?
  - id: gameCenterMatchmakingQueues_experimentMatchmakingQueueSizes_getMetrics
    intent: Get experiment matchmaking queue sizes
    question: What experiment matchmaking queue sizes does my matchmaker report?
  - id: gameCenterMatchmakingQueues_experimentMatchmakingRequests_getMetrics
    intent: Get experiment matchmaking request metrics
    question: How many matchmaking requests did my experiment receive?
  - id: gameCenterMatchmakingQueues_matchmakingQueueSizes_getMetrics
    intent: Get matchmaking queue sizes
    question: How many players are waiting in each matchmaking queue right now?
  phrasing_ops: 10
  slug: rork-gamecentermatchmakingqueues-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterMatchmakingRules API from Rork — 5 operation(s) for gamecentermatchmakingrules.
  name: Rork Game Center Matchmaking Rules API
  phrasing_intents:
  - id: gameCenterMatchmakingRules_createInstance
    intent: Create a matchmaking rule
    question: How do I create a matchmaking rule for my Game Center matchmaker?
  - id: gameCenterMatchmakingRules_updateInstance
    intent: Update a matchmaking rule
    question: How do I change an existing matchmaking rule?
  - id: gameCenterMatchmakingRules_deleteInstance
    intent: Delete a matchmaking rule
    question: How do I delete a matchmaking rule I no longer use?
  - id: gameCenterMatchmakingRules_matchmakingBooleanRuleResults_getMetrics
    intent: Get boolean matchmaking rule metrics
    question: How often do my boolean matchmaking rules pass or fail?
  - id: gameCenterMatchmakingRules_matchmakingNumberRuleResults_getMetrics
    intent: Get number matchmaking rule metrics
    question: How do I see the numeric values of my matchmaking rules over time?
  - id: gameCenterMatchmakingRules_matchmakingRuleErrors_getMetrics
    intent: Get matchmaking rule error metrics
    question: Which matchmaking rules are failing most often?
  phrasing_ops: 6
  slug: rork-gamecentermatchmakingrules-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterMatchmakingRuleSets API from Rork — 8 operation(s) for gamecentermatchmakingrulesets.
  name: Rork Game Center Matchmaking Rule Sets API
  phrasing_intents:
  - id: gameCenterMatchmakingRuleSets_getCollection
    intent: List matchmaking rule sets
    question: What matchmaking rule sets are available for my Game Center matches?
  - id: gameCenterMatchmakingRuleSets_createInstance
    intent: Create a matchmaking rule set
    question: How do I define a new rule set for my matchmaker?
  - id: gameCenterMatchmakingRuleSets_getInstance
    intent: Get a matchmaking rule set
    question: What rules and teams are in one matchmaking rule set?
  - id: gameCenterMatchmakingRuleSets_updateInstance
    intent: Update a matchmaking rule set
    question: Can I change the rules or teams in an existing rule set?
  - id: gameCenterMatchmakingRuleSets_deleteInstance
    intent: Delete a matchmaking rule set
    question: How do I remove a matchmaking rule set I no longer use?
  - id: gameCenterMatchmakingRuleSets_matchmakingQueues_getToManyRelationship
    intent: List a rule set's queue IDs
    question: Which matchmaking queues point to a rule set, by ID only?
  - id: gameCenterMatchmakingRuleSets_matchmakingQueues_getToManyRelated
    intent: List a rule set's queues
    question: What matchmaking queues use a particular rule set?
  - id: gameCenterMatchmakingRuleSets_rules_getToManyRelationship
    intent: List a rule set's rule IDs
    question: Which rule IDs belong to a matchmaking rule set?
  phrasing_ops: 11
  slug: rork-gamecentermatchmakingrulesets-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterMatchmakingRuleSetTests API from Rork — 1 operation(s) for gamecentermatchmakingrulesettests.
  name: Rork Game Center Matchmaking Rule Set Tests API
  phrasing_intents:
  - id: gameCenterMatchmakingRuleSetTests_createInstance
    intent: Test a Game Center matchmaking rule set
    question: How do I test a Game Center matchmaking rule set before using it?
  phrasing_ops: 1
  slug: rork-gamecentermatchmakingrulesettests-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterMatchmakingTeams API from Rork — 2 operation(s) for gamecentermatchmakingteams.
  name: Rork Game Center Matchmaking Teams API
  phrasing_intents:
  - id: gameCenterMatchmakingTeams_createInstance
    intent: Create a matchmaking team
    question: How do I create a matchmaking team for a Game Center match?
  - id: gameCenterMatchmakingTeams_updateInstance
    intent: Update a matchmaking team
    question: How do I rename an existing matchmaking team?
  - id: gameCenterMatchmakingTeams_deleteInstance
    intent: Delete a matchmaking team
    question: How do I delete a matchmaking team I no longer need?
  phrasing_ops: 3
  slug: rork-gamecentermatchmakingteams-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterPlayerAchievementSubmissions API from Rork — 1 operation(s) for gamecenterplayerachievementsubmissions.
  name: Rork Game Center Player Achievement Submissions API
  phrasing_intents:
  - id: gameCenterPlayerAchievementSubmissions_createInstance
    intent: Submit a player's achievement to Game Center
    question: How do I report a player's progress toward a Game Center achievement?
  phrasing_ops: 1
  slug: rork-gamecenterplayerachievementsubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The GameCenterScoreModerations API from Rork — 1 operation(s) for gamecenterscoremoderations.
  name: Rork Game Center Score Moderations API
  phrasing_intents:
  - id: gameCenterScoreModerations_updateInstance
    intent: Moderate a Game Center score moderation
    question: How do I approve or reject a Game Center score moderation?
  phrasing_ops: 1
  slug: rork-gamecenterscoremoderations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseAppStoreReviewScreenshots API from Rork — 2 operation(s) for inapppurchaseappstorereviewscreenshots.
  name: Rork In App Purchase App Store Review Screenshots API
  phrasing_intents:
  - id: inAppPurchaseAppStoreReviewScreenshots_createInstance
    intent: Add a screenshot for in-app purchase review
    question: How do I attach a screenshot to an in-app purchase for App Review?
  - id: inAppPurchaseAppStoreReviewScreenshots_getInstance
    intent: Get an in-app purchase review screenshot
    question: What does an in-app purchase review screenshot contain?
  - id: inAppPurchaseAppStoreReviewScreenshots_updateInstance
    intent: Update an in-app purchase review screenshot
    question: How do I change an existing in-app purchase review screenshot?
  - id: inAppPurchaseAppStoreReviewScreenshots_deleteInstance
    intent: Remove an in-app purchase review screenshot
    question: How do I delete a screenshot I uploaded for an in-app purchase review?
  phrasing_ops: 4
  slug: rork-inapppurchaseappstorereviewscreenshots-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseAvailabilities API from Rork — 4 operation(s) for inapppurchaseavailabilities.
  name: Rork In App Purchase Availabilities API
  phrasing_intents:
  - id: inAppPurchaseAvailabilities_createInstance
    intent: Create an in-app purchase availability
    question: How do I make an in-app purchase available in a new territory?
  - id: inAppPurchaseAvailabilities_getInstance
    intent: Get an in-app purchase availability
    question: Which territories is a given in-app purchase available in?
  - id: inAppPurchaseAvailabilities_availableTerritories_getToManyRelationship
    intent: List territory IDs an in-app purchase is available in
    question: What territory IDs does an in-app purchase availability cover?
  - id: inAppPurchaseAvailabilities_availableTerritories_getToManyRelated
    intent: List territories an in-app purchase is available in
    question: In which countries is a given in-app purchase available?
  phrasing_ops: 4
  slug: rork-inapppurchaseavailabilities-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseContents API from Rork — 1 operation(s) for inapppurchasecontents.
  name: Rork In App Purchase Contents API
  phrasing_intents:
  - id: inAppPurchaseContents_getInstance
    intent: Get an in-app purchase content version
    question: How do I read the content version of an in-app purchase?
  phrasing_ops: 1
  slug: rork-inapppurchasecontents-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseImages API from Rork — 4 operation(s) for inapppurchaseimages.
  name: Rork In App Purchase Images API
  phrasing_intents:
  - id: inAppPurchaseImages_createInstance
    intent: Create an in-app purchase image
    question: How do I upload an image for an in-app purchase?
  - id: inAppPurchaseImages_getInstance
    intent: Get an in-app purchase image
    question: What image is set for an in-app purchase?
  - id: inAppPurchaseImages_updateInstance
    intent: Update an in-app purchase image
    question: Can I replace the image on an in-app purchase?
  - id: inAppPurchaseImages_deleteInstance
    intent: Delete an in-app purchase image
    question: How do I remove an image from an in-app purchase?
  - id: inAppPurchaseImagesV2_createInstance
    intent: Create an in-app purchase image (v2)
    question: How do I create an in-app purchase image with the v2 endpoint?
  - id: inAppPurchaseImagesV2_getInstance
    intent: Get an in-app purchase image (v2)
    question: What image is set for an in-app purchase on v2?
  - id: inAppPurchaseImagesV2_updateInstance
    intent: Update an in-app purchase image (v2)
    question: Can I replace the image on an in-app purchase with the v2 endpoint?
  - id: inAppPurchaseImagesV2_deleteInstance
    intent: Delete an in-app purchase image (v2)
    question: How do I remove an image from an in-app purchase with the v2 endpoint?
  phrasing_ops: 8
  slug: rork-inapppurchaseimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseLocalizations API from Rork — 4 operation(s) for inapppurchaselocalizations.
  name: Rork In App Purchase Localizations API
  phrasing_intents:
  - id: inAppPurchaseLocalizations_createInstance
    intent: Create an in-app purchase localization (v1)
    question: How do I add a localized description for an in-app purchase in the v1 API?
  - id: inAppPurchaseLocalizations_getInstance
    intent: Get an in-app purchase localization (v1)
    question: How do I read a localized in-app purchase description in the v1 API?
  - id: inAppPurchaseLocalizations_updateInstance
    intent: Update an in-app purchase localization (v1)
    question: How do I change the localized name or description of an in-app purchase in v1?
  - id: inAppPurchaseLocalizations_deleteInstance
    intent: Delete an in-app purchase localization (v1)
    question: How do I remove a localized description from an in-app purchase in v1?
  - id: inAppPurchaseLocalizationsV2_createInstance
    intent: Create an in-app purchase localization (v2)
    question: How do I create a localized in-app purchase description with the v2 API?
  - id: inAppPurchaseLocalizationsV2_getInstance
    intent: Get an in-app purchase localization (v2)
    question: How do I read a localized in-app purchase description in the v2 API?
  - id: inAppPurchaseLocalizationsV2_updateInstance
    intent: Update an in-app purchase localization (v2)
    question: How do I change the localized name or description of an in-app purchase in v2?
  - id: inAppPurchaseLocalizationsV2_deleteInstance
    intent: Delete an in-app purchase localization (v2)
    question: How do I remove a localized description from an in-app purchase in v2?
  phrasing_ops: 8
  slug: rork-inapppurchaselocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseOfferCodeCustomCodes API from Rork — 2 operation(s) for inapppurchaseoffercodecustomcodes.
  name: Rork In App Purchase Offer Code Custom Codes API
  phrasing_intents:
  - id: inAppPurchaseOfferCodeCustomCodes_createInstance
    intent: Create a custom code for an offer
    question: How do I generate a custom code for an in-app purchase offer?
  - id: inAppPurchaseOfferCodeCustomCodes_getInstance
    intent: Get a custom code for an offer
    question: What are the details of a custom code for an offer?
  - id: inAppPurchaseOfferCodeCustomCodes_updateInstance
    intent: Update a custom code for an offer
    question: Can I change the details of a custom code for an offer?
  phrasing_ops: 3
  slug: rork-inapppurchaseoffercodecustomcodes-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseOfferCodeOneTimeUseCodes API from Rork — 3 operation(s) for inapppurchaseoffercodeonetimeusecodes.
  name: Rork In App Purchase Offer Code One Time Use Codes API
  phrasing_intents:
  - id: inAppPurchaseOfferCodeOneTimeUseCodes_createInstance
    intent: Create a one-time-use offer code
    question: How do I generate a one-time-use promo code for an in-app purchase?
  - id: inAppPurchaseOfferCodeOneTimeUseCodes_getInstance
    intent: Get a one-time-use offer code
    question: What are the details of a one-time-use offer code?
  - id: inAppPurchaseOfferCodeOneTimeUseCodes_updateInstance
    intent: Update a one-time-use offer code
    question: Can I edit a one-time-use offer code after it's created?
  - id: inAppPurchaseOfferCodeOneTimeUseCodes_values_getToOneRelated
    intent: Get the value of a one-time-use offer code
    question: What is the actual code value behind a one-time-use offer code?
  phrasing_ops: 4
  slug: rork-inapppurchaseoffercodeonetimeusecodes-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseOfferCodes API from Rork — 8 operation(s) for inapppurchaseoffercodes.
  name: Rork In App Purchase Offer Codes API
  phrasing_intents:
  - id: inAppPurchaseOfferCodes_createInstance
    intent: Create an in-app purchase offer code
    question: How do I generate a promo code for an in-app purchase?
  - id: inAppPurchaseOfferCodes_getInstance
    intent: Get an in-app purchase offer code
    question: What are the details of an in-app purchase offer code?
  - id: inAppPurchaseOfferCodes_updateInstance
    intent: Update an in-app purchase offer code
    question: Can I edit an existing in-app purchase offer code?
  - id: inAppPurchaseOfferCodes_customCodes_getToManyRelationship
    intent: List the custom codes of an offer code
    question: Which custom codes are attached to an in-app purchase offer code?
  - id: inAppPurchaseOfferCodes_customCodes_getToManyRelated
    intent: List the custom codes of an offer code
    question: What custom codes were generated for an offer code?
  - id: inAppPurchaseOfferCodes_oneTimeUseCodes_getToManyRelationship
    intent: List the one-time use codes of an offer code
    question: Which one-time use codes are attached to an offer code?
  - id: inAppPurchaseOfferCodes_oneTimeUseCodes_getToManyRelated
    intent: List the one-time use codes of an offer code
    question: What one-time use codes were generated for an offer code?
  - id: inAppPurchaseOfferCodes_prices_getToManyRelationship
    intent: List the prices of an offer code
    question: Which prices apply to an in-app purchase offer code?
  phrasing_ops: 9
  slug: rork-inapppurchaseoffercodes-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchasePricePoints API from Rork — 2 operation(s) for inapppurchasepricepoints.
  name: Rork In App Purchase Price Points API
  phrasing_intents:
  - id: inAppPurchasePricePoints_equalizations_getToManyRelationship
    intent: List price point equalization IDs
    question: Which equalization IDs point to a given in-app purchase price point?
  - id: inAppPurchasePricePoints_equalizations_getToManyRelated
    intent: List price point equalizations
    question: What price point equalizations exist for a territory and in-app purchase?
  phrasing_ops: 2
  slug: rork-inapppurchasepricepoints-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchasePriceSchedules API from Rork — 8 operation(s) for inapppurchasepriceschedules.
  name: Rork In App Purchase Price Schedules API
  phrasing_intents:
  - id: inAppPurchasePriceSchedules_createInstance
    intent: Create an in-app purchase price schedule
    question: How do I create a price schedule for in-app purchases?
  - id: inAppPurchasePriceSchedules_getInstance
    intent: Get an in-app purchase price schedule
    question: What territories and prices are in a price schedule?
  - id: inAppPurchasePriceSchedules_automaticPrices_getToManyRelationship
    intent: List IDs of automatic prices in a schedule
    question: Which automatic price points belong to a schedule?
  - id: inAppPurchasePriceSchedules_automaticPrices_getToManyRelated
    intent: List automatic prices in a schedule
    question: What automatic prices are set for each territory in a schedule?
  - id: inAppPurchasePriceSchedules_baseTerritory_getToOneRelationship
    intent: Get the base territory ID of a schedule
    question: Which territory is the base territory of a price schedule?
  - id: inAppPurchasePriceSchedules_baseTerritory_getToOneRelated
    intent: Get the base territory of an in-app purchase schedule
    question: Which country is the base territory for an in-app purchase price schedule?
  - id: inAppPurchasePriceSchedules_manualPrices_getToManyRelationship
    intent: List IDs of manual prices in a schedule
    question: Which manual price points belong to a schedule?
  - id: inAppPurchasePriceSchedules_manualPrices_getToManyRelated
    intent: List manual prices in a schedule
    question: What manual prices are set for each territory in a schedule?
  phrasing_ops: 8
  slug: rork-inapppurchasepriceschedules-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchases API from Rork — 23 operation(s) for inapppurchases.
  name: Rork In App Purchases API
  phrasing_intents:
  - id: inAppPurchases_getInstance
    intent: Get an in-app purchase (v1)
    question: How do I look up an in-app purchase with the older v1 API?
  - id: inAppPurchasesV2_createInstance
    intent: Create an in-app purchase
    question: How do I add a new in-app purchase to my app?
  - id: inAppPurchasesV2_getInstance
    intent: Get an in-app purchase (v2)
    question: How do I read the details of an in-app purchase with the v2 API?
  - id: inAppPurchasesV2_updateInstance
    intent: Update an in-app purchase
    question: How do I change the price or availability of an in-app purchase?
  - id: inAppPurchasesV2_deleteInstance
    intent: Delete an in-app purchase
    question: How do I remove an in-app purchase I no longer sell?
  - id: inAppPurchasesV2_appStoreReviewScreenshot_getToOneRelationship
    intent: Get an in-app purchase's review screenshot ID
    question: Which review screenshot ID is attached to an in-app purchase?
  - id: inAppPurchasesV2_appStoreReviewScreenshot_getToOneRelated
    intent: Get an in-app purchase's review screenshot
    question: How do I fetch the actual review screenshot image for an in-app purchase?
  - id: inAppPurchasesV2_content_getToOneRelationship
    intent: Get an in-app purchase's content ID
    question: Which content ID is attached to an in-app purchase?
  phrasing_ops: 25
  slug: rork-inapppurchases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseSubmissions API from Rork — 1 operation(s) for inapppurchasesubmissions.
  name: Rork In App Purchase Submissions API
  phrasing_intents:
  - id: inAppPurchaseSubmissions_createInstance
    intent: Submit an in-app purchase for review
    question: How do I submit an in-app purchase for App Review?
  phrasing_ops: 1
  slug: rork-inapppurchasesubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The InAppPurchaseVersions API from Rork — 8 operation(s) for inapppurchaseversions.
  name: Rork In App Purchase Versions API
  phrasing_intents:
  - id: inAppPurchaseVersions_createInstance
    intent: Create an in-app purchase version
    question: How do I create a new version of an in-app purchase?
  - id: inAppPurchaseVersions_getInstance
    intent: Get an in-app purchase version
    question: What price and availability does a given in-app purchase version have?
  - id: inAppPurchaseVersions_image_getToOneRelationship
    intent: Get the image ID of an in-app purchase version
    question: Which image ID is linked to an in-app purchase version?
  - id: inAppPurchaseVersions_image_getToOneRelated
    intent: Get the image of an in-app purchase version
    question: What image does an in-app purchase version actually have, with its full details?
  - id: inAppPurchaseVersions_images_getToManyRelationship
    intent: List image IDs for an in-app purchase version
    question: Which image IDs belong to an in-app purchase version?
  - id: inAppPurchaseVersions_images_getToManyRelated
    intent: List images of an in-app purchase version
    question: What images are attached to an in-app purchase version?
  - id: inAppPurchaseVersions_localizations_getToManyRelationship
    intent: List localization IDs for an in-app purchase version
    question: Which localization IDs are attached to an in-app purchase version?
  - id: inAppPurchaseVersions_localizations_getToManyRelated
    intent: List localizations of an in-app purchase version
    question: What localized descriptions exist for an in-app purchase version?
  phrasing_ops: 8
  slug: rork-inapppurchaseversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The MarketplaceSearchDetails API from Rork — 2 operation(s) for marketplacesearchdetails.
  name: Rork Marketplace Search Details API
  phrasing_intents:
  - id: marketplaceSearchDetails_createInstance
    intent: Create a marketplace search detail
    question: How do I add a new marketplace search detail for a product?
  - id: marketplaceSearchDetails_updateInstance
    intent: Update a marketplace search detail
    question: How do I change the marketplace search details for a product?
  - id: marketplaceSearchDetails_deleteInstance
    intent: Delete a marketplace search detail
    question: How do I remove a marketplace search detail I added by mistake?
  phrasing_ops: 3
  slug: rork-marketplacesearchdetails-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The MarketplaceWebhooks API from Rork — 2 operation(s) for marketplacewebhooks.
  name: Rork Marketplace Webhooks API
  phrasing_intents:
  - id: marketplaceWebhooks_getCollection
    intent: List marketplace webhooks
    question: Which webhooks are configured for my App Store Connect marketplace?
  - id: marketplaceWebhooks_createInstance
    intent: Create a marketplace webhook
    question: How do I send marketplace events to my own endpoint?
  - id: marketplaceWebhooks_updateInstance
    intent: Update a marketplace webhook
    question: Can I change the URL of an existing marketplace webhook?
  - id: marketplaceWebhooks_deleteInstance
    intent: Delete a marketplace webhook
    question: How do I stop a marketplace webhook from firing?
  phrasing_ops: 4
  slug: rork-marketplacewebhooks-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Metrics API from Rork — 15 operation(s) for metrics.
  name: Rork Metrics API
  phrasing_intents:
  - id: apps_betaTesterUsages_getMetrics
    intent: Get beta tester usage for an app
    question: How many beta testers used my app over a period?
  - id: betaGroups_betaTesterUsages_getMetrics
    intent: Get beta tester usage for a group
    question: How many testers used a specific beta group?
  - id: betaGroups_publicLinkUsages_getMetrics
    intent: Get public link usage for a group
    question: How many times has a beta group's public link been opened?
  - id: betaTesters_betaTesterUsages_getMetrics
    intent: Get usage for a beta tester
    question: How many builds has a specific beta tester used?
  - id: builds_betaBuildUsages_getMetrics
    intent: Get usage for a beta build
    question: How many times has a beta build been used?
  - id: gameCenterDetails_classicMatchmakingRequests_getMetrics
    intent: Get classic matchmaking requests for a game
    question: How many classic matchmaking requests did a game receive?
  - id: gameCenterDetails_ruleBasedMatchmakingRequests_getMetrics
    intent: Get rule-based matchmaking requests for a game
    question: How many rule-based matchmaking requests did a game receive?
  - id: gameCenterMatchmakingQueues_experimentMatchmakingQueueSizes_getMetrics
    intent: Get experiment queue sizes for a matchmaking queue
    question: What were the experiment matchmaking queue sizes over time?
  phrasing_ops: 15
  slug: rork-metrics-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Nominations API from Rork — 2 operation(s) for nominations.
  name: Rork Nominations API
  phrasing_intents:
  - id: nominations_getCollection
    intent: List award nominations
    question: Which award nominations are in a given state?
  - id: nominations_createInstance
    intent: Create an award nomination
    question: How do I nominate an app for an award?
  - id: nominations_getInstance
    intent: Get an award nomination
    question: What are the details of one award nomination?
  - id: nominations_updateInstance
    intent: Update an award nomination
    question: Can I change the details of an existing nomination?
  - id: nominations_deleteInstance
    intent: Delete an award nomination
    question: How do I remove an award nomination?
  phrasing_ops: 5
  slug: rork-nominations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The PassTypeIds API from Rork — 4 operation(s) for passtypeids.
  name: Rork Pass Type IDs API
  phrasing_intents:
  - id: passTypeIds_getCollection
    intent: List pass type IDs
    question: Which pass type IDs do I have in App Store Connect?
  - id: passTypeIds_createInstance
    intent: Create a pass type ID
    question: How do I register a new pass type ID for my app?
  - id: passTypeIds_getInstance
    intent: Get a pass type ID
    question: What are the details of one pass type ID?
  - id: passTypeIds_updateInstance
    intent: Update a pass type ID
    question: Can I change the settings of an existing pass type ID?
  - id: passTypeIds_deleteInstance
    intent: Delete a pass type ID
    question: Can I delete a pass type ID I no longer use?
  - id: passTypeIds_certificates_getToManyRelationship
    intent: List certificate IDs for a pass type ID
    question: Which certificate IDs are linked to a pass type ID?
  - id: passTypeIds_certificates_getToManyRelated
    intent: List certificates for a pass type ID
    question: What certificates are attached to a pass type ID?
  phrasing_ops: 7
  slug: rork-passtypeids-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The PreReleaseVersions API from Rork — 6 operation(s) for prereleaseversions.
  name: Rork Pre Release Versions API
  phrasing_intents:
  - id: preReleaseVersions_getCollection
    intent: List pre-release versions
    question: Which pre-release versions have been uploaded for an app?
  - id: preReleaseVersions_getInstance
    intent: Get a pre-release version
    question: What build and state does a specific pre-release version have?
  - id: preReleaseVersions_app_getToOneRelationship
    intent: Get the app ID of a pre-release version
    question: Which app ID is a pre-release version linked to?
  - id: preReleaseVersions_app_getToOneRelated
    intent: Get the full app record for a pre-release version
    question: Which app does a TestFlight pre-release version belong to, with its details?
  - id: preReleaseVersions_builds_getToManyRelationship
    intent: List build IDs of a pre-release version
    question: Which build IDs belong to a pre-release version?
  - id: preReleaseVersions_builds_getToManyRelated
    intent: List builds of a pre-release version
    question: What builds are included in a pre-release version?
  phrasing_ops: 6
  slug: rork-prereleaseversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Profiles API from Rork — 8 operation(s) for profiles.
  name: Rork Profiles API
  phrasing_intents:
  - id: profiles_getCollection
    intent: List provisioning profiles
    question: What provisioning profiles do I have in App Store Connect?
  - id: profiles_createInstance
    intent: Create a provisioning profile
    question: How do I create a new provisioning profile for a development team?
  - id: profiles_getInstance
    intent: Get a provisioning profile
    question: How do I view the details of one provisioning profile?
  - id: profiles_deleteInstance
    intent: Delete a provisioning profile
    question: How do I remove an old provisioning profile?
  - id: profiles_bundleId_getToOneRelationship
    intent: Get a profile's bundle ID ID
    question: Which bundle ID ID does a provisioning profile point to?
  - id: profiles_bundleId_getToOneRelated
    intent: Get a profile's bundle ID
    question: How do I fetch the bundle ID a provisioning profile is for?
  - id: profiles_certificates_getToManyRelationship
    intent: Get a profile's certificate IDs
    question: Which certificate IDs are attached to a provisioning profile?
  - id: profiles_certificates_getToManyRelated
    intent: Get a profile's certificates
    question: How do I fetch the actual certificates a provisioning profile uses?
  phrasing_ops: 10
  slug: rork-profiles-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The PromotedPurchases API from Rork — 2 operation(s) for promotedpurchases.
  name: Rork Promoted Purchases API
  phrasing_intents:
  - id: promotedPurchases_createInstance
    intent: Create a promoted purchase
    question: How do I promote an in-app purchase in the App Store?
  - id: promotedPurchases_getInstance
    intent: Get a promoted purchase
    question: What is the status of a promoted purchase?
  - id: promotedPurchases_updateInstance
    intent: Update a promoted purchase
    question: Can I change the settings of a promoted purchase?
  - id: promotedPurchases_deleteInstance
    intent: Delete a promoted purchase
    question: How do I stop promoting an in-app purchase?
  phrasing_ops: 4
  slug: rork-promotedpurchases-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The ReviewSubmissionItems API from Rork — 2 operation(s) for reviewsubmissionitems.
  name: Rork Review Submission Items API
  phrasing_intents:
  - id: reviewSubmissionItems_createInstance
    intent: Add an item to an App Review submission
    question: How do I add a new item to an App Review submission?
  - id: reviewSubmissionItems_updateInstance
    intent: Update an item in an App Review submission
    question: How do I edit an item already in an App Review submission?
  - id: reviewSubmissionItems_deleteInstance
    intent: Remove an item from an App Review submission
    question: How do I remove an item from an App Review submission?
  phrasing_ops: 3
  slug: rork-reviewsubmissionitems-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The ReviewSubmissions API from Rork — 4 operation(s) for reviewsubmissions.
  name: Rork Review Submissions API
  phrasing_intents:
  - id: reviewSubmissions_getCollection
    intent: List review submissions for an app
    question: Which review submissions have been submitted for an app?
  - id: reviewSubmissions_createInstance
    intent: Submit an app for review
    question: How do I submit an app for App Review?
  - id: reviewSubmissions_getInstance
    intent: Get a review submission
    question: What is the status of a review submission?
  - id: reviewSubmissions_updateInstance
    intent: Update a review submission
    question: Can I change a review submission after it's created?
  - id: reviewSubmissions_items_getToManyRelationship
    intent: List item ids in a review submission
    question: Which item ids are in a review submission?
  - id: reviewSubmissions_items_getToManyRelated
    intent: List the items in a review submission
    question: What items are included in a review submission?
  phrasing_ops: 6
  slug: rork-reviewsubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The RoutingAppCoverages API from Rork — 2 operation(s) for routingappcoverages.
  name: Rork Routing App Coverages API
  phrasing_intents:
  - id: routingAppCoverages_createInstance
    intent: Create a routing app coverage
    question: How do I create a routing app coverage for an app version?
  - id: routingAppCoverages_getInstance
    intent: Get a routing app coverage
    question: What routing app coverage is set up for an app version?
  - id: routingAppCoverages_updateInstance
    intent: Update a routing app coverage
    question: Can I change an existing routing app coverage?
  - id: routingAppCoverages_deleteInstance
    intent: Delete a routing app coverage
    question: How do I remove a routing app coverage?
  phrasing_ops: 4
  slug: rork-routingappcoverages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SalesReports API from Rork — 1 operation(s) for salesreports.
  name: Rork Sales Reports API
  phrasing_intents:
  - id: salesReports_getCollection
    intent: Get a sales report
    question: Can I download the App Store sales report for a vendor?
  phrasing_ops: 1
  slug: rork-salesreports-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SandboxTesters API from Rork — 2 operation(s) for sandboxtesters.
  name: Rork Sandbox Testers API
  slug: rork-sandboxtesters-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SandboxTestersClearPurchaseHistoryRequest API from Rork — 1 operation(s) for sandboxtestersclearpurchasehistoryrequest.
  name: Rork Sandbox Testers Clear Purchase History Request API
  slug: rork-sandboxtestersclearpurchasehistoryrequest-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The ScmGitReferences API from Rork — 1 operation(s) for scmgitreferences.
  name: Rork Scm Git References API
  phrasing_intents:
  - id: scmGitReferences_getInstance
    intent: Get a git reference in an App Store Connect repository
    question: What does a git reference in an App Store Connect repository point to?
  phrasing_ops: 1
  slug: rork-scmgitreferences-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The ScmProviders API from Rork — 4 operation(s) for scmproviders.
  name: Rork Scm Providers API
  phrasing_intents:
  - id: scmProviders_getCollection
    intent: List source control providers
    question: Which source control providers are configured for my Rork account?
  - id: scmProviders_getInstance
    intent: Get a source control provider
    question: What are the details of one source control provider?
  - id: scmProviders_repositories_getToManyRelationship
    intent: List repository IDs for an SCM provider
    question: Which repository IDs are linked to a source control provider?
  - id: scmProviders_repositories_getToManyRelated
    intent: List repositories for an SCM provider
    question: Which repositories are connected to a source control provider?
  phrasing_ops: 4
  slug: rork-scmproviders-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The ScmPullRequests API from Rork — 1 operation(s) for scmpullrequests.
  name: Rork Scm Pull Requests API
  phrasing_intents:
  - id: scmPullRequests_getInstance
    intent: Get an SCM pull request
    question: What are the details of a specific source control pull request?
  phrasing_ops: 1
  slug: rork-scmpullrequests-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The ScmRepositories API from Rork — 6 operation(s) for scmrepositories.
  name: Rork Scm Repositories API
  phrasing_intents:
  - id: scmRepositories_getCollection
    intent: List source control repositories
    question: Which source control repositories are connected to my App Store Connect account?
  - id: scmRepositories_getInstance
    intent: Get a source control repository
    question: What provider and branch does a specific source control repository use?
  - id: scmRepositories_gitReferences_getToManyRelationship
    intent: Count a repository's git references
    question: How many git references does a source control repository have?
  - id: scmRepositories_gitReferences_getToManyRelated
    intent: List a repository's git references
    question: What branches and tags does a connected source control repository have?
  - id: scmRepositories_pullRequests_getToManyRelationship
    intent: Count a repository's pull requests
    question: How many pull requests does a source control repository have?
  - id: scmRepositories_pullRequests_getToManyRelated
    intent: List a repository's pull requests
    question: Which pull requests are open on a connected source control repository?
  phrasing_ops: 6
  slug: rork-scmrepositories-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionAppStoreReviewScreenshots API from Rork — 2 operation(s) for subscriptionappstorereviewscreenshots.
  name: Rork Subscription App Store Review Screenshots API
  phrasing_intents:
  - id: subscriptionAppStoreReviewScreenshots_createInstance
    intent: Add a screenshot for a subscription app review
    question: How do I upload a screenshot for an app's subscription review?
  - id: subscriptionAppStoreReviewScreenshots_getInstance
    intent: Get a subscription app review screenshot
    question: What does a subscription app review screenshot contain?
  - id: subscriptionAppStoreReviewScreenshots_updateInstance
    intent: Update a subscription app review screenshot
    question: Can I replace an existing screenshot on a subscription app review?
  - id: subscriptionAppStoreReviewScreenshots_deleteInstance
    intent: Delete a subscription app review screenshot
    question: How do I remove a screenshot from a subscription app review?
  phrasing_ops: 4
  slug: rork-subscriptionappstorereviewscreenshots-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionAvailabilities API from Rork — 4 operation(s) for subscriptionavailabilities.
  name: Rork Subscription Availabilities API
  phrasing_intents:
  - id: subscriptionAvailabilities_createInstance
    intent: Create a subscription availability
    question: How do I make a subscription available in a new territory?
  - id: subscriptionAvailabilities_getInstance
    intent: Get a subscription availability
    question: What territories is a subscription available in?
  - id: subscriptionAvailabilities_availableTerritories_getToManyRelationship
    intent: List territory IDs a subscription is available in
    question: Which territory IDs does a subscription availability cover?
  - id: subscriptionAvailabilities_availableTerritories_getToManyRelated
    intent: List territories a subscription is available in
    question: In which countries is a subscription available?
  phrasing_ops: 4
  slug: rork-subscriptionavailabilities-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionGracePeriods API from Rork — 1 operation(s) for subscriptiongraceperiods.
  name: Rork Subscription Grace Periods API
  phrasing_intents:
  - id: subscriptionGracePeriods_getInstance
    intent: Get a subscription grace period
    question: What does a subscription grace period look like?
  - id: subscriptionGracePeriods_updateInstance
    intent: Update a subscription grace period
    question: How do I change a subscription grace period?
  phrasing_ops: 2
  slug: rork-subscriptiongraceperiods-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionGroupLocalizations API from Rork — 4 operation(s) for subscriptiongrouplocalizations.
  name: Rork Subscription Group Localizations API
  phrasing_intents:
  - id: subscriptionGroupLocalizationsV2_createInstance
    intent: Create a subscription group localization (v2)
    question: How do I localize a subscription group's name and description in a new language?
  - id: subscriptionGroupLocalizationsV2_getInstance
    intent: Get a subscription group localization (v2)
    question: What name and description does a subscription group localization have in a given language?
  - id: subscriptionGroupLocalizationsV2_updateInstance
    intent: Update a subscription group localization (v2)
    question: Can I change the localized name or description of a subscription group?
  - id: subscriptionGroupLocalizationsV2_deleteInstance
    intent: Delete a subscription group localization (v2)
    question: How do I remove a language localization from a subscription group?
  - id: subscriptionGroupLocalizations_createInstance
    intent: Create a subscription group localization (v1)
    question: How do I localize a subscription group's name and description in a new language with the v1 API?
  - id: subscriptionGroupLocalizations_getInstance
    intent: Get a subscription group localization (v1)
    question: What name and description does a subscription group localization have in a given language?
  - id: subscriptionGroupLocalizations_updateInstance
    intent: Update a subscription group localization (v1)
    question: Can I change the localized name or description of a subscription group?
  - id: subscriptionGroupLocalizations_deleteInstance
    intent: Delete a subscription group localization (v1)
    question: How do I remove a language localization from a subscription group with the v1 API?
  phrasing_ops: 8
  slug: rork-subscriptiongrouplocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionGroupSubmissions API from Rork — 1 operation(s) for subscriptiongroupsubmissions.
  name: Rork Subscription Group Submissions API
  phrasing_intents:
  - id: subscriptionGroupSubmissions_createInstance
    intent: Submit a subscription group for review
    question: How do I submit a subscription group for App Review?
  phrasing_ops: 1
  slug: rork-subscriptiongroupsubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionGroupVersions API from Rork — 4 operation(s) for subscriptiongroupversions.
  name: Rork Subscription Group Versions API
  phrasing_intents:
  - id: subscriptionGroupVersions_createInstance
    intent: Create a subscription group version
    question: How do I create a new version of an App Review subscription group?
  - id: subscriptionGroupVersions_getInstance
    intent: Get a subscription group version
    question: What are the details of a particular subscription group version?
  - id: subscriptionGroupVersions_localizations_getToManyRelationship
    intent: List IDs of a group version's localizations
    question: Can I get only the IDs of the localizations for a subscription group version?
  - id: subscriptionGroupVersions_localizations_getToManyRelated
    intent: List a group version's localized versions
    question: What localized versions exist for a subscription group version?
  phrasing_ops: 4
  slug: rork-subscriptiongroupversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionImages API from Rork — 4 operation(s) for subscriptionimages.
  name: Rork Subscription Images API
  phrasing_intents:
  - id: subscriptionImages_createInstance
    intent: Create a subscription image
    question: How do I upload a promotional image for a subscription?
  - id: subscriptionImages_getInstance
    intent: Get a subscription image
    question: What image is set for a subscription?
  - id: subscriptionImages_updateInstance
    intent: Update a subscription image
    question: How do I change an existing subscription image?
  - id: subscriptionImages_deleteInstance
    intent: Delete a subscription image
    question: Can I remove a subscription image?
  - id: subscriptionImagesV2_createInstance
    intent: Create a subscription image (v2)
    question: Can I create a subscription image with the v2 endpoint?
  - id: subscriptionImagesV2_getInstance
    intent: Get a subscription image (v2)
    question: Can I fetch a subscription image with the v2 endpoint?
  - id: subscriptionImagesV2_updateInstance
    intent: Update a subscription image (v2)
    question: Can I edit a subscription image with the v2 endpoint?
  - id: subscriptionImagesV2_deleteInstance
    intent: Delete a subscription image (v2)
    question: Can I delete a subscription image with the v2 endpoint?
  phrasing_ops: 8
  slug: rork-subscriptionimages-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionIntroductoryOffers API from Rork — 2 operation(s) for subscriptionintroductoryoffers.
  name: Rork Subscription Introductory Offers API
  phrasing_intents:
  - id: subscriptionIntroductoryOffers_createInstance
    intent: Create a subscription introductory offer
    question: How do I create a limited-time introductory offer for a subscription?
  - id: subscriptionIntroductoryOffers_updateInstance
    intent: Update a subscription introductory offer
    question: Can I change the discount or duration of an existing introductory offer?
  - id: subscriptionIntroductoryOffers_deleteInstance
    intent: Delete a subscription introductory offer
    question: Can I remove an introductory offer from a subscription?
  phrasing_ops: 3
  slug: rork-subscriptionintroductoryoffers-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionLocalizations API from Rork — 4 operation(s) for subscriptionlocalizations.
  name: Rork Subscription Localizations API
  phrasing_intents:
  - id: subscriptionLocalizationsV2_createInstance
    intent: Create a subscription localization (v2)
    question: How do I add a localized description for a subscription in the v2 API?
  - id: subscriptionLocalizationsV2_getInstance
    intent: Get a subscription localization (v2)
    question: What does a subscription localization contain in the v2 API?
  - id: subscriptionLocalizationsV2_updateInstance
    intent: Update a subscription localization (v2)
    question: Can I change the localized text of a subscription in the v2 API?
  - id: subscriptionLocalizationsV2_deleteInstance
    intent: Delete a subscription localization (v2)
    question: How do I remove a localized subscription description in the v2 API?
  - id: subscriptionLocalizations_createInstance
    intent: Create a subscription localization (v1)
    question: How do I create a localized subscription description with the v1 API?
  - id: subscriptionLocalizations_getInstance
    intent: Get a subscription localization (v1)
    question: What does a subscription localization contain in the v1 API?
  - id: subscriptionLocalizations_updateInstance
    intent: Update a subscription localization (v1)
    question: Can I change the localized text of a subscription in the v1 API?
  - id: subscriptionLocalizations_deleteInstance
    intent: Delete a subscription localization (v1)
    question: How do I remove a localized subscription description in the v1 API?
  phrasing_ops: 8
  slug: rork-subscriptionlocalizations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionOfferCodeCustomCodes API from Rork — 2 operation(s) for subscriptionoffercodecustomcodes.
  name: Rork Subscription Offer Code Custom Codes API
  phrasing_intents:
  - id: subscriptionOfferCodeCustomCodes_createInstance
    intent: Create a custom code for an offer code
    question: How do I generate a custom code for a subscription offer code?
  - id: subscriptionOfferCodeCustomCodes_getInstance
    intent: Get a custom code for an offer code
    question: What are the details of a custom code on an offer code?
  - id: subscriptionOfferCodeCustomCodes_updateInstance
    intent: Update a custom code for an offer code
    question: Can I change the details of a custom code on an offer code?
  phrasing_ops: 3
  slug: rork-subscriptionoffercodecustomcodes-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionOfferCodeOneTimeUseCodes API from Rork — 3 operation(s) for subscriptionoffercodeonetimeusecodes.
  name: Rork Subscription Offer Code One Time Use Codes API
  phrasing_intents:
  - id: subscriptionOfferCodeOneTimeUseCodes_createInstance
    intent: Create a one-time-use offer code
    question: How do I generate a one-time-use code for a subscription offer?
  - id: subscriptionOfferCodeOneTimeUseCodes_getInstance
    intent: Get a one-time-use code
    question: What are the details of a one-time-use offer code?
  - id: subscriptionOfferCodeOneTimeUseCodes_updateInstance
    intent: Update a one-time-use code
    question: Can I deactivate a one-time-use code?
  - id: subscriptionOfferCodeOneTimeUseCodes_values_getToOneRelated
    intent: Get the values of a one-time-use code
    question: What values does a one-time-use code have?
  phrasing_ops: 4
  slug: rork-subscriptionoffercodeonetimeusecodes-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionOfferCodes API from Rork — 8 operation(s) for subscriptionoffercodes.
  name: Rork Subscription Offer Codes API
  phrasing_intents:
  - id: subscriptionOfferCodes_createInstance
    intent: Create a subscription offer code
    question: How do I generate a promo code for a subscription offer?
  - id: subscriptionOfferCodes_getInstance
    intent: Get a subscription offer code
    question: What is the status of a subscription offer code?
  - id: subscriptionOfferCodes_updateInstance
    intent: Update a subscription offer code
    question: Can I change the price or territory on an existing subscription offer code?
  - id: subscriptionOfferCodes_customCodes_getToManyRelationship
    intent: List custom codes for an offer code
    question: Which custom codes are attached to a subscription offer code?
  - id: subscriptionOfferCodes_customCodes_getToManyRelated
    intent: List custom codes for an offer code
    question: What custom codes were generated for a subscription offer code?
  - id: subscriptionOfferCodes_oneTimeUseCodes_getToManyRelationship
    intent: List one-time-use codes for an offer code
    question: Which one-time-use codes were created for a subscription offer code?
  - id: subscriptionOfferCodes_oneTimeUseCodes_getToManyRelated
    intent: List one-time-use codes for an offer code
    question: What one-time-use codes were generated for a subscription offer code?
  - id: subscriptionOfferCodes_prices_getToManyRelationship
    intent: List prices for an offer code
    question: Which prices are set on a subscription offer code?
  phrasing_ops: 9
  slug: rork-subscriptionoffercodes-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionPlanAvailabilities API from Rork — 4 operation(s) for subscriptionplanavailabilities.
  name: Rork Subscription Plan Availabilities API
  phrasing_intents:
  - id: subscriptionPlanAvailabilities_createInstance
    intent: Create a plan's territory availability
    question: How do I make a subscription plan available in certain territories?
  - id: subscriptionPlanAvailabilities_getInstance
    intent: Get a plan's territory availability
    question: Which territories is a given plan availability set for?
  - id: subscriptionPlanAvailabilities_updateInstance
    intent: Update a plan's territory availability
    question: Can I change the territories a plan is available in?
  - id: subscriptionPlanAvailabilities_availableTerritories_getToManyRelationship
    intent: List territory ids a plan is available in
    question: Can I get just the territory IDs a plan is available in?
  - id: subscriptionPlanAvailabilities_availableTerritories_replaceToManyRelationship
    intent: Set the territories a plan is available in
    question: How do I replace the territories a plan is available in?
  - id: subscriptionPlanAvailabilities_availableTerritories_getToManyRelated
    intent: List territories a plan is available in
    question: Which countries is a subscription plan available in?
  phrasing_ops: 6
  slug: rork-subscriptionplanavailabilities-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionPricePoints API from Rork — 4 operation(s) for subscriptionpricepoints.
  name: Rork Subscription Price Points API
  phrasing_intents:
  - id: subscriptionPricePoints_getInstance
    intent: Get a subscription price point
    question: What does a subscription price point cost in a given territory?
  - id: subscriptionPricePoints_adjustedEqualizations_getToManyRelated
    intent: List adjusted equalizations for a price point
    question: How do I see the adjusted equalization prices a subscription price point has?
  - id: subscriptionPricePoints_equalizations_getToManyRelationship
    intent: Get IDs of equalized price points
    question: Can I get only the IDs of the price points a subscription price point is equalized with?
  - id: subscriptionPricePoints_equalizations_getToManyRelated
    intent: List equalized price points for a price point
    question: Which price points are equalized with a given subscription price point?
  phrasing_ops: 4
  slug: rork-subscriptionpricepoints-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionPrices API from Rork — 2 operation(s) for subscriptionprices.
  name: Rork Subscription Prices API
  phrasing_intents:
  - id: subscriptionPrices_createInstance
    intent: Create a subscription price
    question: How do I add a price for a subscription in App Store Connect?
  - id: subscriptionPrices_deleteInstance
    intent: Delete a subscription price
    question: How do I remove a price from a subscription?
  phrasing_ops: 2
  slug: rork-subscriptionprices-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionPromotionalOffers API from Rork — 4 operation(s) for subscriptionpromotionaloffers.
  name: Rork Subscription Promotional Offers API
  phrasing_intents:
  - id: subscriptionPromotionalOffers_createInstance
    intent: Create a subscription promotional offer
    question: How do I create a promotional offer for a subscription?
  - id: subscriptionPromotionalOffers_getInstance
    intent: Get a subscription promotional offer
    question: What prices and territories are attached to a promotional offer?
  - id: subscriptionPromotionalOffers_updateInstance
    intent: Update a subscription promotional offer
    question: Can I change the prices on an existing promotional offer?
  - id: subscriptionPromotionalOffers_deleteInstance
    intent: Delete a subscription promotional offer
    question: How do I remove a promotional offer?
  - id: subscriptionPromotionalOffers_prices_getToManyRelationship
    intent: List IDs of a promotional offer's prices
    question: Which price IDs belong to a promotional offer?
  - id: subscriptionPromotionalOffers_prices_getToManyRelated
    intent: List a promotional offer's prices
    question: What prices are attached to a promotional offer?
  phrasing_ops: 6
  slug: rork-subscriptionpromotionaloffers-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Subscriptions API from Rork — 28 operation(s) for subscriptions.
  name: Rork Subscriptions API
  phrasing_intents:
  - id: subscriptions_createInstance
    intent: Create a subscription
    question: How do I create a subscription for my app?
  - id: subscriptions_getInstance
    intent: Get a subscription
    question: What are the details of a subscription?
  - id: subscriptions_updateInstance
    intent: Update a subscription
    question: How do I change a subscription's details?
  - id: subscriptions_deleteInstance
    intent: Delete a subscription
    question: How do I delete a subscription?
  - id: subscriptions_appStoreReviewScreenshot_getToOneRelationship
    intent: Get a subscription's review screenshot ID
    question: Which review screenshot ID is attached to a subscription?
  - id: subscriptions_appStoreReviewScreenshot_getToOneRelated
    intent: Get a subscription's App Review screenshot
    question: Can I fetch the App Review screenshot attached to an App Review submission?
  - id: subscriptions_images_getToManyRelationship
    intent: List a subscription's image IDs
    question: Which image IDs belong to a subscription?
  - id: subscriptions_images_getToManyRelated
    intent: List a subscription's images
    question: What images are attached to a subscription?
  phrasing_ops: 32
  slug: rork-subscriptions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionSubmissions API from Rork — 1 operation(s) for subscriptionsubmissions.
  name: Rork Subscription Submissions API
  phrasing_intents:
  - id: subscriptionSubmissions_createInstance
    intent: Submit an app subscription for review
    question: How do I submit an in-app subscription for App Review?
  phrasing_ops: 1
  slug: rork-subscriptionsubmissions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The SubscriptionVersions API from Rork — 8 operation(s) for subscriptionversions.
  name: Rork Subscription Versions API
  phrasing_intents:
  - id: subscriptionVersions_createInstance
    intent: Create a subscription version
    question: How do I create a new version of an auto-renewable subscription?
  - id: subscriptionVersions_getInstance
    intent: Get a subscription version
    question: What is the current state of a subscription version?
  - id: subscriptionVersions_image_getToOneRelationship
    intent: Get the image link for a version
    question: Which image is linked to a subscription version?
  - id: subscriptionVersions_image_getToOneRelated
    intent: Get the image of a subscription version
    question: What image is set for an auto-renewable subscription version?
  - id: subscriptionVersions_images_getToManyRelationship
    intent: List image IDs for a version
    question: Which image IDs are attached to a subscription version?
  - id: subscriptionVersions_images_getToManyRelated
    intent: List images for a subscription version
    question: What images are attached to a subscription version?
  - id: subscriptionVersions_localizations_getToManyRelationship
    intent: List localization IDs for a version
    question: Which localization IDs are attached to a subscription version?
  - id: subscriptionVersions_localizations_getToManyRelated
    intent: List localizations for a subscription version
    question: What localized names and descriptions exist for a subscription version?
  phrasing_ops: 8
  slug: rork-subscriptionversions-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Territories API from Rork — 1 operation(s) for territories.
  name: Rork Territories API
  phrasing_intents:
  - id: territories_getCollection
    intent: List territories
    question: Which countries and regions are available for app distribution?
  phrasing_ops: 1
  slug: rork-territories-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The TerritoryAvailabilities API from Rork — 1 operation(s) for territoryavailabilities.
  name: Rork Territory Availabilities API
  phrasing_intents:
  - id: territoryAvailabilities_updateInstance
    intent: Update a territory availability
    question: Can I change which territories an app is available in?
  phrasing_ops: 1
  slug: rork-territoryavailabilities-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The UserInvitations API from Rork — 4 operation(s) for userinvitations.
  name: Rork User Invitations API
  phrasing_intents:
  - id: userInvitations_getCollection
    intent: List user invitations
    question: Which team members have been invited to our App Store Connect team?
  - id: userInvitations_createInstance
    intent: Invite a team member
    question: How do I invite a new team member to App Store Connect?
  - id: userInvitations_getInstance
    intent: Get a user invitation
    question: Has a specific team invitation been sent?
  - id: userInvitations_deleteInstance
    intent: Revoke a user invitation
    question: How do I withdraw an invitation sent to the wrong person?
  - id: userInvitations_visibleApps_getToManyRelationship
    intent: List app IDs a user invitation covers
    question: Which app IDs are included in a user invitation?
  - id: userInvitations_visibleApps_getToManyRelated
    intent: List apps a user invitation covers
    question: What app names are included in a user invitation?
  phrasing_ops: 6
  slug: rork-userinvitations-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Users API from Rork — 4 operation(s) for users.
  name: Rork Users API
  phrasing_intents:
  - id: users_getCollection
    intent: List users
    question: Which users have a given role?
  - id: users_getInstance
    intent: Get a user
    question: What roles does a particular user have?
  - id: users_updateInstance
    intent: Update a user
    question: How do I change a user's roles?
  - id: users_deleteInstance
    intent: Delete a user
    question: How do I remove a user from the App Store Connect API?
  - id: users_visibleApps_getToManyRelationship
    intent: List a user's visible app IDs
    question: Which app IDs are visible to a user?
  - id: users_visibleApps_createToManyRelationship
    intent: Add apps to a user's visible apps
    question: How do I let a user see an additional app?
  - id: users_visibleApps_replaceToManyRelationship
    intent: Replace a user's visible apps
    question: How do I set exactly which apps a user can see?
  - id: users_visibleApps_deleteToManyRelationship
    intent: Remove apps from a user's visible apps
    question: How do I hide an app from a user?
  phrasing_ops: 9
  slug: rork-users-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The WebhookPings API from Rork — 1 operation(s) for webhookpings.
  name: Rork Webhook Pings API
  phrasing_intents:
  - id: webhookPings_createInstance
    intent: Send a test ping to a webhook
    question: How do I test that my webhook endpoint receives App Store Connect pings?
  phrasing_ops: 1
  slug: rork-webhookpings-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Webhooks API from Rork — 4 operation(s) for webhooks.
  name: Rork Webhooks API
  phrasing_intents:
  - id: webhooks_createInstance
    intent: Create a webhook subscription
    question: How do I subscribe to App Store Connect events with a webhook?
  - id: webhooks_getInstance
    intent: Get a webhook subscription
    question: What URL and status does a webhook subscription have?
  - id: webhooks_updateInstance
    intent: Update a webhook subscription
    question: Can I change the URL of an existing webhook?
  - id: webhooks_deleteInstance
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving events?
  - id: webhooks_deliveries_getToManyRelationship
    intent: List delivery IDs for a webhook
    question: Can I get just the delivery IDs for a webhook?
  - id: webhooks_deliveries_getToManyRelated
    intent: List deliveries for a webhook
    question: Which events did a webhook actually deliver?
  phrasing_ops: 6
  slug: rork-webhooks-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The WinBackOffers API from Rork — 4 operation(s) for winbackoffers.
  name: Rork Win Back Offers API
  phrasing_intents:
  - id: winBackOffers_createInstance
    intent: Create a win-back offer
    question: How do I create a win-back offer for a customer who stopped using my subscription?
  - id: winBackOffers_getInstance
    intent: Get a win-back offer
    question: What prices and territories are attached to a win-back offer?
  - id: winBackOffers_updateInstance
    intent: Update a win-back offer
    question: Can I change the prices on an existing win-back offer?
  - id: winBackOffers_deleteInstance
    intent: Delete a win-back offer
    question: How do I remove a win-back offer I no longer need?
  - id: winBackOffers_prices_getToManyRelationship
    intent: List price ids on a win-back offer
    question: Which price ids are attached to a win-back offer?
  - id: winBackOffers_prices_getToManyRelated
    intent: List prices on a win-back offer
    question: What price points are available for a win-back offer in a given territory?
  phrasing_ops: 6
  slug: rork-winbackoffers-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Analytics Reports API from Rork — 3 operation(s) for analytics reports.
  name: Rork Analytics Reports API
  phrasing_intents:
  - id: analyticsReports_getInstance
    intent: Get an analytics report
    question: How do I fetch one App Store Connect analytics report by ID?
  - id: analyticsReports_instances_getToManyRelationship
    intent: List instance IDs of an analytics report
    question: Can I get just the instance linkages for an analytics report?
  - id: analyticsReports_instances_getToManyRelated
    intent: List data rows of an analytics report
    question: How do I pull the actual data rows behind an analytics report?
  phrasing_ops: 3
  slug: rork-analytics-reports-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The App Categories API from Rork — 6 operation(s) for app categories.
  name: Rork App Categories API
  phrasing_intents:
  - id: appCategories_getCollection
    intent: List app categories
    question: What app categories exist for a given platform?
  - id: appCategories_getInstance
    intent: Get an app category
    question: How do I look up one app category by ID?
  - id: appCategories_parent_getToOneRelationship
    intent: Get an app category's parent ID
    question: Can I get just the parent category ID for an app category?
  - id: appCategories_parent_getToOneRelated
    intent: Get an app category's parent
    question: How do I fetch the parent category of an app category?
  - id: appCategories_subcategories_getToManyRelationship
    intent: Get an app category's subcategory IDs
    question: Can I get only the subcategory IDs under an app category?
  - id: appCategories_subcategories_getToManyRelated
    intent: List an app category's subcategories
    question: How do I list the subcategories under an app category?
  phrasing_ops: 6
  slug: rork-app-categories-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The App Events API from Rork — 4 operation(s) for app events.
  name: Rork App Events API
  phrasing_intents:
  - id: appEvents_createInstance
    intent: Create an app event
    question: How do I create an app event for a new campaign?
  - id: appEvents_getInstance
    intent: Get an app event
    question: How do I look up an app event by ID?
  - id: appEvents_updateInstance
    intent: Update an app event
    question: How do I change an existing app event?
  - id: appEvents_deleteInstance
    intent: Delete an app event
    question: How do I remove an app event?
  - id: appEvents_localizations_getToManyRelationship
    intent: List localization IDs for an app event
    question: Can I get only the localization IDs for an app event?
  - id: appEvents_localizations_getToManyRelated
    intent: List localizations of an app event
    question: How do I get the localized text for an app event?
  phrasing_ops: 6
  slug: rork-app-events-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The App Previews API from Rork — 2 operation(s) for app previews.
  name: Rork App Previews API
  phrasing_intents:
  - id: appPreviews_createInstance
    intent: Upload an app preview
    question: How do I upload a video preview for my app?
  - id: appPreviews_getInstance
    intent: Get an app preview
    question: What video and size does a preview have?
  - id: appPreviews_updateInstance
    intent: Update an app preview
    question: Can I change the video of an existing app preview?
  - id: appPreviews_deleteInstance
    intent: Delete an app preview
    question: How do I remove a preview from an app preview set?
  phrasing_ops: 4
  slug: rork-app-previews-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Beta Testers API from Rork — 9 operation(s) for beta testers.
  name: Rork Beta Testers API
  phrasing_intents:
  - id: betaTesters_getCollection
    intent: List beta testers
    question: Who is on my TestFlight beta tester list?
  - id: betaTesters_createInstance
    intent: Add a beta tester
    question: How do I add a new tester to my TestFlight beta group?
  - id: betaTesters_getInstance
    intent: Get a beta tester
    question: What details are stored for one beta tester?
  - id: betaTesters_deleteInstance
    intent: Remove a beta tester
    question: How do I remove a tester from my TestFlight beta group?
  - id: betaTesters_apps_getToManyRelationship
    intent: List apps a tester is on
    question: Which apps is a given tester enrolled in?
  - id: betaTesters_apps_deleteToManyRelationship
    intent: Remove a tester from apps
    question: How do I take a tester off an app?
  - id: betaTesters_apps_getToManyRelated
    intent: List the apps a beta tester is invited to
    question: Which apps has a given beta tester been invited to test?
  - id: betaTesters_betaGroups_getToManyRelationship
    intent: List beta groups a tester is in
    question: Which TestFlight beta groups is a tester enrolled in?
  phrasing_ops: 16
  slug: rork-beta-testers-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Merchant IDs API from Rork — 4 operation(s) for merchant ids.
  name: Rork Merchant IDs API
  phrasing_intents:
  - id: merchantIds_getCollection
    intent: List merchant IDs
    question: Which merchant IDs have I registered for passbook?
  - id: merchantIds_createInstance
    intent: Create a merchant ID
    question: How do I register a new merchant ID for passbook?
  - id: merchantIds_getInstance
    intent: Get a merchant ID
    question: What details are stored for one merchant ID?
  - id: merchantIds_updateInstance
    intent: Update a merchant ID
    question: Can I change the details of an existing merchant ID?
  - id: merchantIds_deleteInstance
    intent: Delete a merchant ID
    question: Can I delete a merchant ID I no longer use?
  - id: merchantIds_certificates_getToManyRelationship
    intent: List certificate IDs for a merchant ID
    question: Which certificate identifiers belong to a merchant ID?
  - id: merchantIds_certificates_getToManyRelated
    intent: List certificates for a merchant ID
    question: What certificates are attached to a merchant ID?
  phrasing_ops: 7
  slug: rork-merchant-ids-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Subscription groups API from Rork — 8 operation(s) for subscription groups.
  name: Rork Subscription groups API
  phrasing_intents:
  - id: subscriptionGroups_createInstance
    intent: Create a subscription group
    question: How do I group several subscriptions together?
  - id: subscriptionGroups_getInstance
    intent: Get a subscription group
    question: What is configured on a subscription group?
  - id: subscriptionGroups_updateInstance
    intent: Update a subscription group
    question: How do I change a subscription group's settings?
  - id: subscriptionGroups_deleteInstance
    intent: Delete a subscription group
    question: How do I delete a subscription group?
  - id: subscriptionGroups_subscriptionGroupLocalizations_getToManyRelationship
    intent: List a subscription group's localizations
    question: Which localizations are attached to a subscription group?
  - id: subscriptionGroups_subscriptionGroupLocalizations_getToManyRelated
    intent: List a subscription group's localized names
    question: What localized names does a subscription group have?
  - id: subscriptionGroups_subscriptions_getToManyRelationship
    intent: List a subscription group's subscriptions
    question: Which subscriptions belong to a subscription group?
  - id: subscriptionGroups_subscriptions_getToManyRelated
    intent: List a subscription group's subscriptions
    question: Which subscriptions are in a subscription group?
  phrasing_ops: 10
  slug: rork-subscription-groups-api
- baseURL: https://api.appstoreconnect.apple.com/
  baseurl_source: declared
  description: The Webhook Deliveries API from Rork — 1 operation(s) for webhook deliveries.
  name: Rork Webhook Deliveries API
  phrasing_intents:
  - id: webhookDeliveries_createInstance
    intent: Deliver a webhook event
    question: How do I send a webhook delivery to my server?
  phrasing_ops: 1
  slug: rork-webhook-deliveries-api
artifact_total: 274
common:
- group: other
  href: https://artifacts.apis.io/rork/capabilities/rork-capability-edges.yml
  title: Rork Business Capability Map
  type: CapabilityMap
  url: capabilities/rork-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rork/agentic-access/rork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rork-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rork/plans/rork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rork-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rork/rules/rork-rules.yml
  title: ''
  type: Spectral
  url: rules/rork-rules.yml
- group: design
  href: https://artifacts.apis.io/rork/json-ld/rork-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rork-context.jsonld
- group: design
  href: https://artifacts.apis.io/rork/vocabulary/rork-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rork-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rork/data-model/rork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rork-data-model.yml
- group: design
  href: https://artifacts.apis.io/rork/errors/rork-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rork-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rork/conformance/rork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rork-conformance.yml
- group: other
  href: https://artifacts.apis.io/rork/overlays/rork-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rork-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rork/llms/rork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rork-llms.txt
- group: other
  href: https://artifacts.apis.io/rork/a2a/rork-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rork-a2a.yml
- group: build
  href: https://artifacts.apis.io/rork/mcp/rork-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rork-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rork/mcp/rork-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rork-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rork/well-known/rork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rork-well-known.yml
- group: other
  href: https://artifacts.apis.io/rork/hosts/rork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rork-hosts.yml
- group: other
  href: https://artifacts.apis.io/rork/vendors/rork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rork-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rork/authentication/rork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rork-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rork/security/rork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rork.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rork.com
- group: commercial
  title: ''
  type: Pricing
  url: https://rork.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://rork.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://rork.com/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rork.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rork.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://rork.com/support
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rork.com
- group: start
  title: ''
  type: SignUp
  url: https://rork.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rork
- group: commercial
  href: https://artifacts.apis.io/rork/terms/rork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rork/privacy/rork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rork/eligibility/rork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rork-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rork/data-license/rork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rork-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://rork.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.rork.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.rork.com/.well-known/skills/index.json
created: '2026-10-29'
description: Rork is a cross‑platform AI‑powered app builder that enables creators to design, develop, and launch mobile (iOS, Android) and web applications without writing code. Leveraging generative AI, Rork automates UI design, backend integration, and publishing, allowing businesses to bring tools, social apps, and games to the App Store and Google Play within hours. The platform offers a visual editor, pre‑built components, and one‑click deployment, positioning Rork as a fast, no‑code solution for modern app development.
finops:
- has_sources: true
  method: derived
  name: Rork Finops
  primary_unit: ''
  service_category: ''
  slug: rork-finops
  template: true
image: https://rork.com/og-image.png?v=2
json_schemas:
- name: AccessibilityDeclarationCreateRequest
  property_count: 1
  slug: rork-accessibility-declaration-create-request
- name: AccessibilityDeclarationResponse
  property_count: 2
  slug: rork-accessibility-declaration-response
- name: AccessibilityDeclarationUpdateRequest
  property_count: 1
  slug: rork-accessibility-declaration-update-request
- name: ActorResponse
  property_count: 2
  slug: rork-actor-response
- name: ActorsResponse
  property_count: 3
  slug: rork-actors-response
- name: AgeRatingDeclarationResponse
  property_count: 2
  slug: rork-age-rating-declaration-response
- name: AgeRatingDeclarationUpdateRequest
  property_count: 1
  slug: rork-age-rating-declaration-update-request
- name: AlternativeDistributionDomainCreateRequest
  property_count: 1
  slug: rork-alternative-distribution-domain-create-request
- name: AlternativeDistributionDomainResponse
  property_count: 2
  slug: rork-alternative-distribution-domain-response
- name: AlternativeDistributionDomainsResponse
  property_count: 3
  slug: rork-alternative-distribution-domains-response
- name: AlternativeDistributionKeyCreateRequest
  property_count: 1
  slug: rork-alternative-distribution-key-create-request
- name: AlternativeDistributionKeyResponse
  property_count: 2
  slug: rork-alternative-distribution-key-response
- name: AlternativeDistributionKeysResponse
  property_count: 3
  slug: rork-alternative-distribution-keys-response
- name: AlternativeDistributionPackageCreateRequest
  property_count: 1
  slug: rork-alternative-distribution-package-create-request
- name: AlternativeDistributionPackageDeltaResponse
  property_count: 2
  slug: rork-alternative-distribution-package-delta-response
- name: AlternativeDistributionPackageDeltasResponse
  property_count: 3
  slug: rork-alternative-distribution-package-deltas-response
- name: AlternativeDistributionPackageResponse
  property_count: 3
  slug: rork-alternative-distribution-package-response
- name: AlternativeDistributionPackageVariantResponse
  property_count: 2
  slug: rork-alternative-distribution-package-variant-response
- name: AlternativeDistributionPackageVariantsResponse
  property_count: 3
  slug: rork-alternative-distribution-package-variants-response
- name: AlternativeDistributionPackageVersionDeltasLinkagesResponse
  property_count: 3
  slug: rork-alternative-distribution-package-version-deltas-linkages-response
- name: AlternativeDistributionPackageVersionResponse
  property_count: 3
  slug: rork-alternative-distribution-package-version-response
- name: AlternativeDistributionPackageVersionVariantsLinkagesResponse
  property_count: 3
  slug: rork-alternative-distribution-package-version-variants-linkages-response
- name: AlternativeDistributionPackageVersionsLinkagesResponse
  property_count: 3
  slug: rork-alternative-distribution-package-versions-linkages-response
- name: AlternativeDistributionPackageVersionsResponse
  property_count: 4
  slug: rork-alternative-distribution-package-versions-response
- name: AnalyticsReportInstanceResponse
  property_count: 2
  slug: rork-analytics-report-instance-response
- name: AnalyticsReportInstanceSegmentsLinkagesResponse
  property_count: 3
  slug: rork-analytics-report-instance-segments-linkages-response
- name: AnalyticsReportRequestCreateRequest
  property_count: 1
  slug: rork-analytics-report-request-create-request
- name: AnalyticsReportRequestReportsLinkagesResponse
  property_count: 3
  slug: rork-analytics-report-request-reports-linkages-response
- name: AnalyticsReportRequestResponse
  property_count: 3
  slug: rork-analytics-report-request-response
- name: AnalyticsReportSegmentResponse
  property_count: 2
  slug: rork-analytics-report-segment-response
- name: AnalyticsReportSegmentsResponse
  property_count: 3
  slug: rork-analytics-report-segments-response
- name: AnalyticsReportsResponse
  property_count: 3
  slug: rork-analytics-reports-response
- name: AndroidToIosAppMappingDetailCreateRequest
  property_count: 1
  slug: rork-android-to-ios-app-mapping-detail-create-request
- name: AndroidToIosAppMappingDetailResponse
  property_count: 2
  slug: rork-android-to-ios-app-mapping-detail-response
- name: AndroidToIosAppMappingDetailUpdateRequest
  property_count: 1
  slug: rork-android-to-ios-app-mapping-detail-update-request
- name: AppAssetLibraryImageCreateRequest
  property_count: 1
  slug: rork-app-asset-library-image-create-request
- name: AppAssetLibraryImagePlacementsLinkagesResponse
  property_count: 3
  slug: rork-app-asset-library-image-placements-linkages-response
- name: AppAssetLibraryImageResponse
  property_count: 3
  slug: rork-app-asset-library-image-response
- name: AppAssetLibraryImageUpdateRequest
  property_count: 1
  slug: rork-app-asset-library-image-update-request
- name: AppAssetLibraryImagesLinkagesResponse
  property_count: 3
  slug: rork-app-asset-library-images-linkages-response
- name: AppAssetLibraryImagesResponse
  property_count: 4
  slug: rork-app-asset-library-images-response
- name: AppAssetLibraryPlacementCreateRequest
  property_count: 1
  slug: rork-app-asset-library-placement-create-request
- name: AppAssetLibraryPlacementOrderingRequestCreateRequest
  property_count: 1
  slug: rork-app-asset-library-placement-ordering-request-create-request
- name: AppAssetLibraryPlacementOrderingRequestResponse
  property_count: 3
  slug: rork-app-asset-library-placement-ordering-request-response
- name: AppAssetLibraryPlacementResponse
  property_count: 3
  slug: rork-app-asset-library-placement-response
- name: AppAssetLibraryPlacementsResponse
  property_count: 4
  slug: rork-app-asset-library-placements-response
- name: AppAssetLibraryRefDataResponse
  property_count: 3
  slug: rork-app-asset-library-ref-data-response
- name: AppAssetLibraryRefDatumResponse
  property_count: 2
  slug: rork-app-asset-library-ref-datum-response
- name: AppAssetLibraryResponse
  property_count: 2
  slug: rork-app-asset-library-response
- name: AppAssetLibraryVideoCreateRequest
  property_count: 1
  slug: rork-app-asset-library-video-create-request
- name: AppAssetLibraryVideoPlacementsLinkagesResponse
  property_count: 3
  slug: rork-app-asset-library-video-placements-linkages-response
- name: AppAssetLibraryVideoResponse
  property_count: 3
  slug: rork-app-asset-library-video-response
- name: AppAssetLibraryVideoUpdateRequest
  property_count: 1
  slug: rork-app-asset-library-video-update-request
- name: AppAssetLibraryVideosLinkagesResponse
  property_count: 3
  slug: rork-app-asset-library-videos-linkages-response
- name: AppAssetLibraryVideosResponse
  property_count: 4
  slug: rork-app-asset-library-videos-response
- name: AppAvailabilityV2CreateRequest
  property_count: 2
  slug: rork-app-availability-v2-create-request
- name: AppAvailabilityV2Response
  property_count: 3
  slug: rork-app-availability-v2-response
- name: AppAvailabilityV2TerritoryAvailabilitiesLinkagesResponse
  property_count: 3
  slug: rork-app-availability-v2-territory-availabilities-linkages-response
- name: AppClipAdvancedExperienceImageUpdateRequest
  property_count: 1
  slug: rork-app-clip-advanced-experience-image-update-request
- name: TerritoryAvailabilitiesResponse
  property_count: 4
  slug: rork-territory-availabilities-response
jsonld:
- class_count: 120
  name: Rork Context
  property_count: 28
  slug: rork-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.rork.com.
  name: Rork MCP Server
  slug: rork-mcp-yml
modified: '2026-10-29'
name: Rork
nav: Providers
network: true
overview: 'Rork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 205 APIs, including Accessibility Declarations API, Actors API, Age Rating Declarations API, and 202 more. Tagged areas include Company, Artificial Intelligence, App Builder, No-Code, and Mobile.


  The Rork catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rork''s developer surface includes authentication, documentation, pricing, engineering blog, support, getting-started guide, signup flow, and 31 more developer resources.'
plans:
- name: Rork Plans Pricing
  plan_count: 3
  slug: rork-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Rork API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 7
  slug: rork-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.68
  coverage:
    artifact_dirs: 37
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 204
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rork/rork-2026-11-03T142410.png
security:
- kind: authentication
  name: Rork Authentication
  slug: rork-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rork Domain Security
  slug: rork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: actors-get-collection
  slug: rork-actors-get-collection
  url: https://artifacts.apis.io/rork/skills/rork-actors-get-collection.md
slug: rork
tags:
- Company
- Artificial Intelligence
- App Builder
- No-Code
- Mobile
- Web
website: https://rork.com
---
