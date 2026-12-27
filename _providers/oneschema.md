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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 91
  human_in_the_loop: 0
  name: Oneschema Agentic Access
  operation_count: 156
  slug: oneschema-agentic-access
  summary_line: 156 operations · 91 acting
api_count: 14
apis:
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Manage AWS Secrets Manager account connections
  name: Oneschema AWS Secrets Manager Accounts API
  phrasing_intents:
  - id: create-aws-secrets-manager-account
    intent: Create an AWS Secrets Manager account connection
    question: How do I connect OneSchema to an AWS account that holds secrets?
  - id: list-aws-secrets-manager-accounts
    intent: List AWS Secrets Manager account connections
    question: Which AWS Secrets Manager account connections exist for my organization?
  - id: delete-aws-secrets-manager-account
    intent: Delete an AWS Secrets Manager account connection
    question: How do I remove an AWS Secrets Manager account connection?
  - id: get-aws-secrets-manager-account
    intent: Get an AWS Secrets Manager account connection
    question: What role ARN and external ID does a particular AWS Secrets Manager connection use?
  - id: update-aws-secrets-manager-account
    intent: Update an AWS Secrets Manager account connection
    question: Can I rotate the IAM role ARN on an existing AWS Secrets Manager connection?
  - id: test-aws-secrets-manager-account
    intent: Test an AWS Secrets Manager connection
    question: Can I verify that OneSchema can retrieve a secret from an AWS account?
  phrasing_ops: 6
  slug: oneschema-aws-secrets-manager-accounts-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Manage secret references within AWS Secrets Manager accounts
  name: Oneschema AWS Secrets Manager Secrets API
  phrasing_intents:
  - id: create-aws-secrets-manager-secret
    intent: Create a managed secret reference
    question: How do I reference an existing AWS Secrets Manager secret in OneSchema?
  - id: list-aws-secrets-manager-account-secrets
    intent: List managed secrets for an account
    question: Which AWS Secrets Manager secrets are managed for one account?
  - id: delete-aws-secrets-manager-secret
    intent: Delete a managed secret
    question: How do I remove a managed secret reference?
  - id: get-aws-secrets-manager-secret
    intent: Get a managed secret
    question: What does a particular managed secret reference point to?
  - id: update-aws-secrets-manager-secret
    intent: Update a managed secret
    question: Can I change the description or region of an existing managed secret?
  - id: list-aws-secrets-manager-secrets
    intent: List all managed secrets
    question: Which managed secrets exist across my whole organization?
  phrasing_ops: 6
  slug: oneschema-aws-secrets-manager-secrets-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Manage Azure Key Vault account connections
  name: Oneschema Azure Key Vault Accounts API
  phrasing_intents:
  - id: create-azure-key-vault-account
    intent: Connect an Azure Key Vault account
    question: How do I connect a new Azure Key Vault so secrets can be referenced?
  - id: list-azure-key-vault-accounts
    intent: List Azure Key Vault account connections
    question: Which Azure Key Vault connections are configured for my organization?
  - id: delete-azure-key-vault-account
    intent: Delete an Azure Key Vault account connection
    question: Can I delete a Key Vault connection that still has managed secrets?
  - id: get-azure-key-vault-account
    intent: Get an Azure Key Vault account connection
    question: What tenant ID and client ID are configured on a Key Vault connection?
  - id: update-azure-key-vault-account
    intent: Update an Azure Key Vault account connection
    question: Can I rotate the client secret on an existing Key Vault connection?
  - id: test-azure-key-vault-account
    intent: Test an Azure Key Vault connection
    question: Can I verify that a Key Vault connection can actually fetch a secret?
  phrasing_ops: 6
  slug: oneschema-azure-key-vault-accounts-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Manage secret references within Azure Key Vault accounts
  name: Oneschema Azure Key Vault Secrets API
  phrasing_intents:
  - id: create-azure-key-vault-secret
    intent: Register a managed secret from a vault
    question: How do I register a secret from my Azure Key Vault as a managed secret?
  - id: list-azure-key-vault-account-secrets
    intent: List managed secrets in an account
    question: Which managed secrets are registered in one of my Azure Key Vault accounts?
  - id: delete-azure-key-vault-secret
    intent: Delete a managed secret
    question: How do I remove a managed secret I no longer use?
  - id: get-azure-key-vault-secret
    intent: Get a managed secret
    question: What vault and version does a managed secret point to?
  - id: update-azure-key-vault-secret
    intent: Update a managed secret
    question: Can I change the vault URL a managed secret points to?
  - id: list-azure-key-vault-secrets
    intent: List all managed secrets across accounts
    question: Which managed secrets exist across my whole organization?
  phrasing_ops: 6
  slug: oneschema-azure-key-vault-secrets-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Legacy Code Hook operations
  name: Oneschema Code Hooks (Legacy) API
  phrasing_intents:
  - id: create-post-mapping-code-hook
    intent: Create a post-mapping code hook
    question: How do I run custom code after a column mapping is applied?
  - id: create-post-upload-code-hook
    intent: Create a post-upload code hook
    question: How do I run code after a file is uploaded?
  - id: create-validation-code-hook
    intent: Create a validation code hook
    question: How do I validate data against a custom rule before it's processed?
  - id: delete-post-mapping-code-hook
    intent: Delete a post-mapping code hook
    question: How do I remove a post-mapping hook?
  - id: get-post-mapping-code-hook
    intent: Get a post-mapping code hook
    question: What code runs after a column mapping?
  - id: delete-post-upload-code-hook
    intent: Delete a post-upload code hook
    question: How do I remove a post-upload hook?
  - id: get-post-upload-hook
    intent: Get a post-upload code hook
    question: What code runs after a file upload?
  - id: delete-validation-code-hook
    intent: Delete a validation code hook
    question: How do I remove a validation hook?
  phrasing_ops: 9
  slug: oneschema-code-hooks-legacy-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Event webhook operations
  name: Oneschema Event Webhooks API
  phrasing_intents:
  - id: create-event-webhook
    intent: Create an event webhook
    question: How do I get notified by webhook when a record is processed?
  - id: list-event-webhooks
    intent: List event webhooks
    question: Which webhooks are set up to notify my systems about OneSchema events?
  - id: delete-event-webhook
    intent: Delete an event webhook
    question: How do I remove a webhook I no longer need?
  - id: get-event-webhook
    intent: Get an event webhook
    question: What URL and events does a particular webhook send to?
  - id: update-event-webhook
    intent: Update an event webhook
    question: How do I change the URL of an existing webhook?
  phrasing_ops: 5
  slug: oneschema-event-webhooks-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: FileFeed Folder operations
  name: Oneschema FileFeed Folders API
  phrasing_intents:
  - id: create-file-feed-folder
    intent: Create a FileFeed folder
    question: How do I create a folder to organize my file feeds?
  - id: get-file-feed-folders
    intent: List FileFeed folders
    question: Which folders hold my file feeds?
  - id: delete-file-feed-folder
    intent: Delete a FileFeed folder
    question: How do I delete a folder that holds file feeds?
  - id: get-file-feed-folder
    intent: Get a FileFeed folder
    question: What are the details of one FileFeed folder?
  - id: update-file-feed-folder
    intent: Update a FileFeed folder
    question: Can I rename or redescribe an existing FileFeed folder?
  phrasing_ops: 5
  slug: oneschema-filefeed-folders-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Saved column mappings for FileFeeds
  name: Oneschema FileFeed Mappings API
  phrasing_intents:
  - id: get-file-feed-saved-mappings
    intent: List a FileFeed's saved mappings
    question: What saved mappings are configured for a FileFeed?
  - id: update-file-feed-saved-mappings
    intent: Replace a FileFeed's saved mappings
    question: How do I change the column mappings a FileFeed uses?
  phrasing_ops: 2
  slug: oneschema-filefeed-mappings-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: FileFeeds operations
  name: Oneschema FileFeeds API
  phrasing_intents:
  - id: create-file-feed
    intent: Create a file ingestion feed
    question: How do I set up a new feed that pulls files automatically on a schedule?
  - id: get-file-feeds
    intent: List file ingestion feeds
    question: Which file ingestion feeds exist in my organization?
  - id: delete-file-feed
    intent: Delete a file ingestion feed
    question: How do I remove a file feed I no longer need?
  - id: get-file-feed
    intent: Get a file ingestion feed
    question: What sources and destinations does a particular file feed use?
  - id: update-file-feed
    intent: Update a file ingestion feed
    question: Can I pause or reactivate an existing file feed?
  - id: duplicate-file-feed
    intent: Duplicate a file ingestion feed
    question: Can I copy an existing file feed to a new folder?
  phrasing_ops: 6
  slug: oneschema-filefeeds-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: FileFeeds Embed Sessions operations
  name: Oneschema FileFeeds Embed Sessions API
  phrasing_intents:
  - id: create-file-feed-embed-session
    intent: Start an embed session for a FileFeed
    question: How do I open an embed session to edit a FileFeed's transforms?
  - id: upload-file-to-embed-session
    intent: Upload a sample file to a FileFeed embed session
    question: How do I upload a sample file to an open FileFeed edit session?
  phrasing_ops: 2
  slug: oneschema-filefeeds-embed-sessions-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: FileFeeds Imports operations
  name: Oneschema FileFeeds Imports API
  phrasing_intents:
  - id: create-file-feed-import
    intent: Import a file into a file feed
    question: How do I load a file into a file feed?
  - id: get-file-feed-imports
    intent: List imports for a file feed
    question: Which files have been imported into a file feed so far?
  - id: delete-file-feed-import
    intent: Delete a file feed import
    question: Can I remove a failed import from a file feed?
  - id: get-file-feed-import
    intent: Get a file feed import
    question: What is the status of one import in a file feed?
  - id: generate-file-feed-import-error-details
    intent: Download a CSV of import errors
    question: How do I get a CSV of every row error in a file feed import?
  - id: get-import-download-url
    intent: Get a download link for a successful import
    question: Where do I download the file a successful import produced?
  - id: imported-rows
    intent: Get the rows a successful import produced
    question: What rows did a successful file feed import actually load?
  - id: retry-file-feed-import
    intent: Retry a failed file feed import
    question: How do I retry a file feed import that failed?
  phrasing_ops: 8
  slug: oneschema-filefeeds-imports-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Headless Importer operations
  name: Oneschema Headless Importer API
  phrasing_intents:
  - id: create-embed
    intent: Create an Importer embed session
    question: How do I start an Importer session for my spreadsheet?
  - id: import-embed-file
    intent: Import an uploaded file into an embed
    question: How do I import an uploaded file into a Headless Importer embed?
  - id: set-column-mapping-on-an-embed-file
    intent: Map columns in an embed file
    question: How do I map spreadsheet columns to my schema fields?
  - id: set-header-row-on-an-embed-file
    intent: Set the header row in an embed file
    question: How do I mark the header row of a spreadsheet in an embed?
  - id: upload-a-csv-or-excel-file
    intent: Upload a CSV or Excel file to an embed
    question: How do I upload a spreadsheet to start an Importer session?
  phrasing_ops: 5
  slug: oneschema-headless-importer-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Importer Embed Event operations
  name: Oneschema Importer Embed Events API
  phrasing_intents:
  - id: get-embed-event-file-url
    intent: Get a file URL for an embed event
    question: How do I download the file an embed event processed?
  - id: get-embed-event
    intent: Get one event from an embed session
    question: What happened in a single event of an embed session?
  - id: get-embed-events
    intent: List events for an embed session
    question: Which events happened during an embed session?
  phrasing_ops: 3
  slug: oneschema-importer-embed-events-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Importer Embed operations
  name: Oneschema Importer Embeds API
  phrasing_intents:
  - id: get-embeds
    intent: List Importer embed sessions
    question: Which Importer embed sessions has my organization run?
  - id: delete-embed
    intent: Delete an Importer embed session
    question: How do I delete an Importer embed session?
  - id: get-embed
    intent: Get an Importer embed session
    question: What are the details of one Importer embed session?
  - id: get-error-summary-for-an-embed-file
    intent: Get an error summary for an embed file
    question: Which rows in my uploaded file failed validation?
  - id: get-imported-file-url-for-an-embed
    intent: Get a URL to the imported file
    question: Where can I download the file that was imported by an embed?
  - id: get-imported-rows-for-embed
    intent: Get rows imported by an embed
    question: What data did an Importer embed actually import?
  - id: get-uploaded-file-url-for-an-embed
    intent: Get a URL to the uploaded file
    question: Where is the original file I uploaded to an Importer embed?
  phrasing_ops: 7
  slug: oneschema-importer-embeds-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Importer Webhook operations
  name: Oneschema Importer Webhooks API
  phrasing_intents:
  - id: create-importer-webhook
    intent: Create an importer webhook
    question: How do I get validated data pushed to my own URL?
  - id: list-importer-webhooks
    intent: List import webhooks
    question: Which webhooks are set up to push validated data into my database?
  - id: delete-importer-webhook
    intent: Delete an importer webhook
    question: How do I stop the importer from pushing data to a webhook?
  - id: get-importer-webhook
    intent: Get an importer webhook
    question: What URL and type does a specific importer webhook use?
  - id: update-importer-webhook
    intent: Update an importer webhook
    question: Can I change the URL an importer webhook posts to?
  phrasing_ops: 5
  slug: oneschema-importer-webhooks-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Read-only MCP operations for API specs and product guides
  name: Oneschema MCP Server API
  phrasing_intents:
  - id: send-mcp-json-rpc
    intent: Send an MCP JSON-RPC request
    question: How do I call an MCP tool or read a resource over JSON-RPC?
  phrasing_ops: 1
  slug: oneschema-mcp-server-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Manage immutable commit snapshots of a Multi FileFeed's transforms. Commits are created by sending a transforms payload. The endpoint atomically replaces the HEAD and creates an immutable snapshot. Im
  name: Oneschema Multi FileFeed Commits API
  phrasing_intents:
  - id: create-multi-file-feed-commit
    intent: Commit a Multi FileFeed transform snapshot
    question: How do I save my Multi FileFeed transforms as a new commit?
  - id: list-multi-file-feed-commits
    intent: List a Multi FileFeed's commits
    question: What commits exist in my Multi FileFeed?
  - id: get-multi-file-feed-commit
    intent: Get a Multi FileFeed commit's transforms
    question: What transforms were in a particular Multi FileFeed commit?
  - id: revert-multi-file-feed-commit
    intent: Revert a Multi FileFeed to a commit
    question: How do I roll back a Multi FileFeed to an earlier commit?
  phrasing_ops: 4
  slug: oneschema-multi-filefeed-commits-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Multi FileFeed Folder operations
  name: Oneschema Multi FileFeed Folders API
  phrasing_intents:
  - id: create-multi-file-feed-folder
    intent: Create a Multi FileFeed folder
    question: How do I create a folder to organize my Multi FileFeeds?
  - id: list-multi-file-feed-folders
    intent: List Multi FileFeed folders
    question: Which folders contain my Multi FileFeeds?
  - id: delete-multi-file-feed-folder
    intent: Delete a Multi FileFeed folder
    question: How do I delete a folder that contains Multi FileFeeds?
  - id: get-multi-file-feed-folder
    intent: Get a Multi FileFeed folder
    question: What are the details of one Multi FileFeed folder?
  - id: update-multi-file-feed-folder
    intent: Update a Multi FileFeed folder
    question: Can I rename or move an existing Multi FileFeed folder?
  phrasing_ops: 5
  slug: oneschema-multi-filefeed-folders-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: 'Multi FileFeed Imports operations. NOTE: These endpoints are served under the `/v0/multi-file-feeds/` path prefix. The legacy `/v0/workflows/` prefix is still supported for backward compatibility but '
  name: Oneschema Multi FileFeed Imports API
  phrasing_intents:
  - id: create-direct-upload-multi-file-feed-import-file
    intent: Create a direct upload for a Multi FileFeed import
    question: How do I upload a file to a Multi FileFeed import through a presigned URL?
  - id: create-multi-file-feed-import
    intent: Create a Multi FileFeed import
    question: How do I start a new Multi FileFeed import?
  - id: list-multi-file-feed-imports
    intent: List Multi FileFeed imports
    question: What imports have been run on a Multi FileFeed recently?
  - id: get-multi-file-feed-import-errors
    intent: Get errors from a completed Multi FileFeed import
    question: Why did my Multi FileFeed import fail, and how do I see the node errors?
  - id: get-multi-file-feed-import-file-download-url
    intent: Get a download URL for an imported file
    question: How do I download a file that was imported into a Multi FileFeed import?
  - id: get-multi-file-feed-import-files
    intent: List files imported into a Multi FileFeed import
    question: Which files were imported into a Multi FileFeed import?
  - id: get-multi-file-feed-import
    intent: Get a Multi FileFeed import
    question: What is the status of a Multi FileFeed import?
  - id: submit-direct-upload-multi-file-feed-import-file
    intent: Submit a direct upload for a Multi FileFeed import
    question: How do I finalize a file I uploaded directly to a Multi FileFeed import?
  phrasing_ops: 11
  slug: oneschema-multi-filefeed-imports-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Manage the transforms (flowgraph nodes) of a Multi FileFeed. The HEAD is the mutable, editable version of the flowgraph. Commits are immutable snapshots of the HEAD at a point in time. Imports run aga
  name: Oneschema Multi FileFeed Transforms API
  phrasing_intents:
  - id: get-multi-file-feed-head
    intent: Get the draft flowgraph state of a Multi FileFeed
    question: Is the Multi FileFeed's flowgraph currently dirty, and what does its HEAD state look like?
  - id: get-multi-file-feed-transforms-history
    intent: List a Multi FileFeed's transform commits
    question: Who committed changes to my Multi FileFeed workflow and when?
  - id: get-multi-file-feed-transforms
    intent: Get the current transform flowgraph
    question: What does the current flowgraph of my Multi FileFeed look like?
  - id: patch-multi-file-feed-transforms
    intent: Replace a Multi FileFeed's flowgraph
    question: How do I replace the whole transform workflow of a Multi FileFeed?
  phrasing_ops: 4
  slug: oneschema-multi-filefeed-transforms-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Multi FileFeed operations
  name: Oneschema Multi FileFeeds API
  phrasing_intents:
  - id: create-multi-file-feed
    intent: Create a Multi FileFeed
    question: How do I create a Multi FileFeed from a set of templates?
  - id: list-multi-file-feeds
    intent: List Multi FileFeeds
    question: Which Multi FileFeeds exist in my organization?
  - id: delete-multi-file-feed
    intent: Delete a Multi FileFeed
    question: How do I permanently delete a Multi FileFeed?
  - id: get-multi-file-feed
    intent: Get a Multi FileFeed
    question: What source and destination does a Multi FileFeed use?
  - id: update-multi-file-feed
    intent: Update a Multi FileFeed
    question: Can I change the source or destination of an existing Multi FileFeed?
  - id: duplicate-multi-file-feed
    intent: Duplicate a Multi FileFeed
    question: Can I duplicate a Multi FileFeed so I can run user imports right away?
  phrasing_ops: 6
  slug: oneschema-multi-filefeeds-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: S3 Accounts connected to OneSchema
  name: Oneschema S3 Accounts API
  phrasing_intents:
  - id: create-s3-account
    intent: Connect an S3 account with an IAM role
    question: How do I connect an S3 account to OneSchema using an IAM role ARN?
  - id: list-s3-accounts
    intent: List S3 accounts connected to the org
    question: Which S3 accounts are connected to my organization?
  - id: delete-s3-account
    intent: Delete an S3 account
    question: How do I disconnect an S3 account from the organization?
  - id: get-s3-account
    intent: Get an S3 account
    question: What role ARN and external ID does a specific S3 account use?
  phrasing_ops: 4
  slug: oneschema-s3-accounts-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: SFTP Accounts
  name: Oneschema SFTP Accounts API
  phrasing_intents:
  - id: create-sftp-account
    intent: Create an SFTP account
    question: How do I add an SFTP account for a file feed source?
  - id: list-sftp-accounts
    intent: List SFTP accounts
    question: Which SFTP accounts are configured for my organization?
  - id: delete-sftp-account
    intent: Delete an SFTP account
    question: How do I remove an SFTP account?
  - id: get-sftp-account
    intent: Get an SFTP account
    question: How do I view one SFTP account's settings?
  phrasing_ops: 4
  slug: oneschema-sftp-accounts-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Sheets operations
  name: Oneschema Sheets API
  phrasing_intents:
  - id: delete-sheet
    intent: Delete a sheet
    question: How do I delete a sheet?
  - id: get-sheet
    intent: Get a sheet
    question: How do I look up a sheet by its ID?
  - id: update-sheet
    intent: Rename or tag a sheet
    question: Can I rename a sheet or set custom metadata on it?
  - id: export-file-async
    intent: Export a sheet asynchronously
    question: How do I export a sheet to CSV or Excel in the background?
  - id: export-file-csv
    intent: Export a sheet as a CSV file
    question: How do I download a sheet as a CSV file?
  - id: export-file-excel
    intent: Export a sheet as an Excel file
    question: How do I download a sheet as an Excel file?
  - id: export-file-json
    intent: Export a sheet as a JSON file
    question: How do I export a sheet as JSON?
  - id: export-file-jsonlines
    intent: Export a sheet as JSONL
    question: How do I export a sheet as a JSONL file?
  phrasing_ops: 16
  slug: oneschema-sheets-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Template Hooks operations
  name: Oneschema Template Hooks API
  phrasing_intents:
  - id: create-template-hook
    intent: Create a template hook
    question: How do I add a new template hook?
  - id: get-template-hooks
    intent: List template hooks
    question: Which template hooks exist in my organization?
  - id: delete-template-hook
    intent: Delete a template hook
    question: How do I remove a template hook?
  - id: get-template-hook
    intent: Get a template hook
    question: What does a specific template hook contain?
  - id: update-template-hook
    intent: Update a template hook
    question: How do I change an existing template hook?
  phrasing_ops: 5
  slug: oneschema-template-hooks-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Template operations
  name: Oneschema Templates API
  phrasing_intents:
  - id: delete-template-sample-file
    intent: Clear a template's custom sample file
    question: Can I stop showing a custom sample file and go back to the auto-generated one?
  - id: get-template-sample-file
    intent: Download a template's sample file
    question: Can I download the sample file users see when importing data?
  - id: upload-template-sample-file
    intent: Upload a custom sample file for a template
    question: How do I give users a custom Excel or CSV sample file?
  - id: delete-template
    intent: Delete a template
    question: How do I delete a template?
  - id: export-template
    intent: Export a template as JSON
    question: Can I export a template's schema and validation rules as JSON?
  - id: update-template
    intent: Update a template's schema and validation rules
    question: How do I change the columns or validation hooks on an existing template?
  - id: get-templates
    intent: List organization templates
    question: Which templates exist in my organization?
  - id: import-template
    intent: Import a template from JSON
    question: How do I import a new template from JSON?
  phrasing_ops: 9
  slug: oneschema-templates-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Sheet operations within Workspaces
  name: Oneschema Workspace Sheets API
  phrasing_intents:
  - id: assign-sheet-template
    intent: Assign or unassign a template on a sheet
    question: How do I apply a template to a sheet in a workspace?
  phrasing_ops: 1
  slug: oneschema-workspace-sheets-api
