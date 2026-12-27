---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 256
  human_in_the_loop: 0
  name: Cisco XDR Agentic Access
  operation_count: 604
  slug: cisco-xdr-agentic-access
  summary_line: 604 operations · 256 acting
api_count: 12
apis:
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Actor operations
  name: Cisco XDR Actor API
  phrasing_intents:
  - id: postCtiaActor
    intent: Add a threat actor entity
    question: How do I add a threat actor to the CTIA actor database?
  - id: putCtiaActorById
    intent: Update a threat actor
    question: How do I update an existing threat actor?
  - id: getCtiaActorById
    intent: Get one threat actor
    question: What is known about a specific threat actor?
  - id: deleteCtiaActorById
    intent: Delete a threat actor
    question: How do I delete a threat actor?
  - id: getCtiaActorExternalIdByExternalId
    intent: Find threat actors by external ID
    question: Which threat actors are known by a particular external ID?
  - id: getCtiaActorSearch
    intent: Search threat actors
    question: How do I search threat actors by name or source?
  - id: deleteCtiaActorSearch
    intent: Delete threat actors matching a query
    question: How do I delete several threat actors at once?
  - id: getCtiaActorSearchCount
    intent: Count threat actors matching a query
    question: How many threat actors match a given query?
  phrasing_ops: 11
  slug: cisco-xdr-actor-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Asset operations
  name: Cisco XDR Asset API
  phrasing_intents:
  - id: postCtiaAsset
    intent: Add an asset to the threat intelligence database
    question: How do I record a new device or person as an asset in CTIA?
  - id: putCtiaAssetById
    intent: Update an existing asset
    question: How do I change the description or source of an asset I already added?
  - id: getCtiaAssetById
    intent: Get one asset by ID
    question: How do I look up a single asset when I have its ID?
  - id: deleteCtiaAssetById
    intent: Delete one asset
    question: How do I remove an asset from the database?
  - id: getCtiaAssetExternalIdByExternalId
    intent: Find assets by external ID
    question: How do I find the asset record when I only have an external ID?
  - id: getCtiaAssetSearch
    intent: Search assets with a query
    question: How do I search assets by type or source?
  - id: deleteCtiaAssetSearch
    intent: Delete assets matching a query
    question: How do I delete several assets at once?
  - id: getCtiaAssetSearchCount
    intent: Count assets matching a query
    question: How many assets match a given query?
  phrasing_ops: 11
  slug: cisco-xdr-asset-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Asset Mapping operations
  name: Cisco XDR Asset Mapping API
  phrasing_intents:
  - id: postCtiaAssetMapping
    intent: Map an observable to an asset
    question: How do I record that a particular observable refers to a device or person?
  - id: putCtiaAssetMappingById
    intent: Update an asset mapping
    question: How do I change the confidence or validity period of an existing asset mapping?
  - id: getCtiaAssetMappingById
    intent: Get an asset mapping
    question: What confidence and validity period does a given asset mapping have?
  - id: deleteCtiaAssetMappingById
    intent: Delete an asset mapping
    question: How do I remove an asset mapping?
  - id: getCtiaAssetMappingExternalIdByExternalId
    intent: Find asset mappings by external ID
    question: Which asset mappings are linked to a given external ID?
  - id: getCtiaAssetMappingSearch
    intent: Search asset mappings
    question: How do I find asset mappings for a domain, email or IP address?
  - id: deleteCtiaAssetMappingSearch
    intent: Delete asset mappings matching a query
    question: How do I delete all asset mappings that match a query?
  - id: getCtiaAssetMappingSearchCount
    intent: Count asset mappings matching a query
    question: How many asset mappings match a given query?
  phrasing_ops: 12
  slug: cisco-xdr-asset-mapping-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Asset Properties operations
  name: Cisco XDR Asset Properties API
  phrasing_intents:
  - id: postCtiaAssetProperties
    intent: Add an asset property
    question: How do I record a property on an asset, like its vendor or model?
  - id: putCtiaAssetPropertiesById
    intent: Update an asset property
    question: How do I change the validity period of an existing asset property?
  - id: getCtiaAssetPropertiesById
    intent: Get an asset property
    question: What properties are recorded on a particular asset?
  - id: deleteCtiaAssetPropertiesById
    intent: Delete an asset property
    question: How do I delete an asset property?
  - id: getCtiaAssetPropertiesExternalIdByExternalId
    intent: Find asset properties by external ID
    question: Which asset properties are linked to a given external ID?
  - id: getCtiaAssetPropertiesSearch
    intent: Search asset properties
    question: How do I search asset properties by asset reference or source?
  - id: deleteCtiaAssetPropertiesSearch
    intent: Delete asset properties matching a query
    question: How do I delete all asset properties that match a query?
  - id: getCtiaAssetPropertiesSearchCount
    intent: Count asset properties matching a query
    question: How many asset properties match a given query?
  phrasing_ops: 12
  slug: cisco-xdr-asset-properties-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Attack Pattern operations
  name: Cisco XDR Attack Pattern API
  phrasing_intents:
  - id: postCtiaAttackPattern
    intent: Add a new attack pattern
    question: How do I add a new attack pattern to the CTIA intelligence feed?
  - id: putCtiaAttackPatternById
    intent: Update an attack pattern
    question: How do I edit an existing attack pattern?
  - id: getCtiaAttackPatternById
    intent: Get an attack pattern by ID
    question: What does a specific attack pattern contain?
  - id: deleteCtiaAttackPatternById
    intent: Delete an attack pattern
    question: How do I remove an attack pattern?
  - id: getCtiaAttackPatternExternalIdByExternalId
    intent: Find attack patterns by external ID
    question: Which attack patterns reference a given external ID?
  - id: getCtiaAttackPatternSearch
    intent: Search attack patterns
    question: Which attack patterns match a search query?
  - id: deleteCtiaAttackPatternSearch
    intent: Delete attack patterns matching a query
    question: How do I bulk delete attack patterns that match a query?
  - id: getCtiaAttackPatternSearchCount
    intent: Count attack patterns matching a query
    question: How many attack patterns match a search?
  phrasing_ops: 12
  slug: cisco-xdr-attack-pattern-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Bulk API from Cisco XDR — 1 operation(s) for bulk.
  name: Cisco XDR Bulk API
  phrasing_intents:
  - id: postCtiaBulk
    intent: Create many new CTIA entities in bulk
    question: Can I create a batch of new indicators and sightings in one POST?
  - id: putCtiaBulk
    intent: Update many CTIA entities in bulk
    question: Can I update many entities in a single PUT request?
  - id: getCtiaBulk
    intent: Fetch many CTIA entities in one read
    question: Can I fetch indicators, actors and campaigns together in one bulk GET?
  - id: patchCtiaBulk
    intent: Patch many CTIA entities in bulk
    question: Can I add a note to several incidents in one PATCH call?
  - id: deleteCtiaBulk
    intent: Delete many CTIA entities in bulk
    question: Can I remove several indicators and actors in one DELETE?
  phrasing_ops: 5
  slug: cisco-xdr-bulk-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Bundle API from Cisco XDR — 2 operation(s) for bundle.
  name: Cisco XDR Bundle API
  phrasing_intents:
  - id: getCtiaBundleExport
    intent: Export CTIA records and their relationships
    question: How do I export a set of CTIA records with their relationships?
  - id: postCtiaBundleExport
    intent: Export CTIA records by POSTing IDs
    question: Can I POST a list of CTIA record IDs to export them?
  - id: postCtiaBundleImport
    intent: Import many CTIA entities in one call
    question: How do I create many CTIA entities in a single request?
  phrasing_ops: 3
  slug: cisco-xdr-bundle-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Campaign operations
  name: Cisco XDR Campaign API
  phrasing_intents:
  - id: postCtiaCampaign
    intent: Create a cyber threat campaign
    question: How do I record a ransomware or APT campaign in CTIA?
  - id: putCtiaCampaignById
    intent: Update a cyber threat campaign
    question: Can I change the status or confidence of an existing campaign?
  - id: getCtiaCampaignById
    intent: Get a cyber threat campaign
    question: What type and status does a given campaign have?
  - id: deleteCtiaCampaignById
    intent: Delete a cyber threat campaign
    question: How do I delete a single campaign?
  - id: getCtiaCampaignExternalIdByExternalId
    intent: Find a campaign by external ID
    question: Which campaign is tracked by a given external ID?
  - id: getCtiaCampaignSearch
    intent: Search cyber threat campaigns
    question: How do I find campaigns of a given type?
  - id: deleteCtiaCampaignSearch
    intent: Delete campaigns matching a query
    question: How do I remove all campaigns matching a Lucene query?
  - id: getCtiaCampaignSearchCount
    intent: Count campaigns matching a query
    question: How many campaigns match a given query?
  phrasing_ops: 11
  slug: cisco-xdr-campaign-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: COA operations
  name: Cisco XDR COA API
  phrasing_intents:
  - id: postCtiaCoa
    intent: Create a course of action
    question: How do I add a course of action to stop a threat?
  - id: putCtiaCoaById
    intent: Update a course of action
    question: Can I change the cost or effectiveness of an existing course of action?
  - id: getCtiaCoaById
    intent: Get a course of action
    question: What is the objective of a course of action?
  - id: deleteCtiaCoaById
    intent: Delete a course of action
    question: How do I delete a single course of action?
  - id: getCtiaCoaExternalIdByExternalId
    intent: Find courses of action by external ID
    question: Which courses of action are linked to a given external ID?
  - id: getCtiaCoaSearch
    intent: Search courses of action
    question: Can I search courses of action by cost or efficacy?
  - id: deleteCtiaCoaSearch
    intent: Delete courses of action matching a query
    question: How do I delete courses of action that match a query?
  - id: getCtiaCoaSearchCount
    intent: Count courses of action
    question: How many courses of action match a given query?
  phrasing_ops: 11
  slug: cisco-xdr-coa-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: This set of routes allow to quickly get answers from your integrations You might use them at the start of any investigation to quickly get answers from your modules if something is bad.
  name: Cisco XDR Deliberate API
  phrasing_intents:
  - id: postIrohIrohEnrichDeliberateObservables
    intent: Get verdicts for observables across modules
    question: How do I get verdicts for observables from all enabled modules at once?
  phrasing_ops: 1
  slug: cisco-xdr-deliberate-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Feed operations
  name: Cisco XDR Feed API
  phrasing_intents:
  - id: getCtiaFeedByIdViewTxt
    intent: Get a CTIA feed as newline entries
    question: Can I get a CTIA feed's entries as one per line?
  - id: getCtiaFeedByIdView
    intent: Get a CTIA feed as JSON
    question: Can I fetch a CTIA feed as a JSON object?
  - id: postCtiaFeed
    intent: Create a CTIA feed
    question: How do I publish a new CTIA feed?
  - id: putCtiaFeedById
    intent: Update a CTIA feed
    question: Can I change the output format of an existing feed?
  - id: getCtiaFeedById
    intent: Get a CTIA feed
    question: Can I fetch one CTIA feed by its ID?
  - id: deleteCtiaFeedById
    intent: Delete a CTIA feed
    question: Can I delete a CTIA feed by its ID?
  - id: getCtiaFeedExternalIdByExternalId
    intent: Find feeds by external ID
    question: Which CTIA feeds are tagged with a given external ID?
  - id: getCtiaFeedSearch
    intent: Search CTIA feeds
    question: Can I search CTIA feeds with a Lucene query?
  phrasing_ops: 10
  slug: cisco-xdr-feed-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: Feedback Routes
  name: Cisco XDR Feedback API
  phrasing_intents:
  - id: getIrohIrohFeedbackFeedbackById
    intent: Get an IROH feedback item
    question: How do I look up a specific IROH feedback item?
  - id: postIrohIrohFeedbackFeedback
    intent: Submit IROH feedback
    question: How do I report a bug or feature request to IROH?
  phrasing_ops: 2
  slug: cisco-xdr-feedback-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: This set of routes allow to check the health of your integrations setup Verify if your modules are setup correctly and if your credentials are correct.
  name: Cisco XDR Health API
  phrasing_intents:
  - id: postIrohIrohEnrichHealth
    intent: Check health of all IROH enrich modules
    question: Are all my IROH enrich modules healthy?
  - id: postIrohIrohEnrichHealthByModuleInstanceId
    intent: Check health of one IROH enrich module
    question: Is a specific IROH enrich module healthy?
  phrasing_ops: 2
  slug: cisco-xdr-health-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Indicator operations
  name: Cisco XDR Indicator API
  phrasing_intents:
  - id: postCtiaIndicator
    intent: Add a threat intelligence indicator
    question: How do I add a new indicator to threat intelligence?
  - id: putCtiaIndicatorById
    intent: Update an existing indicator
    question: Can I change the confidence on an indicator I already added?
  - id: getCtiaIndicatorById
    intent: Get one indicator
    question: What confidence and TLP does a given indicator have?
  - id: deleteCtiaIndicatorById
    intent: Delete one indicator
    question: How do I delete a single indicator?
  - id: getCtiaIndicatorExternalIdByExternalId
    intent: Find indicators by external ID
    question: Which indicators are linked to a given external ID?
  - id: getCtiaIndicatorSearch
    intent: Search indicators
    question: Can I search indicators by producer or confidence?
  - id: deleteCtiaIndicatorSearch
    intent: Delete indicators matching a query
    question: How do I delete all indicators matching a query?
  - id: getCtiaIndicatorSearchCount
    intent: Count indicators matching a query
    question: How many indicators match a given query?
  phrasing_ops: 13
  slug: cisco-xdr-indicator-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: Inspect related routes
  name: Cisco XDR Inspect API
  phrasing_intents:
  - id: findObservables
    intent: Detect observables in text
    question: Can I pull IP addresses, domains and hashes out of a plain text note?
  phrasing_ops: 1
  slug: cisco-xdr-inspect-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Investigation API from Cisco XDR — 8 operation(s) for investigation.
  name: Cisco XDR Investigation API
  phrasing_intents:
  - id: postCtiaInvestigation
    intent: Create an investigation
    question: How do I open a new investigation into a suspicious observable?
  - id: putCtiaInvestigationById
    intent: Update an investigation
    question: Can I add actions to an investigation after creating it?
  - id: getCtiaInvestigationById
    intent: Get an investigation
    question: What targets and actions are recorded on a specific investigation?
  - id: deleteCtiaInvestigationById
    intent: Delete an investigation
    question: How do I delete a single investigation?
  - id: getCtiaInvestigationExternalIdByExternalId
    intent: Find an investigation by external ID
    question: Which investigation is linked to a given external ID?
  - id: getCtiaInvestigationSearch
    intent: Search investigations
    question: How do I search investigations by source or language?
  - id: deleteCtiaInvestigationSearch
    intent: Bulk delete investigations matching a search
    question: How do I permanently delete all investigations that match a search query in CTIA?
  - id: getCtiaInvestigationSearchCount
    intent: Count investigations matching a query
    question: How many investigations match a given query?
  phrasing_ops: 11
  slug: cisco-xdr-investigation-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: The INVITE API from Cisco XDR — 2 operation(s) for invite.
  name: Cisco XDR INVITE API
  phrasing_intents:
  - id: getIrohIrohAuthInviteConfirm
    intent: Confirm an IROH authentication invite
    question: How do I accept an IROH authentication invite using the confirmation code?
  - id: getIrohIrohAuthInvitePromptByInviteId
    intent: Prompt a user who has been invited to IROH
    question: How do I prompt a user who has been invited to IROH?
  phrasing_ops: 2
  slug: cisco-xdr-invite-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: The Iroh API from Cisco XDR — 3 operation(s) for iroh.
  name: Cisco XDR Iroh API
  phrasing_intents:
  - id: getIrohIrohAuthLogin
    intent: Open the IROH login page
    question: How do I open the IROH login screen?
  - id: getIrohIrohAuthLogout
    intent: Log out of IROH
    question: How do I log out of IROH and go back to the login page?
  - id: getIrohIrohAuthHandleOrgAccessRequest
    intent: Approve an org access request
    question: How do I approve an organization access request using the code I was emailed?
  phrasing_ops: 3
  slug: cisco-xdr-iroh-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Judgement operations
  name: Cisco XDR Judgement API
  phrasing_intents:
  - id: postCtiaJudgement
    intent: Add a judgement on an observable
    question: How do I mark a domain or IP as malicious in CTIA?
  - id: putCtiaJudgementById
    intent: Update an existing judgement
    question: Can I change the disposition of a judgement I already added?
  - id: getCtiaJudgementById
    intent: Get one judgement by ID
    question: What disposition and confidence does a particular judgement have?
  - id: deleteCtiaJudgementById
    intent: Delete one judgement
    question: How do I remove a judgement I added by mistake?
  - id: getCtiaJudgementExternalIdByExternalId
    intent: Find judgements by an external ID
    question: Which judgements are linked to a given external ID?
  - id: getCtiaJudgementSearch
    intent: Search judgements with a query
    question: How do I find judgements that match a search query?
  - id: deleteCtiaJudgementSearch
    intent: Delete judgements matching a query
    question: Can I bulk delete judgements that match a query?
  - id: getCtiaJudgementSearchCount
    intent: Count judgements matching a query
    question: How many judgements match a given query?
  phrasing_ops: 13
  slug: cisco-xdr-judgement-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  conformant_ops: 0
  description: The LOGIN API from Cisco XDR — 4 operation(s) for login.
  name: Cisco XDR LOGIN API
  phrasing_intents:
  - id: getIrohIrohAuthLoginByIdpAnswer
    intent: Answer the identity provider login redirect
    question: What does the identity provider return after I choose my account?
  - id: getIrohIrohAuthLoginByIdp
    intent: Start the identity provider login redirect
    question: How do I send a user to their identity provider to log in?
  - id: getIrohIrohAuthLogins
    intent: List login redirect endpoints
    question: Which login endpoints are available for redirecting users?
  - id: postIrohIrohAuthCode
    intent: Exchange an authorization code for tokens
    question: How do I turn the code from the login redirect into access and refresh tokens?
  phrasing_ops: 4
  slug: cisco-xdr-login-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Malware operations
  name: Cisco XDR Malware API
  phrasing_intents:
  - id: postCtiaMalware
    intent: Add a malware indicator
    question: How do I add a new malware indicator to CTIA?
  - id: putCtiaMalwareById
    intent: Update a malware indicator
    question: How do I change the description of an existing malware indicator?
  - id: getCtiaMalwareById
    intent: Get a malware indicator
    question: What labels and TLP does a malware indicator have?
  - id: deleteCtiaMalwareById
    intent: Delete a malware indicator
    question: How do I delete one malware indicator?
  - id: getCtiaMalwareExternalIdByExternalId
    intent: Find malware by external ID
    question: Which malware indicator has a given external ID?
  - id: getCtiaMalwareSearch
    intent: Search malware indicators
    question: How do I search malware indicators by name or label?
  - id: deleteCtiaMalwareSearch
    intent: Delete malware matching a query
    question: How do I delete malware indicators that match a query?
  - id: getCtiaMalwareSearchCount
    intent: Count malware indicators matching a query
    question: How many malware indicators match a given query?
  phrasing_ops: 11
  slug: cisco-xdr-malware-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Metrics API from Cisco XDR — 1 operation(s) for metrics.
  name: Cisco XDR Metrics API
  phrasing_intents:
  - id: getCtiaMetrics
    intent: Get CTIA metrics
    question: What metrics does the CTIA threat intelligence service report?
  phrasing_ops: 1
  slug: cisco-xdr-metrics-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: ModuleInstance Routes
  name: Cisco XDR Module Instance API
  phrasing_intents:
  - id: getIrohIrohIntModuleInstanceById
    intent: Get an IROH integration module instance
    question: How do I look up one IROH module instance by ID?
  - id: patchIrohIrohIntModuleInstanceById
    intent: Update an IROH integration module instance
    question: How do I change the settings of an existing IROH module instance?
  - id: deleteIrohIrohIntModuleInstanceById
    intent: Delete an IROH integration module instance
    question: How do I remove an IROH module instance?
  - id: getIrohIrohIntModuleInstance
    intent: List IROH integration module instances
    question: Which IROH module instances exist?
  - id: postIrohIrohIntModuleInstance
    intent: Create an IROH integration module instance
    question: How do I create a new IROH module instance?
  phrasing_ops: 5
  slug: cisco-xdr-moduleinstance-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: ModuleType Routes
  name: Cisco XDR Module Type API
  phrasing_intents:
  - id: getIrohIrohIntModuleTypeById
    intent: Get an IROH integration module type
    question: What does a specific IROH module type contain?
  - id: patchIrohIrohIntModuleTypeById
    intent: Update an IROH integration module type
    question: Can I rename an IROH module type?
  - id: deleteIrohIrohIntModuleTypeById
    intent: Delete an IROH integration module type
    question: How do I remove an IROH module type?
  - id: getIrohIrohIntModuleType
    intent: List IROH integration module types
    question: Which IROH module types are available?
  - id: postIrohIrohIntModuleType
    intent: Create an IROH integration module type
    question: How do I add a new module type to an integration?
  phrasing_ops: 5
  slug: cisco-xdr-moduletype-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: ModuleTypePatch Routes
  name: Cisco XDR Module Type Patch API
  phrasing_intents:
  - id: getIrohIrohIntModuleTypePatch
    intent: Search module type patches
    question: Which module type patches have been merged into a module type?
  - id: postIrohIrohIntModuleTypePatch
    intent: Create a module type patch
    question: How do I create a patch that adds a new field to a module type?
  - id: getIrohIrohIntModuleTypePatchById
    intent: Get a module type patch
    question: What patch was applied to a specific module type?
  - id: putIrohIrohIntModuleTypePatchById
    intent: Update a module type patch
    question: How do I change the merge status of an existing module type patch?
  - id: deleteIrohIrohIntModuleTypePatchById
    intent: Delete a module type patch
    question: How do I remove a module type patch I no longer need?
  - id: getIrohIrohIntModuleTypePatchByIdActionPreview
    intent: Preview how a module type would look
    question: What would a module type look like if a patch were merged into it?
  phrasing_ops: 6
  slug: cisco-xdr-moduletypepatch-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Note API from Cisco XDR — 8 operation(s) for note.
  name: Cisco XDR Note API
  phrasing_intents:
  - id: postCtiaNote
    intent: Add a note to a threat intelligence entity
    question: How do I annotate a judgment or indicator with a note?
  - id: putCtiaNoteById
    intent: Replace a note
    question: How do I overwrite a note's content and class?
  - id: patchCtiaNoteById
    intent: Edit part of a note
    question: Can I change just the content of a note without resending the rest?
  - id: getCtiaNoteById
    intent: Get a note by ID
    question: What content and class does a specific note have?
  - id: deleteCtiaNoteById
    intent: Delete a note
    question: How do I delete a single note?
  - id: getCtiaNoteExternalIdByExternalId
    intent: Find notes by external ID
    question: Which notes are linked to a given external ID?
  - id: getCtiaNoteSearch
    intent: Search notes with a query
    question: How do I search notes for a keyword?
  - id: deleteCtiaNoteSearch
    intent: Delete notes matching a query
    question: How do I delete notes that match a search?
  phrasing_ops: 12
  slug: cisco-xdr-note-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: This set of routes allow to get in depth investigation data about a threat You might use them at the start of any investigation to get the full picture and get to know if something has been seen in yo
  name: Cisco XDR Observe API
  phrasing_intents:
  - id: postIrohIrohEnrichObserveObservables
    intent: Enrich observables with threat context
    question: Can I get threat context for observables from all enabled enrich modules?
  - id: postIrohIrohEnrichObserveTargets
    intent: Query threat context for targets
    question: Can I get threat context for a target over a time range?
  phrasing_ops: 2
  slug: cisco-xdr-observe-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: One-click Routes
  name: Cisco XDR One Click API
  phrasing_intents:
  - id: postIrohIrohIntModuleInstanceWrapper
    intent: Create a one-click module instance
    question: How do I install a one-click module for a product tenant?
  phrasing_ops: 1
  slug: cisco-xdr-one-click-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: Access private-intel
  name: Cisco XDR Private Intel API
  phrasing_intents:
  - id: getIrohPrivateIntelIncidentSearch
    intent: Search private intel incidents
    question: Which private intel incidents match a given query?
  - id: getIrohPrivateIntelIncidentByIncidentIdTacticByMitreId
    intent: Get one tactic on an incident
    question: What tactic does a private intel incident use?
  - id: getIrohPrivateIntelIncidentByIncidentIdTactics
    intent: List tactics on an incident
    question: Which tactics are associated with a private intel incident?
  - id: getIrohPrivateIntelIncidentByIncidentId
    intent: Get a private intel incident
    question: What are the details of a private intel incident?
  - id: patchIrohPrivateIntelIncidentByIncidentId
    intent: Update a private intel incident
    question: Can I change the status of a private intel incident?
  - id: postIrohPrivateIntelIncidentByIncidentIdStatus
    intent: Set the status of a private intel incident
    question: How do I record that a private intel incident is resolved?
  - id: postIrohPrivateIntelIncident
    intent: Create a private intel incident
    question: How do I create a private intel incident from a detection?
  - id: getIrohPrivateIntelIncidentSummarySearch
    intent: Search incident summaries
    question: Can I search private intel incident summaries for related entity data?
  phrasing_ops: 22
  slug: cisco-xdr-private-intel-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Properties API from Cisco XDR — 1 operation(s) for properties.
  name: Cisco XDR Properties API
  phrasing_intents:
  - id: getCtiaProperties
    intent: Get the configured CTIA properties
    question: What properties are configured for CTIA in my CTIA service?
  phrasing_ops: 1
  slug: cisco-xdr-properties-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: This set of routes allow to query for records related to observable events.Results are returned in OCSF format.
  name: Cisco XDR Query API
  phrasing_intents:
  - id: postIrohIrohEnrichQueryOcsfSync
    intent: Query OCSF event data synchronously
    question: How do I get OCSF event data back immediately for a field value?
  - id: postIrohIrohEnrichQueryOcsf
    intent: Queue an asynchronous OCSF query
    question: How do I queue an OCSF query and get the results later?
  phrasing_ops: 2
  slug: cisco-xdr-query-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: This set of routes allow to get relevant Reference links and quickly pivot pursuing your investigation on a specific product interface.
  name: Cisco XDR Refer API
  phrasing_intents:
  - id: postIrohIrohEnrichReferObservables
    intent: Get observable references for iroh enrich
    question: How do I get observable references for iroh enrich?
  phrasing_ops: 1
  slug: cisco-xdr-refer-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Relationship operations
  name: Cisco XDR Relationship API
  phrasing_intents:
  - id: postCtiaRelationship
    intent: Create a relationship between intelligence entities
    question: How do I link two intelligence entities together with a relationship?
  - id: putCtiaRelationshipById
    intent: Update an existing relationship
    question: Can I change the type of a relationship I already created?
  - id: getCtiaRelationshipById
    intent: Get one relationship by ID
    question: What type and source does a specific relationship have?
  - id: deleteCtiaRelationshipById
    intent: Delete a CTIA relationship
    question: How do I delete an indicator relationship from CTIA?
  - id: getCtiaRelationshipExternalIdByExternalId
    intent: Find relationships by external ID
    question: Which relationships are linked to a particular external ID?
  - id: getCtiaRelationshipSearch
    intent: Search relationships with a Lucene query
    question: Can I search relationships with a Lucene query?
  - id: deleteCtiaRelationshipSearch
    intent: Delete relationships matching a query
    question: How do I remove relationships that match a Lucene query?
  - id: getCtiaRelationshipSearchCount
    intent: Count relationships matching a query
    question: How many relationships match a given Lucene query?
  phrasing_ops: 11
  slug: cisco-xdr-relationship-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: The Reputation API from Cisco XDR — 1 operation(s) for reputation.
  name: Cisco XDR Reputation API
  phrasing_intents:
  - id: getIrohIrohEnrichReputationObservable
    intent: Get reputation for an observable
    question: Is this IP address or domain known to be malicious?
  phrasing_ops: 1
  slug: cisco-xdr-reputation-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: IROH Response
  name: Cisco XDR Response API
  phrasing_intents:
  - id: postIrohIrohResponseRespondObservables
    intent: List response actions for an observable
    question: What actions can I take on a single observable?
  - id: postIrohIrohResponseRespondSighting
    intent: List response actions for a sighting
    question: What actions can I take on a sighting?
  - id: postIrohIrohResponseRespondTriggerByModuleInstanceIdByActionId
    intent: Trigger a response action
    question: How do I trigger a response action from a module?
  phrasing_ops: 3
  slug: cisco-xdr-response-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: Cookie-based session validation
  name: Cisco XDR Session Cookie API
  phrasing_intents:
  - id: getIrohIrohAuthSessionValidate
    intent: Check the current session
    question: Is my iroh session still valid?
  - id: postIrohIrohAuthSessionExchange
    intent: Get a short-lived access token
    question: How do I get a fresh JWT access token for the API?
  - id: postIrohIrohAuthSessionLogout
    intent: Invalidate the current session
    question: How do I log out of the current session?
  phrasing_ops: 3
  slug: cisco-xdr-session-cookie-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Status API from Cisco XDR — 1 operation(s) for status.
  name: Cisco XDR Status API
  phrasing_intents:
  - id: getCtiaStatus
    intent: Check the CTIA service health
    question: Is the CTIA threat intelligence service up?
  phrasing_ops: 1
  slug: cisco-xdr-status-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Target Record operations
  name: Cisco XDR Target Record API
  phrasing_intents:
  - id: postCtiaTargetRecord
    intent: Record a threat intelligence target
    question: How do I record a new threat intelligence target?
  - id: putCtiaTargetRecordById
    intent: Update a threat intelligence target record
    question: Can I change the targets or source on an existing target record?
  - id: getCtiaTargetRecordById
    intent: Get a threat intelligence target record
    question: What targets are recorded in a specific target record?
  - id: deleteCtiaTargetRecordById
    intent: Delete a threat intelligence target record
    question: How do I delete a single target record?
  - id: getCtiaTargetRecordExternalIdByExternalId
    intent: Find threat intelligence target records by external ID
    question: Which target records reference a given external ID?
  - id: getCtiaTargetRecordSearch
    intent: Search threat intelligence target records
    question: How do I search threat intelligence target records by language or source?
  - id: deleteCtiaTargetRecordSearch
    intent: Delete target records matching a query
    question: How do I delete target records that match a Lucene query?
  - id: getCtiaTargetRecordSearchCount
    intent: Count threat intelligence target records
    question: How many threat intelligence target records exist?
  phrasing_ops: 11
  slug: cisco-xdr-target-record-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Tool operations
  name: Cisco XDR Tool API
  phrasing_intents:
  - id: postCtiaTool
    intent: Add a threat intelligence tool
    question: How do I add a new tool to the threat intelligence database?
  - id: putCtiaToolById
    intent: Update an existing tool
    question: How do I change the description of a tool I already added?
  - id: getCtiaToolById
    intent: Get a tool by ID
    question: How do I look up one tool by its ID?
  - id: deleteCtiaToolById
    intent: Delete a tool
    question: How do I delete a single tool?
  - id: getCtiaToolExternalIdByExternalId
    intent: Find tools by external ID
    question: Which tools are registered under a given external ID?
  - id: getCtiaToolSearch
    intent: Search tools
    question: How do I search tools by title or language?
  - id: deleteCtiaToolSearch
    intent: Delete tools matching a query
    question: How do I delete tools that match a Lucene query?
  - id: getCtiaToolSearchCount
    intent: Count tools matching a query
    question: How many tools match a given query?
  phrasing_ops: 11
  slug: cisco-xdr-tool-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Verdict API from Cisco XDR — 1 operation(s) for verdict.
  name: Cisco XDR Verdict API
  phrasing_intents:
  - id: getCtiaByObservableTypeByObservableValueVerdict
    intent: Get the verdict on an observable
    question: Is this IP address or domain malicious according to CTIA?
  phrasing_ops: 1
  slug: cisco-xdr-verdict-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Version API from Cisco XDR — 1 operation(s) for version.
  name: Cisco XDR Version API
  phrasing_intents:
  - id: getCtiaVersion
    intent: Get the CTIA threat intelligence API version
    question: Which version of the CTIA threat intelligence API is this?
  phrasing_ops: 1
  slug: cisco-xdr-version-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Vulnerability API from Cisco XDR — 9 operation(s) for vulnerability.
  name: Cisco XDR Vulnerability API
  phrasing_intents:
  - id: getCtiaVulnerabilityCpeMatchStrings
    intent: Find vulnerabilities matching CPE 2.3 strings
    question: Which vulnerabilities match a given CPE 2.3 configuration string?
  - id: postCtiaVulnerability
    intent: Add a new vulnerability
    question: How do I add a new CVE vulnerability to the threat intelligence system?
  - id: putCtiaVulnerabilityById
    intent: Update an existing vulnerability
    question: How do I update an existing vulnerability's description or configurations?
  - id: getCtiaVulnerabilityById
    intent: Get one vulnerability by ID
    question: How do I look up a single vulnerability by its ID?
  - id: deleteCtiaVulnerabilityById
    intent: Delete a vulnerability
    question: How do I delete a vulnerability I no longer track?
  - id: getCtiaVulnerabilityExternalIdByExternalId
    intent: Look up a vulnerability by external ID
    question: How do I find a vulnerability using its external ID, like a CVE?
  - id: getCtiaVulnerabilitySearch
    intent: Search vulnerabilities with an ES query
    question: How do I search vulnerabilities with an Elasticsearch query?
  - id: deleteCtiaVulnerabilitySearch
    intent: Delete vulnerabilities matching a query
    question: How do I delete vulnerabilities that match a Lucene query?
  phrasing_ops: 12
  slug: cisco-xdr-vulnerability-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: Webhook Routes
  name: Cisco XDR Webhook API
  phrasing_intents:
  - id: getIrohIrohWebhookWebhookById
    intent: Get an IROH webhook
    question: How do I look up one webhook I set up in IROH?
  - id: patchIrohIrohWebhookWebhookById
    intent: Update an IROH webhook
    question: How do I change the URL or filter of an existing IROH webhook?
  - id: deleteIrohIrohWebhookWebhookById
    intent: Delete an IROH webhook
    question: How do I remove a webhook I no longer need in IROH?
  - id: getIrohIrohWebhookWebhook
    intent: List IROH webhooks
    question: Which webhooks have I set up in IROH?
  - id: postIrohIrohWebhookWebhook
    intent: Create an IROH webhook
    question: How do I create a webhook in IROH that posts to my own URL?
  phrasing_ops: 5
  slug: cisco-xdr-webhook-api
