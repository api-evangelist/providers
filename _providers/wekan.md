---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 163
  human_in_the_loop: 1
  name: WeKan Agentic Access
  operation_count: 279
  slug: wekan-agentic-access
  summary_line: 279 operations · 163 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: The Attachments API from WeKan — 15 operation(s) for attachments.
  name: WeKan Attachments API
  phrasing_intents:
  - id: upload_attachment
    intent: Upload a file to a card
    question: How do I attach a file to a card in Wekan?
  - id: upload_board_background
    intent: Set a board background image
    question: How do I set a background image for a board?
  - id: download_board_background
    intent: Download a board's background image
    question: How do I download the background image of a board?
  - id: download_attachment
    intent: Download an attachment as base64
    question: How do I download an attachment's file as base64?
  - id: get_attachment_info
    intent: Get an attachment's metadata
    question: What is the size and type of an attachment?
  - id: list_board_attachments
    intent: List all attachments on a board
    question: Which files are attached to a board overall?
  - id: list_swimlane_attachments
    intent: List attachments in one swimlane
    question: What files are attached to the cards in a swimlane?
  - id: list_list_attachments
    intent: List attachments in a board list
    question: Which files are attached to a card in a board list?
  phrasing_ops: 15
  slug: wekan-attachments-api
- description: The AttachmentStorageSettings API from WeKan — 1 operation(s) for attachmentstoragesettings.
  name: WeKan Attachment Storage Settings API
  phrasing_intents:
  - id: get_attachment_settings
    intent: Get attachment storage settings
    question: Are file uploads blocked for attachments or avatars?
  - id: update_attachment_settings
    intent: Update attachment storage settings
    question: How do I block avatar uploads?
  phrasing_ops: 2
  slug: wekan-attachmentstoragesettings-api
- description: The Boards API from WeKan — 33 operation(s) for boards.
  name: WeKan Boards API
  phrasing_intents:
  - id: exportJson
    intent: Export an attachment as JSON
    question: Can I export a single attachment on a board to a JSON file?
  - id: getApiBoardsByBoardExport
    intent: Export a board as JSON
    question: How do I export an entire board's data as a JSON file?
  - id: exportExternal
    intent: Export a board to another project tool format
    question: Can I export a board to NextCloud Deck, OpenProject or GitHub format?
  - id: exportCSV/TSV
    intent: Export a board to CSV or TSV
    question: How do I export a board's cards as a CSV or TSV spreadsheet?
  - id: exportKanboard
    intent: Export a board as Kanboard JSON
    question: Can I export a board in Kanboard's column-and-task JSON format?
  - id: exportExcel
    intent: Export a board to Excel
    question: How do I export a board's cards into an Excel spreadsheet?
  - id: exportBoardPDF
    intent: Export a board as a PDF
    question: Can I print a board as a PDF with its title, lists and cards?
  - id: exportZip
    intent: Export a board as a ZIP with attachments
    question: Can I export a board as a ZIP file that includes its attachments as files?
  phrasing_ops: 44
  slug: wekan-boards-api
- description: The CardComments API from WeKan — 2 operation(s) for cardcomments.
  name: WeKan Card Comments API
  phrasing_intents:
  - id: get_board_card_comments
    intent: List comments on a card
    question: What comments have been left on a card?
  - id: post_board_card_comments
    intent: Comment on a card
    question: How do I add a comment to a card?
  - id: get_board_card_comment
    intent: Get one card comment
    question: What does a specific comment on a card say?
  - id: delete_board_card_comment
    intent: Delete a card comment
    question: How do I delete a comment from a card?
  - id: put_board_card_comment
    intent: Edit a card comment
    question: How do I edit a comment I already posted on a card?
  phrasing_ops: 5
  slug: wekan-cardcomments-api