- baseURL: https://api.oneschema.co
  baseurl_source: declared
  description: Workspace operations
  name: Oneschema Workspaces API
  phrasing_intents:
  - id: create-workspace
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: list-workspaces
    intent: List workspaces
    question: Which workspaces do I have access to?
  - id: delete-workspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: get-workspace
    intent: Get a workspace and its sheets
    question: What sheets are in a given workspace?
  - id: update-workspace
    intent: Rename or move a workspace
    question: How do I rename a workspace?
  phrasing_ops: 5
  slug: oneschema-workspaces-api
artifact_total: 98
asyncapis:
- description: ''
  name: Oneschema Webhooks
  slug: oneschema-webhooks
collections:
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts API
  slug: postman-oneschema-aws-secrets-manager-accounts-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts AWS Secrets Manager Secrets API
  slug: postman-oneschema-aws-secrets-manager-secrets-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Azure Key Vault Accounts API
  slug: postman-oneschema-azure-key-vault-accounts-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Azure Key Vault Secrets API
  slug: postman-oneschema-azure-key-vault-secrets-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Code Hooks (Legacy) API
  slug: postman-oneschema-code-hooks-legacy-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Event Webhooks API
  slug: postman-oneschema-event-webhooks-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeed Folders API
  slug: postman-oneschema-filefeed-folders-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeed Mappings API
  slug: postman-oneschema-filefeed-mappings-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeeds API
  slug: postman-oneschema-filefeeds-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeeds Embed Sessions API
  slug: postman-oneschema-filefeeds-embed-sessions-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeeds Imports API
  slug: postman-oneschema-filefeeds-imports-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Headless Importer API
  slug: postman-oneschema-headless-importer-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Importer Embed Events API
  slug: postman-oneschema-importer-embed-events-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Importer Embeds API
  slug: postman-oneschema-importer-embeds-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Importer Webhooks API
  slug: postman-oneschema-importer-webhooks-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts MCP Server API
  slug: postman-oneschema-mcp-server-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeed Commits API
  slug: postman-oneschema-multi-filefeed-commits-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeed Folders API
  slug: postman-oneschema-multi-filefeed-folders-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeed Imports API
  slug: postman-oneschema-multi-filefeed-imports-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeed Transforms API
  slug: postman-oneschema-multi-filefeed-transforms-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeeds API
  slug: postman-oneschema-multi-filefeeds-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts S3 Accounts API
  slug: postman-oneschema-s3-accounts-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts SFTP Accounts API
  slug: postman-oneschema-sftp-accounts-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Sheets API
  slug: postman-oneschema-sheets-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Template Hooks API
  slug: postman-oneschema-template-hooks-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Templates API
  slug: postman-oneschema-templates-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Workspace Sheets API
  slug: postman-oneschema-workspace-sheets-api
