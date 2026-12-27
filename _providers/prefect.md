---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 261
  human_in_the_loop: 6
  name: Prefect Agentic Access
  operation_count: 451
  slug: prefect-agentic-access
  summary_line: 451 operations · 261 acting · 6 human-in-the-loop
api_count: 2
apis:
- description: 'The Prefect Server REST API is the self-hosted variant of the Prefect orchestration API for managing workflows, flow runs, task runs, deployments, and work pools. When running Prefect server locally, '
  name: Prefect Server REST API
  slug: prefect-server-rest-api
- description: 'The Prefect Python SDK is used to build, test, and execute workflows against the Prefect API. It provides decorators such as @flow and @task for defining workflows, along with programmatic interfaces '
  name: Prefect Python SDK
  slug: prefect-python-sdk
- description: View and update account billing information.
  name: Prefect Account Billing API
  phrasing_intents:
  - id: get_billing_details_api_billing__account_id__details_get
    intent: Get an account's billing details
    question: What is the billing address and contact on file for my account?
  - id: get_subscription_restrictions_api_billing__account_id__subscription_restrictions_get
    intent: See usage-based billing restrictions
    question: What usage limits am I hitting on my account?
  - id: cancel_org_subscription_at_period_end_api_billing__account_id__cancel_org_subscription_post
    intent: Cancel an org subscription at period end
    question: Can I cancel my organization's Prefect Cloud subscription so it ends when the current billing period runs out?
  - id: update_slots_api_billing__account_id__update_slots_post
    intent: Add workspace or user slots
    question: How do I add more workspace slots to my account?
  - id: create_billing_portal_session_api_billing__account_id__create_billing_portal_session_post
    intent: Open the billing portal for an account
    question: How do I let a user manage their billing in the portal?
  - id: validate_subscription_status_api_billing__account_id__validate_subscription_status_post
    intent: Confirm a Stripe session updated the subscription
    question: How do I check that a Stripe session actually changed my subscription?
  - id: get_checkout_link_api_billing__account_id__subscribe_post
    intent: Get a checkout link to upgrade an account
    question: How do I upgrade my account to a higher tier?
  - id: manage_subscription_api_billing__account_id__manage_subscription_post
    intent: Open the Stripe customer portal for subscription management
    question: How do I let a user manage their subscription through the customer portal?
  phrasing_ops: 8
  slug: prefect-account-billing-api
- description: The Account Images API from Prefect — 1 operation(s) for account images.
  name: Prefect Account Images API
  phrasing_intents:
  - id: get_account_image_api_accounts__account_id__image_get
    intent: Get an account's profile image
    question: What does my Prefect Cloud account's profile image look like?
  - id: upload_account_image_api_accounts__account_id__image_put
    intent: Upload an account profile image
    question: How do I set a logo image for my Prefect Cloud account?
  - id: delete_account_image_api_accounts__account_id__image_delete
    intent: Remove an account profile image
    question: How do I remove the logo image from an account?
  phrasing_ops: 3
  slug: prefect-account-images-api
- description: View and update user memberships to an Account.
  name: Prefect Account Memberships API
  phrasing_intents:
  - id: read_account_memberships_api_accounts__account_id__account_memberships_filter_post
    intent: List account memberships
    question: Who are the members of my Prefect Cloud account?
  - id: count_account_memberships_api_accounts__account_id__account_memberships_count_post
    intent: Count account memberships
    question: How many members does my account have?
  - id: read_account_membership_by_user_api_accounts__account_id__account_memberships_by_user__user_id__get
    intent: Get a member's account membership
    question: What role does a particular user have in my account?
  - id: read_account_membership_by_bot_api_accounts__account_id__account_memberships_by_bot__bot_id__get
    intent: Get a bot's account membership
    question: What role does a bot have in my account?
  - id: read_account_membership_api_accounts__account_id__account_memberships__id__get
    intent: Get an account membership by ID
    question: Can I fetch an account membership by its membership ID?
  - id: update_account_membership_api_accounts__account_id__account_memberships__id__patch
    intent: Change a member's role
    question: Can I change a user's role in my account?
  - id: delete_account_membership_api_accounts__account_id__account_memberships__id__delete
    intent: Remove a member from an account
    question: How do I remove someone from my account?
  - id: toggle_account_membership_active_api_accounts__account_id__account_memberships__id__active_patch
    intent: Activate or deactivate a membership
    question: Can I deactivate a membership without removing it?
  phrasing_ops: 9
  slug: prefect-account-memberships-api
- description: View and define user Roles within an Account.
  name: Prefect Account Roles API
  phrasing_intents:
  - id: read_account_role_api_accounts__account_id__account_roles__id__get
    intent: Get one account role
    question: How do I look up a single account role by id?
  - id: update_account_role_api_accounts__account_id__account_roles__id__patch
    intent: Rename or change an account role
    question: How do I rename an account role?
  - id: delete_account_role_api_accounts__account_id__account_roles__id__delete
    intent: Delete an account role
    question: How do I remove an account role?
  - id: read_account_roles_api_accounts__account_id__account_roles_filter_post
    intent: List account roles
    question: Which account roles exist in my account?
  phrasing_ops: 4
  slug: prefect-account-roles-api
- description: Set up an account.
  name: Prefect Account SSO API
  phrasing_intents:
  - id: read_sso_setup_url_api_accounts__account_id__sso_setup_url_get
    intent: Get the SSO setup URL for an account
    question: How do I get the link to set up SSO for my account?
  - id: read_dsync_setup_url_api_accounts__account_id__sso_dsync_setup_url_get
    intent: Get the directory sync setup URL for an account
    question: How do I get the link to set up directory sync for my account?
  - id: validate_api_accounts__account_id__sso_validate_post
    intent: Check that the current user has recently authenticated
    question: How do I confirm the current user has recently signed in to the account?
  - id: integrations_api_accounts__account_id__sso_integrations_get
    intent: List SSO and SCIM integrations on an account
    question: Which SSO and SCIM integrations are configured on my account?
  - id: remove_integration_api_accounts__account_id__sso_integrations__integration_id__delete
    intent: Remove an SSO or SCIM integration
    question: How do I remove a directory sync integration from my account?
  phrasing_ops: 5
  slug: prefect-account-sso-api
- description: Interact with Prefect Cloud Accounts.
  name: Prefect Accounts API
  phrasing_intents:
  - id: list_permissions_api_accounts_permissions_get
    intent: List account permissions
    question: Which permissions are available to my account?
  - id: read_account_api_accounts__account_id__get
    intent: Get an account
    question: How do I look up an account by its ID?
  - id: update_account_api_accounts__account_id__patch
    intent: Update an account
    question: How do I rename an account or change its handle?
  - id: delete_account_api_accounts__account_id__delete
    intent: Delete an account
    question: Can I delete an account?
  - id: read_account_settings_api_accounts__account_id__settings_get
    intent: Get an account's settings
    question: What settings are configured on my account?
  - id: update_account_settings_api_accounts__account_id__settings_patch
    intent: Update an account's settings
    question: How do I turn on managed execution for an account?
  - id: read_account_domains_api_accounts__account_id__domains_get
    intent: List an account's domains
    question: Which domains are associated with my account?
  - id: update_account_domains_api_accounts__account_id__domains_patch
    intent: Update an account's domains
    question: How do I add or remove domains from an account?
  phrasing_ops: 12
  slug: prefect-accounts-api
- description: The AI API from Prefect — 1 operation(s) for ai.
  name: Prefect AI API
  phrasing_intents:
  - id: summarize_flow_run_logs_api_accounts__account_id__workspaces__workspace_id__logs_ai_flow_run_logs__flow_run_id__get
    intent: Summarize error logs for a flow run
    question: Can I get a summary of the error logs for a failed flow run?
  phrasing_ops: 1
  slug: prefect-ai-api
- description: The Artifacts API from Prefect — 7 operation(s) for artifacts.
  name: Prefect Artifacts API
  phrasing_intents:
  - id: create_artifact_api_accounts__account_id__workspaces__workspace_id__artifacts__post
    intent: Create an artifact
    question: How do I save a result or table as an artifact?
  - id: read_artifact_api_accounts__account_id__workspaces__workspace_id__artifacts__id__get
    intent: Get an artifact
    question: How do I read one artifact by ID?
  - id: update_artifact_api_accounts__account_id__workspaces__workspace_id__artifacts__id__patch
    intent: Update an artifact
    question: How do I change an artifact's description or metadata?
  - id: delete_artifact_api_accounts__account_id__workspaces__workspace_id__artifacts__id__delete
    intent: Delete an artifact
    question: How do I delete an artifact?
  - id: read_latest_artifact_api_accounts__account_id__workspaces__workspace_id__artifacts__key__latest_get
    intent: Get the latest artifact by key
    question: How do I get the most recent artifact with a given key?
  - id: read_artifacts_api_accounts__account_id__workspaces__workspace_id__artifacts_filter_post
    intent: List artifacts
    question: How do I list all artifacts in a workspace?
  - id: read_latest_artifacts_api_accounts__account_id__workspaces__workspace_id__artifacts_latest_filter_post
    intent: List latest artifacts
    question: How do I get the newest artifact for each key?
  - id: count_artifacts_api_accounts__account_id__workspaces__workspace_id__artifacts_count_post
    intent: Count all artifacts
    question: How many artifacts exist in my workspace?
  phrasing_ops: 9
  slug: prefect-artifacts-api
- description: The Asset Publications API from Prefect — 1 operation(s) for asset publications.
  name: Prefect Asset Publications API
  phrasing_intents:
  - id: create_asset_publication_api_accounts__account_id__workspaces__workspace_id__asset_publications__post
    intent: Publish an asset to a workspace
    question: How do I publish an asset so it can be used in a workspace?
  phrasing_ops: 1
  slug: prefect-asset-publications-api
- description: The Asset Subscriptions API from Prefect — 1 operation(s) for asset subscriptions.
  name: Prefect Asset Subscriptions API
  phrasing_intents:
  - id: create_asset_subscription_api_accounts__account_id__workspaces__workspace_id__asset_subscriptions__post
    intent: Subscribe a workspace to an asset publication
    question: How do I get a workspace to receive a publication automatically?
  phrasing_ops: 1
  slug: prefect-asset-subscriptions-api
- description: The Assets API from Prefect — 11 operation(s) for assets.
  name: Prefect Assets API
  phrasing_intents:
  - id: list_assets_api_accounts__account_id__workspaces__workspace_id__assets__get
    intent: List assets in a workspace
    question: Which asset keys exist in my Prefect Cloud workspace?
  - id: read_asset_api_accounts__account_id__workspaces__workspace_id__assets_key_get
    intent: Read an asset by key
    question: How do I read the definition of an asset by its key?
  - id: delete_asset_api_accounts__account_id__workspaces__workspace_id__assets_key_delete
    intent: Delete an asset
    question: How do I delete an asset I no longer use?
  - id: latest_dependencies_api_accounts__account_id__workspaces__workspace_id__assets_latest_dependencies_get
    intent: Get the latest asset dependencies
    question: What are the most recent versions of all assets in my workspace?
  - id: get_asset_neighbors_api_accounts__account_id__workspaces__workspace_id__assets_neighbors_get
    intent: Get an asset's direct neighbors
    question: Which assets depend on a given asset, and which depend on them?
  - id: filter_assets_api_accounts__account_id__workspaces__workspace_id__assets_filter_post
    intent: Filter assets with a filter expression
    question: How do I filter assets by a custom expression?
  - id: filter_assets_page_api_accounts__account_id__workspaces__workspace_id__assets_filter_next_get
    intent: Get the next page of filtered assets
    question: How do I fetch the next page of a filtered asset list?
  - id: list_asset_materializations_api_accounts__account_id__workspaces__workspace_id__assets_materializations_get
    intent: List an asset's materialization history
    question: When did an asset last get materialized?
  phrasing_ops: 12
  slug: prefect-assets-api
- description: The Automations API from Prefect — 7 operation(s) for automations.
  name: Prefect Automations API
  phrasing_intents:
  - id: create_automation_api_accounts__account_id__workspaces__workspace_id__automations__post
    intent: Create an automation
    question: How do I create an automation that runs when a flow run fails?
  - id: update_automation_api_accounts__account_id__workspaces__workspace_id__automations__id__put
    intent: Replace an automation
    question: How do I fully replace an automation's trigger and actions?
  - id: patch_automation_api_accounts__account_id__workspaces__workspace_id__automations__id__patch
    intent: Enable or disable an automation
    question: How do I pause an automation without deleting it?
  - id: delete_automation_api_accounts__account_id__workspaces__workspace_id__automations__id__delete
    intent: Delete an automation
    question: How do I delete an automation I no longer need?
  - id: read_automation_api_accounts__account_id__workspaces__workspace_id__automations__id__get
    intent: Get an automation
    question: What trigger and actions does a given automation have?
  - id: read_automations_api_accounts__account_id__workspaces__workspace_id__automations_filter_post
    intent: List automations
    question: Which automations exist in my workspace?
  - id: count_automations_api_accounts__account_id__workspaces__workspace_id__automations_count_post
    intent: Count automations
    question: How many automations are in my workspace?
  - id: read_automations_related_to_resource_api_accounts__account_id__workspaces__workspace_id__automations_related_to__resource_id__get
    intent: List automations related to a resource
    question: Which automations are related to a given flow or deployment?
  phrasing_ops: 10
  slug: prefect-automations-api
- description: The Available Assets API from Prefect — 1 operation(s) for available assets.
  name: Prefect Available Assets API
  phrasing_intents:
  - id: list_available_assets_endpoint_api_accounts__account_id__workspaces__workspace_id__available_assets__get
    intent: List assets available to a workspace
    question: Which asset types can I register in a workspace?
  phrasing_ops: 1
  slug: prefect-available-assets-api
- description: The Block capabilities API from Prefect — 1 operation(s) for block capabilities.
  name: Prefect Block capabilities API
  phrasing_intents:
  - id: read_available_block_capabilities_api_accounts__account_id__workspaces__workspace_id__block_capabilities__get
    intent: List block capabilities for a workspace
    question: Which block types can I register in a workspace?
  phrasing_ops: 1
  slug: prefect-block-capabilities-api