- baseURL: https://visibility.amp.cisco.com
  baseurl_source: declared
  description: The WebhookResult API from Cisco XDR — 2 operation(s) for webhookresult.
  name: Cisco XDR Webhook Result API
  phrasing_intents:
  - id: getIrohIrohWebhookWebhookResultById
    intent: Get a webhook result
    question: How do I see the result of one webhook delivery?
  - id: deleteIrohIrohWebhookWebhookResultById
    intent: Delete a webhook result
    question: How do I clear a webhook result I no longer need?
  - id: getIrohIrohWebhookWebhookResult
    intent: List webhook results
    question: Which webhook deliveries failed across my organization?
  phrasing_ops: 3
  slug: cisco-xdr-webhookresult-api
- description: Model Context Protocol server published by CiscoDevNet exposing 27 Cisco XDR tools across Inspect, Investigate, Incidents, Response Actions, Casebooks, Threat Intel, Workflows and Admin, plus 5 resour
  name: Cisco XDR MCP Server
  slug: cisco-xdr-mcp-server
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Calendars API from Cisco XDR — 3 operation(s) for calendars.
  name: Cisco XDR Calendars API
  phrasing_intents:
  - id: listCalendars
    intent: List calendar definitions
    question: Which calendar definitions exist in XDR?
  - id: calendarCreateRequest
    intent: Create a calendar definition
    question: How do I create a new calendar definition?
  - id: getAllCalendarsParam
    intent: Paginate through all calendars
    question: Can I page through every calendar definition?
  - id: getCalendarById
    intent: Get a calendar definition
    question: What are the details of one calendar definition?
  - id: calendarUpdateRequest
    intent: Update a calendar definition
    question: Can I change the properties of an existing calendar?
  - id: deleteCalendarById
    intent: Delete a calendar definition
    question: How do I delete a calendar definition?
  phrasing_ops: 6
  slug: cisco-xdr-calendars-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Categories API from Cisco XDR — 2 operation(s) for categories.
  name: Cisco XDR Categories API
  phrasing_intents:
  - id: listCategories
    intent: List categories
    question: What categories are defined in XDR?
  - id: categoryCreateRequest
    intent: Create a category
    question: How do I create a new category?
  - id: getCategoryById
    intent: Get a category
    question: What are the details of a category?
  - id: categoryUpdateRequest
    intent: Update a category
    question: Can I rename an existing category?
  - id: deleteCategoryById
    intent: Delete a category
    question: How do I delete a category?
  phrasing_ops: 5
  slug: cisco-xdr-categories-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The ChangeOwner API from Cisco XDR — 1 operation(s) for changeowner.
  name: Cisco XDR Change Owner API
  phrasing_intents:
  - id: changeOwnerUpdateRequest
    intent: Change the owner of an entity
    question: How do I transfer ownership of an entity to another user?
  phrasing_ops: 1
  slug: cisco-xdr-changeowner-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Comments API from Cisco XDR — 2 operation(s) for comments.
  name: Cisco XDR Comments API
  phrasing_intents:
  - id: commentCreateRequest
    intent: Comment on an XDR entity
    question: How do I add a comment to a threat or alert?
  - id: getAllCommentsQueryParam
    intent: List comments on an entity
    question: What comments have been left on a threat or alert?
  phrasing_ops: 2
  slug: cisco-xdr-comments-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Events API from Cisco XDR — 2 operation(s) for events.
  name: Cisco XDR Events API
  phrasing_intents:
  - id: GetAllEvents
    intent: List events
    question: What events are in my XDR tenant?
  - id: EventCreateRequest
    intent: Create an event
    question: How do I create a new event with a schema ID?
  - id: GeEventByID
    intent: Get an event
    question: How do I read one event by its ID?
  - id: EventUpdateRequest
    intent: Update an event
    question: How do I rename an existing event?
  - id: DeleteEventByID
    intent: Delete an event
    question: How do I delete an event?
  phrasing_ops: 5
  slug: cisco-xdr-events-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The EventsRateLimit API from Cisco XDR — 1 operation(s) for eventsratelimit.
  name: Cisco XDR Events Rate Limit API
  phrasing_intents:
  - id: getEventsRateLimit
    intent: Get the events rate limit
    question: What is my current events rate limit?
  phrasing_ops: 1
  slug: cisco-xdr-eventsratelimit-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Metadata API from Cisco XDR — 1 operation(s) for metadata.
  name: Cisco XDR Metadata API
  phrasing_intents:
  - id: RefreshToken
    intent: Get a new metadata access token
    question: How do I refresh the metadata API access token when it expires?
  phrasing_ops: 1
  slug: cisco-xdr-metadata-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Ratings API from Cisco XDR — 3 operation(s) for ratings.
  name: Cisco XDR Ratings API
  phrasing_intents:
  - id: ratingCreateRequest
    intent: Rate an entity
    question: How do I rate a threat or indicator in XDR?
  - id: ratingLoginUserPostRequest
    intent: Get my rating on an entity
    question: What rating have I given to an entity?
  - id: readRatingByIDParams
    intent: Update a rating
    question: How do I change an existing rating?
  phrasing_ops: 3
  slug: cisco-xdr-ratings-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The References API from Cisco XDR — 1 operation(s) for references.
  name: Cisco XDR References API
  phrasing_intents:
  - id: referenceRequest
    intent: Look up a reference by ID
    question: What does a specific reference ID contain?
  phrasing_ops: 1
  slug: cisco-xdr-references-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The RemoteMeta API from Cisco XDR — 3 operation(s) for remotemeta.
  name: Cisco XDR Remote Meta API
  phrasing_intents:
  - id: getAllRemoteMeta
    intent: List remote metadata definitions
    question: What remote metadata definitions are configured in XDR?
  - id: RemoteMetaCreateRequest
    intent: Create a remote metadata definition
    question: How do I define a new remotemeta entry for a custom remote?
  - id: getRemoteMetaByID
    intent: Get a remote metadata definition
    question: What properties does a specific remotemeta entry have?
  - id: RemoteMetaUpdateRequest
    intent: Update a remote metadata definition
    question: Can I change the properties of an existing remotemeta?
  - id: deleteRemoteMetaByID
    intent: Delete a remote metadata definition
    question: How do I remove a remotemeta entry?
  - id: RemoteMetaConfigRequest
    intent: Generate or revoke a remotemeta package
    question: How do I generate a package for a remotemeta entry?
  phrasing_ops: 6
  slug: cisco-xdr-remotemeta-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Rules API from Cisco XDR — 4 operation(s) for rules.
  name: Cisco XDR Rules API
  phrasing_intents:
  - id: RuleCreateRequest
    intent: Create a detection rule
    question: How do I create a new detection rule?
  - id: getAllRulesQueryParam
    intent: List detection rules
    question: Which detection rules are enabled?
  - id: rulePriorityOrderRequest
    intent: Reorder detection rules
    question: How do I change the priority order of rules?
  - id: getRuleRequest
    intent: Get a detection rule
    question: How do I view one detection rule?
  - id: RuleUpdateRequest
    intent: Update a detection rule
    question: How do I change the properties of an existing rule?
  - id: DeleteRuleByID
    intent: Delete a detection rule
    question: How do I delete a detection rule?
  phrasing_ops: 6
  slug: cisco-xdr-rules-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The RuntimeUsers API from Cisco XDR — 2 operation(s) for runtimeusers.
  name: Cisco XDR Runtime Users API
  phrasing_intents:
  - id: listRuntimeUsers
    intent: List runtime users
    question: Which runtime users exist in my XDR tenant?
  - id: runtimeUserCreateRequest
    intent: Create a runtime user
    question: How do I create a runtime user for a new integration?
  - id: getRuntimeUserById
    intent: Get a runtime user
    question: What properties does a runtime user have?
  - id: deleteRuntimeUserById
    intent: Delete a runtime user
    question: How do I remove a runtime user I no longer need?
  - id: runtimeUserUpdateRequest
    intent: Update a runtime user
    question: Can I rename an existing runtime user?
  phrasing_ops: 5
  slug: cisco-xdr-runtimeusers-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Schedules API from Cisco XDR — 2 operation(s) for schedules.
  name: Cisco XDR Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List saved schedules
    question: Which saved schedules are available in XDR?
  - id: scheduleCreateRequest
    intent: Create a saved schedule
    question: How do I save a schedule for later?
  - id: getScheduleById
    intent: Get a saved schedule
    question: What are the details of one saved schedule?
  - id: scheduleUpdateRequest
    intent: Update a saved schedule
    question: Can I rename a saved schedule?
  - id: deleteScheduleById
    intent: Delete a saved schedule
    question: How do I remove a saved schedule?
  phrasing_ops: 5
  slug: cisco-xdr-schedules-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Schemas API from Cisco XDR — 2 operation(s) for schemas.
  name: Cisco XDR Schemas API
  phrasing_intents:
  - id: getAllSchemaQueryParams
    intent: List schema templates for a base type
    question: Which schema templates exist for a given base type?
  - id: schemaCreateRequest
    intent: Create a schema template
    question: How do I create a new schema template for all base types?
  - id: getSchemaById
    intent: Get a schema template
    question: What attributes does a schema template have?
  - id: schemaUpdateRequest
    intent: Update a schema template
    question: How do I rename an existing schema template?
  - id: deleteSchemaById
    intent: Delete a schema template
    question: How do I remove a schema template?
  phrasing_ops: 5
  slug: cisco-xdr-schemas-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The ShareObjectPermissions API from Cisco XDR — 1 operation(s) for shareobjectpermissions.
  name: Cisco XDR Share Object Permissions API
  phrasing_intents:
  - id: ReadObjectSharePermissions
    intent: Get who can access a workflow
    question: Who has access to a particular workflow?
  - id: UpdateObjectSharePermissions
    intent: Update who can access a workflow
    question: How do I change who has access to a workflow?
  - id: CreateObjectSharePermissions
    intent: Share a workflow with users and groups
    question: How do I share a workflow with specific users?
  phrasing_ops: 3
  slug: cisco-xdr-shareobjectpermissions-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The SXIROHIncident API from Cisco XDR — 1 operation(s) for sxirohincident.
  name: Cisco XDR SXIROH Incident API
  phrasing_intents:
  - id: SXIROHIncidentPostRequest
    intent: Report an incident to SX IROH
    question: How do I report an incident to SX IROH?
  phrasing_ops: 1
  slug: cisco-xdr-sxirohincident-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Tables API from Cisco XDR — 2 operation(s) for tables.
  name: Cisco XDR Tables API
  phrasing_intents:
  - id: tableGetRowsReqParams
    intent: Read rows from a table
    question: How do I read rows from a custom table?
  - id: tableUpdateRowPostRequest
    intent: Update, add or delete rows in a table
    question: How do I add rows to a custom table?
  phrasing_ops: 2
  slug: cisco-xdr-tables-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The TableTypes API from Cisco XDR — 2 operation(s) for tabletypes.
  name: Cisco XDR Table Types API
  phrasing_intents:
  - id: getAllTableType
    intent: List custom table types
    question: Which custom table types are defined in XDR?
  - id: tableTypeCreateRequest
    intent: Create a custom table type
    question: How do I define a new table type for custom data?
  - id: getTableTypeById
    intent: Get a custom table type
    question: What are the column limits of one table type?
  - id: tableTypePutRequest
    intent: Update a custom table type
    question: How do I change the column count of an existing table type?
  - id: delTableTypeById
    intent: Delete a custom table type
    question: How do I delete a custom table type?
  phrasing_ops: 5
  slug: cisco-xdr-tabletypes-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Targets API from Cisco XDR — 3 operation(s) for targets.
  name: Cisco XDR Targets API
  phrasing_intents:
  - id: getAllTargetQueryParams
    intent: List targets
    question: Which targets are defined in my XDR tenant?
  - id: targetCreateRequest
    intent: Create a target
    question: How do I define a new target for telemetry collection?
  - id: targetValidateRequest
    intent: Validate targets
    question: How do I check that my targets are valid before saving them?
  - id: getTargetById
    intent: Get a target
    question: What properties does a specific target have?
  - id: targetUpdateRequest
    intent: Update a target
    question: How do I change the properties of an existing target?
  - id: deleteTargetById
    intent: Delete a target
    question: How do I remove a target I no longer collect telemetry for?
  phrasing_ops: 6
  slug: cisco-xdr-targets-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Tasks API from Cisco XDR — 5 operation(s) for tasks.
  name: Cisco XDR Tasks API
  phrasing_intents:
  - id: getAllTasksQueryParam
    intent: List tasks
    question: How do I list all tasks assigned to me?
  - id: getAllTasksInBatch
    intent: Get tasks in a batch
    question: Can I fetch several tasks in one request?
  - id: listTaskSummary
    intent: Summarize my tasks
    question: How many of my tasks are not completed, due soon or overdue?
  - id: readTaskRequest
    intent: Get a task
    question: How do I read one task by its ID?
  - id: taskPatchRequest
    intent: Update a task
    question: How do I change a task's due date or assignees?
  - id: taskActionRequest
    intent: Respond to a task
    question: How does an assignee reply to a task?
  phrasing_ops: 6
  slug: cisco-xdr-tasks-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Tenants API from Cisco XDR — 3 operation(s) for tenants.
  name: Cisco XDR Tenants API
  phrasing_intents:
  - id: getAllTenants
    intent: List tenants and sub-tenants
    question: Which tenants and sub-tenants exist in my tenant hierarchy?
  - id: getTenantById
    intent: Get a tenant by ID
    question: How do I look up one tenant's details by its ID?
  - id: tenantUpdateRequest
    intent: Enable or disable a tenant
    question: How do I disable a tenant without deleting it?
  - id: TenantPostRequest
    intent: Create a tenant
    question: How do I create a new tenant?
  phrasing_ops: 4
  slug: cisco-xdr-tenants-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Triggers API from Cisco XDR — 2 operation(s) for triggers.
  name: Cisco XDR Triggers API
  phrasing_intents:
  - id: getTriggersById
    intent: List all triggers of a workflow
    question: What triggers are attached to a workflow?
  - id: triggerCreateRequest
    intent: Create a trigger on a workflow
    question: How do I attach a new trigger to a workflow?
  - id: getTriggerById
    intent: Get one trigger of a workflow
    question: Can I fetch a single trigger by its ID?
  - id: triggerUpdateRequest
    intent: Update a trigger on a workflow
    question: How do I change the reference of an existing trigger?
  - id: triggerDeleteRequest
    intent: Delete a trigger from a workflow
    question: How do I remove a trigger from a workflow?
  phrasing_ops: 5
  slug: cisco-xdr-triggers-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Variables API from Cisco XDR — 3 operation(s) for variables.
  name: Cisco XDR Variables API
  phrasing_intents:
  - id: listVariables
    intent: List variables
    question: What variables are defined in my environment?
  - id: variableCreateRequest
    intent: Create a variable
    question: How do I define a new variable?
  - id: getVariableById
    intent: Get a variable
    question: How do I look up one variable by ID?
  - id: VariableUpdateRequest
    intent: Update a variable
    question: How do I change a variable's properties?
  - id: deleteVariableById
    intent: Delete a variable
    question: How do I delete a variable?
  - id: getVariableRefeById
    intent: List references to a variable
    question: Which objects reference a given variable?
  phrasing_ops: 6
  slug: cisco-xdr-variables-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The VariableTypes API from Cisco XDR — 3 operation(s) for variabletypes.
  name: Cisco XDR Variable Types API
  phrasing_intents:
  - id: VariableTypeCreateRequest
    intent: Create a custom variable type
    question: How do I define a new variable type for custom fields?
  - id: getAllVarTypesRequest
    intent: List all variable types
    question: What variable types exist in my XDR tenant?
  - id: ReadVariableTypeRequest
    intent: Get a variable type
    question: What schema and keys does a given variable type have?
  - id: VariableTypeUpdateRequest
    intent: Update a variable type
    question: How do I change the schema of an existing variable type?
  - id: DeleteVariableTypeRequest
    intent: Delete a variable type
    question: How do I remove a custom variable type?
  phrasing_ops: 5
  slug: cisco-xdr-variabletypes-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Webhooks API from Cisco XDR — 3 operation(s) for webhooks.
  name: Cisco XDR Webhooks API
  phrasing_intents:
  - id: GetAllWebhooks
    intent: List webhooks
    question: Which webhooks are configured in XDR?
  - id: WebhookCreateRequest
    intent: Create a webhook
    question: How do I send XDR alerts to a webhook URL?
  - id: readWebhookByID
    intent: Get a webhook
    question: What URL and properties does a particular webhook have?
  - id: WebhookUpdateRequest
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhookByID
    intent: Delete a webhook
    question: How do I stop XDR from sending alerts to a webhook?
  - id: WebhookRefreshAPIKeyRequest
    intent: Rotate a webhook's API key
    question: How do I rotate the API key on a webhook?
  phrasing_ops: 6
  slug: cisco-xdr-webhooks-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Workflows API from Cisco XDR — 20 operation(s) for workflows.
  name: Cisco XDR Workflows API
  phrasing_intents:
  - id: getAllWorkflowsPostQueryParams
    intent: List workflows (v1.1)
    question: Which workflows are in my XDR tenant?
  - id: startWorkflowRequestV1Dot1
    intent: Start a workflow (v1.1)
    question: How do I kick off a workflow by its unique name?
  - id: getAllWorkflowsPostQueryParamsV1Dot2
    intent: List workflows (v1.2)
    question: Can I sort workflows by when they were last updated?
  - id: getAllWorkflowsQueryParamsV1
    intent: List workflows (v1)
    question: What workflows exist in my tenant using the v1 API?
  - id: workflowCreateRequest
    intent: Create a workflow
    question: How do I create a new workflow definition?
  - id: workflowBatchGetPostRequest
    intent: Retrieve several workflows at once
    question: Can I fetch a batch of workflows by their IDs in one call?
  - id: startWorkflowRequest
    intent: Start a workflow (v1)
    question: How do I start a workflow by its ID?
  - id: workflowInputParams
    intent: See a workflow's input parameters
    question: What input variables does a workflow expect before I start it?
  phrasing_ops: 26
  slug: cisco-xdr-workflows-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The WorkflowVariableReferences API from Cisco XDR — 1 operation(s) for workflowvariablereferences.
  name: Cisco XDR Workflow Variable References API
  phrasing_intents:
  - id: workflowObjRefRequestQueryParams
    intent: List variable references in a workflow
    question: Which variables are referenced in a workflow?
  phrasing_ops: 1
  slug: cisco-xdr-workflowvariablereferences-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Xchange API from Cisco XDR — 4 operation(s) for xchange.
  name: Cisco XDR Xchange API
  phrasing_intents:
  - id: readXchangeByIDParams
    intent: Get an Xchange object
    question: How do I look up an Xchange object by its ID?
  - id: readReleaseNotesParams
    intent: Get an Xchange's release notes
    question: What changes are in each published version of an Xchange?
  - id: readAllXchangeQueryParams
    intent: List Xchange objects
    question: Which Xchange objects exist in a section?
  - id: XChangeFeaturedPostRequest
    intent: Replace the featured Xchange list
    question: How do I set which Xchange objects appear as featured?
  phrasing_ops: 4
  slug: cisco-xdr-xchange-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Incident Overview API from Cisco XDR — 16 operation(s) for incident overview.
  name: Cisco XDR Incident Overview API
  phrasing_intents:
  - id: getV2IncidentByIncidentIdSummary
    intent: Get a full summary of an incident
    question: What does the full summary of an incident include?
  - id: getV2IncidentByIncidentIdMitre
    intent: List MITRE tactics and techniques in an incident
    question: Which MITRE tactics and techniques were found in this incident?
  - id: getV2IncidentByIncidentIdTargets
    intent: List assets involved in an incident
    question: Which assets were involved in this incident?
  - id: getV2IncidentByIncidentIdObservables
    intent: List observables linked to an incident
    question: What observables are linked to this incident?
  - id: getV2IncidentByIncidentIdIndicators
    intent: List indicators linked to an incident
    question: Which indicators are tied to this incident?
  - id: getV2IncidentByIncidentIdEntities
    intent: List entities associated with an incident
    question: Which entities are associated with this incident?
  - id: getV2IncidentByIncidentIdEvents
    intent: List events linked to an incident
    question: What events are linked to this incident?
  - id: postV2IncidentByIncidentIdEvents
    intent: Look up events by sighting IDs
    question: Can I look up events by sighting ID instead of listing them?
  phrasing_ops: 18
  slug: cisco-xdr-incident-overview-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Incident Report API from Cisco XDR — 3 operation(s) for incident report.
  name: Cisco XDR Incident Report API
  phrasing_intents:
  - id: getV2IncidentByIncidentIdReport
    intent: Get an incident's full report
    question: What does the full report say about a particular incident?
  - id: getV2IncidentByIncidentIdReportBySectionId
    intent: Get one section of an incident report
    question: Can I read just one section of an incident report?
  - id: postV2IncidentByIncidentIdReportBySectionId
    intent: Update an incident report section
    question: How do I edit a section of an incident report?
  - id: postV2IncidentByIncidentIdReportBySectionIdRegenerate
    intent: Regenerate an incident report section
    question: Can I regenerate a report section from scratch?
  phrasing_ops: 4
  slug: cisco-xdr-incident-report-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Incident Routes using Entities API from Cisco XDR — 5 operation(s) for incident routes using entities.
  name: Cisco XDR Incident Routes using Entities API
  phrasing_intents:
  - id: getV3IncidentByIncidentIdEvents
    intent: List events for an incident
    question: What happened during a particular incident?
  - id: getV3IncidentByIncidentIdStoryboard
    intent: Get the XDR 2.0 storyboard for an incident
    question: What does the XDR 2.0 storyboard for an incident show?
  - id: postV3IncidentByIncidentIdStoryboardFeedback
    intent: Submit storyboard feedback
    question: How do I rate the XDR 2.0 storyboard for an incident?
  - id: getV3IncidentByIncidentIdGraph
    intent: Draw an incident's entity graph
    question: Can I visualize the related events in an incident on a graph?
  - id: postV3IncidentByIncidentIdGraph
    intent: Post an incident graph request
    question: Can I send an entity graph query for an incident as a POST body?
  - id: getV3IncidentByIncidentIdEntityByEntityId
    intent: Get an entity's attributes in an incident
    question: What attributes does a specific entity have in an incident?
  phrasing_ops: 6
  slug: cisco-xdr-incident-routes-using-entities-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Incident Summary API from Cisco XDR — 1 operation(s) for incident summary.
  name: Cisco XDR Incident Summary API
  phrasing_intents:
  - id: getV1IncidentSummarySearch
    intent: Search incident summaries
    question: Can I search incident summaries by query or by status?
  phrasing_ops: 1
  slug: cisco-xdr-incident-summary-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Investigation Creation API from Cisco XDR — 4 operation(s) for investigation creation.
  name: Cisco XDR Investigation Creation API
  phrasing_intents:
  - id: postV2Investigation
    intent: Create an investigation from observables
    question: How do I start an investigation from observables?
  - id: postV2InvestigationBundle
    intent: Create an investigation from a snapshot bundle
    question: Can I create an investigation from a snapshot bundle?
  - id: postV2InvestigationSnapshot
    intent: Create an investigation from a snapshot
    question: How do I create an investigation from a snapshot?
  - id: getV2InvestigationByInvestigationIdSnapshot
    intent: Create an investigation from an investigation ID
    question: Can I create an investigation from an investigation ID?
  phrasing_ops: 4
  slug: cisco-xdr-investigation-creation-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Investigation Data API from Cisco XDR — 11 operation(s) for investigation data.
  name: Cisco XDR Investigation Data API
  phrasing_intents:
  - id: getV2InvestigationByInvestigationIdErrors
    intent: List errors found in an investigation
    question: What errors were found during an investigation?
  - id: getV2InvestigationByInvestigationIdEntities
    intent: List entities involved in an investigation
    question: Which entities were involved in an investigation?
  - id: getV2InvestigationByInvestigationIdEvents
    intent: List events in an investigation
    question: What events happened during an investigation?
  - id: getV2InvestigationByInvestigationIdVerdicts
    intent: List verdicts on an investigation
    question: What verdicts were reached on an investigation?
  - id: getV2InvestigationByInvestigationIdGraph
    intent: Get the relation graph of an investigation
    question: How are the entities in an investigation related?
  - id: getV2InvestigationByInvestigationIdIndicators
    intent: List indicators attached to an investigation
    question: Which indicators are attached to an investigation?
  - id: getV2InvestigationByInvestigationIdObservables
    intent: List observables attached to an investigation
    question: Which observables are attached to an investigation?
  - id: getV2InvestigationByInvestigationIdOverview
    intent: Get metadata about an investigation
    question: What metadata is stored about an investigation?
  phrasing_ops: 11
  slug: cisco-xdr-investigation-data-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Investigation Routes using Entities API from Cisco XDR — 3 operation(s) for investigation routes using entities.
  name: Cisco XDR Investigation Routes using Entities API
  phrasing_intents:
  - id: getV3InvestigationByInvestigationIdEvents
    intent: List events in an investigation
    question: What events are in a particular investigation?
  - id: getV3InvestigationByInvestigationIdGraph
    intent: Get the investigation graph
    question: How do I visualize the relationships in an investigation?
  - id: postV3InvestigationByInvestigationIdGraph
    intent: Render an investigation graph from a list of observables
    question: Can I build an investigation graph from a list of observables?
  - id: getV3InvestigationByInvestigationIdEntityByEntityId
    intent: Get an investigation entity
    question: What attributes does a specific entity in an investigation have?
  phrasing_ops: 4
  slug: cisco-xdr-investigation-routes-using-entities-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Investigation Save/Update API from Cisco XDR — 8 operation(s) for investigation save/update.
  name: Cisco XDR Investigation Save/Update API
  phrasing_intents:
  - id: postV2InvestigationByInvestigationIdBundle
    intent: Add threat context to an investigation
    question: How do I attach threat intelligence to an investigation?
  - id: postV2InvestigationByInvestigationIdObservableAdd
    intent: Add observables to an investigation
    question: How do I add observables to an investigation?
  - id: postV2InvestigationByInvestigationIdObservableRemove
    intent: Remove observables from an investigation
    question: How do I remove observables from an investigation?
  - id: postV2InvestigationByInvestigationIdTask
    intent: Run a task on an investigation
    question: How do I run a task against an investigation?
  - id: putV2InvestigationByInvestigationIdEdit
    intent: Save an investigation in place
    question: How do I save an investigation without creating a copy?
  - id: postV2InvestigationByInvestigationIdCopy
    intent: Copy an investigation
    question: How do I make a copy of an investigation?
  - id: deleteV2InvestigationByInvestigationIdDelete
    intent: Delete an investigation
    question: How do I delete an investigation?
  - id: postV2InvestigationByInvestigationIdSaveAs
    intent: Save an investigation as a new entity
    question: How do I save an investigation as a new investigation?
  phrasing_ops: 8
  slug: cisco-xdr-investigation-save-update-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Report API from Cisco XDR — 13 operation(s) for report.
  name: Cisco XDR Report API
  phrasing_intents:
  - id: getV2ReportIncidentStatusByAssignment
    intent: Count incidents by status and assignment
    question: How many incidents are open versus closed in each assignment bucket?
  - id: getV2ReportMitreAttackIncidents
    intent: Count incidents by MITRE tactic and technique
    question: Which MITRE tactics and techniques are most often seen in incidents?
  - id: getV2ReportTopSeenTechniques
    intent: List the most seen techniques across incidents
    question: What are the most frequently seen techniques across all incidents?
  - id: getV2ReportDetectionSourcesHistogram
    intent: Count incidents per detection source per day
    question: How many incidents came in from each detection source each day?
  - id: getV2ReportTopTargetedDevices
    intent: List the most targeted devices
    question: Which devices are targeted most often in incidents?
  - id: getV2ReportTopTargetedUsers
    intent: List the most targeted users
    question: Which users are targeted most often in incidents?
  - id: getV2ReportTopTargetedAssets
    intent: List the most targeted assets
    question: Which assets are targeted most often in incidents?
  - id: getV2ReportTeamMeanTimeToEngage
    intent: Report team mean time to engage
    question: How long does the team take on average to engage each incident?
  phrasing_ops: 13
  slug: cisco-xdr-report-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Casebook operations
  name: Cisco XDR Casebook API
  phrasing_intents:
  - id: postV2Casebook
    intent: Create a casebook
    question: How do I create a new casebook with a title and description?
  - id: getV2CasebookExternalIdByExternalId
    intent: Look up a casebook by external ID
    question: How do I find a casebook using an external ID?
  - id: getV2CasebookSearch
    intent: Search casebooks
    question: Which casebooks contain a given text?
  - id: getV2CasebookByCasebookId
    intent: Get a casebook
    question: What observables and texts are in a casebook?
  - id: putV2CasebookByCasebookId
    intent: Replace a casebook
    question: How do I overwrite a casebook's bundle and texts?
  - id: deleteV2CasebookByCasebookId
    intent: Delete a casebook
    question: How do I delete a casebook?
  - id: patchV2CasebookByCasebookId
    intent: Partially update a casebook
    question: How do I change just the title of a casebook?
  - id: getV2CasebookByCasebookIdSummary
    intent: Get a casebook with its incidents
    question: Which incidents are related to a casebook?
  phrasing_ops: 26
  slug: cisco-xdr-casebook-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Events operations
  name: Cisco XDR Event API
  phrasing_intents:
  - id: getCtiaEventHistoryByEntityId
    intent: Get the timeline history of an entity
    question: How do I see the timeline history of an entity?
  - id: getCtiaEventSearch
    intent: Search CTIA events with a query
    question: How do I search CTIA events with a Lucene query?
  - id: deleteCtiaEventSearch
    intent: Delete CTIA events matching a query
    question: How do I delete CTIA events that match a Lucene query?
  - id: getCtiaEventSearchCount
    intent: Count CTIA events matching a query
    question: How many CTIA events match a given query?
  - id: getCtiaEventById
    intent: Get a CTIA event by ID
    question: How do I fetch one CTIA event by its ID?
  - id: deleteCtiaEventById
    intent: Delete a CTIA event by ID
    question: How do I delete a single CTIA event?
  - id: getIrohIrohEventEventById
    intent: Get an IROH event
    question: How do I fetch an event in the IROH event format?
  - id: postIrohIrohEventEventSearch
    intent: Search Iroh events
    question: How do I find Iroh events by a custom attribute value?
  phrasing_ops: 9
  slug: cisco-xdr-event-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Graph QL API from Cisco XDR — 1 operation(s) for graph ql.
  name: Cisco XDR Graph QL API
  phrasing_intents:
  - id: postCtiaGraphql
    intent: Run a GraphQL query against CTIA
    question: Can I run a Relay-compatible GraphQL query against CTIA?
  phrasing_ops: 1
  slug: cisco-xdr-graph-ql-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Incident operations
  name: Cisco XDR Incident API
  phrasing_intents:
  - id: getV1IncidentByIncidentIdAssets
    intent: List assets involved in an incident (v1)
    question: Which endpoints and hosts were involved in an incident, per the v1 endpoint?
  - id: getV1IncidentByIncidentIdSummary
    intent: Get an incident summary (v1)
    question: What does the v1 incident summary endpoint return for an incident?
  - id: getV1IncidentByIncidentIdEvents
    intent: List events in an incident (v1)
    question: Which events were detected for an incident, per the v1 endpoint?
  - id: postV2Incident
    intent: Create a new incident
    question: How do I create a new incident with a confidence and status?
  - id: postV2IncidentDelete
    intent: Delete several incidents at once
    question: How do I bulk delete incidents by ID?
  - id: getV2IncidentSearch
    intent: Search incidents
    question: Which incidents were detected by a particular source?
  - id: getV2IncidentSearchCount
    intent: Count incidents matching a search
    question: How many incidents match a given search?
  - id: getV2IncidentByIncidentId
    intent: Get one incident
    question: What are the details of a single incident?
  phrasing_ops: 58
  slug: cisco-xdr-incident-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: Sighting operations
  name: Cisco XDR Sighting API
  phrasing_intents:
  - id: getV2SightingBySightingIdFindings
    intent: List the findings of a sighting
    question: What did the sensor find about a sighting?
  - id: postCtiaSighting
    intent: Create a sighting
    question: How do I report a new sighting from my sensor?
  - id: putCtiaSightingById
    intent: Update a sighting
    question: How do I change the resolution of an existing sighting?
  - id: getCtiaSightingById
    intent: Get a sighting
    question: How do I look up one sighting by its ID?
  - id: deleteCtiaSightingById
    intent: Delete a sighting
    question: How do I delete one sighting?
  - id: getCtiaSightingExternalIdByExternalId
    intent: Find sightings by external ID
    question: How do I find sightings that carry a given external ID?
  - id: getCtiaSightingSearch
    intent: Search sightings
    question: How do I search sightings with an Elasticsearch query?
  - id: deleteCtiaSightingSearch
    intent: Delete sightings matching a query
    question: How do I delete sightings that match a query?
  phrasing_ops: 13
  slug: cisco-xdr-sighting-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Target Groups API from Cisco XDR — 2 operation(s) for target groups.
  name: Cisco XDR Target Groups API
  phrasing_intents:
  - id: getAllTargetGroups
    intent: List target groups
    question: Which target groups exist in my XDR environment?
  - id: targetGroupCreateRequest
    intent: Create a target group
    question: How do I create a target group from a schedule?
  - id: getTargetGroupById
    intent: Get a target group
    question: What criteria and targets make up a target group?
  - id: targetGroupUpdateRequest
    intent: Update a target group
    question: How do I change the targets in an existing target group?
  - id: deleteTargetGroupByID
    intent: Delete a target group
    question: How do I delete a target group?
  phrasing_ops: 5
  slug: cisco-xdr-target-groups-api