- collection_type: postman
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Workspaces API
  slug: postman-oneschema-workspaces-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts API
  slug: open-oneschema-aws-secrets-manager-accounts-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts AWS Secrets Manager Secrets API
  slug: open-oneschema-aws-secrets-manager-secrets-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Azure Key Vault Accounts API
  slug: open-oneschema-azure-key-vault-accounts-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Azure Key Vault Secrets API
  slug: open-oneschema-azure-key-vault-secrets-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Code Hooks (Legacy) API
  slug: open-oneschema-code-hooks-legacy-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Event Webhooks API
  slug: open-oneschema-event-webhooks-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeed Folders API
  slug: open-oneschema-filefeed-folders-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeed Mappings API
  slug: open-oneschema-filefeed-mappings-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeeds API
  slug: open-oneschema-filefeeds-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeeds Embed Sessions API
  slug: open-oneschema-filefeeds-embed-sessions-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts FileFeeds Imports API
  slug: open-oneschema-filefeeds-imports-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Headless Importer API
  slug: open-oneschema-headless-importer-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Importer Embed Events API
  slug: open-oneschema-importer-embed-events-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Importer Embeds API
  slug: open-oneschema-importer-embeds-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Importer Webhooks API
  slug: open-oneschema-importer-webhooks-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts MCP Server API
  slug: open-oneschema-mcp-server-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeed Commits API
  slug: open-oneschema-multi-filefeed-commits-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeed Folders API
  slug: open-oneschema-multi-filefeed-folders-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeed Imports API
  slug: open-oneschema-multi-filefeed-imports-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeed Transforms API
  slug: open-oneschema-multi-filefeed-transforms-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Multi FileFeeds API
  slug: open-oneschema-multi-filefeeds-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts S3 Accounts API
  slug: open-oneschema-s3-accounts-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts SFTP Accounts API
  slug: open-oneschema-sftp-accounts-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Sheets API
  slug: open-oneschema-sheets-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Template Hooks API
  slug: open-oneschema-template-hooks-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Templates API
  slug: open-oneschema-templates-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Workspace Sheets API
  slug: open-oneschema-workspace-sheets-api