- description: Interact with a Workspace's Blocks.
  name: Prefect Block documents API
  phrasing_intents:
  - id: read_block_documents_for_block_type_api_accounts__account_id__workspaces__workspace_id__block_types_slug__slug__block_documents_get
    intent: List block documents of a block type
    question: Which credentials or connections of a given type are stored in my workspace?
  - id: read_block_document_by_name_for_block_type_api_accounts__account_id__workspaces__workspace_id__block_types_slug__slug__block_documents_name__block_document_name__get
    intent: Get a block document by name
    question: How do I fetch one stored block document by its name?
  - id: create_block_document_api_accounts__account_id__workspaces__workspace_id__block_documents__post
    intent: Create a block document
    question: How do I create a new block document for a block type?
  - id: create_or_update_block_document_api_accounts__account_id__workspaces__workspace_id__block_documents__put
    intent: Create or replace a block document
    question: How do I create a new block document with a PUT request?
  - id: read_block_documents_api_accounts__account_id__workspaces__workspace_id__block_documents_filter_post
    intent: Query block documents
    question: Which block documents match a filter?
  - id: count_block_documents_api_accounts__account_id__workspaces__workspace_id__block_documents_count_post
    intent: Count workspaces block documents
    question: How many block documents are in my workspace?
  - id: read_block_document_by_id_api_accounts__account_id__workspaces__workspace_id__block_documents__id__get
    intent: Get a block document by ID
    question: How do I read a block document's data by its ID?
  - id: delete_block_document_api_accounts__account_id__workspaces__workspace_id__block_documents__id__delete
    intent: Delete a block document
    question: How do I delete a stored block document?
  phrasing_ops: 12
  slug: prefect-block-documents-api
- description: Interact with a Workspace's Block schemas.
  name: Prefect Block schemas API
  phrasing_intents:
  - id: create_block_schema_api_accounts__account_id__workspaces__workspace_id__block_schemas__post
    intent: Create a block schema
    question: How do I register a new block schema for a block type in my workspace?
  - id: delete_block_schema_api_accounts__account_id__workspaces__workspace_id__block_schemas__id__delete
    intent: Delete a block schema
    question: Can I remove a block schema from my workspace?
  - id: read_block_schema_by_id_api_accounts__account_id__workspaces__workspace_id__block_schemas__id__get
    intent: Get a block schema by its id
    question: What does a particular block schema contain?
  - id: read_block_schemas_api_accounts__account_id__workspaces__workspace_id__block_schemas_filter_post
    intent: List block schemas in a workspace
    question: Which block schemas are registered in my workspace?
  - id: read_block_schema_by_checksum_api_accounts__account_id__workspaces__workspace_id__block_schemas_checksum__checksum__get
    intent: Get a block schema from its checksum
    question: Can I retrieve a block schema using its checksum?
  phrasing_ops: 5
  slug: prefect-block-schemas-api
- description: Interact with a Workspace's Block types.
  name: Prefect Block types API
  phrasing_intents:
  - id: create_block_type_api_accounts__account_id__workspaces__workspace_id__block_types__post
    intent: Create a block type
    question: How do I define a new block type for storing configuration?
  - id: read_block_type_by_id_api_accounts__account_id__workspaces__workspace_id__block_types__id__get
    intent: Get a block type by ID
    question: What is the description of a block type with a given ID?
  - id: update_block_type_api_accounts__account_id__workspaces__workspace_id__block_types__id__patch
    intent: Update a block type
    question: Can I change the description of an existing block type?
  - id: delete_block_type_api_accounts__account_id__workspaces__workspace_id__block_types__id__delete
    intent: Delete a block type
    question: How do I remove a block type I no longer use?
  - id: read_block_type_by_slug_api_accounts__account_id__workspaces__workspace_id__block_types_slug__slug__get
    intent: Look up a block type by its slug
    question: How do I find a block type when I only know its slug, not its ID?
  - id: read_block_types_api_accounts__account_id__workspaces__workspace_id__block_types_filter_post
    intent: List block types
    question: Which block types are available in my workspace?
  - id: read_block_documents_for_block_type_api_accounts__account_id__workspaces__workspace_id__block_types_slug__slug__block_documents_get
    intent: List block documents of a block type
    question: What block documents are registered for a given block type?
  - id: read_block_document_by_name_for_block_type_api_accounts__account_id__workspaces__workspace_id__block_types_slug__slug__block_documents_name__block_document_name__get
    intent: Get a named block document of a block type
    question: Can I fetch a saved block document by its name within a block type?
  phrasing_ops: 9
  slug: prefect-block-types-api
- description: Manage bots (service accounts) within an Account
  name: Prefect Bots API
  phrasing_intents:
  - id: create_bot_api_accounts__account_id__bots__post
    intent: Create a bot
    question: How do I create a bot account for my Prefect Cloud account?
  - id: read_bot_api_accounts__account_id__bots__id__get
    intent: Get a bot
    question: What role is a particular bot assigned in my account?
  - id: update_bot_api_accounts__account_id__bots__id__patch
    intent: Update a bot
    question: Can I rename an existing bot?
  - id: delete_bot_api_accounts__account_id__bots__id__delete
    intent: Delete a bot
    question: How do I remove a bot from my account?
  - id: read_bots_api_accounts__account_id__bots_filter_post
    intent: Find bots in an account
    question: Which bots exist in my account?
  - id: rotate_api_key_api_accounts__account_id__bots__id__rotate_api_key_post
    intent: Rotate a bot's API key
    question: How do I rotate a bot's API key?
  - id: read_bot_api_keys_api_accounts__account_id__bots__id__read_bot_api_keys_get
    intent: List a bot's API keys
    question: What API keys does a bot have?
  - id: delete_bot_api_key_api_accounts__account_id__bots__id__delete_bot_api_key__api_key_id__delete
    intent: Delete a bot's API key
    question: How do I revoke one of a bot's API keys?
  phrasing_ops: 8
  slug: prefect-bots-api
- description: The Collections API from Prefect — 2 operation(s) for collections.
  name: Prefect Collections API
  phrasing_intents:
  - id: read_view_content_api_collections_views__view__get
    intent: Read a view's content from the registry
    question: What does a particular view in the collection registry contain?
  - id: read_available_work_pool_types_api_accounts__account_id__workspaces__workspace_id__collections_work_pool_types_get
    intent: List work pool types available in a workspace
    question: Which work pool types can I use in a given workspace?
  phrasing_ops: 2
  slug: prefect-collections-api
- description: Interact with a Workspace's Task Run Concurrency Limits.
  name: Prefect Concurrency Limits API
  phrasing_intents:
  - id: create_concurrency_limit_api_accounts__account_id__workspaces__workspace_id__concurrency_limits__post
    intent: Create a concurrency limit for a tag
    question: How do I cap how many flows or tasks run at once for a given tag?
  - id: read_concurrency_limit_api_accounts__account_id__workspaces__workspace_id__concurrency_limits__id__get
    intent: Get a concurrency limit by id
    question: What concurrency limit does a particular limit id refer to?
  - id: delete_concurrency_limit_api_accounts__account_id__workspaces__workspace_id__concurrency_limits__id__delete
    intent: Delete a concurrency limit by id
    question: How do I remove a concurrency limit I no longer need?
  - id: read_concurrency_limit_by_tag_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_tag__tag__get
    intent: Get a concurrency limit by tag
    question: What concurrency limit is set on a particular tag?
  - id: delete_concurrency_limit_by_tag_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_tag__tag__delete
    intent: Delete a concurrency limit by tag
    question: How do I remove the concurrency limit on a tag?
  - id: read_concurrency_limits_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_filter_post
    intent: List concurrency limits
    question: Which concurrency limits exist in my workspace?
  - id: reset_concurrency_limit_by_tag_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_tag__tag__reset_post
    intent: Reset a concurrency limit's active slots
    question: How do I clear the active slots on a concurrency limit?
  - id: increment_concurrency_limits_v1_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_increment_post
    intent: Acquire a concurrency slot for a task run
    question: How does a task run claim a concurrency slot?
  phrasing_ops: 9
  slug: prefect-concurrency-limits-api
- description: Interact with a Workspace's Global Concurrency Limits.
  name: Prefect Concurrency Limits V2 API
  phrasing_intents:
  - id: create_concurrency_limit_v2_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits__post
    intent: Create a concurrency limit
    question: How do I cap how many flow runs can run at once?
  - id: read_concurrency_limit_v2_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits__id_or_name__get
    intent: Get a concurrency limit
    question: What is the current limit and active slots of a concurrency limit?
  - id: update_concurrency_limit_v2_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits__id_or_name__patch
    intent: Update a concurrency limit
    question: Can I raise an existing concurrency limit?
  - id: delete_concurrency_limit_v2_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits__id_or_name__delete
    intent: Delete a concurrency limit
    question: How do I remove a concurrency limit I no longer need?
  - id: read_all_concurrency_limits_v2_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits_filter_post
    intent: List concurrency limits
    question: Which concurrency limits exist in my workspace?
  - id: paginate_concurrency_limits_v2_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits_paginate_post
    intent: Paginate concurrency limits
    question: How do I page through concurrency limits with a cursor?
  - id: bulk_increment_active_slots_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits_increment_post
    intent: Increment active slots across limits
    question: How do I mark several concurrency limits as active at once?
  - id: bulk_increment_active_slots_with_lease_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits_increment_with_lease_post
    intent: Increment slots with a lease
    question: Can I increment slots and hold a lease on them?
  phrasing_ops: 11
  slug: prefect-concurrency-limits-v2-api
- description: Interact with a Workspace's Deployments.
  name: Prefect Deployments API
  phrasing_intents:
  - id: create_deployment_api_accounts__account_id__workspaces__workspace_id__deployments__post
    intent: Create a new deployment
    question: How do I create a scheduled deployment of a flow?
  - id: branch_from_deployment_api_accounts__account_id__workspaces__workspace_id__deployments__id__branch_post
    intent: Branch a deployment into a new one
    question: How do I branch an existing deployment under a new branch name?
  - id: update_deployment_api_accounts__account_id__workspaces__workspace_id__deployments__id__patch
    intent: Update a deployment's settings
    question: Can I edit a deployment's parameters or tags after creating it?
  - id: read_deployment_api_accounts__account_id__workspaces__workspace_id__deployments__id__get
    intent: Get one deployment by id
    question: What schedules and concurrency limits does a specific deployment have?
  - id: delete_deployment_api_accounts__account_id__workspaces__workspace_id__deployments__id__delete
    intent: Delete a deployment
    question: How do I delete a deployment?
  - id: read_deployment_by_name_api_accounts__account_id__workspaces__workspace_id__deployments_name__flow_name___deployment_name__get
    intent: Get a deployment by flow and deployment name
    question: How do I find a deployment when I only know its flow name and deployment name?
  - id: read_deployments_api_accounts__account_id__workspaces__workspace_id__deployments_filter_post
    intent: List deployments matching a filter
    question: How do I list every deployment in a workspace?
  - id: paginate_deployments_api_accounts__account_id__workspaces__workspace_id__deployments_paginate_post
    intent: Paginate deployments
    question: How do I page through deployments with a cursor?
  phrasing_ops: 32
  slug: prefect-deployments-api
- description: The Download API from Prefect — 3 operation(s) for download.
  name: Prefect Download API
  phrasing_intents:
  - id: get_flow_run_logs_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__logs_get
    intent: Get logs for a flow run
    question: How do I read the logs from one flow run?
  - id: download_flow_run_logs_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__download_logs_csv_get
    intent: Download flow run logs as CSV
    question: Can I download a flow run's logs as a CSV file?
  - id: download_flow_run_logs_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__logs_download_get
    intent: Download a flow run's logs as CSV
    question: Can I export all logs for a flow run as a CSV file?
  phrasing_ops: 3
  slug: prefect-download-api
- description: The Event Publications API from Prefect — 3 operation(s) for event publications.
  name: Prefect Event Publications API
  phrasing_intents:
  - id: create_publication_api_accounts__account_id__workspaces__workspace_id__event_publications__post
    intent: Create an event publication
    question: How do I publish events to a webhook or another system?
  - id: list_publications_api_accounts__account_id__workspaces__workspace_id__event_publications__get
    intent: List event publications
    question: Which event publications exist in my workspace?
  - id: read_publication_api_accounts__account_id__workspaces__workspace_id__event_publications__publication_id__get
    intent: Get an event publication
    question: What event and resource does a specific publication target?
  - id: update_publication_api_accounts__account_id__workspaces__workspace_id__event_publications__publication_id__patch
    intent: Update an event publication
    question: Can I change the event an existing publication targets?
  - id: delete_publication_api_accounts__account_id__workspaces__workspace_id__event_publications__publication_id__delete
    intent: Delete an event publication
    question: How do I stop an event publication permanently?
  - id: list_publication_subscribers_api_accounts__account_id__workspaces__workspace_id__event_publications__publication_id__subscriptions_get
    intent: List subscribers to an event publication
    question: Who is subscribed to a particular event publication?
  phrasing_ops: 6
  slug: prefect-event-publications-api
- description: The Event Subscriptions API from Prefect — 2 operation(s) for event subscriptions.
  name: Prefect Event Subscriptions API
  phrasing_intents:
  - id: create_subscription_api_accounts__account_id__workspaces__workspace_id__event_subscriptions__post
    intent: Subscribe to an event publication
    question: How do I get notified when a flow run finishes?
  - id: list_subscriptions_api_accounts__account_id__workspaces__workspace_id__event_subscriptions__get
    intent: List event subscriptions
    question: Which event subscriptions are set up in my workspace?
  - id: read_subscription_api_accounts__account_id__workspaces__workspace_id__event_subscriptions__subscription_id__get
    intent: Get an event subscription
    question: What events and resource does a given subscription cover?
  - id: update_subscription_api_accounts__account_id__workspaces__workspace_id__event_subscriptions__subscription_id__patch
    intent: Update an event subscription
    question: Can I pause a subscription without deleting it?
  - id: delete_subscription_api_accounts__account_id__workspaces__workspace_id__event_subscriptions__subscription_id__delete
    intent: Delete an event subscription
    question: How do I stop receiving notifications from a subscription?
  phrasing_ops: 5
  slug: prefect-event-subscriptions-api