- baseURL: https://private.intel.amp.cisco.com
  baseurl_source: declared
  description: The Workflow Instances API from Cisco XDR — 7 operation(s) for workflow instances.
  name: Cisco XDR Workflow Instances API
  phrasing_intents:
  - id: getAllWorkflowInstancesQueryParams
    intent: List workflow instances (v1.1)
    question: How do I list all workflow instances started within a date range?
  - id: listWorkflowInstancesV1
    intent: List workflow instances
    question: Which workflow instances are running on my workflow?
  - id: WorkflowInstanceBatchDeletePostRequest
    intent: Delete workflow instances in a batch
    question: How do I delete several workflow instances at once?
  - id: instancesSummaryQueryParam
    intent: Summarize workflow instances
    question: How many workflow instances have failed or succeeded overall?
  - id: getWFInstanceById
    intent: Get a workflow instance
    question: What is the status of one workflow instance?
  - id: ManageWFInstanceByID
    intent: Cancel, pause, resume or rerun a workflow instance
    question: How do I pause a running workflow instance?
  - id: deleteWFInstanceById
    intent: Delete a workflow instance
    question: How do I delete a single workflow instance?
  - id: getWFActionInstanceById
    intent: Get an action instance inside a workflow
    question: What happened in one action of a workflow instance?
  phrasing_ops: 9
  slug: cisco-xdr-workflow-instances-api