- collection_type: open
  name: OneSchema AWS Secrets Manager AWS Secrets Manager Accounts Workspaces API
  slug: open-oneschema-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/oneschema/plans/oneschema-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oneschema-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.oneschema.co/
- group: other
  href: https://artifacts.apis.io/oneschema/capabilities/oneschema-capability-edges.yml
  title: Oneschema Business Capability Map
  type: CapabilityMap
  url: capabilities/oneschema-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/oneschema/overlays/oneschema-aws-secrets-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oneschema-aws-secrets-manager-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oneschema/overview
- group: auth
  href: https://artifacts.apis.io/oneschema/security/oneschema-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneschema-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/oneschema/agentic-access/oneschema-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oneschema-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oneschema/authentication/oneschema-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oneschema-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oneschema.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oneschema.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oneschema.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oneschema.co/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.oneschema.co/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@oneschema.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oneschema
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oneschema.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.oneschema.co/signup
- group: start
  title: ''
  type: Login
  url: https://app.oneschema.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oneschema.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oneschema.co/privacy-notice
- group: build
  href: https://artifacts.apis.io/oneschema/packages/oneschema-packages.yml
  title: ''
  type: Packages
  url: packages/oneschema-packages.yml
- group: build
  href: https://artifacts.apis.io/oneschema/packages/oneschema-packages.yml
  title: ''
  type: SDKs
  url: packages/oneschema-packages.yml
