---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: EVE Online Agentic Access
  operation_count: 411
  slug: eve-online-agentic-access
  summary_line: 411 operations · 64 acting
api_count: 7
apis:
- description: EVE Single Sign-On (SSO) is the OAuth 2.0 authorization service for EVE Online third-party applications, hosted at login.eveonline.com. It supports the Authorization Code flow for confidential (server
  name: EVE Single Sign-On (SSO)
  slug: eve-sso
- description: The EVE Image Server (also referred to as IEC, the Image Export Collection) is a public, anonymous HTTP service hosted at images.evetech.net that returns portraits and renders for in-game entities. Su
  name: EVE Image Server (IEC)
  slug: image-server
- description: The EVE Static Data Export (SDE) is the bulk download of all the static reference data behind the EVE universe — types, groups, categories, market groups, dogma attributes, blueprints, regions, conste
  name: EVE Static Data Export (SDE)
  slug: static-data-export
- description: 'EVE Online is the underlying massively multiplayer online (MMO) space game from CCP Games. The game client is the consumer of the third-party developer ecosystem — it is where capsuleers actually fly '
  name: EVE Online Game Client
  slug: eve-online-game
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 0
  description: The Alliance API from EVE Online — 8 operation(s) for alliance.
  name: EVE Online Alliance API
  phrasing_intents:
  - id: get_alliances
    intent: List all player alliances
    question: Which player alliances exist in EVE Online?
  - id: get_alliances_alliance_id
    intent: Get public info about an alliance
    question: What is the public information for a specific alliance?
  - id: get_alliances_alliance_id_corporations
    intent: List an alliance's member corporations
    question: Which corporations belong to an alliance?
  - id: get_alliances_alliance_id_icons
    intent: Get an alliance's icon URLs
    question: Where can I get the logo images for an alliance?
  - id: getV1Alliances
    intent: List all alliances (v1)
    question: Can I list all alliances using the v1 endpoint?
  - id: getV1AlliancesByAllianceIdCorporations
    intent: List an alliance's corporations (v1)
    question: Can I list an alliance's member corps with the v1 endpoint?
  - id: getV1AlliancesByAllianceIdIcons
    intent: Get an alliance's icon (v1)
    question: Can I get an alliance's logo via the v1 endpoint?
  - id: getV3AlliancesByAllianceId
    intent: Get alliance info (v3)
    question: Can I fetch alliance details with the v3 endpoint?
  phrasing_ops: 8
  slug: eve-online-alliance-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Assets API from EVE Online — 12 operation(s) for assets.
  name: EVE Online Assets API
  phrasing_intents:
  - id: get_characters_character_id_assets
    intent: List a character's assets
    question: What does a player have in their hangar and wallet?
  - id: post_characters_character_id_assets_locations
    intent: Get locations of character items
    question: Where are a player's ships and items located?
  - id: post_characters_character_id_assets_names
    intent: Get names for character asset IDs
    question: How do I turn a character's item IDs into readable names?
  - id: get_corporations_corporation_id_assets
    intent: List a corporation's assets
    question: What does a corporation have in its hangars and offices?
  - id: post_corporations_corporation_id_assets_locations
    intent: Get locations of corporation items
    question: Where are a corporation's ships and items located?
  - id: post_corporations_corporation_id_assets_names
    intent: Get names for corporation asset IDs
    question: How do I get the names of a corporation's named items?
  - id: postV1CharactersByCharacterIdAssetsNames
    intent: Get character asset names (v1)
    question: What does the v1 endpoint return for a character's item IDs?
  - id: postV1CorporationsByCorporationIdAssetsNames
    intent: Get corporation asset names (v1)
    question: How do I retrieve a corporation's named item labels on v1?
  phrasing_ops: 12
  slug: eve-online-assets-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Calendar API from EVE Online — 6 operation(s) for calendar.
  name: EVE Online Calendar API
  phrasing_intents:
  - id: get_characters_character_id_calendar
    intent: List a character's calendar event summaries
    question: What events are on my character's calendar?
  - id: get_characters_character_id_calendar_event_id
    intent: Get one calendar event
    question: What are the details of a specific calendar event?
  - id: put_characters_character_id_calendar_event_id
    intent: Respond to a calendar event
    question: How do I accept or decline a calendar event on my character's calendar?
  - id: get_characters_character_id_calendar_event_id_attendees
    intent: List attendees of a calendar event
    question: Who is invited to a calendar event?
  - id: getV1CharactersByCharacterIdCalendar
    intent: List a character's calendar event summaries (v1)
    question: Can I list a character's calendar events using the v1 endpoint?
  - id: getV1CharactersByCharacterIdCalendarByEventIdAttendees
    intent: List attendees of a calendar event (v1)
    question: Can I get the attendee list for an event through the v1 calendar route?
  - id: getV3CharactersByCharacterIdCalendarByEventId
    intent: Get one calendar event (v3)
    question: Can I fetch a single event through the v3 calendar route?
  - id: putV3CharactersByCharacterIdCalendarByEventId
    intent: Respond to a calendar event (v3)
    question: Can I set my response to an event through the v3 calendar route?
  phrasing_ops: 8
  slug: eve-online-calendar-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Character API from EVE Online — 28 operation(s) for character.
  name: EVE Online Character API
  phrasing_intents:
  - id: post_characters_affiliation
    intent: Bulk look up character affiliations
    question: How do I find the corporation, alliance and faction for a list of characters at once?
  - id: get_characters_character_id
    intent: Get a character's public profile
    question: What is the public name, race and corporation of a character?
  - id: get_characters_character_id_agents_research
    intent: Get a character's agent research progress
    question: How far along is a character's research on an agent?
  - id: get_characters_character_id_blueprints
    intent: List a character's blueprints
    question: Which blueprints does a character own?
  - id: get_characters_character_id_corporationhistory
    intent: Get a character's corporation history
    question: Which corporations has a character been a member of?
  - id: post_characters_character_id_cspa
    intent: Calculate CSPA charges between characters
    question: How much would it cost to send a CSPA charge from one character to others?
  - id: get_characters_character_id_fatigue
    intent: Get a character's jump fatigue
    question: How much jump fatigue does a character have?
  - id: get_characters_character_id_medals
    intent: List a character's medals
    question: Which medals has a character earned?
  phrasing_ops: 28
  slug: eve-online-character-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Clones API from EVE Online — 4 operation(s) for clones.
  name: EVE Online Clones API
  phrasing_intents:
  - id: get_characters_character_id_clones
    intent: List a character's clones
    question: Which clones does my character have?
  - id: get_characters_character_id_implants
    intent: List implants on the active clone
    question: What implants is my active clone wearing?
  - id: getV1CharactersByCharacterIdImplants
    intent: List implants on the active clone (v1)
    question: Can I get the implants on my active clone through the v1 endpoint?
  - id: getV2CharactersByCharacterIdClones
    intent: List a character's clones (v2)
    question: Can I get a character's clone list from the v2 endpoint?
  phrasing_ops: 4
  slug: eve-online-clones-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Contacts API from EVE Online — 13 operation(s) for contacts.
  name: EVE Online Contacts API
  phrasing_intents:
  - id: get_alliances_alliance_id_contacts
    intent: List an alliance's contacts
    question: Who are the members of an alliance I'm allied with?
  - id: get_alliances_alliance_id_contacts_labels
    intent: List an alliance's contact labels
    question: What labels exist for an alliance's contacts?
  - id: delete_characters_character_id_contacts
    intent: Bulk remove contacts from a character
    question: How do I remove several contacts from a player character?
  - id: get_characters_character_id_contacts
    intent: List a character's contacts
    question: Who are the contacts on my character's contact list?
  - id: post_characters_character_id_contacts
    intent: Bulk add contacts for a character
    question: How do I add several new contacts to a character at once?
  - id: put_characters_character_id_contacts
    intent: Bulk edit contacts for a character
    question: How do I raise the standing of several existing contacts at once?
  - id: get_characters_character_id_contacts_labels
    intent: Get a character's contact labels
    question: What custom labels exist on my character's contacts?
  - id: get_corporations_corporation_id_contacts
    intent: List a corporation's contacts
    question: Who are the members of a corporation I belong to?
  phrasing_ops: 18
  slug: eve-online-contacts-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Contracts API from EVE Online — 18 operation(s) for contracts.
  name: EVE Online Contracts API
  phrasing_intents:
  - id: get_characters_character_id_contracts
    intent: List a character's contracts
    question: Which contracts has a character been issued, accepted or assigned?
  - id: get_characters_character_id_contracts_contract_id_bids
    intent: List bids on a character contract
    question: Who bid on a contract a character is involved in?
  - id: get_characters_character_id_contracts_contract_id_items
    intent: List items of a character contract
    question: What items are in a contract a character is involved in?
  - id: get_contracts_public_bids_contract_id
    intent: List bids on a public contract
    question: Who has bid on a public auction contract?
  - id: get_contracts_public_items_contract_id
    intent: List items of a public contract
    question: What items are in a public contract?
  - id: get_contracts_public_region_id
    intent: List public contracts in a region
    question: Which public contracts are posted in a region?
  - id: get_corporations_corporation_id_contracts
    intent: List a corporation's contracts
    question: Which contracts has my corporation issued, accepted or been assigned to?
  - id: get_corporations_corporation_id_contracts_contract_id_bids
    intent: List bids on a contract
    question: Who has bid on a corporation contract?
  phrasing_ops: 18
  slug: eve-online-contracts-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 0
  description: The Corporation API from EVE Online — 44 operation(s) for corporation.
  name: EVE Online Corporation API
  phrasing_intents:
  - id: get_corporations_npccorps
    intent: List NPC corporations
    question: Which NPC corporations exist in EVE Online?
  - id: get_corporations_corporation_id
    intent: Get a corporation's public info
    question: What is the public information for a corporation?
  - id: get_corporations_corporation_id_alliancehistory
    intent: Get a corporation's alliance history
    question: Which alliances has a corporation been in?
  - id: get_corporations_corporation_id_blueprints
    intent: List a corporation's blueprints
    question: What blueprints does a corporation own?
  - id: get_corporations_corporation_id_containers_logs
    intent: Get a corporation's ALSC audit logs
    question: What has been recorded in my corporation's audit log secure containers?
  - id: get_corporations_corporation_id_divisions
    intent: Get a corporation's hangar and wallet divisions
    question: What hangar and wallet division names does a corporation use?
  - id: get_corporations_corporation_id_facilities
    intent: List a corporation's facilities
    question: Which industrial facilities does my corporation have?
  - id: get_corporations_corporation_id_icons
    intent: Get a corporation's icon URLs
    question: Where can I get a corporation's logo image?
  phrasing_ops: 44
  slug: eve-online-corporation-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 0
  description: The Dogma API from EVE Online — 10 operation(s) for dogma.
  name: EVE Online Dogma API
  phrasing_intents:
  - id: get_dogma_attributes
    intent: List dogma attribute IDs
    question: Which attribute IDs are used in EVE Online's dogma system?
  - id: get_dogma_attributes_attribute_id
    intent: Get a dogma attribute
    question: What does a specific dogma attribute do?
  - id: get_dogma_dynamic_items_type_id_item_id
    intent: Get a dynamic item from a mutaplasmid
    question: What does a mutated item look like after a mutaplasmid?
  - id: get_dogma_effects
    intent: List dogma effect IDs
    question: Which effect IDs exist in the dogma system?
  - id: get_dogma_effects_effect_id
    intent: Get a dogma effect
    question: What does a specific dogma effect do?
  - id: getV1DogmaAttributes
    intent: List dogma attribute IDs (v1)
    question: Can I get the v1 list of dogma attribute IDs?
  - id: getV1DogmaAttributesByAttributeId
    intent: Get a dogma attribute (v1)
    question: Can I fetch one attribute by ID with the v1 endpoint?
  - id: getV1DogmaDynamicItemsByTypeIdByItemId
    intent: Get a dynamic item (v1)
    question: Can I get a mutaplasmid result with the v1 endpoint?
  phrasing_ops: 10
  slug: eve-online-dogma-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 6
  description: The Faction Warfare API from EVE Online — 16 operation(s) for faction warfare.
  name: EVE Online Faction Warfare API
  phrasing_intents:
  - id: get_characters_character_id_fw_stats
    intent: Get a character's faction warfare stats
    question: How many kills and victory points has a particular player racked up in faction warfare?
  - id: get_corporations_corporation_id_fw_stats
    intent: Get a corporation's faction warfare stats
    question: How does a corporation rank in faction warfare?
  - id: get_fw_leaderboards
    intent: Get the faction warfare leaderboard
    question: Which four factions are leading in faction warfare kills and victory points?
  - id: get_fw_leaderboards_characters
    intent: Get the top faction warfare pilots
    question: Who are the top 100 pilots in faction warfare?
  - id: get_fw_leaderboards_corporations
    intent: Get the top faction warfare corporations
    question: Which ten corporations are leading in faction warfare?
  - id: get_fw_stats
    intent: Get faction warfare statistics overview
    question: What are the overall statistics for factions involved in faction warfare?
  - id: get_fw_systems
    intent: Get faction warfare system ownership
    question: Which faction controls each faction warfare system right now?
  - id: get_fw_wars
    intent: Get which NPC factions are at war
    question: Which NPC factions are currently at war in faction warfare?
  phrasing_ops: 16
  slug: eve-online-faction-warfare-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Fittings API from EVE Online — 5 operation(s) for fittings.
  name: EVE Online Fittings API
  phrasing_intents:
  - id: get_characters_character_id_fittings
    intent: List a character's fittings
    question: What fittings has my character saved?
  - id: post_characters_character_id_fittings
    intent: Save a new fitting for a character
    question: How do I save a new ship fitting for my character?
  - id: delete_characters_character_id_fittings_fitting_id
    intent: Delete a character's fitting
    question: How do I delete one of my character's fittings?
  - id: postV1CharactersByCharacterIdFittings
    intent: Save a fitting via the v1 route
    question: Is there a v1 endpoint for saving a new fitting?
  - id: deleteV1CharactersByCharacterIdFittingsByFittingId
    intent: Delete a fitting via the v1 route
    question: Is there a v1 endpoint for deleting a fitting?
  - id: getV2CharactersByCharacterIdFittings
    intent: List a character's fittings via v2
    question: Is there a v2 route for listing a character's fittings?
  phrasing_ops: 6
  slug: eve-online-fittings-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Fleets API from EVE Online — 16 operation(s) for fleets.
  name: EVE Online Fleets API
  phrasing_intents:
  - id: get_characters_character_id_fleet
    intent: Find which fleet a character is in
    question: Which fleet is a particular character currently in?
  - id: get_fleets_fleet_id
    intent: Get details about a fleet
    question: What are the details of a fleet, like its MOTD and free-move setting?
  - id: put_fleets_fleet_id
    intent: Update a fleet's settings
    question: How do I change a fleet's MOTD or free-move setting?
  - id: get_fleets_fleet_id_members
    intent: List a fleet's members
    question: Who are the members of a fleet?
  - id: post_fleets_fleet_id_members
    intent: Invite a character to a fleet
    question: How do I invite a player into my fleet?
  - id: delete_fleets_fleet_id_members_member_id
    intent: Kick a fleet member
    question: How do I kick a player out of my fleet?
  - id: put_fleets_fleet_id_members_member_id
    intent: Move a fleet member to a role
    question: How do I move a fleet member to a different role?
  - id: delete_fleets_fleet_id_squads_squad_id
    intent: Delete a fleet squad
    question: How do I delete a squad from a fleet?
  phrasing_ops: 28
  slug: eve-online-fleets-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 1
  description: The Incursions API from EVE Online — 2 operation(s) for incursions.
  name: EVE Online Incursions API
  phrasing_intents:
  - id: get_incursions
    intent: List current incursions (dev)
    question: Which incursions are currently happening in New Eden?
  - id: getV1Incursions
    intent: List current incursions (v1)
    question: What incursions are active right now?
  phrasing_ops: 2
  slug: eve-online-incursions-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 2
  description: The Industry API from EVE Online — 16 operation(s) for industry.
  name: EVE Online Industry API
  phrasing_intents:
  - id: get_characters_character_id_industry_jobs
    intent: List a character's industry jobs
    question: What industry jobs has a player placed in EVE Online?
  - id: get_characters_character_id_mining
    intent: List a character's mining ledger
    question: What has a player mined over the last 30 days?
  - id: get_corporation_corporation_id_mining_extractions
    intent: List moon extraction timers for a corporation
    question: When will my corporation's moon extraction refineries finish mining?
  - id: get_corporation_corporation_id_mining_observers
    intent: List mining observers for a corporation
    question: Who is observing mining for my corporation?
  - id: get_corporation_corporation_id_mining_observers_observer_id
    intent: List mining seen by one observer
    question: What mining has a specific observer recorded for my corporation?
  - id: get_corporations_corporation_id_industry_jobs
    intent: List a corporation's industry jobs
    question: What is a corporation currently producing through its industry jobs?
  - id: get_industry_facilities
    intent: List industry facilities
    question: Which stations and structures can run industry jobs?
  - id: get_industry_systems
    intent: List solar system cost indices
    question: How much does it cost to buy materials in each solar system?
  phrasing_ops: 16
  slug: eve-online-industry-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 1
  description: The Insurance API from EVE Online — 2 operation(s) for insurance.
  name: EVE Online Insurance API
  phrasing_intents:
  - id: get_insurance_prices
    intent: List ship insurance levels (dev)
    question: What insurance levels are available for each ship type on the dev server?
  - id: getV1InsurancePrices
    intent: List ship insurance levels
    question: What insurance levels can I buy for ships in the live game?
  phrasing_ops: 2
  slug: eve-online-insurance-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Killmails API from EVE Online — 6 operation(s) for killmails.
  name: EVE Online Killmails API
  phrasing_intents:
  - id: get_characters_character_id_killmails_recent
    intent: List a character's recent kills and losses
    question: What has a particular player killed or lost in the last 90 days?
  - id: get_corporations_corporation_id_killmails_recent
    intent: List a corporation's recent kills and losses
    question: What has a corporation killed or lost recently?
  - id: get_killmails_killmail_id_killmail_hash
    intent: Get a single killmail
    question: Who killed whom in a specific killmail?
  - id: getV1CharactersByCharacterIdKillmailsRecent
    intent: List a character's recent kills and losses (v1)
    question: Can I get a player's kills and losses from the v1 endpoint?
  - id: getV1CorporationsByCorporationIdKillmailsRecent
    intent: List a corporation's recent kills and losses
    question: What has my corporation killed or lost recently in EVE Online?
  - id: getV1KillmailsByKillmailIdByKillmailHash
    intent: Get a single killmail (v1)
    question: Can I fetch one killmail by ID and hash on v1?
  phrasing_ops: 6
  slug: eve-online-killmails-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Location API from EVE Online — 6 operation(s) for location.
  name: EVE Online Location API
  phrasing_intents:
  - id: get_characters_character_id_location
    intent: Get a character's current location
    question: Which solar system is my character currently in?
  - id: get_characters_character_id_online
    intent: Check if a character is online
    question: Is my character currently online?
  - id: get_characters_character_id_ship
    intent: Get a character's current ship
    question: What ship is my character flying right now?
  - id: getV1CharactersByCharacterIdLocation
    intent: Get a character's location (v1)
    question: Where is a character located according to the v1 API?
  - id: getV1CharactersByCharacterIdShip
    intent: Get a character's current ship (v1)
    question: Which ship is a character flying on the v1 API?
  - id: getV2CharactersByCharacterIdOnline
    intent: Check a character's online status (v2)
    question: Is a character online according to the v2 API?
  phrasing_ops: 6
  slug: eve-online-location-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Loyalty API from EVE Online — 4 operation(s) for loyalty.
  name: EVE Online Loyalty API
  phrasing_intents:
  - id: get_characters_character_id_loyalty_points
    intent: Get a character's loyalty points
    question: How many loyalty points does a character have across all corporations?
  - id: get_loyalty_stores_corporation_id_offers
    intent: List offers from a loyalty store
    question: What can I buy with loyalty points from a corporation's store?
  - id: getV1CharactersByCharacterIdLoyaltyPoints
    intent: Get a character's loyalty points (v1)
    question: Can I get a character's loyalty points through the v1 endpoint?
  - id: getV1LoyaltyStoresByCorporationIdOffers
    intent: List offers from a loyalty store (v1)
    question: What does the v1 loyalty store offer list contain?
  phrasing_ops: 4
  slug: eve-online-loyalty-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Mail API from EVE Online — 13 operation(s) for mail.
  name: EVE Online Mail API
  phrasing_intents:
  - id: get_characters_character_id_mail
    intent: List a character's mail headers
    question: What mail has my character received recently?
  - id: post_characters_character_id_mail
    intent: Send a mail to others
    question: How do I send a private message to other players?
  - id: get_characters_character_id_mail_labels
    intent: List a character's mail labels and unread counts
    question: Which mail labels does my character have and how many unread messages are in each?
  - id: post_characters_character_id_mail_labels
    intent: Create a mail label
    question: How do I create a new mail label for organizing messages?
  - id: delete_characters_character_id_mail_labels_label_id
    intent: Delete a mail label
    question: How do I remove a mail label I no longer use?
  - id: get_characters_character_id_mail_lists
    intent: List a character's mailing list subscriptions
    question: Which mailing lists is my character subscribed to?
  - id: delete_characters_character_id_mail_mail_id
    intent: Delete a mail
    question: How do I delete a mail I no longer need?
  - id: get_characters_character_id_mail_mail_id
    intent: Read a single mail
    question: How do I read the full text of one mail?
  phrasing_ops: 20
  slug: eve-online-mail-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 1
  description: The Market API from EVE Online — 22 operation(s) for market.
  name: EVE Online Market API
  phrasing_intents:
  - id: get_characters_character_id_orders
    intent: List a character's open market orders
    question: What buy and sell orders has a player placed on the market?
  - id: get_characters_character_id_orders_history
    intent: List a character's cancelled and expired orders
    question: Which of a player's market orders were cancelled or expired?
  - id: get_corporations_corporation_id_orders
    intent: List a corporation's open market orders
    question: What is my corporation currently selling or buying on the market?
  - id: get_corporations_corporation_id_orders_history
    intent: List a corporation's cancelled market orders
    question: Which of my corporation's market orders have expired in the last 90 days?
  - id: get_markets_groups
    intent: List item market groups
    question: What item market groups exist in EVE?
  - id: get_markets_groups_market_group_id
    intent: Get an item market group
    question: What is the name and description of a market group?
  - id: get_markets_prices
    intent: List item market prices
    question: What are the current buy and sell prices for an item?
  - id: get_markets_structures_structure_id
    intent: List orders in a structure
    question: What buy and sell orders are sitting in a station or structure?
  phrasing_ops: 22
  slug: eve-online-market-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Planetary Interaction API from EVE Online — 8 operation(s) for planetary interaction.
  name: EVE Online Planetary Interaction API
  phrasing_intents:
  - id: get_characters_character_id_planets
    intent: List a character's planetary colonies
    question: Which planetary colonies does a character own?
  - id: get_characters_character_id_planets_planet_id
    intent: Get a planetary colony's layout
    question: What pins and routes are on one of my planets?
  - id: get_corporations_corporation_id_customs_offices
    intent: List a corporation's customs offices
    question: Where are the customs offices owned by my corporation?
  - id: get_universe_schematics_schematic_id
    intent: Get a planetary factory schematic
    question: What does a planetary factory schematic produce?
  - id: getV1CharactersByCharacterIdPlanets
    intent: List a character's planets (v1)
    question: Which planets does a character own, using the v1 route?
  - id: getV1CorporationsByCorporationIdCustomsOffices
    intent: List a corporation's customs offices
    question: Which customs offices does a corporation own?
  - id: getV1UniverseSchematicsBySchematicId
    intent: Get a planetary schematic (v1)
    question: What does a planetary factory schematic produce, using the v1 route?
  - id: getV3CharactersByCharacterIdPlanetsByPlanetId
    intent: Get a planetary colony's layout (v3)
    question: What pins and routes are on one of my planets, using the v3 route?
  phrasing_ops: 8
  slug: eve-online-planetary-interaction-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Routes API from EVE Online — 2 operation(s) for routes.
  name: EVE Online Routes API
  phrasing_intents:
  - id: get_route_origin_destination
    intent: Get the jump route between two systems
    question: What is the shortest jump route from one solar system to another?
  - id: getV1RouteByOriginByDestination
    intent: Get the route between two systems (v1)
    question: Which v1 route call returns the systems between two solar systems?
  phrasing_ops: 2
  slug: eve-online-routes-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Search API from EVE Online — 2 operation(s) for search.
  name: EVE Online Search API
  phrasing_intents:
  - id: get_characters_character_id_search
    intent: Search a character's name across categories
    question: How do I find a character's name in the EVE universe by searching a string?
  - id: getV3CharactersByCharacterIdSearch
    intent: Search a character's name (v3 route)
    question: Is there a v3 route for searching a character's name?
  phrasing_ops: 2
  slug: eve-online-search-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Skills API from EVE Online — 6 operation(s) for skills.
  name: EVE Online Skills API
  phrasing_intents:
  - id: get_characters_character_id_attributes
    intent: Get a character's attributes
    question: What are the attributes of a character, like intelligence and memory?
  - id: get_characters_character_id_skillqueue
    intent: List a character's skill queue
    question: What skills is a character queued to train next?
  - id: get_characters_character_id_skills
    intent: List a character's trained skills
    question: Which skills has a character already trained?
  - id: getV1CharactersByCharacterIdAttributes
    intent: Get a character's attributes (v1)
    question: What does the v1 attributes route return for a character?
  - id: getV2CharactersByCharacterIdSkillqueue
    intent: List a character's skill queue (v2)
    question: What does the v2 skill queue route return for a character?
  - id: getV4CharactersByCharacterIdSkills
    intent: List a character's trained skills (v4)
    question: What does the v4 skills route return for a character?
  phrasing_ops: 6
  slug: eve-online-skills-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 3
  description: The Sovereignty API from EVE Online — 6 operation(s) for sovereignty.
  name: EVE Online Sovereignty API
  phrasing_intents:
  - id: get_sovereignty_campaigns
    intent: List sovereignty campaigns
    question: Which sovereignty campaigns are currently active in New Eden?
  - id: get_sovereignty_map
    intent: List sovereignty of solar systems
    question: Which solar systems are controlled by which factions?
  - id: get_sovereignty_structures
    intent: List sovereignty structures
    question: Which sovereignty structures are currently active?
  - id: getV1SovereigntyCampaigns
    intent: List sovereignty campaigns (v1)
    question: Can I get sovereignty campaign data through the v1 endpoint?
  - id: getV1SovereigntyMap
    intent: List sovereignty of systems (v1)
    question: Can I get sovereignty system data through the v1 endpoint?
  - id: getV1SovereigntyStructures
    intent: List sovereignty structures (v1)
    question: Can I get sovereignty structure data through the v1 endpoint?
  phrasing_ops: 6
  slug: eve-online-sovereignty-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  conformant_ops: 1
  description: The Status API from EVE Online — 2 operation(s) for status.
  name: EVE Online Status API
  phrasing_intents:
  - id: get_status
    intent: Get EVE Online uptime and player counts (dev)
    question: How many players are logged in on the development server right now?
  - id: getV1Status
    intent: Get EVE Online uptime and player counts (v1)
    question: What is the current player count on the v1 status endpoint?
  phrasing_ops: 2
  slug: eve-online-status-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Universe API from EVE Online — 79 operation(s) for universe.
  name: EVE Online Universe API
  slug: eve-online-universe-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The User Interface API from EVE Online — 10 operation(s) for user interface.
  name: EVE Online User Interface API
  phrasing_intents:
  - id: post_ui_autopilot_waypoint
    intent: Add a solar system to the autopilot route
    question: How do I set a solar system as an autopilot waypoint in the client?
  - id: post_ui_openwindow_contract
    intent: Open a contract window in the client
    question: How do I open a contract window for a player contract in the client?
  - id: post_ui_openwindow_information
    intent: Open an information window for a target
    question: How do I open a character, corporation or alliance information window in the client?
  - id: post_ui_openwindow_marketdetails
    intent: Open market details for an item type
    question: How do I open the market details window for a type ID in the client?
  - id: post_ui_openwindow_newmail
    intent: Open a new mail window in the client
    question: How do I open the New Mail window with a subject and recipients?
  - id: postV1UiOpenwindowContract
    intent: Open a contract window (v1)
    question: Can I open a contract window for a player contract using the v1 endpoint?
  - id: postV1UiOpenwindowInformation
    intent: Open an information window (v1)
    question: Can I open a character or corporation info window with the v1 endpoint?
  - id: postV1UiOpenwindowMarketdetails
    intent: Open market details (v1)
    question: Can I open market details for an item type with the v1 endpoint?
  phrasing_ops: 10
  slug: eve-online-user-interface-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Wallet API from EVE Online — 12 operation(s) for wallet.
  name: EVE Online Wallet API
  phrasing_intents:
  - id: get_characters_character_id_wallet
    intent: Get a character's wallet balance
    question: How much ISK does a character have in their wallet?
  - id: get_characters_character_id_wallet_journal
    intent: Get a character's wallet journal
    question: What transactions has a character made in their wallet over the last 30 days?
  - id: get_characters_character_id_wallet_transactions
    intent: Get a character's wallet transactions
    question: Which wallet transactions has a character made?
  - id: get_corporations_corporation_id_wallets
    intent: Get a corporation's wallet balance
    question: How much ISK is in a corporation's wallet?
  - id: get_corporations_corporation_id_wallets_division_journal
    intent: Get a corporation's division wallet journal
    question: What transactions has a corporation made in one of its wallet divisions?
  - id: get_corporations_corporation_id_wallets_division_transactions
    intent: Get a corporation's division wallet transactions
    question: Which transactions have gone through a corporation's division wallet?
  - id: getV1CharactersByCharacterIdWalletTransactions
    intent: Get a character's wallet transactions (v1)
    question: What does the v1 character wallet transactions route return?
  - id: getV1CorporationsByCorporationIdWallets
    intent: Get a corporation's wallet balance (v1)
    question: What does the v1 corporation wallet balance route return?
  phrasing_ops: 12
  slug: eve-online-wallet-api
- baseURL: https://esi.evetech.net/latest
  baseurl_source: declared
  description: The Wars API from EVE Online — 6 operation(s) for wars.
  name: EVE Online Wars API
  phrasing_intents:
  - id: get_wars
    intent: List wars (legacy route)
    question: Which wars are currently active in New Eden?
  - id: get_wars_war_id
    intent: Get a war's details (legacy route)
    question: What are the details of a specific war?
  - id: get_wars_war_id_killmails
    intent: List kills in a war (legacy route)
    question: Which kills happened in a particular war?
  - id: getV1Wars
    intent: List wars (v1 route)
    question: Can I get the current wars list from the v1 wars endpoint?
  - id: getV1WarsByWarId
    intent: Get a war's details (v1 route)
    question: Can I fetch one war's details from the v1 wars endpoint?
  - id: getV1WarsByWarIdKillmails
    intent: List kills in a war (v1 route)
    question: Can I get the killmails for a war from the v1 wars endpoint?
  phrasing_ops: 6
  slug: eve-online-wars-api
artifact_total: 144
collections:
- collection_type: open
  name: EVE Swagger Interface Alliance agent API
  slug: open-eve-online-agent-api
- collection_type: open
  name: EVE Swagger Interface Alliance API
  slug: open-eve-online-alliance-api
- collection_type: open
  name: EVE Swagger Interface Alliance Assets API
  slug: open-eve-online-assets-api
- collection_type: open
  name: EVE Swagger Interface Alliance Calendar API
  slug: open-eve-online-calendar-api
- collection_type: open
  name: EVE Swagger Interface Alliance Character API
  slug: open-eve-online-character-api
- collection_type: open
  name: EVE Swagger Interface Alliance Clones API
  slug: open-eve-online-clones-api
- collection_type: open
  name: EVE Swagger Interface Alliance Contacts API
  slug: open-eve-online-contacts-api
- collection_type: open
  name: EVE Swagger Interface Alliance Contracts API
  slug: open-eve-online-contracts-api
- collection_type: open
  name: EVE Swagger Interface Alliance Corporation API
  slug: open-eve-online-corporation-api
- collection_type: open
  name: EVE Swagger Interface Alliance Dogma API
  slug: open-eve-online-dogma-api
- collection_type: open
  name: EVE Swagger Interface Alliance EmptyValueParams API
  slug: open-eve-online-emptyvalueparams-api
- collection_type: open
  name: EVE Swagger Interface Alliance Faction Warfare API
  slug: open-eve-online-faction-warfare-api
- collection_type: open
  name: EVE Swagger Interface Alliance Fittings API
  slug: open-eve-online-fittings-api
- collection_type: open
  name: EVE Swagger Interface Alliance Fleets API
  slug: open-eve-online-fleets-api
- collection_type: open
  name: EVE Swagger Interface Alliance Incursions API
  slug: open-eve-online-incursions-api
- collection_type: open
  name: EVE Swagger Interface Alliance Industry API
  slug: open-eve-online-industry-api
- collection_type: open
  name: EVE Swagger Interface Alliance Insurance API
  slug: open-eve-online-insurance-api
- collection_type: open
  name: EVE Swagger Interface Alliance Killmails API
  slug: open-eve-online-killmails-api
- collection_type: open
  name: EVE Swagger Interface Alliance Location API
  slug: open-eve-online-location-api
- collection_type: open
  name: EVE Swagger Interface Alliance Loyalty API
  slug: open-eve-online-loyalty-api
- collection_type: open
  name: EVE Swagger Interface Alliance Mail API
  slug: open-eve-online-mail-api
- collection_type: open
  name: EVE Swagger Interface Alliance Market API
  slug: open-eve-online-market-api
- collection_type: open
  name: EVE Swagger Interface Alliance One API
  slug: open-eve-online-one-api
- collection_type: open
  name: EVE Swagger Interface Alliance pet API
  slug: open-eve-online-pet-api
- collection_type: open
  name: EVE Swagger Interface Alliance Planetary Interaction API
  slug: open-eve-online-planetary-interaction-api
- collection_type: open
  name: EVE Swagger Interface Alliance RegularParams API
  slug: open-eve-online-regularparams-api
- collection_type: open
  name: EVE Swagger Interface Alliance Report API
  slug: open-eve-online-report-api
- collection_type: open
  name: EVE Swagger Interface Alliance Routes API
  slug: open-eve-online-routes-api
- collection_type: open
  name: EVE Swagger Interface Alliance Search API
  slug: open-eve-online-search-api
- collection_type: open
  name: EVE Swagger Interface Alliance session API
  slug: open-eve-online-session-api
- collection_type: open
  name: EVE Swagger Interface Alliance Skills API
  slug: open-eve-online-skills-api
- collection_type: open
  name: EVE Swagger Interface Alliance Sovereignty API
  slug: open-eve-online-sovereignty-api
- collection_type: open
  name: EVE Swagger Interface Alliance sql API
  slug: open-eve-online-sql-api
- collection_type: open
  name: EVE Swagger Interface Alliance Status API
  slug: open-eve-online-status-api
- collection_type: open
  name: EVE Swagger Interface Alliance store API
  slug: open-eve-online-store-api
- collection_type: open
  name: EVE Swagger Interface Alliance Streams API
  slug: open-eve-online-streams-api
- collection_type: open
  name: EVE Swagger Interface Alliance Test Api 1 API
  slug: open-eve-online-test-api-1-api
- collection_type: open
  name: EVE Swagger Interface Alliance Test Api 2 API
  slug: open-eve-online-test-api-2-api
- collection_type: open
  name: EVE Swagger Interface Alliance Test API with Schema API
  slug: open-eve-online-test-api-with-schema-api
- collection_type: open
  name: EVE Swagger Interface Alliance Test API
  slug: open-eve-online-test-api
- collection_type: open
  name: EVE Swagger Interface Alliance Universe API
  slug: open-eve-online-universe-api
- collection_type: open
  name: EVE Swagger Interface Alliance user API
  slug: open-eve-online-user-api
- collection_type: open
  name: EVE Swagger Interface Alliance User Interface API
  slug: open-eve-online-user-interface-api
- collection_type: open
  name: EVE Swagger Interface Alliance Wallet API
  slug: open-eve-online-wallet-api
- collection_type: open
  name: EVE Swagger Interface Alliance Wars API
  slug: open-eve-online-wars-api
- collection_type: open
  name: EVE Swagger Interface Alliance Zero API
  slug: open-eve-online-zero-api
- collection_type: open
  name: EVE Swagger Interface
  slug: open-eve-online
common:
- group: agent
  href: https://artifacts.apis.io/eve-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/eve-online/packages/eve-online-packages.yml
  title: ''
  type: Packages
  url: packages/eve-online-packages.yml
- group: design
  href: https://artifacts.apis.io/eve-online/rules/eve-online-rules.yml
  title: ''
  type: Spectral
  url: rules/eve-online-rules.yml
- group: design
  href: https://artifacts.apis.io/eve-online/rules/eve-online-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/eve-online-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/eve-online/json-ld/eve-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eve-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/eve-online/vocabulary/eve-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eve-online-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eve-online/data-model/eve-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eve-online-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.fenris.com
- group: design
  href: https://artifacts.apis.io/eve-online/errors/eve-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eve-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eve-online/conformance/eve-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eve-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eve-online/llms/eve-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eve-online-llms.txt
- group: auth
  href: https://artifacts.apis.io/eve-online/well-known/eve-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eve-online-security.txt
- group: auth
  href: https://artifacts.apis.io/eve-online/well-known/eve-online-eveonline-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eve-online-eveonline-security.txt
- group: auth
  href: https://artifacts.apis.io/eve-online/well-known/eve-online-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eve-online-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/eve-online/well-known/eve-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eve-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/eve-online/hosts/eve-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eve-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/eve-online/vendors/eve-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eve-online-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.eveonline.com/signup
- group: company
  title: ''
  type: Newsroom
  url: https://community.eveonline.com/news/news-channels/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/esi/esi-docs/issues
- group: agent
  href: https://artifacts.apis.io/eve-online/agentic-access/eve-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eve-online-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eve-online/security/eve-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eve-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eve-online/security/eve-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eve-online-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eve-online/authentication/eve-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eve-online-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eve-online/scopes/eve-online-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eve-online-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.eveonline.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.eveonline.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.eveonline.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.eveonline.com/docs/services/esi/overview/
- group: other
  title: ''
  type: APIExplorer
  url: https://developers.eveonline.com/api-explorer
- group: docs
  title: ''
  type: Swagger
  url: https://esi.evetech.net/ui
- group: company
  title: ''
  type: Blog
  url: https://developers.eveonline.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.eveonline.com/blog
- group: operate
  title: ''
  type: SupportIssues
  url: https://github.com/esi/esi-issues
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/esi
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/esi/esi-docs
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/esi/esi-issues
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/esi/esi-routes
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/esi/eve-glue
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/esi/esi-swagger-ui
- group: auth
  title: ''
  type: Authentication
  url: https://developers.eveonline.com/docs/services/sso/
- group: auth
  title: ''
  type: OAuth2
  url: https://login.eveonline.com/.well-known/oauth-authorization-server
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.eveonline.com/docs/services/esi/rate-limiting/
- group: other
  title: ''
  type: BestPractices
  url: https://developers.eveonline.com/docs/services/esi/best-practices/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.eveonline.com/support/policies/terms-of-service-en/
- group: commercial
  title: EVE Online Developer License Agreement
  type: License
  url: https://developers.eveonline.com/license-agreement
- group: operate
  title: ''
  type: Community
  url: https://developers.eveonline.com/docs/community/
- group: operate
  title: ''
  type: Discord
  url: https://www.eveonline.com/discord
- group: operate
  title: ''
  type: Forums
  url: https://forums.eveonline.com/
- group: build
  title: Django-ESI (Python)
  type: SDKs
  url: https://gitlab.com/allianceauth/django-esi
- group: build
  title: ESI.ts (TypeScript)
  type: SDKs
  url: https://www.npmjs.com/package/@lgriffin/esi.ts
- group: build
  title: goesi (Go)
  type: SDKs
  url: https://github.com/antihax/goesi
- group: build
  title: SeAT - Services, Engagement and Tracking
  type: Tools
  url: https://github.com/eveseat/seat
- group: build
  title: Alliance Auth
  type: Tools
  url: https://gitlab.com/allianceauth/allianceauth
- group: build
  title: EOE MCP - EVE Online ESI MCP (community)
  type: Tools
  url: https://github.com/Berman510/EOE_MCP
- group: build
  title: EVE MCP Server (community, C#)
  type: Tools
  url: https://github.com/pfh59/eve-mcp-server
- group: operate
  title: ''
  type: CommunityResources
  url: https://developers.eveonline.com/docs/community/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.eveonline.com/news/announcements
- group: other
  title: ''
  type: Branding
  url: https://web.ccpgamescdn.com/eveonlineassets/developers/eve-sso-login-black-large.png
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/eve-online/terms/eve-online-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eve-online-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/eve-online/data-license/eve-online-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eve-online-data-license.yml
created: '2026-05-28'
description: EVE Online is a massively multiplayer online (MMO) space game published by CCP Games. The EVE Online third-party developer ecosystem is built around the EVE Swagger Interface (ESI), a RESTful HTTP API hosted at esi.evetech.net that exposes the game state for capsuleers to read and write programmatically, the EVE Single Sign-On (SSO) OAuth 2.0 service hosted at login.eveonline.com for delegated authorization with per-scope consent, the Image Server hosted at images.evetech.net for character portraits, corporation logos and item renders, and the Static Data Export (SDE) for the bulk universe, type, and dogma data that does not change between server downtimes.
features:
- EVE Online is free-to-play under the Alpha account model with paid Omega subscriptions starting at roughly $19.99/month for full ship and skill access
- The ESI third-party API is completely free to use; CCP does not charge for API calls
- 'ESI rate limit (sliding window, per route + per applicationID:characterID bucket): around 100 requests/second sustained for most public routes, with route-specific token budgets advertised in X-Ratelimit-Limit headers'
- 'Token cost per response: 2xx = 2 tokens, 3xx = 1 token, 4xx = 5 tokens, 5xx = 0 tokens'
- 'Error rate limit on legacy routes: 100 non-2xx/3xx responses per minute, after which 420 is returned across all ESI routes'
- Roughly 180 ESI endpoints across 30 resource tags (Universe, Corporation, Character, Fleets, Market, Industry, Contracts, Mail, Assets, Wallet, Killmails, Sovereignty, Wars, and more)
- OAuth 2.0 (Authorization Code + PKCE) via EVE SSO with around 60 fine-grained scopes
- JWT (RS256) access tokens validated against the SSO JWKS, with sub = CHARACTER:EVE:<id>
- X-Compatibility-Date header for pinning API behavior to a known date
- ETag, Last-Modified, Expires, and X-Pages caching/pagination headers on every cached route
- Anonymous Image Server (images.evetech.net) for portraits, corp/alliance logos and item renders
- Static Data Export (SDE) for bulk universe/type/dogma data, refreshed roughly twice a year
image: https://web.ccpgamescdn.com/eveonlineassets/developers/eve-sso-login-black-large.png
json_schemas:
- name: get_alliances_alliance_id_ok
  property_count: 7
  slug: eve-online-alliance
- name: get_characters_character_id_assets_200_ok
  property_count: 8
  slug: eve-online-asset
- name: get_characters_character_id_ok
  property_count: 11
  slug: eve-online-character
- name: get_characters_character_id_contracts_200_ok
  property_count: 22
  slug: eve-online-contract
- name: get_corporations_corporation_id_ok
  property_count: 14
  slug: eve-online-corporation
- name: get_fleets_fleet_id_members_200_ok
  property_count: 10
  slug: eve-online-fleet-member
- name: get_characters_character_id_industry_jobs_200_ok
  property_count: 22
  slug: eve-online-industry-job
- name: get_killmails_killmail_id_killmail_hash_ok
  property_count: 7
  slug: eve-online-killmail
- name: get_characters_character_id_mail_200_ok
  property_count: 7
  slug: eve-online-mail-header
- name: get_markets_region_id_orders_200_ok
  property_count: 12
  slug: eve-online-market-order
- name: get_universe_regions_region_id_ok
  property_count: 4
  slug: eve-online-region
- name: get_characters_character_id_skillqueue_200_ok
  property_count: 8
  slug: eve-online-skill-queue
- name: get_sovereignty_map_200_ok
  property_count: 4
  slug: eve-online-sovereignty-system
- name: get_universe_stations_station_id_ok
  property_count: 12
  slug: eve-online-station
- name: get_status_ok
  property_count: 4
  slug: eve-online-status
- name: get_universe_structures_structure_id_ok
  property_count: 5
  slug: eve-online-structure
- name: get_universe_systems_system_id_ok
  property_count: 10
  slug: eve-online-system
- name: get_universe_types_type_id_ok
  property_count: 16
  slug: eve-online-type
- name: get_characters_character_id_wallet_journal_200_ok
  property_count: 13
  slug: eve-online-wallet-journal
- name: get_wars_war_id_ok
  property_count: 10
  slug: eve-online-war
json_structures:
- name: EVE Online Alliance Structure
  property_count: 7
  slug: eve-online-alliance-structure
- name: EVE Online Asset Structure
  property_count: 8
  slug: eve-online-asset-structure
- name: EVE Online Character Structure
  property_count: 11
  slug: eve-online-character-structure
- name: EVE Online Contract Structure
  property_count: 22
  slug: eve-online-contract-structure
- name: EVE Online Corporation Structure
  property_count: 14
  slug: eve-online-corporation-structure
- name: EVE Online Fleet Member Structure
  property_count: 10
  slug: eve-online-fleet-member-structure
- name: EVE Online Industry Job Structure
  property_count: 22
  slug: eve-online-industry-job-structure
- name: EVE Online Killmail Structure
  property_count: 7
  slug: eve-online-killmail-structure
- name: EVE Online Mail Header Structure
  property_count: 7
  slug: eve-online-mail-header-structure
- name: EVE Online Market Order Structure
  property_count: 12
  slug: eve-online-market-order-structure
- name: EVE Online Region Structure
  property_count: 4
  slug: eve-online-region-structure
- name: EVE Online Skill Queue Structure
  property_count: 8
  slug: eve-online-skill-queue-structure
- name: EVE Online Sovereignty System Structure
  property_count: 4
  slug: eve-online-sovereignty-system-structure
- name: EVE Online Station Structure
  property_count: 12
  slug: eve-online-station-structure
- name: EVE Online Status Structure
  property_count: 4
  slug: eve-online-status-structure
- name: EVE Online Structure Structure
  property_count: 5
  slug: eve-online-structure-structure
- name: EVE Online System Structure
  property_count: 10
  slug: eve-online-system-structure
- name: EVE Online Type Structure
  property_count: 16
  slug: eve-online-type-structure
- name: EVE Online Wallet Journal Structure
  property_count: 13
  slug: eve-online-wallet-journal-structure
- name: EVE Online War Structure
  property_count: 10
  slug: eve-online-war-structure
jsonld:
- class_count: 42
  name: Eve Online Context
  property_count: 66
  slug: eve-online-context
layout: provider
modified: '2026-05-30'
name: EVE Online
nav: Providers
network: true
overview: 'EVE Online publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Alliance API, Assets API, Calendar API, and 31 more. Tagged areas include Authentication, Authorization, Gaming, Image, and MMO.


  The EVE Online catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  EVE Online''s developer surface includes signup flow, authentication, documentation, getting-started guide, engineering blog, changelog, tooling, and 55 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: EVE Online — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: eve-online-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: EVE Online API Rules
  rule_count: 37
  severity_counts:
    error: 11
    hint: 0
    info: 10
    warn: 16
  slug: eve-online-rules
scopes:
- name: EVE Online Scopes
  scope_count: 63
  slug: eve-online-scopes
  summary_line: 63 scopes · implicit
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.66
  coverage:
    artifact_dirs: 40
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 62.2
    discoverability: 82.1
    operational_transparency: 42.9
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 70.2
      derived: 0
      marker_coverage: 0.0
      total: 51
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eve-online/eve-online-2026-06-20T180855.png
security:
- kind: authentication
  name: EVE Online Authentication
  slug: eve-online-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: EVE Online Domain Security
  slug: eve-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EVE Online Vulnerability Disclosure
  slug: eve-online-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: eve-online-get-character-assets
  slug: eve-online-get-character-assets
  url: https://artifacts.apis.io/eve-online/skills/eve-online-get-character-assets.md
- name: eve-online-manage-fleet-members
  slug: eve-online-manage-fleet-members
  url: https://artifacts.apis.io/eve-online/skills/eve-online-manage-fleet-members.md
- name: eve-online-send-and-list-mail
  slug: eve-online-send-and-list-mail
  url: https://artifacts.apis.io/eve-online/skills/eve-online-send-and-list-mail.md
slug: eve-online
tags:
- Authentication
- Authorization
- Gaming
- Image
- MMO
- OAuth
- REST
- SSO
- Static Data
website: https://www.eveonline.com
---