artifact_total: 326
asyncapis:
- description: ''
  name: Cisco Xdr Webhooks
  slug: cisco-xdr-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/cisco-xdr/agentic-access/cisco-xdr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-xdr-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-xdr/finops/cisco-xdr-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-xdr-finops.yml
- group: design
  href: https://artifacts.apis.io/cisco-xdr/rules/cisco-xdr-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-xdr-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-xdr/json-ld/cisco-xdr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-xdr-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-xdr/vocabulary/cisco-xdr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-xdr-vocabulary.yml
- group: start
  href: https://artifacts.apis.io/cisco-xdr/sandbox/cisco-xdr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-xdr-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/cisco-xdr/lifecycle/cisco-xdr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cisco-xdr-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/cisco-xdr/hosts/cisco-xdr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-xdr-hosts.yml
- group: build
  href: https://artifacts.apis.io/cisco-xdr/integrations/cisco-xdr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cisco-xdr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cisco-xdr/vendors/cisco-xdr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-xdr-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cisco.com/site/us/en/products/security/xdr/index.html
- group: other
  href: https://artifacts.apis.io/cisco-xdr/capabilities/cisco-xdr-capability-edges.yml
  title: Cisco XDR Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-xdr-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cisco-xdr/overlays/cisco-xdr-incidents-investigations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-xdr-incidents-investigations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-xdr/overlays/cisco-xdr-automation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-xdr-automation-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/cisco-xdr/scopes/cisco-xdr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cisco-xdr-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cisco-xdr/authentication/cisco-xdr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-xdr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cisco-xdr/security/cisco-xdr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-xdr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-xdr/security/cisco-xdr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-xdr-domain-security.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/docs/cisco-xdr/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/cisco-xdr/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/cisco-xdr/
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/CiscoDevNet/xdr-mcp-community
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/site/us/en/products/security/xdr/index.html
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: docs
  href: https://artifacts.apis.io/cisco-xdr/openapi/_original/cisco-xdr-incidents-investigations-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/cisco-xdr-incidents-investigations-openapi.json