- group: agent
  href: https://artifacts.apis.io/oneschema/well-known/oneschema-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oneschema-well-known.yml
- group: auth
  href: https://artifacts.apis.io/oneschema/well-known/oneschema-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oneschema-security.txt
- group: agent
  href: https://artifacts.apis.io/oneschema/mcp/oneschema-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oneschema-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oneschema/llms/oneschema-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneschema-llms.txt
- group: design
  href: https://artifacts.apis.io/oneschema/conformance/oneschema-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oneschema-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.oneschema.co/security
- group: design
  href: https://artifacts.apis.io/oneschema/errors/oneschema-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oneschema-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oneschema/lifecycle/oneschema-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oneschema-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oneschema.co
- group: design
  href: https://artifacts.apis.io/oneschema/conventions/oneschema-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oneschema-conventions.yml
- group: operate
  href: https://artifacts.apis.io/oneschema/changelog/oneschema-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oneschema-changelog.yml
- group: design
  href: https://artifacts.apis.io/oneschema/components/oneschema-components.yml
  title: ''
  type: Components
  url: components/oneschema-components.yml
- group: design
  href: https://artifacts.apis.io/oneschema/data-model/oneschema-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oneschema-data-model.yml
- group: start
  href: https://artifacts.apis.io/oneschema/sandbox/oneschema-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/oneschema-sandbox.yml