- description: The Cards API from WeKan — 19 operation(s) for cards.
  name: WeKan Cards API
  phrasing_intents:
  - id: delete_board_cards_bulk
    intent: Delete several cards on a board at once
    question: How do I bulk delete cards from a board?
  - id: post_board_cards_labels
    intent: Add labels to cards on a board
    question: How do I label a batch of cards on a board?
  - id: get_board_customFieldValue
    intent: Find cards matching a custom field value
    question: Which cards on a board have a given custom field value?
  - id: get_board_cards_count
    intent: Count all cards on a board
    question: How many cards are on a board?
  - id: get_board_list_cards
    intent: List cards in a board list
    question: What cards are in a particular list on a board?
  - id: post_board_list_cards
    intent: Create a card on a board list
    question: How do I add a story to a board list in Wekan?
  - id: get_board_list_card
    intent: Get a card in a board list
    question: How do I read one card's details from a board list?
  - id: put_board_list_card
    intent: Update a card on a board list
    question: How do I change the assignees and members on a card?
  phrasing_ops: 24
  slug: wekan-cards-api
- description: The Checklists API from WeKan — 2 operation(s) for checklists.
  name: WeKan Checklists API
  phrasing_intents:
  - id: get_board_card_checklists
    intent: List a card's checklists
    question: What checklists are on a card?
  - id: post_board_card_checklists
    intent: Add checklists to a card
    question: How do I add several checklists to a card at once?
  - id: get_board_card_checklist
    intent: Get a card checklist
    question: What are the items in one checklist on a card?
  - id: delete_board_card_checklist
    intent: Delete a card checklist
    question: How do I remove a checklist from a card?
  - id: put_board_card_checklist
    intent: Rename a card checklist
    question: How do I rename a checklist on a card?
  phrasing_ops: 5
  slug: wekan-checklists-api
- description: The Dependencies API from WeKan — 3 operation(s) for dependencies.
  name: WeKan Dependencies API
  phrasing_intents:
  - id: get_card_dependencies
    intent: List one card's dependencies
    question: Which cards does a given card depend on?
  - id: new_card_dependency
    intent: Add or update a card dependency
    question: How do I mark one card as blocking another card?
  - id: edit_card_dependency
    intent: Edit a dependency line's type, color or icon
    question: Can I change the type of a dependency line on a Wekan card?
  - id: delete_card_dependency
    intent: Remove a card dependency
    question: How do I remove a blocking dependency between two cards?
  - id: get_board_dependencies
    intent: List all card dependencies on a board
    question: What do all the dependency lines look like across a board?
  phrasing_ops: 5
  slug: wekan-dependencies-api
- description: The Integrations API from WeKan — 3 operation(s) for integrations.
  name: WeKan Integrations API
  phrasing_intents:
  - id: get_board_integrations
    intent: List a board's integrations
    question: Which integrations are connected to my board?
  - id: post_board_integrations
    intent: Connect an integration to a board
    question: How do I connect a new integration to a board?
  - id: get_board_int
    intent: Get one board integration
    question: What settings does a specific board integration have?
  - id: put_board_int
    intent: Update a board integration's notification settings
    question: How do I change whether a board integration sends notifications?
  - id: delete_board_int
    intent: Remove a board integration
    question: How do I disconnect an integration from a board?
  - id: delete_board_int_activities
    intent: Clear a board integration's activity history
    question: How do I clear the activity history of a board integration?
  - id: post_board_int_activities
    intent: Send activities to a board integration
    question: How do I push activity data into a board integration?
  phrasing_ops: 7
  slug: wekan-integrations-api
- description: The Lists API from WeKan — 6 operation(s) for lists.
  name: WeKan Lists API
  phrasing_intents:
  - id: get_board_lists
    intent: List the lists on a board
    question: What lists are on a Wekan board?
  - id: post_board_lists
    intent: Create a list on a board
    question: How do I add a new column to a board?
  - id: get_board_list
    intent: Get a board list
    question: How do I read one column of a board?
  - id: put_board_list
    intent: Rename or update a board list
    question: Can I rename a column on a board?
  - id: delete_board_list
    intent: Delete a board list
    question: How do I delete a column from a board?
  - id: post_board_list_copy
    intent: Copy a list to another board
    question: How do I duplicate a column onto a different board?
  - id: post_board_list_move
    intent: Move a list to another swimlane on a board
    question: How do I move a column into a different swimlane on a board?
  - id: post_board_list_archive
    intent: Archive a board list
    question: How do I archive a column on a board?
  phrasing_ops: 9
  slug: wekan-lists-api