- group: docs
  href: https://artifacts.apis.io/cisco-xdr/openapi/_original/cisco-xdr-automation-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/cisco-xdr-automation-openapi.json
- group: design
  href: https://artifacts.apis.io/cisco-xdr/conventions/cisco-xdr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-xdr-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco-xdr/errors/cisco-xdr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-xdr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-xdr/data-model/cisco-xdr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-xdr-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-xdr/lifecycle/cisco-xdr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-xdr-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tdr.cisco.com/
- group: operate
  href: https://artifacts.apis.io/cisco-xdr/changelog/cisco-xdr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-xdr-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.cisco.com/docs/cisco-xdr/api-changelog/
- group: operate
  href: https://artifacts.apis.io/cisco-xdr/rate-limits/cisco-xdr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-xdr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-xdr/plans/cisco-xdr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-xdr-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cisco-xdr/packages/cisco-xdr-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-xdr-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-xdr/packages/cisco-xdr-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-xdr-packages.yml
- group: agent
  href: https://artifacts.apis.io/cisco-xdr/well-known/cisco-xdr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-xdr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-xdr/well-known/cisco-xdr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-xdr-security.txt
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: auth
  href: https://artifacts.apis.io/cisco-xdr/security/cisco-xdr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-xdr-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustportal.cisco.com/