- description: Interact with Prefect Observability
  name: Prefect Events API
  phrasing_intents:
  - id: create_account_events_api_accounts__account_id__events_post
    intent: Record a batch of account events
    question: How do I log a batch of events for an account?
  - id: read_account_events_api_accounts__account_id__events_filter_post
    intent: List account-level event stream
    question: What events have happened on my account?
  - id: read_account_events_page_api_accounts__account_id__events_filter_next_get
    intent: Get the next page of an account event query
    question: How do I fetch the next page of an account event query?
  - id: count_account_events_api_accounts__account_id__events_count_by__countable__post
    intent: Count an account's events by a field
    question: How do I count an account's events by day or type?
  - id: create_workspace_events_api_accounts__account_id__workspaces__workspace_id__events_post
    intent: Record a batch of workspace events
    question: How do I log events for a single workspace?
  - id: read_workspace_events_api_accounts__account_id__workspaces__workspace_id__events_filter_post
    intent: List workspace-level event stream
    question: What events have happened in one workspace?
  - id: read_workspace_events_page_api_accounts__account_id__workspaces__workspace_id__events_filter_next_get
    intent: Get the next page of a workspace event query
    question: How do I fetch the next page of a workspace event query?
  - id: count_workspace_events_api_accounts__account_id__workspaces__workspace_id__events_count_by__countable__post
    intent: Count a workspace's events by a field
    question: How do I count a workspace's events by day or type?
  phrasing_ops: 11
  slug: prefect-events-api
- description: Interact with a Workspace's Flow Run States.
  name: Prefect Flow Run States API
  phrasing_intents:
  - id: read_flow_run_state_api_accounts__account_id__workspaces__workspace_id__flow_run_states__id__get
    intent: Get one flow run state
    question: Can I look up a single flow run state by its id?
  - id: read_flow_run_states_api_accounts__account_id__workspaces__workspace_id__flow_run_states__get
    intent: List states of a flow run
    question: Which states has a flow run gone through?
  phrasing_ops: 2
  slug: prefect-flow-run-states-api
- description: Interact with a Workspace's Flow Runs.
  name: Prefect Flow Runs API
  phrasing_intents:
  - id: create_flow_run_api_accounts__account_id__workspaces__workspace_id__flow_runs__post
    intent: Start a flow run
    question: How do I kick off a flow run for a flow?
  - id: read_flow_runs_api_accounts__account_id__workspaces__workspace_id__flow_runs_filter_post
    intent: Query flow runs in a workspace
    question: How do I query flow runs across deployments in a workspace?
  - id: read_flow_runs_minimal_api_accounts__account_id__workspaces__workspace_id__flow_runs_filter_minimal_post
    intent: Query flow runs without full state data
    question: Is there a faster way to look up flow runs when I don't need the full state?
  - id: update_flow_run_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__patch
    intent: Update a flow run
    question: Can I change the parameters or tags on an existing flow run?
  - id: read_flow_run_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__get
    intent: Get a flow run
    question: What state is a particular flow run in?
  - id: delete_flow_run_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__delete
    intent: Delete a flow run
    question: How do I delete a flow run?
  - id: count_flow_runs_api_accounts__account_id__workspaces__workspace_id__flow_runs_count_post
    intent: Count flow runs in a workspace
    question: How many flow runs match a given filter in my workspace?
  - id: average_flow_run_lateness_api_accounts__account_id__workspaces__workspace_id__flow_runs_lateness_post
    intent: Compute average flow run lateness
    question: On average, how late are my flow runs behind their schedule?
  phrasing_ops: 27
  slug: prefect-flow-runs-api
- description: Interact with a Workspace's Flows.
  name: Prefect Flows API
  phrasing_intents:
  - id: create_flow_api_accounts__account_id__workspaces__workspace_id__flows__post
    intent: Create a flow
    question: How do I create a new flow in a workspace?
  - id: update_flow_api_accounts__account_id__workspaces__workspace_id__flows__id__patch
    intent: Update a flow's tags or labels
    question: How do I change the tags on an existing flow?
  - id: read_flow_api_accounts__account_id__workspaces__workspace_id__flows__id__get
    intent: Get a flow by id
    question: How do I look up one flow by its id?
  - id: delete_flow_api_accounts__account_id__workspaces__workspace_id__flows__id__delete
    intent: Delete a flow
    question: How do I delete a flow?
  - id: count_flows_api_accounts__account_id__workspaces__workspace_id__flows_count_post
    intent: Count flows in a workspace
    question: How many flows are in my workspace?
  - id: read_flow_by_name_api_accounts__account_id__workspaces__workspace_id__flows_name__name__get
    intent: Get a flow by name
    question: How do I fetch a flow when I only know its name?
  - id: read_flows_api_accounts__account_id__workspaces__workspace_id__flows_filter_post
    intent: Query flows with a filter
    question: How do I find flows that match a filter?
  - id: bulk_delete_flows_api_accounts__account_id__workspaces__workspace_id__flows_bulk_delete_post
    intent: Bulk delete flows
    question: How do I delete many flows at once?
  phrasing_ops: 11
  slug: prefect-flows-api
- description: Manage account invitations.
  name: Prefect Invitations API
  phrasing_intents:
  - id: create_invitation_api_accounts__account_id__invitations__post
    intent: Invite a user to an account
    question: How do I invite someone to join my Prefect Cloud account?
  - id: read_invitation_api_accounts__account_id__invitations__id__get
    intent: Get an invitation
    question: Has a specific invitation to my account been accepted yet?
  - id: read_invitations_api_accounts__account_id__invitations_filter_post
    intent: List invitations to an account
    question: Which pending invitations exist for my account?
  - id: count_invitations_api_accounts__account_id__invitations_count_post
    intent: Count invitations to an account
    question: How many invitations have been sent to my account?
  - id: revoke_invitation_api_accounts__account_id__invitations__id__revoke_post
    intent: Revoke an invitation
    question: Can I cancel an invitation before the user accepts it?
  - id: accept_invitation_api_invitations__id__accept_post
    intent: Accept an invitation
    question: How do I accept an invitation to join an account?
  - id: reject_invitation_api_invitations__id__reject_post
    intent: Reject an invitation
    question: Can I decline an invitation to an account?
  phrasing_ops: 7
  slug: prefect-invitations-api
- description: Interact with a Workspace's Logs.
  name: Prefect Logs API
  phrasing_intents:
  - id: create_logs_api_accounts__account_id__workspaces__workspace_id__logs__post
    intent: Send run logs into a workspace
    question: How do I send custom log lines into a Prefect Cloud workspace for analysis?
  - id: read_logs_api_accounts__account_id__workspaces__workspace_id__logs_filter_post
    intent: Query logs with a filter
    question: How do I filter logs by level or text across a workspace?
  - id: get_flow_run_logs_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__logs_get
    intent: Get logs for a flow run
    question: What did my flow run log at a specific level?
  - id: download_flow_run_logs_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__download_logs_csv_get
    intent: Download flow run logs as CSV
    question: How do I export all logs from a flow run as a CSV file?
  - id: download_flow_run_logs_api_accounts__account_id__workspaces__workspace_id__flow_runs__id__logs_download_get
    intent: Download all logs for a flow run
    question: How do I export every log line from a flow run as a CSV file?
  - id: read_trace_observed_loggers_api_accounts__account_id__workspaces__workspace_id__traces__trace_id__observed_loggers_get
    intent: List loggers used in a flow run
    question: Which loggers did my flow run actually emit?
  - id: read_workspace_observed_loggers_api_accounts__account_id__workspaces__workspace_id__observed_loggers_get
    intent: List loggers used across a workspace
    question: Which loggers have been used across my whole workspace?
  phrasing_ops: 7
  slug: prefect-logs-api
- description: The Managed Automations API from Prefect — 6 operation(s) for managed automations.
  name: Prefect Managed Automations API
  phrasing_intents:
  - id: list_managed_automations_api_accounts__account_id__workspaces__workspace_id__automations_managed__get
    intent: List managed automations in a workspace
    question: Which managed automations are configured in my workspace?
  - id: create_or_update_managed_automation_api_accounts__account_id__workspaces__workspace_id__automations_managed__automation_type__put
    intent: Create or update a managed automation
    question: How do I enable a managed automation like zombie cleanup in a workspace?
  - id: delete_managed_automation_api_accounts__account_id__workspaces__workspace_id__automations_managed__automation_type__delete
    intent: Delete a managed automation
    question: How do I remove a managed automation from a workspace?
  - id: list_managed_automation_types_api_accounts__account_id__workspaces__workspace_id__automations_managed_types_get
    intent: List managed automation types
    question: What types of managed automations can I configure?
  - id: list_managed_automations_by_workspace_api_accounts__account_id__managed_automations__get
    intent: List managed automations across all workspaces
    question: Which managed automations are enabled across every workspace in my account?
  - id: delete_all_managed_automations_api_accounts__account_id__managed_automations_delete
    intent: Delete all managed automations
    question: How do I remove every managed automation from my account?
  - id: quick_enable_managed_automations_api_accounts__account_id__managed_automations_quick_enable_post
    intent: Quick-enable all managed automations
    question: How do I turn on all managed automations across my account at once?
  phrasing_ops: 7
  slug: prefect-managed-automations-api
- description: Inspect the current User.
  name: Prefect Me API
  phrasing_intents:
  - id: read_my_profile_api_me__get
    intent: View my user profile
    question: What are my own user profile details in Prefect Cloud?
  - id: read_my_sessions_api_me_sessions_get
    intent: List my user sessions
    question: Which sessions am I currently logged in to?
  - id: filter_my_sessions_api_me_sessions_filter_post
    intent: Filter my user sessions
    question: Can I filter my own sessions by IP address?
  - id: terminate_my_session_api_me_sessions__session_id__terminate_post
    intent: Terminate one of my sessions
    question: Can I end a session I no longer trust?
  - id: read_my_api_keys_api_me_api_keys_get
    intent: List my API keys
    question: What API keys have I generated?
  - id: filter_my_api_keys_api_me_api_keys_filter_post
    intent: Filter my API keys
    question: Can I search my own API keys by name?
  - id: read_my_accounts_api_me_accounts_get
    intent: List the accounts I belong to
    question: Which accounts am I a member of?
  - id: read_my_organizations_api_me_organizations_get
    intent: List my organization accounts
    question: Which of my accounts are organizations?
  phrasing_ops: 19
  slug: prefect-me-api
- description: The Metrics API from Prefect — 6 operation(s) for metrics.
  name: Prefect Metrics API
  phrasing_intents:
  - id: read_prefect_metric_timeseries_api_accounts__account_id__workspaces__workspace_id__ui_metrics_prefect__metric__timeseries_post
    intent: Read a Prefect metric as a timeseries
    question: How do I get a timeseries of a Prefect metric in fixed time buckets?
  - id: read_prefect_metric_timeseries_api_accounts__account_id__workspaces__workspace_id__ui_metrics_prefect__metric__post
    intent: Read a Prefect metric over time (base endpoint)
    question: How do I query a Prefect metric over time using the plain metric endpoint without the timeseries suffix?
  - id: read_prefect_metric_grouped_api_accounts__account_id__workspaces__workspace_id__ui_metrics_prefect__metric__grouped_post
    intent: Group a Prefect metric by related resource
    question: How do I see a Prefect metric broken down by related resource, such as per deployment?
  - id: read_flow_run_resource_metrics_api_accounts__account_id__workspaces__workspace_id__metrics_flow_runs__flow_run_id__get
    intent: Get CPU and memory metrics for a flow run
    question: What CPU and memory did a flow run use?
  - id: read_deployment_resource_peaks_endpoint_api_accounts__account_id__workspaces__workspace_id__metrics_deployments__deployment_id__resource_peaks_get
    intent: Get the peak resource use of a deployment
    question: What was the highest CPU and memory use across all runs of a deployment?
  - id: list_available_flow_run_metrics_api_accounts__account_id__workspaces__workspace_id__metrics_flow_runs__flow_run_id__names_get
    intent: List the metric names available for a flow run
    question: Which metric names are available for a flow run?
  phrasing_ops: 6
  slug: prefect-metrics-api
- description: The Pins API from Prefect — 3 operation(s) for pins.
  name: Prefect Pins API
  phrasing_intents:
  - id: create_user_pin_api_accounts__account_id__workspaces__workspace_id__pins__post
    intent: Pin a flow or other resource for the current user
    question: How do I pin a flow so it shows up in my workspace?
  - id: read_user_pins_api_accounts__account_id__workspaces__workspace_id__pins_filter_post
    intent: List the current user's pinned resources
    question: Which flows have I pinned in this workspace?
  - id: delete_user_pin_api_accounts__account_id__workspaces__workspace_id__pins__id__delete
    intent: Unpin a resource from my workspace
    question: How do I remove a pinned object I no longer use?
  phrasing_ops: 3
  slug: prefect-pins-api
- description: The Rate Limits API from Prefect — 7 operation(s) for rate limits.
  name: Prefect Rate Limits API
  phrasing_intents:
  - id: read_rate_limit_status_api_accounts__account_id__rate_limits_status_get
    intent: Check if rate limits are exceeded
    question: Is my account currently hitting any rate limits?
  - id: read_rate_limit_usage_api_accounts__account_id__rate_limits_usage_get
    intent: Read rate limit usage for an account
    question: How much of each rate limit has my account used?
  - id: download_rate_limit_usage_api_accounts__account_id__rate_limits_usage_download_get
    intent: Download rate limit usage as CSV
    question: Can I export my rate limit usage as a CSV file?
  - id: read_orchestration_api_grouped_usage_api_accounts__account_id__rate_limits_orchestration_api_get
    intent: Group orchestration API usage by dimension
    question: How is orchestration API usage split across workspaces?
  - id: read_events_grouped_usage_api_accounts__account_id__rate_limits_events_get
    intent: Group events API usage by dimension
    question: How is events API usage distributed across workspaces?
  - id: list_api_key_names_api_accounts__account_id__rate_limits_api_key_names_get
    intent: List API key names used in rate limits
    question: Which API keys has my account used recently?
  - id: list_actor_names_api_accounts__account_id__rate_limits_actor_names_get
    intent: List actors that hit rate limits
    question: Which users or service accounts have been hitting rate limits?
  phrasing_ops: 7
  slug: prefect-rate-limits-api