- description: The Login API from WeKan — 2 operation(s) for login.
  name: WeKan Login API
  phrasing_intents:
  - id: login
    intent: Log in to WeKan with a username and password
    question: How do I get an API token to call authenticated WeKan methods?
  - id: register
    intent: Register a new user with WeKan
    question: How do I create a new WeKan account?
  phrasing_ops: 2
  slug: wekan-login-api
- description: The Org API from WeKan — 3 operation(s) for org.
  name: WeKan Org API
  phrasing_intents:
  - id: get_admin_orgs
    intent: List all organizations with their feature toggles
    question: Which organizations exist in Wekan and what feature toggles do they have?
  - id: update_admin_org_features
    intent: Set feature toggles on one organization
    question: How do I turn on shared templates for one organization?
  - id: update_all_admin_org_features
    intent: Set one feature toggle on all organizations
    question: Can a global admin switch off shared templates for every organization at once?
  phrasing_ops: 3
  slug: wekan-org-api
- description: The Organizations API from WeKan — 3 operation(s) for organizations.
  name: WeKan Organizations API
  phrasing_intents:
  - id: get_admin_orgs
    intent: List all organizations with feature toggles
    question: Which organizations exist and what feature toggles do they have?
  - id: update_admin_org_features
    intent: Change feature toggles on one organization
    question: How do I turn on shared templates for one organization?
  - id: update_all_admin_org_features
    intent: Set one feature toggle on every organization
    question: Can I turn off org-shared templates for every organization at once?
  phrasing_ops: 3
  slug: wekan-organizations-api
- description: The Problems API from WeKan — 3 operation(s) for problems.
  name: WeKan Problems API
  phrasing_intents:
  - id: get_admin_problems
    intent: Get the admin problems overview
    question: What migrations or repairs are in progress in Wekan?
  - id: get_admin_problem_stream
    intent: Get one page of an admin problem stream
    question: What security problems are showing up in the admin panel?
  - id: acknowledge_admin_problem_stream
    intent: Acknowledge new problems in an admin stream
    question: How do I mark new problems in a stream as seen?
  phrasing_ops: 3
  slug: wekan-problems-api
- description: The Rules API from WeKan — 2 operation(s) for rules.
  name: WeKan Rules API
  phrasing_intents:
  - id: get_board_rules
    intent: List a board's automation rules
    question: Which automation rules are set up on my board?
  - id: new_board_rule
    intent: Add an automation rule to a board
    question: How do I automatically remove a member when a card is moved off a list?
  - id: get_board_rule
    intent: Get one automation rule
    question: What trigger and action does a specific board rule use?
  - id: edit_board_rule
    intent: Edit an automation rule
    question: Can I change just the trigger of an existing board rule?
  - id: delete_board_rule
    intent: Delete an automation rule
    question: How do I remove an automation rule from a board?
  phrasing_ops: 5
  slug: wekan-rules-api
- description: The Settings API from WeKan — 5 operation(s) for settings.
  name: WeKan Settings API
  phrasing_intents:
  - id: get_attachment_settings
    intent: Get global attachment and avatar upload settings
    question: Are attachments and avatars currently blocked from uploading?
  - id: update_attachment_settings
    intent: Update global attachment and avatar upload settings
    question: How do I block avatar uploads for everyone?
  - id: get_global_settings
    intent: Get global admin settings
    question: What global admin settings are configured?
  - id: update_global_settings
    intent: Update global admin settings
    question: How do I change a global setting like the site name?
  - id: get_oauth_provider_settings
    intent: Get OAuth login provider settings
    question: Which OAuth login providers are enabled and how are they configured?
  - id: update_oauth_provider_settings
    intent: Update one OAuth provider's settings
    question: How do I turn off the Google login provider?
  - id: update_passwordless_settings
    intent: Turn passwordless email sign-in on or off
    question: How do I disable passwordless email sign-in codes?
  phrasing_ops: 7
  slug: wekan-settings-api