- group: design
  href: https://artifacts.apis.io/cisco-xdr/conformance/cisco-xdr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-xdr-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-xdr/asyncapi/cisco-xdr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-xdr-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cisco-xdr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cisco-xdr/llms/cisco-xdr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-xdr-llms.txt
- group: other
  href: https://artifacts.apis.io/cisco-xdr/overlays/cisco-xdr-inspect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-xdr-inspect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-xdr/overlays/cisco-xdr-iroh-response-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-xdr-iroh-response-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cisco-xdr/mcp/cisco-xdr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-xdr-mcp.yml
- group: build
  href: https://artifacts.apis.io/cisco-xdr/mcp/cisco-xdr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-xdr-tool-crosswalk.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/cisco-xdr/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/cisco-xdr/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://developer.cisco.com/docs/cisco-xdr/developer-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.xdr.security.cisco.com/
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/xdr
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: start
  title: ''
  type: Login
  url: https://xdr.us.security.cisco.com/
- group: other
  href: https://artifacts.apis.io/cisco-xdr/compliance/cisco-xdr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cisco-xdr-compliance.yml
created: '2026-08-19'
description: 'Cisco XDR is Cisco''s extended detection and response platform, the successor to SecureX. It correlates telemetry from Cisco Secure Endpoint, Secure Firewall, Umbrella, Duo, Secure Email and third-party sources into incidents, and exposes four distinct REST API families behind a single OAuth 2.0 authorization server: the IROH platform (inspect, enrich, response actions, integration modules, events, webhooks) at visibility.amp.cisco.com, the CTIA private-intelligence store at private.intel.amp.cisco.com, the Conure v2 incidents and investigations service at conure.us.security.cisco.com, and the Automation workflow engine at automate.us.security.cisco.com. All four publish anonymously fetchable machine-readable contracts — 52 documents, 581 operations, 1,176 schema definitions — and Cisco additionally ships a 27-tool MCP server through CiscoDevNet, stdio-only. There is no sandbox, no test mode and no idempotency key anywhere, including on the operation that blocks, isolates and
  quarantines.'