- description: The Resources API from Prefect — 10 operation(s) for resources.
  name: Prefect Resources API
  phrasing_intents:
  - id: read_resources_hierarchy_api_accounts__account_id__workspaces__workspace_id__resources_hierarchy_filter_post
    intent: Get the resource hierarchy
    question: How do I see the full hierarchy of resources in a workspace?
  - id: filter_workspace_resources_api_accounts__account_id__workspaces__workspace_id__resources_filter_post
    intent: List resources matching a filter
    question: Which resources in a workspace match a filter?
  - id: read_resources_page_api_accounts__account_id__workspaces__workspace_id__resources_filter_next_get
    intent: Get the next page of search results for a workspace
    question: How do I continue a resource search across pages in a workspace?
  - id: get_filtered_resources_count_api_accounts__account_id__workspaces__workspace_id__resources_filter_count_post
    intent: Count resources matching a filter
    question: How many resources match a given filter?
  - id: filter_related_workspace_resources_api_accounts__account_id__workspaces__workspace_id__resources_related_post
    intent: List resources related to a filter
    question: Which resources interacted with a filtered set of resources?
  - id: read_related_resources_page_api_accounts__account_id__workspaces__workspace_id__resources_related_next_get
    intent: Get the next page of related resources
    question: How do I fetch the next page of a related resources query?
  - id: get_related_resources_count_api_accounts__account_id__workspaces__workspace_id__resources_related_count_post
    intent: Count resources related to a filter
    question: How many resources interacted with a filtered set?
  - id: get_hidden_resources_api_accounts__account_id__workspaces__workspace_id__resources_hidden_resources_get
    intent: List hidden resources
    question: Which resources are hidden from my workspace?
  phrasing_ops: 10
  slug: prefect-resources-api
- description: The Root API from Prefect — 1 operation(s) for root.
  name: Prefect Root API
  phrasing_intents:
  - id: hello_api_accounts__account_id__workspaces__workspace_id__hello_get
    intent: Say hello to a workspace
    question: Can I ping a workspace to confirm it's reachable?
  phrasing_ops: 1
  slug: prefect-root-api
- description: The Schemas API from Prefect — 2 operation(s) for schemas.
  name: Prefect Schemas API
  phrasing_intents:
  - id: validate_obj_api_accounts__account_id__workspaces__workspace_id__ui_schemas_validate_post
    intent: Validate UI schema values against a schema
    question: Can I check that a set of values fits a UI schema before saving it?
  - id: validate_schema_api_accounts__account_id__workspaces__workspace_id__ui_schemas_validate_schema_post
    intent: Validate a UI schema for a workspace
    question: Can I check that a UI schema for a workspace is valid before saving it?
  phrasing_ops: 2
  slug: prefect-schemas-api
- description: The SLAs API from Prefect — 9 operation(s) for slas.
  name: Prefect SLAs API
  phrasing_intents:
  - id: create_sla_api_accounts__account_id__workspaces__workspace_id__slas__post
    intent: Create a workspace SLA
    question: How do I set up a service-level agreement for a workspace?
  - id: apply_slas_api_accounts__account_id__workspaces__workspace_id__slas_apply_resource_slas__resource_id__post
    intent: Apply SLAs to a block
    question: How do I attach existing SLAs to a block?
  - id: read_slas_api_accounts__account_id__workspaces__workspace_id__slas_filter_post
    intent: List SLAs in a workspace
    question: Which service-level agreements exist in my workspace?
  - id: read_slas_by_owner_resource_api_accounts__account_id__workspaces__workspace_id__slas_by_owner__owner_resource__post
    intent: List SLAs owned by a resource
    question: What SLAs are assigned to a particular block?
  - id: read_sla_api_accounts__account_id__workspaces__workspace_id__slas__sla_id__get
    intent: Get a workspace SLA
    question: What time-to-resolution does a particular workspace SLA set?
  - id: update_sla_api_accounts__account_id__workspaces__workspace_id__slas__sla_id__patch
    intent: Enable or disable a workspace SLA
    question: How do I turn an existing SLA on or off?
  - id: delete_sla_api_accounts__account_id__workspaces__workspace_id__slas__sla_id__delete
    intent: Delete a workspace SLA
    question: How do I remove a service-level agreement from a workspace?
  - id: read_flow_runs_api_accounts__account_id__workspaces__workspace_id__slas_flow_runs_post
    intent: List flow runs with SLA violations
    question: Which flow runs violated an SLA in the last day?
  phrasing_ops: 12
  slug: prefect-slas-api
- description: The Spans API from Prefect — 9 operation(s) for spans.
  name: Prefect Spans API
  phrasing_intents:
  - id: read_spans_api_accounts__account_id__workspaces__workspace_id__traces__trace_id__get
    intent: List spans in a trace
    question: Which spans ran in a particular flow run?
  - id: read_span_context_api_accounts__account_id__workspaces__workspace_id__traces__trace_id__context__span_id__get
    intent: Get full context window for a span
    question: Can I get the full parent/sibling context for one span in a trace?
  - id: read_trace_observed_states_api_accounts__account_id__workspaces__workspace_id__traces__trace_id__observed_states_get
    intent: List states seen in a trace
    question: What state types and names actually occurred in a flow run?
  - id: read_trace_observed_tags_api_accounts__account_id__workspaces__workspace_id__traces__trace_id__observed_tags_get
    intent: List tags seen in a trace
    question: Which tags were used in a flow run, and how often?
  - id: read_single_span_api_accounts__account_id__workspaces__workspace_id__traces__trace_id__spans__span_id__get
    intent: Get one span in a trace
    question: What happened inside a single span of a flow run?
  - id: read_spans_by_ids_api_accounts__account_id__workspaces__workspace_id__traces__trace_id__spans_get
    intent: Get several spans in a trace
    question: Can I fetch multiple spans by their IDs in one call?
  - id: lookup_span_by_run_id_api_accounts__account_id__workspaces__workspace_id__spans_lookup__run_id__get
    intent: Find the trace of a run ID
    question: Can I turn a child run's ID into its trace view?
  - id: read_span_observed_tags_api_accounts__account_id__workspaces__workspace_id__spans__span_id__observed_tags_get
    intent: List tags seen under a span
    question: What tags exist on a span and all of its descendants?
  phrasing_ops: 9
  slug: prefect-spans-api
- description: Interact with a Workspace's Task Run States.
  name: Prefect Task Run States API
  phrasing_intents:
  - id: read_task_run_state_api_accounts__account_id__workspaces__workspace_id__task_run_states__id__get
    intent: Get a task run state
    question: Can I look up a single task run state by id?
  - id: read_task_run_states_api_accounts__account_id__workspaces__workspace_id__task_run_states__get
    intent: List states of a task run
    question: Which states has a particular task run passed through?
  phrasing_ops: 2
  slug: prefect-task-run-states-api
- description: Interact with a Workspace's Task Runs.
  name: Prefect Task Runs API
  phrasing_intents:
  - id: read_task_runs_api_accounts__account_id__workspaces__workspace_id__task_runs_filter_post
    intent: Query task runs
    question: Can I filter task runs by flow or deployment through the API?
  - id: delete_task_run_api_accounts__account_id__workspaces__workspace_id__task_runs__id__delete
    intent: Delete a task run
    question: Can I delete a stuck task run?
  - id: update_task_run_api_accounts__account_id__workspaces__workspace_id__task_runs__id__patch
    intent: Rename a task run
    question: Can I rename a task run after it has already started?
  - id: read_task_run_api_accounts__account_id__workspaces__workspace_id__task_runs__id__get
    intent: Get a task run
    question: How do I look up one task run's state and timings?
  - id: create_task_run_api_accounts__account_id__workspaces__workspace_id__task_runs__post
    intent: Create a task run
    question: How do I create a new task run inside a flow run?
  - id: count_task_runs_api_accounts__account_id__workspaces__workspace_id__task_runs_count_post
    intent: Count task runs
    question: How many task runs did a flow run produce?
  - id: task_run_history_api_accounts__account_id__workspaces__workspace_id__task_runs_history_post
    intent: Get task run history over time
    question: How have task run states changed over a period of time?
  - id: get_task_run_artifacts_api_accounts__account_id__workspaces__workspace_id__task_runs__id__artifacts_get
    intent: Get artifacts from a task run
    question: Where can I read the outputs a task run wrote to artifacts?
  phrasing_ops: 14
  slug: prefect-task-runs-api
- description: The Task Workers API from Prefect — 1 operation(s) for task workers.
  name: Prefect Task Workers API
  phrasing_intents:
  - id: read_task_workers_api_accounts__account_id__workspaces__workspace_id__task_workers_filter_post
    intent: List task workers in a workspace
    question: Which task workers are running in my workspace?
  phrasing_ops: 1
  slug: prefect-task-workers-api
- description: The Teams API from Prefect — 5 operation(s) for teams.
  name: Prefect Teams API
  phrasing_intents:
  - id: create_team_api_accounts__account_id__teams__post
    intent: Create a team
    question: How do I create a team in a Prefect Cloud account?
  - id: read_team_api_accounts__account_id__teams__id__get
    intent: Get a team
    question: What are the details of a team in my account?
  - id: update_team_api_accounts__account_id__teams__id__put
    intent: Update a team's metadata
    question: How do I rename a team or change its description?
  - id: delete_team_api_accounts__account_id__teams__id__delete
    intent: Delete a team
    question: How do I delete a team from my account?
  - id: read_teams_api_accounts__account_id__teams_filter_post
    intent: Query teams
    question: Which teams exist in my account?
  - id: upsert_team_members_api_accounts__account_id__teams__id__members_put
    intent: Add or replace team members
    question: How do I add people to a team?
  - id: remove_team_member_api_accounts__account_id__teams__team_id__members__actor_id__delete
    intent: Remove a member from a team
    question: How do I take someone off a team?
  phrasing_ops: 7
  slug: prefect-teams-api
- description: The UI API from Prefect — 10 operation(s) for ui.
  name: Prefect UI API
  phrasing_intents:
  - id: count_deployments_by_flow_api_accounts__account_id__workspaces__workspace_id__ui_flows_count_deployments_post
    intent: Count deployments of specific flows
    question: How many deployments exist for each of a list of flows?
  - id: next_runs_by_flow_api_accounts__account_id__workspaces__workspace_id__ui_flows_next_runs_post
    intent: Get the next run of each flow
    question: When is the next run scheduled for each of my flows?
  - id: read_flow_run_history_api_accounts__account_id__workspaces__workspace_id__ui_flow_runs_history_post
    intent: List flow run history (legacy)
    question: How do I read the flow run history with the older pagination?
  - id: read_flow_run_history_v2_api_accounts__account_id__workspaces__workspace_id__ui_flow_runs_history_v2_post
    intent: List flow run history (v2)
    question: Can I page through flow run history with the v2 endpoint?
  - id: count_task_runs_by_flow_run_api_accounts__account_id__workspaces__workspace_id__ui_flow_runs_count_task_runs_post
    intent: Count task runs per flow run
    question: How many task runs did each of my flow runs spawn?
  - id: read_dashboard_task_run_counts_api_accounts__account_id__workspaces__workspace_id__ui_task_runs_dashboard_counts_post
    intent: Count task runs for the dashboard
    question: How do I get task run counts for the dashboard view?
  - id: read_task_run_counts_by_state_api_accounts__account_id__workspaces__workspace_id__ui_task_runs_count_post
    intent: Count task runs by state
    question: How many task runs are in each state for my flows?
  - id: validate_obj_api_accounts__account_id__workspaces__workspace_id__ui_schemas_validate_post
    intent: Validate an object against a schema
    question: How do I check that a JSON object fits a schema before saving it?
  phrasing_ops: 10
  slug: prefect-ui-api
- description: Interact with User objects, including creating API Keys.
  name: Prefect Users API
  phrasing_intents:
  - id: read_user_api_users__id__get
    intent: Get a user
    question: How do I look up a user's profile by id?
  - id: update_user_api_users__id__patch
    intent: Update a user's profile
    question: How do I change a user's email or location?
  - id: delete_user_api_users__id__delete
    intent: Delete a user
    question: How do I remove a user from my Prefect Cloud account?
  - id: create_user_api_key_api_users__id__api_keys_post
    intent: Create an API key for a user
    question: How do I generate a new API key for a user?
  - id: read_user_api_keys_api_users__id__api_keys_get
    intent: List a user's API keys
    question: Which API keys exist for a user?
  - id: read_user_api_key_api_users__id__api_keys__api_key_id__get
    intent: Get one API key for a user
    question: How do I view a single API key's details?
  - id: delete_user_api_key_api_users__id__api_keys__api_key_id__delete
    intent: Delete a user's API key
    question: How do I revoke a user's API key?
  phrasing_ops: 7
  slug: prefect-users-api