- description: The Swimlanes API from WeKan — 4 operation(s) for swimlanes.
  name: WeKan Swimlanes API
  phrasing_intents:
  - id: get_board_swimlanes
    intent: List swimlanes on a board
    question: What swimlanes exist on a board?
  - id: post_board_swimlanes
    intent: Add a swimlane to a board
    question: How do I add a new swimlane to a board?
  - id: get_board_swimlane
    intent: Get a swimlane on a board
    question: What are the details of one swimlane on a board?
  - id: put_board_swimlane
    intent: Update a swimlane on a board
    question: How do I rename or edit a swimlane on a board?
  - id: delete_board_swimlane
    intent: Delete a swimlane from a board
    question: How do I remove a swimlane from a board?
  - id: post_board_swimlane_copy
    intent: Copy a swimlane to another board
    question: How do I duplicate a swimlane onto a different board?
  - id: post_board_swimlane_move
    intent: Move a swimlane to another board
    question: How do I move a swimlane from one board to another?
  phrasing_ops: 7
  slug: wekan-swimlanes-api
- description: The Team API from WeKan — 3 operation(s) for team.
  name: WeKan Team API
  phrasing_intents:
  - id: get_admin_teams
    intent: List all teams with their feature toggles
    question: Which teams exist in Wekan and which feature toggles are on for each?
  - id: update_admin_team_features
    intent: Turn a feature toggle on or off for one team
    question: How do I turn on team-shared templates for just one team?
  - id: update_all_admin_team_features
    intent: Set a feature toggle on all teams at once
    question: How do I switch one team feature on or off for every team in Wekan at once?
  phrasing_ops: 3
  slug: wekan-team-api
- description: The Teams API from WeKan — 3 operation(s) for teams.
  name: WeKan Teams API
  phrasing_intents:
  - id: get_admin_teams
    intent: List teams with feature toggles
    question: Which teams exist and which features are toggled on each?
  - id: update_admin_team_features
    intent: Set feature toggles on one team
    question: How do I turn on shared templates for a single team?
  - id: update_all_admin_team_features
    intent: Set one feature on all teams
    question: Can I enable a feature across every team at once?
  phrasing_ops: 3
  slug: wekan-teams-api
- description: The Users API from WeKan — 8 operation(s) for users.
  name: WeKan Users API
  phrasing_intents:
  - id: get_admin_domains
    intent: List email domains by user count
    question: Which email domains have the most Wekan users?
  - id: post_board_user_add
    intent: Add a user to a board
    question: How do I add a user to a board?
  - id: post_board_user_remove
    intent: Remove a user from a board
    question: How do I remove a user from a board?
  - id: post_user
    intent: Create a user token
    question: How do I create a token for a user?
  - id: post_deletetoken
    intent: Delete a user token
    question: How do I delete a user's API token?
  - id: get_user
    intent: Get the current user
    question: Who am I logged in as?
  - id: get_users
    intent: List all users
    question: Who are all the users in Wekan?
  - id: post_users
    intent: Create a user
    question: How do I create a new user account?
  phrasing_ops: 11
  slug: wekan-users-api
- description: The Checklist Items API from WeKan — 2 operation(s) for checklist items.
  name: WeKan Checklist Items API
  phrasing_intents:
  - id: post_board_card_checklist_items
    intent: Add an item to a checklist
    question: How do I add a new item to a checklist on a card?
  - id: get_board_card_checklist_item
    intent: Get a checklist item
    question: How do I read one item from a checklist?
  - id: put_board_card_checklist_item
    intent: Update a checklist item
    question: How do I mark a checklist item as done?
  - id: delete_board_card_checklist_item
    intent: Remove a checklist item
    question: How do I remove an item from a checklist?
  phrasing_ops: 4
  slug: wekan-checklist-items-api