finops:
- has_sources: true
  method: derived
  name: Cisco XDR Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-xdr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco.png
json_schemas:
- name: ActionDefinitionGetResponse ...
  property_count: 22
  slug: cisco-xdr-action-definition-get-response
- name: ActionInstanceGetResponse ...
  property_count: 23
  slug: cisco-xdr-action-instance-get-response
- name: Actor
  property_count: 23
  slug: cisco-xdr-actor
- name: AllReferences
  property_count: 2
  slug: cisco-xdr-all-references
- name: AssetMapping
  property_count: 18
  slug: cisco-xdr-asset-mapping
- name: AssetProperties
  property_count: 14
  slug: cisco-xdr-asset-properties
- name: Asset
  property_count: 16
  slug: cisco-xdr-asset
- name: AttackPattern
  property_count: 19
  slug: cisco-xdr-attack-pattern
- name: Body116639
  property_count: 19
  slug: cisco-xdr-body116639
- name: Body116650
  property_count: 19
  slug: cisco-xdr-body116650
- name: Body116663
  property_count: 19
  slug: cisco-xdr-body116663
- name: Body116683
  property_count: 58
  slug: cisco-xdr-body116683
- name: BundleExportIds
  property_count: 1
  slug: cisco-xdr-bundle-export-ids
- name: BundleImportBundle
  property_count: 64
  slug: cisco-xdr-bundle-import-bundle
- name: BundleImportResult
  property_count: 1
  slug: cisco-xdr-bundle-import-result
- name: CalendarGetAllResponse ...
  property_count: 12
  slug: cisco-xdr-calendar-get-all-response
- name: CalendarGetResponse ...
  property_count: 15
  slug: cisco-xdr-calendar-get-response
- name: CalendarPostRequest ..
  property_count: 7
  slug: cisco-xdr-calendar-post-request
- name: CalendarPutRequest ...
  property_count: 5
  slug: cisco-xdr-calendar-put-request
- name: Campaign
  property_count: 21
  slug: cisco-xdr-campaign
- name: CasebookObservablesUpdate
  property_count: 2
  slug: cisco-xdr-casebook-observables-update
- name: Casebook
  property_count: 24
  slug: cisco-xdr-casebook
- name: CasebookTextsUpdate
  property_count: 2
  slug: cisco-xdr-casebook-texts-update
- name: CategoryGetResponse ...
  property_count: 14
  slug: cisco-xdr-category-get-response
- name: CategoryPostRequest ...
  property_count: 6
  slug: cisco-xdr-category-post-request
- name: CategoryPutRequest represents a payload for modifying an existing category by its ID.
  property_count: 4
  slug: cisco-xdr-category-put-request
- name: ChangeOwnerRequest ...
  property_count: 2
  slug: cisco-xdr-change-owner-request
- name: COA
  property_count: 24
  slug: cisco-xdr-coa
- name: CodeBody
  property_count: 2
  slug: cisco-xdr-code-body
- name: CommentPostRequest
  property_count: 4
  slug: cisco-xdr-comment-post-request
- name: Comment
  property_count: 15
  slug: cisco-xdr-comment
- name: CommentsPostRequestParams ...
  property_count: 3
  slug: cisco-xdr-comments-post-request-params
- name: CreateTableTypeGetResponse ...
  property_count: 18
  slug: cisco-xdr-create-table-type-get-response
- name: DeliberateEnvelopedObserveBundle
  property_count: 2
  slug: cisco-xdr-deliberate-enveloped-observe-bundle
- name: EnvelopedActionResult
  property_count: 2
  slug: cisco-xdr-enveloped-action-result
- name: EnvelopedActions
  property_count: 2
  slug: cisco-xdr-enveloped-actions
- name: EnvelopedHealth
  property_count: 2
  slug: cisco-xdr-enveloped-health
- name: EnvelopedQueryOCSFBundle
  property_count: 2
  slug: cisco-xdr-enveloped-query-ocsfbundle
- name: EnvelopedRefs
  property_count: 2
  slug: cisco-xdr-enveloped-refs
- name: EnvelopedReputation
  property_count: 2
  slug: cisco-xdr-enveloped-reputation
- name: EnvelopedSingleHealth
  property_count: 2
  slug: cisco-xdr-enveloped-single-health
- name: EventBucket
  property_count: 5
  slug: cisco-xdr-event-bucket
- name: EventPostRequest
  property_count: 7
  slug: cisco-xdr-event-post-request
- name: EventPutRequest ...
  property_count: 3
  slug: cisco-xdr-event-put-request
- name: Event
  property_count: 7
  slug: cisco-xdr-event
- name: EventsRateLimitGetResponse ...
  property_count: 5
  slug: cisco-xdr-events-rate-limit-get-response
- name: Feed
  property_count: 23
  slug: cisco-xdr-feed
- name: FeedView
  property_count: 2
  slug: cisco-xdr-feed-view
- name: Feedback
  property_count: 15
  slug: cisco-xdr-feedback
- name: GenericSearch
  property_count: 0
  slug: cisco-xdr-generic-search
- name: An GetAllCalendarPaginatedResponse model.
  property_count: 3
  slug: cisco-xdr-get-all-calendar-paginated-response
- name: An GetAllCommentsResponse model.
  property_count: 3
  slug: cisco-xdr-get-all-comments-response
- name: An GetAllRuleResponse model.
  property_count: 21
  slug: cisco-xdr-get-all-rule-response
- name: An GetAllRulesPaginatedResponse model.
  property_count: 3
  slug: cisco-xdr-get-all-rules-paginated-response
- name: An GetAllTasksResponse model.
  property_count: 2
  slug: cisco-xdr-get-all-tasks-response
- name: GetAllVarTypesPostRequest ...
  property_count: 1
  slug: cisco-xdr-get-all-var-types-post-request
- name: A GetAllVariableTypesResponse model.
  property_count: 2
  slug: cisco-xdr-get-all-variable-types-response
- name: An GetTaskResponse model.
  property_count: 30
  slug: cisco-xdr-get-task-response
- name: Incident
  property_count: 30
  slug: cisco-xdr-incident
- name: IncidentSearchResults
  property_count: 37
  slug: cisco-xdr-incident-search-results
- name: IncidentStatusUpdate
  property_count: 1
  slug: cisco-xdr-incident-status-update
- name: IncidentSummarySearchResults
  property_count: 37
  slug: cisco-xdr-incident-summary-search-results
- name: IncidentWithEnrichmentStatus
  property_count: 36
  slug: cisco-xdr-incident-with-enrichment-status
- name: Indicator
  property_count: 26
  slug: cisco-xdr-indicator
- name: An InstancesSummaryResponse model.
  property_count: 7
  slug: cisco-xdr-instances-summary-response
- name: Investigation
  property_count: 25
  slug: cisco-xdr-investigation
- name: Judgement
  property_count: 20
  slug: cisco-xdr-judgement
- name: Malware
  property_count: 18
  slug: cisco-xdr-malware
- name: MetadataRefreshToken
  property_count: 8
  slug: cisco-xdr-metadata-refresh-token
- name: MetricResult
  property_count: 3
  slug: cisco-xdr-metric-result
- name: ModuleInstanceResponse
  property_count: 13
  slug: cisco-xdr-module-instance-response
- name: ModuleTypePatch
  property_count: 12
  slug: cisco-xdr-module-type-patch
- name: ModuleType
  property_count: 31
  slug: cisco-xdr-module-type
- name: NewActor
  property_count: 30
  slug: cisco-xdr-new-actor
- name: NewAssetMapping
  property_count: 25
  slug: cisco-xdr-new-asset-mapping
- name: NewAssetProperties
  property_count: 21
  slug: cisco-xdr-new-asset-properties
- name: NewAsset
  property_count: 23
  slug: cisco-xdr-new-asset
- name: NewAttackPattern
  property_count: 26
  slug: cisco-xdr-new-attack-pattern
- name: NewBundleExport
  property_count: 66
  slug: cisco-xdr-new-bundle-export
- name: NewCampaign
  property_count: 28
  slug: cisco-xdr-new-campaign
- name: NewCasebook
  property_count: 24
  slug: cisco-xdr-new-casebook
- name: NewCOA
  property_count: 31
  slug: cisco-xdr-new-coa
- name: NewFeed
  property_count: 23
  slug: cisco-xdr-new-feed
- name: NewFeedbackParams
  property_count: 7
  slug: cisco-xdr-new-feedback-params
- name: NewIncident
  property_count: 37
  slug: cisco-xdr-new-incident
- name: NewInvestigation
  property_count: 25
  slug: cisco-xdr-new-investigation
- name: NewJudgement
  property_count: 27
  slug: cisco-xdr-new-judgement
- name: NewMalware
  property_count: 25
  slug: cisco-xdr-new-malware
- name: NewModuleInstanceParams
  property_count: 7
  slug: cisco-xdr-new-module-instance-params
- name: NewModuleTypeParams
  property_count: 21
  slug: cisco-xdr-new-module-type-params
- name: NewModuleTypePatch
  property_count: 2
  slug: cisco-xdr-new-module-type-patch
- name: NewNote
  property_count: 22
  slug: cisco-xdr-new-note
- name: NewRelationship
  property_count: 24
  slug: cisco-xdr-new-relationship
- name: NewSighting
  property_count: 37
  slug: cisco-xdr-new-sighting
- name: NewTargetRecord
  property_count: 22
  slug: cisco-xdr-new-target-record
- name: NewTool
  property_count: 25
  slug: cisco-xdr-new-tool
- name: NewVulnerability
  property_count: 26
  slug: cisco-xdr-new-vulnerability
- name: NewWebhookParams
  property_count: 12
  slug: cisco-xdr-new-webhook-params
- name: Note
  property_count: 15
  slug: cisco-xdr-note
- name: Observable
  property_count: 2
  slug: cisco-xdr-observable
- name: ObserveEnvelopedObserveBundle
  property_count: 2
  slug: cisco-xdr-observe-enveloped-observe-bundle
- name: ObserveTargetsBody
  property_count: 3
  slug: cisco-xdr-observe-targets-body
- name: OCSFQuery
  property_count: 9
  slug: cisco-xdr-ocsfquery
- name: OneClickModuleCreateParams
  property_count: 4
  slug: cisco-xdr-one-click-module-create-params
- name: OneClickModuleWrapperResult
  property_count: 4
  slug: cisco-xdr-one-click-module-wrapper-result
- name: PartialActor
  property_count: 30
  slug: cisco-xdr-partial-actor
- name: PartialAssetMapping
  property_count: 25
  slug: cisco-xdr-partial-asset-mapping
- name: PartialAssetProperties
  property_count: 21
  slug: cisco-xdr-partial-asset-properties
- name: PartialAsset
  property_count: 23
  slug: cisco-xdr-partial-asset
- name: PartialAttackPattern
  property_count: 26
  slug: cisco-xdr-partial-attack-pattern
- name: PartialCampaign
  property_count: 28
  slug: cisco-xdr-partial-campaign
- name: PartialCasebook
  property_count: 24
  slug: cisco-xdr-partial-casebook
- name: PartialCOA
  property_count: 31
  slug: cisco-xdr-partial-coa
- name: PartialEvent
  property_count: 9
  slug: cisco-xdr-partial-event
- name: PartialFeed
  property_count: 23
  slug: cisco-xdr-partial-feed
- name: PartialIncident
  property_count: 37
  slug: cisco-xdr-partial-incident
- name: PartialInvestigation
  property_count: 25
  slug: cisco-xdr-partial-investigation
- name: PartialJudgement
  property_count: 27
  slug: cisco-xdr-partial-judgement
- name: PartialMalware
  property_count: 25
  slug: cisco-xdr-partial-malware
- name: PartialNewCasebook
  property_count: 24
  slug: cisco-xdr-partial-new-casebook
- name: PartialNewIncident
  property_count: 37
  slug: cisco-xdr-partial-new-incident
- name: PartialNewNote
  property_count: 22
  slug: cisco-xdr-partial-new-note
- name: PartialNote
  property_count: 22
  slug: cisco-xdr-partial-note
- name: PartialRelationship
  property_count: 24
  slug: cisco-xdr-partial-relationship
- name: PartialSighting
  property_count: 37
  slug: cisco-xdr-partial-sighting
- name: PartialTargetRecord
  property_count: 22
  slug: cisco-xdr-partial-target-record
- name: PartialTool
  property_count: 25
  slug: cisco-xdr-partial-tool