- description: The Variables API from Prefect — 5 operation(s) for variables.
  name: Prefect Variables API
  phrasing_intents:
  - id: create_variable_api_accounts__account_id__workspaces__workspace_id__variables__post
    intent: Create a workspace variable
    question: How do I store a secret value, like a database connection string, as a variable in a workspace?
  - id: read_variable_api_accounts__account_id__workspaces__workspace_id__variables__id__get
    intent: Read a variable by ID
    question: What value is stored in a particular variable?
  - id: update_variable_api_accounts__account_id__workspaces__workspace_id__variables__id__patch
    intent: Update a variable by ID
    question: Can I change the value of an existing variable?
  - id: delete_variable_api_accounts__account_id__workspaces__workspace_id__variables__id__delete
    intent: Delete a variable by ID
    question: How do I remove a variable from a workspace?
  - id: read_variable_by_name_api_accounts__account_id__workspaces__workspace_id__variables_name__name__get
    intent: Read a variable by name
    question: How do I look up a variable's value by its name?
  - id: update_variable_by_name_api_accounts__account_id__workspaces__workspace_id__variables_name__name__patch
    intent: Update a variable by name
    question: Can I change the value of a variable when I only know its name?
  - id: delete_variable_by_name_api_accounts__account_id__workspaces__workspace_id__variables_name__name__delete
    intent: Delete a variable by name
    question: How do I delete a variable in a workspace by its name?
  - id: read_variables_api_accounts__account_id__workspaces__workspace_id__variables_filter_post
    intent: List variables matching a filter
    question: How do I list all variables in a workspace?
  phrasing_ops: 9
  slug: prefect-variables-api
- description: The Webhooks API from Prefect — 4 operation(s) for webhooks.
  name: Prefect Webhooks API
  phrasing_intents:
  - id: create_webhook_api_accounts__account_id__workspaces__workspace_id__webhooks__post
    intent: Create a webhook
    question: How do I send Prefect events to my own HTTP endpoint?
  - id: update_webhook_api_accounts__account_id__workspaces__workspace_id__webhooks__webhook_id__put
    intent: Replace a webhook's template
    question: How do I overwrite a webhook's template completely?
  - id: partial_update_webhook_api_accounts__account_id__workspaces__workspace_id__webhooks__webhook_id__patch
    intent: Enable or disable a webhook
    question: How do I temporarily pause a webhook without deleting it?
  - id: delete_webhook_api_accounts__account_id__workspaces__workspace_id__webhooks__webhook_id__delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: read_webhook_api_accounts__account_id__workspaces__workspace_id__webhooks__webhook_id__get
    intent: Get a webhook
    question: What template does a given webhook use?
  - id: query_webhooks_api_accounts__account_id__workspaces__workspace_id__webhooks_filter_post
    intent: List webhooks in a workspace
    question: Which webhooks exist in my workspace?
  - id: rotate_webhook_slug_api_accounts__account_id__workspaces__workspace_id__webhooks__webhook_id__rotate_post
    intent: Rotate a webhook's URL slug
    question: How do I get a new URL for an existing webhook?
  phrasing_ops: 7
  slug: prefect-webhooks-api
- description: The Work Pools API from Prefect — 20 operation(s) for work pools.
  name: Prefect Work Pools API
  phrasing_intents:
  - id: preview_work_pool_configuration_api_accounts__account_id__workspaces__workspace_id__work_pools_configuration_preview_post
    intent: Preview a work pool configuration
    question: Can I check a work pool's configuration for an account before creating it?
  - id: create_work_pool_api_accounts__account_id__workspaces__workspace_id__work_pools__post
    intent: Create a work pool
    question: How do I create a new work pool for a deployment?
  - id: read_work_pool_api_accounts__account_id__workspaces__workspace_id__work_pools__name__get
    intent: Get a work pool
    question: How do I look up a work pool by name?
  - id: update_work_pool_api_accounts__account_id__workspaces__workspace_id__work_pools__name__patch
    intent: Update a work pool
    question: How do I pause or resume a work pool?
  - id: delete_work_pool_api_accounts__account_id__workspaces__workspace_id__work_pools__name__delete
    intent: Delete a work pool
    question: How do I delete a work pool I no longer use?
  - id: read_work_pools_api_accounts__account_id__workspaces__workspace_id__work_pools_filter_post
    intent: List work pools
    question: Which work pools exist in my workspace?
  - id: paginate_work_pools_api_accounts__account_id__workspaces__workspace_id__work_pools_paginate_post
    intent: Paginate work pools
    question: How do I get every work pool in a workspace page by page?
  - id: count_work_pools_api_accounts__account_id__workspaces__workspace_id__work_pools_count_post
    intent: Count work pools
    question: How many work pools are in my workspace?
  phrasing_ops: 25
  slug: prefect-work-pools-api
- description: Interact with a Workspace's Work Queues.
  name: Prefect Work Queues API
  phrasing_intents:
  - id: create_work_queue_api_accounts__account_id__workspaces__workspace_id__work_queues__post
    intent: Create a work queue
    question: How do I create a work queue for my default agent work pool?
  - id: update_work_queue_api_accounts__account_id__workspaces__workspace_id__work_queues__id__patch
    intent: Update a work queue
    question: Can I pause a work queue or change its priority?
  - id: read_work_queue_api_accounts__account_id__workspaces__workspace_id__work_queues__id__get
    intent: Get a work queue
    question: What is the concurrency limit and priority of a work queue?
  - id: delete_work_queue_api_accounts__account_id__workspaces__workspace_id__work_queues__id__delete
    intent: Delete a work queue
    question: How do I delete a work queue I no longer need?
  - id: read_work_queue_by_name_api_accounts__account_id__workspaces__workspace_id__work_queues_name__name__get
    intent: Get a work queue by name
    question: Can I look up a work queue using its name instead of its id?
  - id: read_work_queue_runs_api_accounts__account_id__workspaces__workspace_id__work_queues__id__get_runs_post
    intent: List runs in a work queue
    question: Which flow runs are waiting in a work queue?
  - id: read_work_queues_api_accounts__account_id__workspaces__workspace_id__work_queues_filter_post
    intent: Query work queues
    question: How do I find work queues that match a filter?
  - id: paginate_work_queues_api_accounts__account_id__workspaces__workspace_id__work_queues_paginate_post
    intent: Paginate work queues
    question: Can I page through all work queues in a workspace?
  phrasing_ops: 10
  slug: prefect-work-queues-api
- description: The Workspace Access API from Prefect — 1 operation(s) for workspace access.
  name: Prefect Workspace Access API
  phrasing_intents:
  - id: read_actor_access_api_accounts__account_id__workspaces__workspace_id__access__get
    intent: List who has access to a workspace
    question: Which users and service accounts have access to a workspace?
  phrasing_ops: 1
  slug: prefect-workspace-access-api
- description: The Workspace Bot Access API from Prefect — 3 operation(s) for workspace bot access.
  name: Prefect Workspace Bot Access API
  phrasing_intents:
  - id: upsert_workspace_bot_access_api_accounts__account_id__workspaces__workspace_id__bot_access__post
    intent: Grant bots access to a workspace
    question: How do I give a bot access to a workspace?
  - id: read_workspace_bot_accesses_api_accounts__account_id__workspaces__workspace_id__bot_access_filter_post
    intent: List bot access to a workspace
    question: Which bots have access to a workspace?
  - id: read_workspace_bot_access_api_accounts__account_id__workspaces__workspace_id__bot_access__id__get
    intent: Get one bot's access to a workspace
    question: What does a single bot's access to a workspace look like?
  - id: delete_workspace_bot_access_api_accounts__account_id__workspaces__workspace_id__bot_access__id__delete
    intent: Revoke a bot's access to a workspace
    question: How do I revoke a bot's access to a workspace?
  phrasing_ops: 4
  slug: prefect-workspace-bot-access-api
- description: Manage workspace invitations.
  name: Prefect Workspace Invitations API
  phrasing_intents:
  - id: create_workspace_invitation_api_accounts__account_id__workspaces__workspace_id__invitations__post
    intent: Invite a user to a workspace
    question: How do I invite a teammate to a Prefect Cloud workspace?
  - id: read_workspace_invitation_api_accounts__account_id__workspaces__workspace_id__invitations__id__get
    intent: Get a workspace invitation
    question: Has a workspace invitation been accepted yet?
  - id: read_workspace_invitations_api_accounts__account_id__workspaces__workspace_id__invitations_filter_post
    intent: List workspace invitations
    question: Which users have been invited to my workspace?
  - id: revoke_workspace_invitation_api_accounts__account_id__workspaces__workspace_id__invitations__id__revoke_post
    intent: Revoke a workspace invitation
    question: How do I cancel an invitation before it is accepted?
  phrasing_ops: 4
  slug: prefect-workspace-invitations-api
- description: The Workspace Rate Limit Allocations API from Prefect — 1 operation(s) for workspace rate limit allocations.
  name: Prefect Workspace Rate Limit Allocations API
  phrasing_intents:
  - id: read_workspace_rate_limit_allocations_api_accounts__account_id__rate_limit_allocations__get
    intent: List rate limit allocations for an account
    question: Which workspaces in my account have rate limit allocations?
  - id: upsert_workspace_rate_limit_allocations_api_accounts__account_id__rate_limit_allocations__put
    intent: Set rate limit allocations for all workspaces
    question: How do I set rate limits for every workspace in my account at once?
  phrasing_ops: 2
  slug: prefect-workspace-rate-limit-allocations-api
- description: View and define Roles within a Workspace.
  name: Prefect Workspace Roles API
  phrasing_intents:
  - id: create_workspace_role_api_accounts__account_id__workspace_roles__post
    intent: Create a custom workspace role
    question: How do I create a custom role with its own set of scopes in a workspace?
  - id: update_workspace_role_api_accounts__account_id__workspace_roles__id__patch
    intent: Update a custom workspace role
    question: Can I change the scopes of an existing workspace role?
  - id: delete_workspace_role_api_accounts__account_id__workspace_roles__id__delete
    intent: Delete a custom workspace role
    question: How do I remove a custom role I no longer need?
  - id: read_workspace_role_api_accounts__account_id__workspace_roles__id__get
    intent: Read a workspace role
    question: What scopes does a particular workspace role grant?
  - id: read_workspace_roles_api_accounts__account_id__workspace_roles_filter_post
    intent: Query workspace roles
    question: Which roles exist in my workspace?
  phrasing_ops: 5
  slug: prefect-workspace-roles-api
- description: View available workspace scopes.
  name: Prefect Workspace Scopes API
  phrasing_intents:
  - id: get_workspace_scopes_api_workspace_scopes_get
    intent: List workspace scopes
    question: Which scopes are available to my workspace?
  phrasing_ops: 1
  slug: prefect-workspace-scopes-api
- description: The Workspace Team Access API from Prefect — 3 operation(s) for workspace team access.
  name: Prefect Workspace Team Access API
  phrasing_intents:
  - id: upsert_workspace_team_access_api_accounts__account_id__workspaces__workspace_id__team_access__put
    intent: Grant teams access to a workspace
    question: How do I give a team access to a workspace?
  - id: read_workspace_team_accesses_api_accounts__account_id__workspaces__workspace_id__team_access_filter_post
    intent: List teams with access to a workspace
    question: Which teams have access to a workspace?
  - id: remove_workspace_team_access_api_accounts__account_id__workspaces__workspace_id__team_access__team_id__delete
    intent: Revoke a team's access to a workspace
    question: How do I revoke a team's access to a workspace?
  phrasing_ops: 3
  slug: prefect-workspace-team-access-api
- description: Manage users' access to a Workspace.
  name: Prefect Workspace User Access API
  phrasing_intents:
  - id: upsert_workspace_user_access_api_accounts__account_id__workspaces__workspace_id__user_access__post
    intent: Add or update a user's access to a workspace
    question: How do I give a user access to a workspace in my account?
  - id: read_workspace_user_accesses_api_accounts__account_id__workspaces__workspace_id__user_access_filter_post
    intent: List user access to a workspace
    question: Which users have access to a workspace in my account?
  - id: read_workspace_user_access_api_accounts__account_id__workspaces__workspace_id__user_access__id__get
    intent: Get a user's access to a workspace
    question: What role does a specific user have in a workspace?
  - id: delete_workspace_user_access_api_accounts__account_id__workspaces__workspace_id__user_access__id__delete
    intent: Revoke a user's access to a workspace
    question: How do I remove a user's access to a workspace?
  phrasing_ops: 4
  slug: prefect-workspace-user-access-api
- description: Interact with Prefect Cloud Workspaces.
  name: Prefect Workspaces API
  phrasing_intents:
  - id: create_workspace_api_accounts__account_id__workspaces__post
    intent: Create a workspace
    question: How do I create a new workspace in an account?
  - id: read_workspace_api_accounts__account_id__workspaces__workspace_id__get
    intent: Get a workspace
    question: What are the details of one workspace in my account?
  - id: update_workspace_api_accounts__account_id__workspaces__workspace_id__patch
    intent: Update a workspace
    question: Can I rename a workspace or change its handle?
  - id: delete_workspace_api_accounts__account_id__workspaces__workspace_id__delete
    intent: Delete a workspace
    question: How do I delete a workspace I no longer use?
  - id: read_managed_execution_details_api_accounts__account_id__workspaces__workspace_id__managed_execution_details_get
    intent: Get managed execution usage for a workspace
    question: How much compute time has my workspace used this billing period?
  - id: read_workspaces_api_accounts__account_id__workspaces_filter_post
    intent: Search workspaces in an account
    question: Which workspaces exist in my account?
  - id: transfer_workspace_api_accounts__account_id__workspaces__workspace_id__transfer_post
    intent: Transfer a workspace to another account
    question: How do I move a workspace to a different account?
  - id: validate_transfer_workspace_api_accounts__account_id__workspaces__workspace_id__validate_transfer_post
    intent: Validate a workspace transfer
    question: Will transferring a workspace to another account succeed?
  phrasing_ops: 11
  slug: prefect-workspaces-api
- description: The Admin API from Prefect, for admin.
  name: Prefect Admin API
  slug: prefect-admin-api
- description: The Csrf Token API from Prefect, for csrf token.
  name: Prefect Csrf Token API
  slug: prefect-csrf-token-api
- description: The Flow Run Notification Policies API from Prefect, for flow run notification policies.
  name: Prefect Flow Run Notification Policies API
  slug: prefect-flow-run-notification-policies-api