- group: design
  href: https://artifacts.apis.io/oneschema/asyncapi/oneschema-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oneschema-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/oneschema/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/oneschema/security/oneschema-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oneschema-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oneschema.co/security
- group: auth
  href: https://artifacts.apis.io/oneschema/security/oneschema-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oneschema-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/oneschema/terms/oneschema-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oneschema-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oneschema/privacy/oneschema-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oneschema-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oneschema/compliance/oneschema-compliance.yml
  title: ''
  type: Attestations
  url: compliance/oneschema-compliance.yml
- group: other
  href: https://artifacts.apis.io/oneschema/eligibility/oneschema-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oneschema-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oneschema/data-license/oneschema-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oneschema-data-license.yml
created: '2026-07-17'
description: OneSchema is an embeddable data onboarding and file-import platform for developers. Its core Importer embeds a guided CSV and spreadsheet upload experience — file upload, header detection, AI-assisted column mapping, and row-level validation against reusable Templates — directly inside a customer-facing product, so end users import clean, schema-compliant data in minutes. Beyond the embedded Importer, OneSchema offers Multi FileFeeds for automating recurring, transformation-heavy file ingestion pipelines (SFTP, S3, Google Drive/Sheets, Salesforce, SQL sources; AI file and PDF transforms; validation and delivery), a REST API at api.oneschema.co for headless importer sessions, templates, sheets, webhooks and connections, first-party JavaScript/React/Angular/Vue SDKs, and a hosted MCP server for AI coding assistants.
finops:
- has_sources: true
  method: derived
  name: Oneschema Finops
  primary_unit: user
  service_category: ''
  slug: oneschema-finops
  template: false