- name: PartialVulnerability
  property_count: 26
  slug: cisco-xdr-partial-vulnerability
- name: PatchIncident
  property_count: 30
  slug: cisco-xdr-patch-incident
- name: PatchModuleInstanceParams
  property_count: 6
  slug: cisco-xdr-patch-module-instance-params
- name: PatchModuleTypeParams
  property_count: 21
  slug: cisco-xdr-patch-module-type-params
- name: PatchWebhookParams
  property_count: 12
  slug: cisco-xdr-patch-webhook-params
- name: RatingLoginUserRequest ...
  property_count: 2
  slug: cisco-xdr-rating-login-user-request
- name: RatingPostRequest
  property_count: 4
  slug: cisco-xdr-rating-post-request
- name: RatingPutRequest
  property_count: 1
  slug: cisco-xdr-rating-put-request
- name: A RatingResponse model.
  property_count: 11
  slug: cisco-xdr-rating-response
- name: Relationship
  property_count: 17
  slug: cisco-xdr-relationship
- name: RelayGraphQLQuery
  property_count: 3
  slug: cisco-xdr-relay-graph-qlquery
- name: RelayGraphQLResponse
  property_count: 2
  slug: cisco-xdr-relay-graph-qlresponse
- name: ReleaseNote
  property_count: 2
  slug: cisco-xdr-release-note
- name: RemoteMetaGetResponse ...
  property_count: 16
  slug: cisco-xdr-remote-meta-get-response
- name: RemoteMetaPostRequest
  property_count: 7
  slug: cisco-xdr-remote-meta-post-request
- name: RemoteMetaPutRequest ...
  property_count: 4
  slug: cisco-xdr-remote-meta-put-request
- name: Response116945
  property_count: 20
  slug: cisco-xdr-response116945
- name: Response116966
  property_count: 19
  slug: cisco-xdr-response116966
- name: Response116967
  property_count: 19
  slug: cisco-xdr-response116967
- name: Response8148706
  property_count: 4
  slug: cisco-xdr-response8148706
- name: RulePostRequest
  property_count: 7
  slug: cisco-xdr-rule-post-request
- name: RulePutRequest
  property_count: 4
  slug: cisco-xdr-rule-put-request
- name: Rule ...
  property_count: 18
  slug: cisco-xdr-rule
- name: RulesPostRequest ...
  property_count: 3
  slug: cisco-xdr-rules-post-request
- name: RuntimeUserDefinitionGetAllResponse ...
  property_count: 13
  slug: cisco-xdr-runtime-user-definition-get-all-response
- name: RuntimeUserDefinitionGetResponse ...
  property_count: 18
  slug: cisco-xdr-runtime-user-definition-get-response
- name: RuntimeUserDefinitionPatchRequest ...
  property_count: 4
  slug: cisco-xdr-runtime-user-definition-patch-request
- name: RuntimeUserDefinitionPostRequest ...
  property_count: 7
  slug: cisco-xdr-runtime-user-definition-post-request
- name: SchedulePostRequest ...
  property_count: 5
  slug: cisco-xdr-schedule-definition-post-request
- name: ScheduleGetAllResponse ...
  property_count: 13
  slug: cisco-xdr-schedule-get-all-response
- name: ScheduleGetResponse ...
  property_count: 13
  slug: cisco-xdr-schedule-get-response
- name: SchedulePutRequest ...
  property_count: 2
  slug: cisco-xdr-schedule-put-request
- name: SchemaByTypeResponse ...
  property_count: 2
  slug: cisco-xdr-schema-by-type-response
- name: SchemaNewPostRequest ...
  property_count: 2
  slug: cisco-xdr-schema-new-post-request
- name: SchemaNewPostResponse ...
  property_count: 2
  slug: cisco-xdr-schema-new-post-response
- name: A SchemaPutRequest for one or more schema templates.
  property_count: 17
  slug: cisco-xdr-schema-put-request
- name: Schema ...
  property_count: 26
  slug: cisco-xdr-schema
- name: SearchEventsResult
  property_count: 2
  slug: cisco-xdr-search-events-result
- name: SessionStatusResponse
  property_count: 5
  slug: cisco-xdr-session-status-response
- name: SessionTokenExchangeResponse
  property_count: 5
  slug: cisco-xdr-session-token-exchange-response
- name: ShareObjectPermissions ...
  property_count: 2
  slug: cisco-xdr-share-object-permissions
- name: Sighting
  property_count: 33
  slug: cisco-xdr-sighting
- name: StatusInfo
  property_count: 1
  slug: cisco-xdr-status-info
- name: StrContent
  property_count: 1
  slug: cisco-xdr-str-content
- name: TableGetResponse ...
  property_count: 7
  slug: cisco-xdr-table-get-response
- name: TableTypePostRequest ...
  property_count: 9
  slug: cisco-xdr-table-type-post-request
- name: TableTypeSchemaResponse ...
  property_count: 14
  slug: cisco-xdr-table-type-schema-response
- name: An TakeActionRequest model.
  property_count: 3
  slug: cisco-xdr-take-action-request
- name: TargetDefinitionGetResponse ...
  property_count: 20
  slug: cisco-xdr-target-definition-get-response
- name: TargetGroupGetAllResponse ...
  property_count: 13
  slug: cisco-xdr-target-group-get-all-response
- name: TargetGroupGetResponse ...
  property_count: 15
  slug: cisco-xdr-target-group-get-response
- name: TargetGroupRequest ...
  property_count: 9
  slug: cisco-xdr-target-group-request
- name: TargetRecord
  property_count: 15
  slug: cisco-xdr-target-record
- name: An TaskPatchRequest model.
  property_count: 14
  slug: cisco-xdr-task-patch-request
- name: An TasksSummaryResponse model.
  property_count: 7
  slug: cisco-xdr-tasks-summary-response
- name: TenantPutRequest ...
  property_count: 2
  slug: cisco-xdr-tenant-put-request
- name: Tenant ...
  property_count: 20
  slug: cisco-xdr-tenant
- name: TokenResponse
  property_count: 4
  slug: cisco-xdr-token-response
- name: Tool
  property_count: 18
  slug: cisco-xdr-tool
- name: TriggerPostRequest
  property_count: 7
  slug: cisco-xdr-trigger-post-request
- name: TriggerPutRequest
  property_count: 6
  slug: cisco-xdr-trigger-put-request
- name: Trigger ...
  property_count: 17
  slug: cisco-xdr-trigger
- name: UpdateTableRowPostRequest
  property_count: 3
  slug: cisco-xdr-update-table-row-post-request
- name: VariableGetAllResponse
  property_count: 11
  slug: cisco-xdr-variable-get-all-response
- name: VariableGetResponse
  property_count: 11
  slug: cisco-xdr-variable-get-response
- name: VariablePostRequest
  property_count: 4
  slug: cisco-xdr-variable-post-request
- name: VariablePutRequest represents a payload for modifying an existing variable by its ID.
  property_count: 1
  slug: cisco-xdr-variable-put-request
- name: variableTypeGetResponse
  property_count: 17
  slug: cisco-xdr-variable-type-get-response
- name: VariableTypePostRequest
  property_count: 9
  slug: cisco-xdr-variable-type-post-request
- name: VariableTypePutRequest
  property_count: 7
  slug: cisco-xdr-variable-type-put-request
- name: variableTypeResponse
  property_count: 9
  slug: cisco-xdr-variable-type-response
- name: Verdict
  property_count: 6
  slug: cisco-xdr-verdict
- name: VersionInfo
  property_count: 6
  slug: cisco-xdr-version-info
- name: Vulnerability
  property_count: 19
  slug: cisco-xdr-vulnerability
- name: WebhookGetAllResponse ...
  property_count: 16
  slug: cisco-xdr-webhook-get-all-response
- name: WebhookGetResponse ...
  property_count: 18
  slug: cisco-xdr-webhook-get-response
- name: WebhookPostRequest
  property_count: 7
  slug: cisco-xdr-webhook-post-request
- name: WebhookPutRequest ...
  property_count: 3
  slug: cisco-xdr-webhook-put-request
- name: WebhookResult
  property_count: 13
  slug: cisco-xdr-webhook-result
- name: Webhook
  property_count: 18
  slug: cisco-xdr-webhook
- name: WorkflowDefinitionGetAllResponse ...
  property_count: 21
  slug: cisco-xdr-workflow-definition-get-all-response
- name: WorkflowDefinitionGetResponse ...
  property_count: 27
  slug: cisco-xdr-workflow-definition-get-response
- name: WorkflowDefinitionPostRequest ...
  property_count: 11
  slug: cisco-xdr-workflow-definition-post-request
- name: WorkflowDefinitionPutRequest ...
  property_count: 10
  slug: cisco-xdr-workflow-definition-put-request
- name: WorkflowInstanceBatchDeletePostReq ...
  property_count: 3
  slug: cisco-xdr-workflow-instance-batch-delete-post-req
- name: WorkflowInstanceGetAllResponse ...
  property_count: 19
  slug: cisco-xdr-workflow-instance-get-all-response
- name: WorkflowInstanceGetResponse ...
  property_count: 26
  slug: cisco-xdr-workflow-instance-get-response
- name: WorkflowObjRefResponse response model.
  property_count: 1
  slug: cisco-xdr-workflow-obj-ref-response
- name: WorkflowsInstancePostRequest ...
  property_count: 2
  slug: cisco-xdr-workflows-instance-post-request
- name: WorkflowsPostRequest ...
  property_count: 5
  slug: cisco-xdr-workflows-post-request
- name: XchangeGetAllPaginationResponse
  property_count: 3
  slug: cisco-xdr-xchange-get-all-pagination-response
- name: XchangeGetResponse ...
  property_count: 16
  slug: cisco-xdr-xchange-get-response
- name: XChangeIDOrder
  property_count: 2
  slug: cisco-xdr-xchange-idorder
jsonld:
- class_count: 120
  name: Cisco Xdr Context
  property_count: 282
  slug: cisco-xdr-context
layout: provider
mcp_servers:
- description: ''
  name: Cisco XDR MCP Server
  slug: xdr-mcp-community
modified: '2026-09-16'
name: Cisco XDR
nav: Providers
network: true
overview: 'Cisco XDR publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 89 APIs, including Actor API, Asset API, Asset Mapping API, and 86 more. Tagged areas include Security, XDR, Threat Detection, Incident Response, and SOC.


  The Cisco XDR catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cisco XDR''s developer surface includes sandbox, pricing, authentication, developer portal, documentation, API reference, changelog, and 54 more developer resources.'
plans:
- name: Cisco XDR Plans Pricing
  plan_count: 3
  slug: cisco-xdr-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Cisco XDR Rate Limits
  slug: cisco-xdr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Cisco XDR API Rules
  rule_count: 56
  severity_counts:
    error: 35
    hint: 0
    info: 6
    warn: 15
  slug: cisco-xdr-rules
scopes:
- name: Cisco XDR Scopes
  scope_count: 41
  slug: cisco-xdr-scopes
  summary_line: 41 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.53
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 78.6
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 56.8
      derived: 0
      marker_coverage: 100.0
      total: 88
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-xdr/cisco-xdr-2026-09-02T145050.png
security:
- kind: authentication
  name: Cisco XDR Authentication
  slug: cisco-xdr-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Cisco XDR Domain Security
  slug: cisco-xdr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco XDR Vulnerability Disclosure
  slug: cisco-xdr-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cisco XDR Trust Center
  slug: cisco-xdr-trust-center
  summary_line: ISO 27001, FedRAMP, GDPR, SOC 2, BSI C5
skill_count: 4
skills:
- name: cisco-xdr-investigate-observable
  slug: cisco-xdr-investigate-observable
  url: https://artifacts.apis.io/cisco-xdr/skills/cisco-xdr-investigate-observable.md
- name: cisco-xdr-provider-agents
  slug: cisco-xdr-provider-agents
  url: https://artifacts.apis.io/cisco-xdr/skills/cisco-xdr-provider-agents.md
- name: cisco-xdr-respond-to-threat
  slug: cisco-xdr-respond-to-threat
  url: https://artifacts.apis.io/cisco-xdr/skills/cisco-xdr-respond-to-threat.md
- name: cisco-xdr-triage-incident
  slug: cisco-xdr-triage-incident
  url: https://artifacts.apis.io/cisco-xdr/skills/cisco-xdr-triage-incident.md
slug: cisco-xdr
tags:
- Security
- XDR
- Threat Detection
- Incident Response
- SOC
- Threat Intelligence
- Extended Detection and Response
- Authentication
- Webhook
- Automation
- MCP
website: https://www.cisco.com/site/us/en/products/security/xdr/index.html
---