- description: Interact with a Workspace's Saved Searches.
  name: Prefect Saved Searches API
  phrasing_intents:
  - id: create_saved_search_api_accounts__account_id__workspaces__workspace_id__saved_searches__put
    intent: Save a new search
    question: How do I save a search so I can run it again later?
  - id: read_saved_search_api_accounts__account_id__workspaces__workspace_id__saved_searches__id__get
    intent: Get a saved search
    question: Can I fetch the filters of one saved search?
  - id: delete_saved_search_api_accounts__account_id__workspaces__workspace_id__saved_searches__id__delete
    intent: Delete a saved search
    question: How do I remove a saved search?
  - id: read_saved_searches_api_accounts__account_id__workspaces__workspace_id__saved_searches_filter_post
    intent: List saved searches
    question: Which saved searches exist in my workspace?
  phrasing_ops: 4
  slug: prefect-saved-searches-api
artifact_total: 364
asyncapis:
- description: ''
  name: Prefect Webhooks
  slug: prefect-webhooks
collections:
- collection_type: open
  name: Prefect Cloud Account Billing API
  slug: open-prefect-account-billing-api
- collection_type: open
  name: Prefect Cloud Account Billing Account Images API
  slug: open-prefect-account-images-api
- collection_type: open
  name: Prefect Cloud Account Billing Account Memberships API
  slug: open-prefect-account-memberships-api
- collection_type: open
  name: Prefect Cloud Account Billing Account Roles API
  slug: open-prefect-account-roles-api
- collection_type: open
  name: Prefect Cloud Account Billing Account SSO API
  slug: open-prefect-account-sso-api
- collection_type: open
  name: Prefect Cloud Account Billing Accounts API
  slug: open-prefect-accounts-api
- collection_type: open
  name: Prefect Cloud Account Billing AI API
  slug: open-prefect-ai-api
- collection_type: open
  name: Prefect Cloud Account Billing Artifacts API
  slug: open-prefect-artifacts-api
- collection_type: open
  name: Prefect Cloud Account Billing Asset Publications API
  slug: open-prefect-asset-publications-api
- collection_type: open
  name: Prefect Cloud Account Billing Asset Subscriptions API
  slug: open-prefect-asset-subscriptions-api
- collection_type: open
  name: Prefect Cloud Account Billing Assets API
  slug: open-prefect-assets-api
- collection_type: open
  name: Prefect Cloud Account Billing Automations API
  slug: open-prefect-automations-api
- collection_type: open
  name: Prefect Cloud Account Billing Available Assets API
  slug: open-prefect-available-assets-api
- collection_type: open
  name: Prefect Cloud Account Billing Block capabilities API
  slug: open-prefect-block-capabilities-api
- collection_type: open
  name: Prefect Cloud Account Billing Block documents API
  slug: open-prefect-block-documents-api
- collection_type: open
  name: Prefect Cloud Account Billing Block schemas API
  slug: open-prefect-block-schemas-api
- collection_type: open
  name: Prefect Cloud Account Billing Block types API
  slug: open-prefect-block-types-api
- collection_type: open
  name: Prefect Cloud Account Billing Bots API
  slug: open-prefect-bots-api
- collection_type: open
  name: Prefect Cloud Account Billing Collections API
  slug: open-prefect-collections-api
- collection_type: open
  name: Prefect Cloud Account Billing Concurrency Limits API
  slug: open-prefect-concurrency-limits-api
- collection_type: open
  name: Prefect Cloud Account Billing Concurrency Limits V2 API
  slug: open-prefect-concurrency-limits-v2-api
- collection_type: open
  name: Prefect Cloud Account Billing Deployments API
  slug: open-prefect-deployments-api
- collection_type: open
  name: Prefect Cloud Account Billing Download API
  slug: open-prefect-download-api
- collection_type: open
  name: Prefect Cloud Account Billing Event Publications API
  slug: open-prefect-event-publications-api
- collection_type: open
  name: Prefect Cloud Account Billing Event Subscriptions API
  slug: open-prefect-event-subscriptions-api
- collection_type: open
  name: Prefect Cloud Account Billing Events API
  slug: open-prefect-events-api
- collection_type: open
  name: Prefect Cloud Account Billing Flow Run States API
  slug: open-prefect-flow-run-states-api
- collection_type: open
  name: Prefect Cloud Account Billing Flow Runs API
  slug: open-prefect-flow-runs-api
- collection_type: open
  name: Prefect Cloud Account Billing Flows API
  slug: open-prefect-flows-api
- collection_type: open
  name: Prefect Cloud Account Billing Invitations API
  slug: open-prefect-invitations-api
- collection_type: open
  name: Prefect Cloud Account Billing Logs API
  slug: open-prefect-logs-api
- collection_type: open
  name: Prefect Cloud Account Billing Managed Automations API
  slug: open-prefect-managed-automations-api
- collection_type: open
  name: Prefect Cloud Account Billing Me API
  slug: open-prefect-me-api
- collection_type: open
  name: Prefect Cloud Account Billing Metrics API
  slug: open-prefect-metrics-api
- collection_type: open
  name: Prefect Cloud Account Billing Pins API
  slug: open-prefect-pins-api
- collection_type: open
  name: Prefect Cloud Account Billing Rate Limits API
  slug: open-prefect-rate-limits-api
- collection_type: open
  name: Prefect Cloud Account Billing Resources API
  slug: open-prefect-resources-api
- collection_type: open
  name: Prefect Cloud Account Billing Root API
  slug: open-prefect-root-api
- collection_type: open
  name: Prefect Cloud Account Billing SavedSearches API
  slug: open-prefect-savedsearches-api
- collection_type: open
  name: Prefect Cloud Account Billing Schemas API
  slug: open-prefect-schemas-api
- collection_type: open
  name: Prefect Cloud Account Billing SLAs API
  slug: open-prefect-slas-api
- collection_type: open
  name: Prefect Cloud Account Billing Spans API
  slug: open-prefect-spans-api
- collection_type: open
  name: Prefect Cloud Account Billing Task Run States API
  slug: open-prefect-task-run-states-api
- collection_type: open
  name: Prefect Cloud Account Billing Task Runs API
  slug: open-prefect-task-runs-api
- collection_type: open
  name: Prefect Cloud Account Billing Task Workers API
  slug: open-prefect-task-workers-api
- collection_type: open
  name: Prefect Cloud Account Billing Teams API
  slug: open-prefect-teams-api
- collection_type: open
  name: Prefect Cloud Account Billing UI API
  slug: open-prefect-ui-api
- collection_type: open
  name: Prefect Cloud Account Billing Users API
  slug: open-prefect-users-api
- collection_type: open
  name: Prefect Cloud Account Billing Variables API
  slug: open-prefect-variables-api
- collection_type: open
  name: Prefect Cloud Account Billing Webhooks API
  slug: open-prefect-webhooks-api
- collection_type: open
  name: Prefect Cloud Account Billing Work Pools API
  slug: open-prefect-work-pools-api
- collection_type: open
  name: Prefect Cloud Account Billing Work Queues API
  slug: open-prefect-work-queues-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspace Access API
  slug: open-prefect-workspace-access-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspace Bot Access API
  slug: open-prefect-workspace-bot-access-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspace Invitations API
  slug: open-prefect-workspace-invitations-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspace Rate Limit Allocations API
  slug: open-prefect-workspace-rate-limit-allocations-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspace Roles API
  slug: open-prefect-workspace-roles-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspace Scopes API
  slug: open-prefect-workspace-scopes-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspace Team Access API
  slug: open-prefect-workspace-team-access-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspace User Access API
  slug: open-prefect-workspace-user-access-api
- collection_type: open
  name: Prefect Cloud Account Billing Workspaces API
  slug: open-prefect-workspaces-api
- collection_type: open
  name: Prefect Cloud API
  slug: open-prefect
common:
- group: agent
  href: https://artifacts.apis.io/prefect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prefect/asyncapi/prefect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prefect-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prefect/rules/prefect-rules.yml
  title: ''
  type: Spectral
  url: rules/prefect-rules.yml
- group: design
  href: https://artifacts.apis.io/prefect/json-ld/prefect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prefect-context.jsonld
- group: design
  href: https://artifacts.apis.io/prefect/vocabulary/prefect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prefect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prefect/data-model/prefect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prefect-data-model.yml
- group: design
  href: https://artifacts.apis.io/prefect/conventions/prefect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prefect-conventions.yml
- group: design
  href: https://artifacts.apis.io/prefect/conventions/prefect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prefect-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.prefect.io/security
- group: design
  href: https://artifacts.apis.io/prefect/errors/prefect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prefect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prefect/conformance/prefect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prefect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prefect/llms/prefect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prefect-llms.txt
- group: other
  href: https://artifacts.apis.io/prefect/a2a/prefect-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prefect-a2a.yml
- group: agent
  href: https://artifacts.apis.io/prefect/well-known/prefect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prefect-well-known.yml
- group: other
  href: https://artifacts.apis.io/prefect/hosts/prefect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prefect-hosts.yml
- group: build
  href: https://artifacts.apis.io/prefect/integrations/prefect-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/prefect-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prefect/vendors/prefect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prefect-vendors.yml
- group: build
  href: https://artifacts.apis.io/prefect/packages/prefect-packages.yml
  title: ''
  type: SDKs
  url: packages/prefect-packages.yml
- group: build
  href: https://artifacts.apis.io/prefect/packages/prefect-packages.yml
  title: ''
  type: Packages
  url: packages/prefect-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://reference.prefect.io/prefect/blocks/webhook/
- group: docs
  title: ''
  type: Documentation
  url: https://www.prefect.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.prefect.io/llms.txt
- group: operate
  href: https://artifacts.apis.io/prefect/rate-limits/prefect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prefect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prefect/finops/prefect-finops.yml
  title: ''
  type: FinOps
  url: finops/prefect-finops.yml
- group: commercial
  href: https://artifacts.apis.io/prefect/plans/prefect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prefect-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.prefect.io/
- group: other
  href: https://artifacts.apis.io/prefect/capabilities/prefect-capability-edges.yml
  title: Prefect Business Capability Map
  type: CapabilityMap
  url: capabilities/prefect-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PrefectHQ/prefect/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PrefectHQ/prefect/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/PrefectHQ/prefect/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/PrefectHQ/prefect/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/PrefectHQ/prefect/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/PrefectHQ/prefect/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/prefect/agentic-access/prefect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prefect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prefect/security/prefect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prefect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prefect/security/prefect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prefect-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prefect
- group: start
  title: ''
  type: Portal
  url: https://www.prefect.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prefect.io/v3/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.prefect.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prefect.io/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.prefect.cloud/
- group: operate
  title: ''
  type: Support
  url: https://www.prefect.io/support
- group: operate
  title: ''
  type: Community
  url: https://www.prefect.io/community
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.prefect.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prefect.io/
- group: auth
  title: ''
  type: Security
  url: https://www.prefect.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prefect.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prefect.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PrefectHQ
- group: build
  title: ''
  type: Integrations
  url: https://docs.prefect.io/integrations/integrations
- group: start
  title: ''
  type: Login
  url: https://app.prefect.cloud/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/PrefectHQ/prefect-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.prefect.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/prefect/terms/prefect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prefect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prefect/privacy/prefect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prefect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prefect/compliance/prefect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prefect-compliance.yml
- group: other
  href: https://artifacts.apis.io/prefect/eligibility/prefect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prefect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prefect/ai-preferences/prefect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prefect-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prefect/data-license/prefect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prefect-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/prefecthq/colin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/prefecthq/fastmcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/prefecthq/prefect-mcp-server
coverage:
  checked: '2026-12-10'
  detail: Docs site (mintlify) serves only rendered HTML/JS and the OpenAPI URL redirects (308) without a spec.
  evidence:
  - status: 308
    url: https://docs.prefect.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-03'
description: Prefect is a Python-native workflow orchestration platform that enables teams to build, schedule, monitor, and manage data pipelines, AI agents, and MCP servers. It offers a hybrid execution model where the cloud control plane coordinates workflows while code and data remain on customer infrastructure, supporting both managed cloud and self‑hosted open‑source deployments. Prefect focuses on fault‑tolerant, durable execution, agentic workflows, and secure access governance for modern data and AI workloads. Prefect provides a hybrid execution model where the cloud control plane coordinates workflows while code and data remain in customer infrastructure, offering both a managed cloud platform and a self-hosted open-source server.
finops:
- has_sources: true
  method: derived
  name: Prefect Finops
  primary_unit: user
  service_category: ''
  slug: prefect-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prefect.png
json_schemas:
- name: AccountMemberSummaryResponse
  property_count: 16
  slug: prefect-account-member-summary-response
- name: AccountMembershipBulkSetActive
  property_count: 2
  slug: prefect-account-membership-bulk-set-active
- name: AccountMembershipUpdate
  property_count: 1
  slug: prefect-account-membership-update
- name: AccountMembershipsResponse
  property_count: 11
  slug: prefect-account-memberships-response
- name: AccountPermission
  property_count: 0
  slug: prefect-account-permission
- name: AccountResponse
  property_count: 30
  slug: prefect-account-response
- name: AccountRole
  property_count: 7
  slug: prefect-account-role
- name: AccountRoleUpdate
  property_count: 2
  slug: prefect-account-role-update
- name: AccountSettingsUpdate
  property_count: 7
  slug: prefect-account-settings-update
- name: AccountUpdate
  property_count: 10
  slug: prefect-account-update
- name: APIKeyCreateResponse
  property_count: 5
  slug: prefect-apikey-create-response
- name: APIKeyCreate
  property_count: 2
  slug: prefect-apikey-create
- name: APIKeyReadResponse
  property_count: 5
  slug: prefect-apikey-read-response
- name: ArtifactCollection
  property_count: 11
  slug: prefect-artifact-collection
- name: ArtifactCreate
  property_count: 7
  slug: prefect-artifact-create
- name: Artifact
  property_count: 10
  slug: prefect-artifact
- name: AssetCatalogItem
  property_count: 5
  slug: prefect-asset-catalog-item
- name: AssetDependency
  property_count: 4
  slug: prefect-asset-dependency
- name: AssetGraphPage
  property_count: 4
  slug: prefect-asset-graph-page
- name: AssetGraph
  property_count: 3
  slug: prefect-asset-graph
- name: AssetPublicationCreate
  property_count: 1
  slug: prefect-asset-publication-create
- name: AssetSubscriptionCreate
  property_count: 1
  slug: prefect-asset-subscription-create