image: https://cdn.prod.website-files.com/62902d243ad8aef519be0d3e/62902d243ad8ae4014be0e97_oneschema-256.png
layout: provider
mcp_servers:
- description: Hosted, read-only MCP server that gives AI coding assistants direct access to OneSchema API specifications and product guides.
  name: Oneschema MCP Server
  slug: oneschema
modified: '2026-07-20'
name: Oneschema
nav: Providers
network: true
overview: 'Oneschema publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including AWS Secrets Manager Accounts API, AWS Secrets Manager Secrets API, Azure Key Vault Accounts API, and 25 more. Tagged areas include Company, Data Onboarding, CSV Import, Data Validation, and File Processing.


  The Oneschema catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Oneschema''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 39 more developer resources.'
plans:
- name: Oneschema Plans Pricing
  plan_count: 7
  slug: oneschema-plans-pricing
- name: Oneschema Price Estimates
  plan_count: 0
  slug: oneschema-price-estimates
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Oneschema API Rules
  rule_count: 67
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 12
  slug: oneschema-rules
score:
  band: exemplar
  composite: 69.0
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
    base: 66.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.04
  coverage:
    artifact_dirs: 41
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 65.5
    developer_ergonomics: 72.7
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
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
screenshot: https://apis.io/screenshots/oneschema/oneschema-2026-08-07T190340.png
security:
- kind: authentication
  name: Oneschema Authentication
  slug: oneschema-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Oneschema Domain Security
  slug: oneschema-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oneschema Vulnerability Disclosure
  slug: oneschema-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Oneschema Trust Center
  slug: oneschema-trust-center
  summary_line: SOC 2 Type II, SOC 3, HIPAA, GDPR, CCPA
skill_count: 3
skills:
- name: Run a headless OneSchema import
  slug: oneschema-headless-import
  url: https://artifacts.apis.io/oneschema/skills/oneschema-headless-import.md
- name: Manage OneSchema templates
  slug: oneschema-manage-templates
  url: https://artifacts.apis.io/oneschema/skills/oneschema-manage-templates.md
- name: Automate a Multi FileFeed import
  slug: oneschema-multi-filefeed-import
  url: https://artifacts.apis.io/oneschema/skills/oneschema-multi-filefeed-import.md
slug: oneschema
tags:
- Company
- Data Onboarding
- CSV Import
- Data Validation
- File Processing
- ETL
- Data Integration
- Embeddable UI
- Spreadsheets
- Developer Tools
- AI Data Transformation
website: https://www.oneschema.co/
---