- description: The Custom Fields API from WeKan — 4 operation(s) for custom fields.
  name: WeKan Custom Fields API
  phrasing_intents:
  - id: get_board_custom-fields
    intent: List a board's custom fields
    question: What custom fields are defined on a board?
  - id: post_board_custom-fields
    intent: Create a custom field on a board
    question: How do I add a custom field to a board?
  - id: get_board_customField
    intent: Get a board custom field
    question: What type and options does a specific custom field have?
  - id: put_board_customField
    intent: Update a board custom field
    question: How do I rename or change a custom field on a board?
  - id: delete_board_customField
    intent: Delete a board custom field
    question: How do I remove a custom field from a board?
  - id: post_board_customField_dropdown-items
    intent: Add dropdown items to a custom field
    question: How do I add options to a dropdown custom field?
  - id: put_board_customField_dropdownItem
    intent: Rename a dropdown item
    question: How do I rename an option in a dropdown custom field?
  - id: delete_board_customField_dropdownItem
    intent: Remove a dropdown item
    question: How do I delete an option from a dropdown custom field?
  phrasing_ops: 8
  slug: wekan-custom-fields-api
- description: The Event Log API from WeKan — 3 operation(s) for event log.
  name: WeKan Event Log API
  phrasing_intents:
  - id: get_admin_problems
    intent: Get the admin problems overview
    question: Which Wekan migrations or repairs are in progress right now?
  - id: get_admin_problem_stream
    intent: Read one page of an admin event stream
    question: What security or integrity problems has Wekan logged recently?
  - id: acknowledge_admin_problem_stream
    intent: Acknowledge new problems in an event stream
    question: How do I mark all new problems in a stream as seen?
  phrasing_ops: 3
  slug: wekan-event-log-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/wekan/capabilities/wekan-capability-edges.yml
  title: WeKan Business Capability Map
  type: CapabilityMap
  url: capabilities/wekan-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wekan/agentic-access/wekan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wekan-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wekan/rules/wekan-rules.yml
  title: ''
  type: Spectral
  url: rules/wekan-rules.yml
- group: design
  href: https://artifacts.apis.io/wekan/vocabulary/wekan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wekan-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wekan/data-model/wekan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wekan-data-model.yml
- group: design
  href: https://artifacts.apis.io/wekan/errors/wekan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wekan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wekan/conformance/wekan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wekan-conformance.yml
- group: other
  href: https://artifacts.apis.io/wekan/hosts/wekan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wekan-hosts.yml
- group: other
  href: https://artifacts.apis.io/wekan/vendors/wekan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wekan-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wekan/authentication/wekan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wekan-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wekan.github.io/
created: '2026-10-27'
description: WeKan is an open-source kanban board application that helps teams visualize work, manage tasks, and improve workflow efficiency. It offers features such as customizable boards, drag‑and‑drop cards, real‑time collaboration, and integrations with tools like GitHub and Trello. The project is community‑driven, with active development and a focus on flexibility and ease of use for both personal and enterprise environments.
layout: provider
modified: '2026-10-27'
name: WeKan
nav: Providers
network: true
overview: 'WeKan publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Attachments API, Attachment Storage Settings API, Boards API, and 19 more. Tagged areas include Company.


  The WeKan catalog on APIs.io includes 1 Spectral governance ruleset.


  WeKan''s developer surface includes authentication and 10 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: WeKan API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 3
  slug: wekan-rules
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 19.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 40.8
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/wekan/wekan-2026-11-03T150113.png
security:
- kind: authentication
  name: WeKan Authentication
  slug: wekan-authentication
  summary_line: apiKey · 1 scheme
slug: wekan
tags:
- Company
website: https://wekan.github.io/
---