- name: AutomationCreate
  property_count: 10
  slug: prefect-automation-create
- name: AutomationPartialUpdate
  property_count: 1
  slug: prefect-automation-partial-update
- name: Automation
  property_count: 15
  slug: prefect-automation
- name: AutomationUpdate
  property_count: 9
  slug: prefect-automation-update
- name: AvailableAssetsPage
  property_count: 2
  slug: prefect-available-assets-page
- name: BillingDetailsResponse
  property_count: 11
  slug: prefect-billing-details-response
- name: BillingRestrictionsResponse
  property_count: 3
  slug: prefect-billing-restrictions-response
- name: BlockDocumentAccessControl
  property_count: 2
  slug: prefect-block-document-access-control
- name: BlockDocumentCreate
  property_count: 5
  slug: prefect-block-document-create
- name: BlockDocument
  property_count: 12
  slug: prefect-block-document
- name: BlockDocumentUpdate
  property_count: 3
  slug: prefect-block-document-update
- name: BlockSchemaCreate
  property_count: 4
  slug: prefect-block-schema-create
- name: BlockSchema
  property_count: 9
  slug: prefect-block-schema
- name: BlockTypeCreate
  property_count: 6
  slug: prefect-block-type-create
- name: BlockType
  property_count: 10
  slug: prefect-block-type
- name: BlockTypeUpdate
  property_count: 4
  slug: prefect-block-type-update
- name: Body_bulk_decrement_active_slots_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits_decrement_post
  property_count: 4
  slug: prefect-body-bulk-decrement-active-slots-api-accounts-account-id-workspaces-workspace-id-v2-concurrency-limits-decrement-post
- name: Body_bulk_increment_active_slots_with_lease_api_accounts__account_id__workspaces__workspace_id__v2_concurrency_limits_increment_with_lease_post
  property_count: 5
  slug: prefect-body-bulk-increment-active-slots-with-lease-api-accounts-account-id-workspaces-workspace-id-v2-concurrency-limits-increment-with-lease-post
- name: Body_count_account_events_api_accounts__account_id__events_count_by__countable__post
  property_count: 3
  slug: prefect-body-count-account-events-api-accounts-account-id-events-count-by-countable-post
- name: Body_count_account_memberships_api_accounts__account_id__account_memberships_count_post
  property_count: 5
  slug: prefect-body-count-account-memberships-api-accounts-account-id-account-memberships-count-post
- name: Body_count_block_documents_api_accounts__account_id__workspaces__workspace_id__block_documents_count_post
  property_count: 3
  slug: prefect-body-count-block-documents-api-accounts-account-id-workspaces-workspace-id-block-documents-count-post
- name: Body_count_invitations_api_accounts__account_id__invitations_count_post
  property_count: 1
  slug: prefect-body-count-invitations-api-accounts-account-id-invitations-count-post
- name: Body_count_latest_artifacts_api_accounts__account_id__workspaces__workspace_id__artifacts_latest_count_post
  property_count: 5
  slug: prefect-body-count-latest-artifacts-api-accounts-account-id-workspaces-workspace-id-artifacts-latest-count-post
- name: Body_count_variables_api_accounts__account_id__workspaces__workspace_id__variables_count_post
  property_count: 1
  slug: prefect-body-count-variables-api-accounts-account-id-workspaces-workspace-id-variables-count-post
- name: Body_count_workspace_events_api_accounts__account_id__workspaces__workspace_id__events_count_by__countable__post
  property_count: 3
  slug: prefect-body-count-workspace-events-api-accounts-account-id-workspaces-workspace-id-events-count-by-countable-post
- name: Body_create_billing_portal_session_api_billing__account_id__create_billing_portal_session_post
  property_count: 1
  slug: prefect-body-create-billing-portal-session-api-billing-account-id-create-billing-portal-session-post
- name: Body_decrement_concurrency_limits_v1_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_decrement_post
  property_count: 2
  slug: prefect-body-decrement-concurrency-limits-v1-api-accounts-account-id-workspaces-workspace-id-concurrency-limits-decrement-post
- name: Body_filter_assets_api_accounts__account_id__workspaces__workspace_id__assets_filter_post
  property_count: 2
  slug: prefect-body-filter-assets-api-accounts-account-id-workspaces-workspace-id-assets-filter-post
- name: Body_filter_related_workspace_resources_api_accounts__account_id__workspaces__workspace_id__resources_related_post
  property_count: 2
  slug: prefect-body-filter-related-workspace-resources-api-accounts-account-id-workspaces-workspace-id-resources-related-post
- name: Body_filter_workspace_resources_api_accounts__account_id__workspaces__workspace_id__resources_filter_post
  property_count: 2
  slug: prefect-body-filter-workspace-resources-api-accounts-account-id-workspaces-workspace-id-resources-filter-post
- name: Body_get_filtered_resources_count_api_accounts__account_id__workspaces__workspace_id__resources_filter_count_post
  property_count: 2
  slug: prefect-body-get-filtered-resources-count-api-accounts-account-id-workspaces-workspace-id-resources-filter-count-post
- name: Body_increment_concurrency_limits_v1_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_increment_post
  property_count: 2
  slug: prefect-body-increment-concurrency-limits-v1-api-accounts-account-id-workspaces-workspace-id-concurrency-limits-increment-post
- name: Body_manage_subscription_api_billing__account_id__manage_subscription_post
  property_count: 1
  slug: prefect-body-manage-subscription-api-billing-account-id-manage-subscription-post
- name: Body_paginate_flows_api_accounts__account_id__workspaces__workspace_id__flows_paginate_post
  property_count: 8
  slug: prefect-body-paginate-flows-api-accounts-account-id-workspaces-workspace-id-flows-paginate-post
- name: Body_query_webhooks_api_accounts__account_id__workspaces__workspace_id__webhooks_filter_post
  property_count: 3
  slug: prefect-body-query-webhooks-api-accounts-account-id-workspaces-workspace-id-webhooks-filter-post
- name: Body_read_account_memberships_api_accounts__account_id__account_memberships_filter_post
  property_count: 7
  slug: prefect-body-read-account-memberships-api-accounts-account-id-account-memberships-filter-post
- name: Body_read_account_roles_api_accounts__account_id__account_roles_filter_post
  property_count: 3
  slug: prefect-body-read-account-roles-api-accounts-account-id-account-roles-filter-post
- name: Body_read_artifacts_api_accounts__account_id__workspaces__workspace_id__artifacts_filter_post
  property_count: 8
  slug: prefect-body-read-artifacts-api-accounts-account-id-workspaces-workspace-id-artifacts-filter-post
- name: Body_read_automations_api_accounts__account_id__workspaces__workspace_id__automations_filter_post
  property_count: 4
  slug: prefect-body-read-automations-api-accounts-account-id-workspaces-workspace-id-automations-filter-post
- name: Body_read_block_documents_api_accounts__account_id__workspaces__workspace_id__block_documents_filter_post
  property_count: 7
  slug: prefect-body-read-block-documents-api-accounts-account-id-workspaces-workspace-id-block-documents-filter-post
- name: Body_read_block_schemas_api_accounts__account_id__workspaces__workspace_id__block_schemas_filter_post
  property_count: 3
  slug: prefect-body-read-block-schemas-api-accounts-account-id-workspaces-workspace-id-block-schemas-filter-post
- name: Body_read_block_types_api_accounts__account_id__workspaces__workspace_id__block_types_filter_post
  property_count: 4
  slug: prefect-body-read-block-types-api-accounts-account-id-workspaces-workspace-id-block-types-filter-post
- name: Body_read_concurrency_limits_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_filter_post
  property_count: 2
  slug: prefect-body-read-concurrency-limits-api-accounts-account-id-workspaces-workspace-id-concurrency-limits-filter-post
- name: Body_read_dashboard_task_run_counts_api_accounts__account_id__workspaces__workspace_id__ui_task_runs_dashboard_counts_post
  property_count: 6
  slug: prefect-body-read-dashboard-task-run-counts-api-accounts-account-id-workspaces-workspace-id-ui-task-runs-dashboard-counts-post
- name: Body_read_flow_run_history_api_accounts__account_id__workspaces__workspace_id__ui_flow_runs_history_post
  property_count: 8
  slug: prefect-body-read-flow-run-history-api-accounts-account-id-workspaces-workspace-id-ui-flow-runs-history-post
- name: Body_read_flow_run_history_v2_api_accounts__account_id__workspaces__workspace_id__ui_flow_runs_history_v2_post
  property_count: 9
  slug: prefect-body-read-flow-run-history-v2-api-accounts-account-id-workspaces-workspace-id-ui-flow-runs-history-v2-post
- name: Body_read_flows_api_accounts__account_id__workspaces__workspace_id__flows_filter_post
  property_count: 8
  slug: prefect-body-read-flows-api-accounts-account-id-workspaces-workspace-id-flows-filter-post
- name: Body_read_invitations_api_accounts__account_id__invitations_filter_post
  property_count: 3
  slug: prefect-body-read-invitations-api-accounts-account-id-invitations-filter-post
- name: Body_read_latest_artifacts_api_accounts__account_id__workspaces__workspace_id__artifacts_latest_filter_post
  property_count: 8
  slug: prefect-body-read-latest-artifacts-api-accounts-account-id-workspaces-workspace-id-artifacts-latest-filter-post
- name: Body_read_logs_api_accounts__account_id__workspaces__workspace_id__logs_filter_post
  property_count: 4
  slug: prefect-body-read-logs-api-accounts-account-id-workspaces-workspace-id-logs-filter-post
- name: Body_read_resources_hierarchy_api_accounts__account_id__workspaces__workspace_id__resources_hierarchy_filter_post
  property_count: 3
  slug: prefect-body-read-resources-hierarchy-api-accounts-account-id-workspaces-workspace-id-resources-hierarchy-filter-post
- name: Body_read_saved_searches_api_accounts__account_id__workspaces__workspace_id__saved_searches_filter_post
  property_count: 2
  slug: prefect-body-read-saved-searches-api-accounts-account-id-workspaces-workspace-id-saved-searches-filter-post
- name: Body_read_task_workers_api_accounts__account_id__workspaces__workspace_id__task_workers_filter_post
  property_count: 1
  slug: prefect-body-read-task-workers-api-accounts-account-id-workspaces-workspace-id-task-workers-filter-post
- name: Body_read_teams_api_accounts__account_id__teams_filter_post
  property_count: 6
  slug: prefect-body-read-teams-api-accounts-account-id-teams-filter-post
- name: Body_read_user_pins_api_accounts__account_id__workspaces__workspace_id__pins_filter_post
  property_count: 3
  slug: prefect-body-read-user-pins-api-accounts-account-id-workspaces-workspace-id-pins-filter-post
- name: Body_read_variables_api_accounts__account_id__workspaces__workspace_id__variables_filter_post
  property_count: 4
  slug: prefect-body-read-variables-api-accounts-account-id-workspaces-workspace-id-variables-filter-post
- name: Body_read_workspace_bot_accesses_api_accounts__account_id__workspaces__workspace_id__bot_access_filter_post
  property_count: 5
  slug: prefect-body-read-workspace-bot-accesses-api-accounts-account-id-workspaces-workspace-id-bot-access-filter-post
- name: Body_read_workspace_events_api_accounts__account_id__workspaces__workspace_id__events_filter_post
  property_count: 2
  slug: prefect-body-read-workspace-events-api-accounts-account-id-workspaces-workspace-id-events-filter-post
- name: Body_read_workspace_invitations_api_accounts__account_id__workspaces__workspace_id__invitations_filter_post
  property_count: 3
  slug: prefect-body-read-workspace-invitations-api-accounts-account-id-workspaces-workspace-id-invitations-filter-post
- name: Body_read_workspace_roles_api_accounts__account_id__workspace_roles_filter_post
  property_count: 3
  slug: prefect-body-read-workspace-roles-api-accounts-account-id-workspace-roles-filter-post
- name: Body_read_workspace_team_accesses_api_accounts__account_id__workspaces__workspace_id__team_access_filter_post
  property_count: 2
  slug: prefect-body-read-workspace-team-accesses-api-accounts-account-id-workspaces-workspace-id-team-access-filter-post
- name: Body_read_workspace_user_accesses_api_accounts__account_id__workspaces__workspace_id__user_access_filter_post
  property_count: 5
  slug: prefect-body-read-workspace-user-accesses-api-accounts-account-id-workspaces-workspace-id-user-access-filter-post
- name: Body_read_workspaces_api_accounts__account_id__workspaces_filter_post
  property_count: 3
  slug: prefect-body-read-workspaces-api-accounts-account-id-workspaces-filter-post
- name: Body_reset_concurrency_limit_by_tag_api_accounts__account_id__workspaces__workspace_id__concurrency_limits_tag__tag__reset_post
  property_count: 1
  slug: prefect-body-reset-concurrency-limit-by-tag-api-accounts-account-id-workspaces-workspace-id-concurrency-limits-tag-tag-reset-post
- name: Body_task_run_history_api_accounts__account_id__workspaces__workspace_id__task_runs_history_post
  property_count: 7
  slug: prefect-body-task-run-history-api-accounts-account-id-workspaces-workspace-id-task-runs-history-post
- name: Body_update_slots_api_billing__account_id__update_slots_post
  property_count: 2
  slug: prefect-body-update-slots-api-billing-account-id-update-slots-post
- name: Body_upload_account_image_api_accounts__account_id__image_put
  property_count: 1
  slug: prefect-body-upload-account-image-api-accounts-account-id-image-put
- name: Body_upsert_team_members_api_accounts__account_id__teams__id__members_put
  property_count: 1
  slug: prefect-body-upsert-team-members-api-accounts-account-id-teams-id-members-put
- name: Body_validate_api_accounts__account_id__sso_validate_post
  property_count: 1
  slug: prefect-body-validate-api-accounts-account-id-sso-validate-post
- name: Body_validate_obj_api_accounts__account_id__workspaces__workspace_id__ui_schemas_validate_post
  property_count: 2
  slug: prefect-body-validate-obj-api-accounts-account-id-workspaces-workspace-id-ui-schemas-validate-post
- name: Body_validate_subscription_status_api_billing__account_id__validate_subscription_status_post
  property_count: 1
  slug: prefect-body-validate-subscription-status-api-billing-account-id-validate-subscription-status-post
- name: BotAPIKeyReadResponse
  property_count: 2
  slug: prefect-bot-apikey-read-response
- name: BotCreateResponse
  property_count: 8
  slug: prefect-bot-create-response
- name: BotCreate
  property_count: 3
  slug: prefect-bot-create
- name: BotReadResponse
  property_count: 8
  slug: prefect-bot-read-response
- name: BotRotateAPIKey
  property_count: 2
  slug: prefect-bot-rotate-apikey
- name: BotUpdate
  property_count: 2
  slug: prefect-bot-update
- name: ConcurrencyLimitCreate
  property_count: 2
  slug: prefect-concurrency-limit-create
- name: ConcurrencyLimit
  property_count: 6
  slug: prefect-concurrency-limit
- name: ConcurrencyLimitV2Create
  property_count: 6
  slug: prefect-concurrency-limit-v2-create
- name: ConcurrencyLimitV2
  property_count: 10
  slug: prefect-concurrency-limit-v2
- name: ConcurrencyLimitV2Update
  property_count: 6
  slug: prefect-concurrency-limit-v2-update
- name: DeploymentCreate
  property_count: 31
  slug: prefect-deployment-create
- name: DeploymentResourcePeaksResponse
  property_count: 1
  slug: prefect-deployment-resource-peaks-response
- name: DeploymentResponse
  property_count: 40
  slug: prefect-deployment-response
- name: DeploymentUpdate
  property_count: 25
  slug: prefect-deployment-update
- name: DeploymentVersionResponse
  property_count: 21
  slug: prefect-deployment-version-response
- name: DistinctValuesResponse
  property_count: 1
  slug: prefect-distinct-values-response
- name: EventCount
  property_count: 5
  slug: prefect-event-count
- name: EventPage
  property_count: 3
  slug: prefect-event-page
- name: Event
  property_count: 7
  slug: prefect-event
- name: FlowCreate
  property_count: 3
  slug: prefect-flow-create
- name: FlowRunCreate
  property_count: 16
  slug: prefect-flow-run-create
- name: FlowRunHistoryResponse
  property_count: 5
  slug: prefect-flow-run-history-response
- name: FlowRunResponse
  property_count: 39
  slug: prefect-flow-run-response
- name: Flow
  property_count: 8
  slug: prefect-flow
- name: FlowUpdate
  property_count: 2
  slug: prefect-flow-update
- name: FrequencySla
  property_count: 5
  slug: prefect-frequency-sla
- name: FreshnessSla
  property_count: 7
  slug: prefect-freshness-sla
- name: GlobalConcurrencyLimitResponse
  property_count: 8
  slug: prefect-global-concurrency-limit-response
- name: GroupedMetricQuery
  property_count: 8
  slug: prefect-grouped-metric-query-input
- name: GroupedMetricResponse
  property_count: 3
  slug: prefect-grouped-metric-response
- name: InvitationCreate
  property_count: 2
  slug: prefect-invitation-create
- name: InvitationReadResponse
  property_count: 8
  slug: prefect-invitation-read-response
- name: LatenessSla
  property_count: 5
  slug: prefect-lateness-sla
- name: LogCreate
  property_count: 7
  slug: prefect-log-create
- name: Log
  property_count: 10
  slug: prefect-log
- name: MarvinResult
  property_count: 2
  slug: prefect-marvin-result
- name: MaterializationEvent
  property_count: 14
  slug: prefect-materialization-event
- name: MeReadResponse
  property_count: 8
  slug: prefect-me-read-response
- name: MinimalFlowRun
  property_count: 38
  slug: prefect-minimal-flow-run
- name: ObjectActorAccess
  property_count: 4
  slug: prefect-object-actor-access
- name: ObservedLogger
  property_count: 4
  slug: prefect-observed-logger
- name: ObservedState
  property_count: 4
  slug: prefect-observed-state
- name: ObservedTag
  property_count: 2
  slug: prefect-observed-tag
- name: PublicationCreate
  property_count: 3
  slug: prefect-publication-create
- name: PublicationPage
  property_count: 2
  slug: prefect-publication-page
- name: PublicationResponse
  property_count: 10
  slug: prefect-publication-response
- name: PublicationSubscriberPage
  property_count: 2
  slug: prefect-publication-subscriber-page
- name: PublicationUpdate
  property_count: 4
  slug: prefect-publication-update
- name: RateLimitGroupedUsageResponse
  property_count: 6
  slug: prefect-rate-limit-grouped-usage-response
- name: RateLimitStatusResponse
  property_count: 1
  slug: prefect-rate-limit-status-response
- name: RateLimitUsageResponse
  property_count: 5
  slug: prefect-rate-limit-usage-response
- name: ReferenceEvent
  property_count: 11
  slug: prefect-reference-event
- name: RelatedResourcePage
  property_count: 3
  slug: prefect-related-resource-page
- name: ResourcePage
  property_count: 3
  slug: prefect-resource-page
- name: SavedSearchCreate
  property_count: 2
  slug: prefect-saved-search-create
- name: SavedSearch
  property_count: 5
  slug: prefect-saved-search
- name: ServiceLevelAgreement
  property_count: 17
  slug: prefect-service-level-agreement
- name: SimpleFlowRun
  property_count: 5
  slug: prefect-simple-flow-run
- name: SimpleNextFlowRun
  property_count: 6
  slug: prefect-simple-next-flow-run
- name: SpanIdentifierResponse
  property_count: 2
  slug: prefect-span-identifier-response
- name: SpanResponse
  property_count: 18
  slug: prefect-span-response
- name: SpansResponse
  property_count: 3
  slug: prefect-spans-response
- name: State
  property_count: 7
  slug: prefect-state
- name: SubscriptionCreate
  property_count: 4
  slug: prefect-subscription-create
- name: SubscriptionPage
  property_count: 2
  slug: prefect-subscription-page
- name: SubscriptionResponse
  property_count: 12
  slug: prefect-subscription-response
- name: SubscriptionUpdate
  property_count: 4
  slug: prefect-subscription-update
- name: TaskRunCreate
  property_count: 13
  slug: prefect-task-run-create
- name: TaskRun
  property_count: 27
  slug: prefect-task-run
- name: TaskWorkerResponse
  property_count: 3
  slug: prefect-task-worker-response
- name: TeamCreate
  property_count: 2
  slug: prefect-team-create
- name: TeamResponse
  property_count: 9
  slug: prefect-team-response
- name: TeamUpdate
  property_count: 3
  slug: prefect-team-update
- name: TimeToCompletionSla
  property_count: 5
  slug: prefect-time-to-completion-sla
- name: TimeseriesMetricQuery
  property_count: 7
  slug: prefect-timeseries-metric-query-input
- name: TimeseriesMetricResponse
  property_count: 4
  slug: prefect-timeseries-metric-response
- name: UsageLimitsResponse
  property_count: 14
  slug: prefect-usage-limits-response
- name: UserAccountResponse
  property_count: 8
  slug: prefect-user-account-response
- name: UserOrganizationResponse
  property_count: 5
  slug: prefect-user-organization-response
- name: UserPinCreate
  property_count: 2
  slug: prefect-user-pin-create
- name: UserPin
  property_count: 7
  slug: prefect-user-pin
- name: User
  property_count: 15
  slug: prefect-user
- name: UserSessionResponse
  property_count: 9
  slug: prefect-user-session-response
- name: UserUpdate
  property_count: 9
  slug: prefect-user-update
- name: UserWorkspaceResponse
  property_count: 7
  slug: prefect-user-workspace-response
- name: VariableCreate
  property_count: 3
  slug: prefect-variable-create
- name: Variable
  property_count: 6
  slug: prefect-variable
- name: VariableUpdate
  property_count: 3
  slug: prefect-variable-update
- name: WebhookCreate
  property_count: 5
  slug: prefect-webhook-create
- name: WebhookPartialUpdate
  property_count: 1
  slug: prefect-webhook-partial-update
- name: WebhookRead
  property_count: 12
  slug: prefect-webhook-read
- name: Webhook
  property_count: 11
  slug: prefect-webhook
- name: WebhookUpdate
  property_count: 5
  slug: prefect-webhook-update
- name: WorkOSIntegrationResponse
  property_count: 3
  slug: prefect-work-osintegration-response
- name: WorkPoolCreate
  property_count: 7
  slug: prefect-work-pool-create
- name: WorkPoolResponse
  property_count: 18
  slug: prefect-work-pool-response
- name: WorkQueueConcurrencyStatusPage
  property_count: 7
  slug: prefect-work-queue-concurrency-status-page
- name: WorkQueueCreate
  property_count: 6
  slug: prefect-work-queue-create
- name: WorkQueueResponse
  property_count: 17
  slug: prefect-work-queue-response
- name: WorkQueue
  property_count: 15
  slug: prefect-work-queue
- name: WorkQueueStatusDetail
  property_count: 4
  slug: prefect-work-queue-status-detail
- name: WorkQueueUpdate
  property_count: 7
  slug: prefect-work-queue-update
- name: Worker
  property_count: 11
  slug: prefect-worker
- name: WorkspaceBotAccessCreate
  property_count: 2
  slug: prefect-workspace-bot-access-create
- name: WorkspaceBotAccessResponse
  property_count: 8
  slug: prefect-workspace-bot-access-response
- name: WorkspaceCreate
  property_count: 3
  slug: prefect-workspace-create
- name: WorkspaceInvitationCreate
  property_count: 1
  slug: prefect-workspace-invitation-create
- name: WorkspaceInvitationReadResponse
  property_count: 10
  slug: prefect-workspace-invitation-read-response
- name: WorkspaceManagedAutomationsResponse
  property_count: 4
  slug: prefect-workspace-managed-automations-response
- name: WorkspaceRateLimitAllocation
  property_count: 6
  slug: prefect-workspace-rate-limit-allocation
- name: WorkspaceRateLimitAllocationsUpsert
  property_count: 1
  slug: prefect-workspace-rate-limit-allocations-upsert
- name: WorkspaceRoleCreate
  property_count: 4
  slug: prefect-workspace-role-create
- name: WorkspaceRole
  property_count: 9
  slug: prefect-workspace-role
- name: WorkspaceRoleUpdate
  property_count: 4
  slug: prefect-workspace-role-update
- name: Workspace
  property_count: 9
  slug: prefect-workspace
- name: WorkspaceScope
  property_count: 5
  slug: prefect-workspace-scope
- name: WorkspaceSettings
  property_count: 2
  slug: prefect-workspace-settings
- name: WorkspaceSettingsUpdate
  property_count: 2
  slug: prefect-workspace-settings-update
- name: WorkspaceTeamAccessCreate
  property_count: 2
  slug: prefect-workspace-team-access-create
- name: WorkspaceTeamAccessResponse
  property_count: 7
  slug: prefect-workspace-team-access-response
- name: WorkspaceTeamAccess
  property_count: 6
  slug: prefect-workspace-team-access
- name: WorkspaceUpdate
  property_count: 4
  slug: prefect-workspace-update
- name: WorkspaceUsageResponse
  property_count: 8
  slug: prefect-workspace-usage-response
- name: WorkspaceUserAccessCreate
  property_count: 2
  slug: prefect-workspace-user-access-create
- name: WorkspaceUserAccessResponse
  property_count: 11
  slug: prefect-workspace-user-access-response
jsonld:
- class_count: 120
  name: Prefect Context
  property_count: 168
  slug: prefect-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at docs.prefect.io over HTTP; 3 tools listed.
  name: Prefect MCP Server
  slug: prefect
modified: '2026-05-30'
name: Prefect
nav: Providers
network: true
overview: 'Prefect publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 66 APIs, including Account Billing API, Account Images API, Account Memberships API, and 63 more. Tagged areas include Automation, Data Pipeline, Orchestration, Python, and Workflows.


  The Prefect catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Prefect''s developer surface includes documentation, API reference, developer portal, getting-started guide, engineering blog, pricing, signup flow, and 56 more developer resources.'
plans:
- name: Prefect Plans Pricing
  plan_count: 4
  slug: prefect-plans-pricing
- name: Prefect Price Estimates
  plan_count: 0
  slug: prefect-price-estimates
random_paper: 25
rate_limits:
- limit_count: 2
  name: Prefect Rate Limits
  slug: prefect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Prefect API Rules
  rule_count: 44
  severity_counts:
    error: 23
    hint: 0
    info: 3
    warn: 18
  slug: prefect-rules
score:
  band: exemplar
  composite: 75.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: base
      contribution: 3.37
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 66.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.01
  coverage:
    artifact_dirs: 47
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 64.5
    discoverability: 66.7
    operational_transparency: 73.8
  open_source:
    applies: true
    score: 100.0
  previous_composite: 75.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 64
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/prefect/prefect-2026-06-20T192044.png
security:
- kind: domain-security
  name: Prefect Domain Security
  slug: prefect-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Prefect Trust Center
  slug: prefect-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 5
skills:
- name: prefect-create-and-read-account-events
  slug: prefect-create-and-read-account-events
  url: https://artifacts.apis.io/prefect/skills/prefect-create-and-read-account-events.md
- name: prefect-create-and-read-bot
  slug: prefect-create-and-read-bot
  url: https://artifacts.apis.io/prefect/skills/prefect-create-and-read-bot.md
- name: prefect-list-and-read-asset
  slug: prefect-list-and-read-asset
  url: https://artifacts.apis.io/prefect/skills/prefect-list-and-read-asset.md
- name: prefect-update-account-settings
  slug: prefect-update-account-settings
  url: https://artifacts.apis.io/prefect/skills/prefect-update-account-settings.md
- name: prefect-webhook-create-read-delete
  slug: prefect-webhook-create-read-delete
  url: https://artifacts.apis.io/prefect/skills/prefect-webhook-create-read-delete.md
slug: prefect
tags:
- Automation
- Data Pipeline
- Orchestration
- Python
- Workflows
website: https://www.prefect.io/
---
