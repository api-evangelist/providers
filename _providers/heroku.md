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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 154
  human_in_the_loop: 7
  name: Heroku Agentic Access
  operation_count: 336
  slug: heroku-agentic-access
  summary_line: 336 operations · 154 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: Heroku's remote MCP server (OAuth) at https://mcp.heroku.com/mcp and its stdio package @heroku/mcp-server, exposing app, add-on, dyno, pipeline and Postgres tools to AI agents.
  name: Heroku MCP Server
  slug: heroku-mcp-server
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Account management
  name: Heroku Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account information
    question: What name and email are on my Heroku account?
  - id: updateAccount
    intent: Update my account settings
    question: Can I change the name on my account?
  - id: accountDelete
    intent: Delete my account
    question: How do I permanently delete my Heroku account?
  - id: accountInfoByUser
    intent: Get an account by identity
    question: How do I look up an account when I only know its identity?
  - id: accountUpdateByUser
    intent: Update an account by identity
    question: Can I change the name on an account when I only know its identity?
  - id: accountDeleteByUser
    intent: Delete an account by identity
    question: Can I delete an account when I only have its identity?
  phrasing_ops: 6
  slug: heroku-account-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Add-on service management
  name: Heroku Add-ons API
  phrasing_intents:
  - id: listAddons
    intent: List add-ons on an app
    question: Which add-ons are attached to my app?
  - id: createAddon
    intent: Add an add-on to an app
    question: How do I attach a database add-on to my app?
  - id: getAddon
    intent: Get an add-on's details
    question: What plan and status does a specific add-on have?
  - id: deleteAddon
    intent: Remove an add-on from an app
    question: How do I detach a paid add-on from my app?
  phrasing_ops: 4
  slug: heroku-add-ons-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Application management
  name: Heroku Apps API
  phrasing_intents:
  - id: listApps
    intent: List my apps
    question: Which apps exist on my account?
  - id: createApp
    intent: Create an app
    question: How do I create a new app on Heroku?
  - id: getApp
    intent: Get an app's info
    question: What region and stack is my app on?
  - id: updateApp
    intent: Update an app
    question: How do I turn maintenance mode on for an app?
  - id: deleteApp
    intent: Delete an app
    question: How do I delete an app?
  phrasing_ops: 5
  slug: heroku-apps-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Build management
  name: Heroku Builds API
  phrasing_intents:
  - id: listBuilds
    intent: List an app's builds
    question: What builds have been run on my app?
  - id: createBuild
    intent: Build an app from source
    question: How do I trigger a new build of my app?
  - id: getBuild
    intent: Get an app build
    question: What happened in a specific build of my app?
  phrasing_ops: 3
  slug: heroku-builds-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: App collaborator management
  name: Heroku Collaborators API
  phrasing_intents:
  - id: listCollaborators
    intent: List an app's collaborators
    question: Who has access to my Heroku app?
  - id: createCollaborator
    intent: Add a collaborator to an app
    question: How do I invite a teammate to an app?
  - id: deleteCollaborator
    intent: Remove a collaborator from an app
    question: How do I remove someone from an app?
  phrasing_ops: 3
  slug: heroku-collaborators-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Environment configuration variables
  name: Heroku Config Vars API
  phrasing_intents:
  - id: getConfigVars
    intent: Get an app's config vars
    question: What config vars are set on my app?
  - id: updateConfigVars
    intent: Update an app's config vars
    question: How do I change a config var on my app?
  - id: configVarInfoForApp
    intent: Read an app's config vars
    question: Which environment settings are currently defined for my Heroku app?
  - id: configVarUpdate
    intent: Add, change or remove an app's config vars
    question: How do I add or change environment variables on a Heroku app?
  - id: configVarInfoForAppRelease
    intent: Get config vars for a release
    question: What config vars were set on a specific release?
  phrasing_ops: 5
  slug: heroku-config-vars-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Custom domain management
  name: Heroku Domains API
  phrasing_intents:
  - id: listDomains
    intent: List an app's custom domains
    question: Which custom domains are attached to my app?
  - id: createDomain
    intent: Add a custom domain to an app
    question: How do I point a custom domain at my app?
  - id: getDomain
    intent: Get an app's custom domain
    question: Is a particular custom domain attached to my app?
  - id: deleteDomain
    intent: Remove a custom domain from an app
    question: How do I stop a custom domain from pointing at my app?
  phrasing_ops: 4
  slug: heroku-domains-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Process (dyno) management
  name: Heroku Dynos API
  phrasing_intents:
  - id: listDynos
    intent: List an app's dynos
    question: Which dynos are running on my app?
  - id: createDyno
    intent: Run a one-off command on an app
    question: How do I run a one-off command on my app?
  - id: getDyno
    intent: Get a dyno's status
    question: Is a particular dyno running?
  - id: stopDyno
    intent: Stop a dyno
    question: How do I stop a dyno that's running?
  - id: restartAllDynos
    intent: Restart all dynos on an app
    question: How do I restart every dyno on an app?
  phrasing_ops: 5
  slug: heroku-dynos-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Process type scaling
  name: Heroku Formation API
  phrasing_intents:
  - id: listFormation
    intent: List process type scaling for an app
    question: How many dynos of each process type is my app running?
  - id: batchUpdateFormation
    intent: Scale several process types at once
    question: Can I scale up the web and worker dynos of an app in one request?
  - id: updateFormation
    intent: Scale one process type
    question: How do I scale just the web dynos of an app up or down?
  - id: formationInfo
    intent: Get scaling info for one process type
    question: How many dynos is a specific process type running?
  - id: formationUpdate
    intent: Scale or resize one process type
    question: Can I scale a single process type up or down?
  - id: formationList
    intent: List all process types running on an app
    question: Which process types does my Heroku app have configured, and how many dynos each?
  - id: formationBatchUpdate
    intent: Update dyno formation in bulk
    question: How do I scale several process types up or down at once?
  phrasing_ops: 7
  slug: heroku-formation-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Application logging
  name: Heroku Log Sessions API
  phrasing_intents:
  - id: createLogSession
    intent: Stream an app's logs over a session
    question: How do I stream logs from my app in real time?
  phrasing_ops: 1
  slug: heroku-log-sessions-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Deployment pipeline management
  name: Heroku Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List deployment pipelines
    question: Which deployment pipelines exist in my account?
  - id: createPipeline
    intent: Create a deployment pipeline
    question: How do I create a new pipeline for staging and production?
  - id: getPipeline
    intent: Get a deployment pipeline
    question: What are the details of one pipeline?
  - id: updatePipeline
    intent: Rename a deployment pipeline
    question: Can I rename an existing pipeline?
  - id: deletePipeline
    intent: Delete a deployment pipeline
    question: How do I delete a pipeline I no longer use?
  - id: listPipelineCouplings
    intent: List apps coupled to a pipeline
    question: Which apps are connected to a pipeline?
  - id: createPipelineCoupling
    intent: Couple an app to a pipeline stage
    question: How do I promote an app to a stage in a pipeline?
  phrasing_ops: 7
  slug: heroku-pipelines-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Available regions
  name: Heroku Regions API
  phrasing_intents:
  - id: listRegions
    intent: List available regions
    question: Which regions can I deploy apps into?
  phrasing_ops: 1
  slug: heroku-regions-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Release management
  name: Heroku Releases API
  phrasing_intents:
  - id: listReleases
    intent: List an app's releases
    question: What releases has my app had?
  - id: createRelease
    intent: Roll back an app to a previous release
    question: How do I roll back my app to an earlier release?
  - id: getRelease
    intent: Get an app release
    question: What changed in a particular release?
  phrasing_ops: 3
  slug: heroku-releases-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Available stacks
  name: Heroku Stacks API
  phrasing_intents:
  - id: listStacks
    intent: List available Heroku stacks
    question: Which Heroku stacks can I deploy my app on?
  phrasing_ops: 1
  slug: heroku-stacks-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Account Delinquency API from Heroku — 1 operation(s) for account delinquency.
  name: Heroku Account Delinquency API
  phrasing_intents:
  - id: accountDelinquencyInfo
    intent: Check my account's delinquency status
    question: Is my Heroku account delinquent?
  phrasing_ops: 1
  slug: heroku-account-delinquency-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Account Feature API from Heroku — 2 operation(s) for account feature.
  name: Heroku Account Feature API
  phrasing_intents:
  - id: accountFeatureInfo
    intent: Get an account feature
    question: Is a given account feature enabled?
  - id: accountFeatureUpdate
    intent: Enable or disable an account feature
    question: How do I turn an account feature on or off?
  - id: accountFeatureList
    intent: List account features
    question: Which account features are available to my account?
  phrasing_ops: 3
  slug: heroku-account-feature-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Action API from Heroku — 2 operation(s) for add-on action.
  name: Heroku Add-on Action API
  phrasing_intents:
  - id: addOnActionProvision
    intent: Provision an add-on
    question: How do I mark an add-on as provisioned for use?
  - id: addOnActionDeprovision
    intent: Deprovision an add-on
    question: How do I mark an add-on as deprovisioned?
  phrasing_ops: 2
  slug: heroku-add-on-action-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on API from Heroku — 6 operation(s) for add-on.
  name: Heroku Add On API
  phrasing_intents:
  - id: addOnList
    intent: List all add-ons
    question: Which add-ons exist across my whole account?
  - id: addOnInfo
    intent: Get an add-on's details
    question: What plan and status does a given add-on have?
  - id: addOnCreate
    intent: Create an add-on on an app
    question: How do I provision a new add-on on an app?
  - id: addOnListByApp
    intent: List an app's add-ons
    question: Which add-ons are attached to one of my apps?
  - id: addOnDelete
    intent: Delete an add-on from an app
    question: How do I remove an add-on from my app?
  - id: addOnInfoByApp
    intent: Get an app's add-on
    question: What plan is a particular add-on on my app on?
  - id: addOnUpdate
    intent: Change an add-on's plan
    question: Can I change an add-on's plan?
  - id: addOnListByUser
    intent: List add-ons a user has access to
    question: Which add-ons does a given user have access to?
  phrasing_ops: 9
  slug: heroku-add-on-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Attachment API from Heroku — 6 operation(s) for add-on attachment.
  name: Heroku Add-on Attachment API
  phrasing_intents:
  - id: addOnAttachmentCreate
    intent: Attach an add-on to an app
    question: How do I attach a database add-on to my app?
  - id: addOnAttachmentList
    intent: List add-on attachments
    question: Which add-on attachments exist on my account?
  - id: addOnAttachmentDelete
    intent: Detach an add-on attachment
    question: How do I detach an add-on from my app?
  - id: addOnAttachmentInfo
    intent: Get an add-on attachment
    question: What add-on attachment is this attachment identity?
  - id: addOnAttachmentListByAddOn
    intent: List add-on attachments for an add-on
    question: Which apps are attached to a particular add-on?
  - id: addOnAttachmentListByApp
    intent: List add-on attachments on an app
    question: What add-on attachments does an app have?
  - id: addOnAttachmentInfoByApp
    intent: Get an add-on attachment on an app
    question: What add-on attachment does my app have with this scoped identity?
  - id: addOnAttachmentResolution
    intent: Resolve an add-on attachment by name
    question: How do I find an add-on attachment by its name?
  phrasing_ops: 8
  slug: heroku-add-on-attachment-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Config API from Heroku — 1 operation(s) for add-on config.
  name: Heroku Add-on Config API
  phrasing_intents:
  - id: addOnConfigList
    intent: Get an add-on's configuration
    question: What configuration settings does my add-on expose?
  - id: addOnConfigUpdate
    intent: Update an add-on's configuration
    question: How do I change an add-on's configuration?
  phrasing_ops: 2
  slug: heroku-add-on-config-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Region Capability API from Heroku — 3 operation(s) for add-on region capability.
  name: Heroku Add-on Region Capability API
  phrasing_intents:
  - id: addOnRegionCapabilityList
    intent: List add-on region capabilities
    question: Which add-on services are available in each region?
  - id: addOnRegionCapabilityListByAddOnService
    intent: List add-on region capabilities for a service
    question: Which regions support a particular add-on service?
  - id: addOnRegionCapabilityListByRegion
    intent: List add-on region capabilities for a region
    question: Which add-on services are available in a given region?
  phrasing_ops: 3
  slug: heroku-add-on-region-capability-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Service API from Heroku — 2 operation(s) for add-on service.
  name: Heroku Add-on Service API
  phrasing_intents:
  - id: addOnServiceInfo
    intent: Get an add-on service's details
    question: What does a particular add-on service offer?
  - id: addOnServiceList
    intent: List add-on services
    question: Which add-on services are available?
  phrasing_ops: 2
  slug: heroku-add-on-service-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Webhook API from Heroku — 2 operation(s) for add-on webhook.
  name: Heroku Add-on Webhook API
  phrasing_intents:
  - id: addOnWebhookCreate
    intent: Subscribe an add-on to webhooks
    question: How do I get my add-on to notify a URL when events happen?
  - id: addOnWebhookList
    intent: List an add-on's webhook subscriptions
    question: Which webhook subscriptions does my add-on have?
  - id: addOnWebhookDelete
    intent: Remove an add-on webhook subscription
    question: How do I stop an add-on from sending webhooks?
  - id: addOnWebhookInfo
    intent: Get an add-on webhook subscription
    question: What URL and level does a specific add-on webhook use?
  - id: addOnWebhookUpdate
    intent: Update an add-on webhook subscription
    question: Can I change the URL an add-on webhook points to?
  phrasing_ops: 5
  slug: heroku-add-on-webhook-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Webhook Delivery API from Heroku — 2 operation(s) for add-on webhook delivery.
  name: Heroku Add-on Webhook Delivery API
  phrasing_intents:
  - id: addOnWebhookDeliveryInfo
    intent: Get one add-on webhook delivery
    question: Did a specific webhook delivery to my add-on partner succeed?
  - id: addOnWebhookDeliveryList
    intent: List add-on webhook deliveries
    question: Which webhook deliveries has my add-on partner received?
  phrasing_ops: 2
  slug: heroku-add-on-webhook-delivery-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Webhook Event API from Heroku — 2 operation(s) for add-on webhook event.
  name: Heroku Add-on Webhook Event API
  phrasing_intents:
  - id: addOnWebhookEventInfo
    intent: Get one add-on webhook event
    question: What happened in a specific webhook event from my add-on?
  - id: addOnWebhookEventList
    intent: List an add-on's webhook events
    question: Which webhook events has my add-on sent?
  phrasing_ops: 2
  slug: heroku-add-on-webhook-event-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Allowed Add-on Service API from Heroku — 2 operation(s) for allowed add-on service.
  name: Heroku Allowed Add-on Service API
  phrasing_intents:
  - id: allowedAddOnServiceListByTeam
    intent: List add-on services allowed for a team
    question: Which add-on services are allowed for my team?
  - id: allowedAddOnServiceCreateByTeam
    intent: Allow an add-on service for a team
    question: How do I let my team install a specific add-on service?
  - id: allowedAddOnServiceDeleteByTeam
    intent: Remove an allowed add-on service
    question: How do I stop a team from installing an add-on service?
  phrasing_ops: 3
  slug: heroku-allowed-add-on-service-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App API from Heroku — 3 operation(s) for app.
  name: Heroku App API
  phrasing_intents:
  - id: appDelete
    intent: Delete an app
    question: How do I permanently remove an app?
  - id: appInfo
    intent: Get info about an app
    question: What is the current stack and region of my app?
  - id: appUpdate
    intent: Rename or change an app's stack
    question: Can I rename an app?
  - id: appListOwnedAndCollaborated
    intent: List apps I own or collaborate on
    question: Which apps am I the owner of?
  - id: appEnableACM
    intent: Enable ACM for an app
    question: How do I turn on ACM for an app?
  - id: appDisableACM
    intent: Disable ACM for an app
    question: How do I turn off ACM for an app?
  - id: appRefreshACM
    intent: Refresh ACM for an app
    question: How do I refresh ACM for an app?
  phrasing_ops: 7
  slug: heroku-app-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Feature API from Heroku — 2 operation(s) for app feature.
  name: Heroku App Feature API
  phrasing_intents:
  - id: appFeatureInfo
    intent: Get an app feature's status
    question: Is a particular add-on feature enabled on my app?
  - id: appFeatureUpdate
    intent: Enable or disable an app feature
    question: How do I turn an add-on feature on or off for my app?
  - id: appFeatureList
    intent: List an app's features
    question: Which add-on features are enabled on my app?
  phrasing_ops: 3
  slug: heroku-app-feature-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Transfer API from Heroku — 2 operation(s) for app transfer.
  name: Heroku App Transfer API
  phrasing_intents:
  - id: appTransferCreate
    intent: Transfer an app to someone
    question: How do I hand over an app to another person?
  - id: appTransferList
    intent: List app transfers
    question: Which app transfers have I started?
  - id: appTransferDelete
    intent: Cancel an app transfer
    question: How do I cancel an app transfer I no longer want?
  - id: appTransferInfo
    intent: Get an app transfer
    question: What's the status of an app transfer I started?
  - id: appTransferUpdate
    intent: Accept or decline an app transfer
    question: How do I accept an app transfer that was sent to me?
  phrasing_ops: 5
  slug: heroku-app-transfer-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Webhook API from Heroku — 2 operation(s) for app webhook.
  name: Heroku App Webhook API
  phrasing_intents:
  - id: appWebhookCreate
    intent: Subscribe an app to webhooks
    question: How do I get notified when my app's dynos scale up or down?
  - id: appWebhookList
    intent: List an app's webhook subscriptions
    question: Which webhooks are my app subscribed to?
  - id: appWebhookDelete
    intent: Remove an app webhook subscription
    question: How do I stop my app from receiving webhooks?
  - id: appWebhookInfo
    intent: Get an app webhook subscription
    question: What URL and level does a particular app webhook use?
  - id: appWebhookUpdate
    intent: Update an app webhook subscription
    question: Can I change the URL an app webhook sends to?
  phrasing_ops: 5
  slug: heroku-app-webhook-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Webhook Delivery API from Heroku — 2 operation(s) for app webhook delivery.
  name: Heroku App Webhook Delivery API
  phrasing_intents:
  - id: appWebhookDeliveryInfo
    intent: Get one webhook delivery
    question: Did a specific webhook delivery to my app succeed?
  - id: appWebhookDeliveryList
    intent: List webhook deliveries
    question: Which webhook deliveries has my app received?
  phrasing_ops: 2
  slug: heroku-app-webhook-delivery-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Webhook Event API from Heroku — 2 operation(s) for app webhook event.
  name: Heroku App Webhook Event API
  phrasing_intents:
  - id: appWebhookEventInfo
    intent: Get one webhook event
    question: What did a specific webhook event fire for my app?
  - id: appWebhookEventList
    intent: List an app's webhook events
    question: Which webhook events has my app fired?
  phrasing_ops: 2
  slug: heroku-app-webhook-event-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Audit Trail Archive API from Heroku — 2 operation(s) for audit trail archive.
  name: Heroku Audit Trail Archive API
  phrasing_intents:
  - id: archiveInfo
    intent: Get a month's audit trail archive
    question: Where can I download the audit trail for one month?
  - id: archiveList
    intent: List audit trail archives
    question: Which months have audit trail archives for my account?
  phrasing_ops: 2
  slug: heroku-audit-trail-archive-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Audit Trail Event API from Heroku — 1 operation(s) for audit trail event.
  name: Heroku Audit Trail Event API
  phrasing_intents:
  - id: auditTrailEventList
    intent: List audit trail events
    question: Who changed what in my enterprise account yesterday?
  phrasing_ops: 1
  slug: heroku-audit-trail-event-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Buildpack Installations API from Heroku — 1 operation(s) for buildpack installations.
  name: Heroku Buildpack Installations API
  phrasing_intents:
  - id: buildpackInstallationUpdate
    intent: Update an app's buildpack installations
    question: How do I change the buildpacks an app uses?
  - id: buildpackInstallationList
    intent: List an app's buildpack installations
    question: Which buildpacks are installed on my app?
  phrasing_ops: 2
  slug: heroku-buildpack-installations-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Collaborator API from Heroku — 2 operation(s) for collaborator.
  name: Heroku Collaborator API
  phrasing_intents:
  - id: collaboratorCreate
    intent: Add a collaborator to an app
    question: How do I invite someone to an app?
  - id: collaboratorList
    intent: List collaborators on an app
    question: Who are the collaborators on my app?
  - id: collaboratorDelete
    intent: Remove a collaborator from an app
    question: How do I remove someone from an app?
  - id: collaboratorInfo
    intent: Get a collaborator's details
    question: What role does a particular collaborator have?
  phrasing_ops: 4
  slug: heroku-collaborator-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Credit API from Heroku — 2 operation(s) for credit.
  name: Heroku Credit API
  phrasing_intents:
  - id: creditCreate
    intent: Apply a discount card code
    question: How do I redeem a discount card on my account?
  - id: creditList
    intent: List my account credits
    question: Which credits have been applied to my account?
  - id: creditInfo
    intent: Get details of one credit
    question: How do I look up a single credit on my account?
  phrasing_ops: 3
  slug: heroku-credit-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Domain API from Heroku — 2 operation(s) for domain.
  name: Heroku Domain API
  phrasing_intents:
  - id: domainCreate
    intent: Add a custom domain to an app
    question: How do I point a custom domain at my app?
  - id: domainList
    intent: List an app's custom domains
    question: Which custom domains are attached to my app?
  - id: domainUpdate
    intent: Point a custom domain at a different SNI endpoint
    question: Can I change which SNI endpoint an existing custom domain uses?
  - id: domainDelete
    intent: Remove a custom domain from an app
    question: How do I stop a custom domain from pointing at my app?
  - id: domainInfo
    intent: Get an app's custom domain
    question: What SNI endpoint is a given custom domain using?
  phrasing_ops: 5
  slug: heroku-domain-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Dyno API from Heroku — 5 operation(s) for dyno.
  name: Heroku Dyno API
  phrasing_intents:
  - id: dynoCreate
    intent: Start a one-off dyno command
    question: How do I run a one-off command on my app, like a database migration?
  - id: dynoRestartAll
    intent: Restart all dynos on an app
    question: Can I restart every dyno on my app at once?
  - id: dynoList
    intent: List an app's dynos
    question: Which dynos are running on my app?
  - id: dynoRestart
    intent: Restart a dyno
    question: How do I restart just one dyno?
  - id: dynoInfo
    intent: Get info about a dyno
    question: What is the state and memory usage of a specific dyno?
  - id: dynoRestartFormation
    intent: Restart a formation type
    question: Can I restart only the web dynos of an app?
  - id: dynoStop
    intent: Stop a dyno
    question: How do I stop a single dyno that is misbehaving?
  - id: dynoStopFormation
    intent: Stop a formation type
    question: Can I stop all the worker dynos of an app?
  phrasing_ops: 8
  slug: heroku-dyno-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Dyno Size API from Heroku — 3 operation(s) for dyno size.
  name: Heroku Dyno Size API
  phrasing_intents:
  - id: dynoSizeInfo
    intent: Get details of a dyno size
    question: What memory and CPU does a given dyno size offer?
  - id: dynoSizeList
    intent: List all dyno sizes
    question: Which dyno sizes are available to my account?
  - id: dynoSizeListAppDynoSizes
    intent: List dyno sizes available to an app
    question: Which dyno sizes can I scale my app to?
  phrasing_ops: 3
  slug: heroku-dyno-size-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Enterprise Account API from Heroku — 2 operation(s) for enterprise account.
  name: Heroku Enterprise Account API
  phrasing_intents:
  - id: enterpriseAccountList
    intent: List enterprise accounts I belong to
    question: Which enterprise accounts am I a member of?
  - id: enterpriseAccountInfo
    intent: Get an enterprise account's details
    question: What are the details of a specific enterprise account?
  - id: enterpriseAccountUpdate
    intent: Update an enterprise account
    question: Can I rename an enterprise account?
  phrasing_ops: 3
  slug: heroku-enterprise-account-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Enterprise Account Daily Usage API from Heroku — 1 operation(s) for enterprise account daily usage.
  name: Heroku Enterprise Account Daily Usage API
  phrasing_intents:
  - id: enterpriseAccountDailyUsageInfo
    intent: Get an enterprise account's daily usage
    question: How much did an enterprise account use each day over a date range?
  phrasing_ops: 1
  slug: heroku-enterprise-account-daily-usage-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Enterprise Account Member API from Heroku — 2 operation(s) for enterprise account member.
  name: Heroku Enterprise Account Member API
  phrasing_intents:
  - id: enterpriseAccountMemberList
    intent: List members of an enterprise account
    question: Who are the members of my enterprise account?
  - id: enterpriseAccountMemberCreate
    intent: Add a member to an enterprise account
    question: How do I add a new user to an enterprise account?
  - id: enterpriseAccountMemberUpdate
    intent: Change a member's permissions in an enterprise account
    question: How do I change a member's permissions in an enterprise account?
  - id: enterpriseAccountMemberDelete
    intent: Remove a member from an enterprise account
    question: How do I remove a user from an enterprise account?
  phrasing_ops: 4
  slug: heroku-enterprise-account-member-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Enterprise Account Monthly Usage API from Heroku — 1 operation(s) for enterprise account monthly usage.
  name: Heroku Enterprise Account Monthly Usage API
  phrasing_intents:
  - id: enterpriseAccountMonthlyUsageInfo
    intent: Get an enterprise account's monthly usage
    question: How much has my Heroku enterprise account used each month?
  phrasing_ops: 1
  slug: heroku-enterprise-account-monthly-usage-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Filters API from Heroku — 1 operation(s) for filters.
  name: Heroku Filters API
  phrasing_intents:
  - id: filterAppsApps
    intent: Filter apps by app ID
    question: How do I get a list of apps matching a given app ID?
  phrasing_ops: 1
  slug: heroku-filters-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Generation API from Heroku — 3 operation(s) for generation.
  name: Heroku Generation API
  phrasing_intents:
  - id: generationInfo
    intent: Get a stack generation
    question: What generation is a given stack running?
  - id: generationList
    intent: List available generations
    question: Which generations are available for my account?
  - id: generationListByTeam
    intent: List generations for a team
    question: Which generations are available to a particular team?
  phrasing_ops: 3
  slug: heroku-generation-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Heroku Build API - Build API from Heroku — 3 operation(s) for heroku build api - build.
  name: Heroku Heroku Build API - Build API
  phrasing_intents:
  - id: buildCreate
    intent: Build an app from source
    question: How do I trigger a new build of my app from source code?
  - id: buildList
    intent: List an app's builds
    question: What builds have run on my app?
  - id: buildInfo
    intent: Get a build's details
    question: What status is a particular build in?
  - id: buildCancel
    intent: Cancel a running build
    question: How do I stop a build that is still running?
  - id: buildDeleteCache
    intent: Clear an app's build cache
    question: How do I clear the cached build layers for an app?
  phrasing_ops: 5
  slug: heroku-heroku-build-api-build-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Heroku Setup API - App Setup API from Heroku — 2 operation(s) for heroku setup api - app setup.
  name: Heroku Heroku Setup API - App Setup API
  phrasing_intents:
  - id: appSetupCreate
    intent: Set up an app from a gzipped tarball
    question: How do I create an app setup from a gzipped tar archive?
  - id: appSetupInfo
    intent: Check an app setup's status
    question: Has my app setup finished?
  phrasing_ops: 2
  slug: heroku-heroku-setup-api-app-setup-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Heroku Vault API - Invoice Address API from Heroku — 1 operation(s) for heroku vault api - invoice address.
  name: Heroku Heroku Vault API - Invoice Address API
  phrasing_intents:
  - id: invoiceAddressInfo
    intent: Get the account's invoice address
    question: What billing address is on file for my account?
  - id: invoiceAddressUpdate
    intent: Update the account's invoice address
    question: How do I change the address on my invoices?
  phrasing_ops: 2
  slug: heroku-heroku-vault-api-invoice-address-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Identity Provider API from Heroku — 2 operation(s) for identity provider.
  name: Heroku Identity Provider API
  phrasing_intents:
  - id: identityProviderListByTeam
    intent: List a team's SSO identity providers
    question: Which SSO identity providers are configured for my team?
  - id: identityProviderCreateByTeam
    intent: Add an SSO identity provider to a team
    question: How do I enable SSO for a team with my identity provider?
  - id: identityProviderUpdateByTeam
    intent: Update a team's identity provider
    question: Can I rotate the SSO certificate on an existing identity provider?
  - id: identityProviderDeleteByTeam
    intent: Remove an identity provider from a team
    question: Can I remove an identity provider from a team?
  phrasing_ops: 4
  slug: heroku-identity-provider-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Inbound Ruleset API from Heroku — 3 operation(s) for inbound ruleset.
  name: Heroku Inbound Ruleset API
  phrasing_intents:
  - id: inboundRulesetCurrent
    intent: Get the current inbound ruleset for a space
    question: What inbound rules are currently applied to my space?
  - id: inboundRulesetCreate
    intent: Create an inbound ruleset for a space
    question: How do I set up a new inbound ruleset for a space?
  - id: inboundRulesetInfo
    intent: Get an inbound ruleset
    question: What rules does a specific inbound ruleset contain?
  - id: inboundRulesetList
    intent: List inbound rulesets for a space
    question: Which inbound rulesets exist for my space?
  phrasing_ops: 4
  slug: heroku-inbound-ruleset-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Invoice API from Heroku — 2 operation(s) for invoice.
  name: Heroku Invoice API
  phrasing_intents:
  - id: invoiceInfo
    intent: Get an invoice
    question: Can I look up the details of one invoice by its identity?
  - id: invoiceList
    intent: List my invoices
    question: Which invoices have I been charged for?
  phrasing_ops: 2
  slug: heroku-invoice-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Key API from Heroku — 2 operation(s) for key.
  name: Heroku Key API
  phrasing_intents:
  - id: keyInfo
    intent: Get information about a platform API key
    question: What are the details of a platform API key I already have?
  - id: keyList
    intent: List my platform API keys
    question: Which platform API keys do I have?
  phrasing_ops: 2
  slug: heroku-key-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Log Drain API from Heroku — 4 operation(s) for log drain.
  name: Heroku Log Drain API
  phrasing_intents:
  - id: logDrainCreate
    intent: Add a log drain to an app
    question: How do I send my app's logs to a syslog server?
  - id: logDrainList
    intent: List an app's log drains
    question: Which external URLs is my app sending logs to?
  - id: logDrainUpdate
    intent: Update an add-on log drain
    question: How do I change the URL of a log drain owned by an add-on?
  - id: logDrainDelete
    intent: Delete an app log drain
    question: How do I stop my app sending logs to a URL?
  - id: logDrainInfo
    intent: Get an app log drain
    question: What URL is a particular log drain on my app sending to?
  - id: logDrainListByAddOn
    intent: List an add-on's log drains
    question: Which log drains does an add-on own?
  phrasing_ops: 6
  slug: heroku-log-drain-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Log Session API from Heroku — 1 operation(s) for log session.
  name: Heroku Log Session API
  phrasing_intents:
  - id: logSessionCreate
    intent: Stream app logs to a session
    question: How do I stream logs from a Heroku app to a log session?
  phrasing_ops: 1
  slug: heroku-log-session-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OAuth Authorization API from Heroku — 3 operation(s) for oauth authorization.
  name: Heroku OAuth Authorization API
  phrasing_intents:
  - id: oauthAuthorizationCreate
    intent: Grant an app an OAuth authorization
    question: How do I let an app access my Heroku account with OAuth?
  - id: oauthAuthorizationList
    intent: List my OAuth authorizations
    question: Which OAuth authorizations have I granted to apps?
  - id: oauthAuthorizationDelete
    intent: Revoke an OAuth authorization
    question: How do I revoke an app's OAuth access to my account?
  - id: oauthAuthorizationInfo
    intent: Get an OAuth authorization
    question: What scopes does a particular OAuth authorization cover?
  - id: oauthAuthorizationUpdate
    intent: Update an OAuth authorization
    question: Can I change the description on an OAuth authorization?
  - id: oauthAuthorizationRegenerate
    intent: Regenerate an OAuth authorization's tokens
    question: How do I rotate the tokens of an OAuth authorization?
  phrasing_ops: 6
  slug: heroku-oauth-authorization-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OAuth Client API from Heroku — 3 operation(s) for oauth client.
  name: Heroku OAuth Client API
  phrasing_intents:
  - id: oauthClientCreate
    intent: Create an OAuth client
    question: How do I register a new OAuth client for my app?
  - id: oauthClientList
    intent: List OAuth clients
    question: Which OAuth clients have I registered?
  - id: oauthClientDelete
    intent: Delete an OAuth client
    question: How do I remove an OAuth client I no longer use?
  - id: oauthClientInfo
    intent: Get an OAuth client's details
    question: What redirect URI does a given OAuth client use?
  - id: oauthClientUpdate
    intent: Update an OAuth client
    question: Can I change the redirect URI of an existing OAuth client?
  - id: oauthClientRotateCredentials
    intent: Rotate an OAuth client's credentials
    question: How do I rotate the credentials of an OAuth client?
  phrasing_ops: 6
  slug: heroku-oauth-client-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OAuth Session API from Heroku — 2 operation(s) for oauth session.
  name: Heroku OAuth Session API
  phrasing_intents:
  - id: oauthSessionDelete
    intent: Revoke an OAuth session
    question: How do I revoke an OAuth session so the user must re-authorize?
  - id: oauthSessionInfo
    intent: Get an OAuth session
    question: What scopes and expiry does a given OAuth session have?
  - id: oauthSessionList
    intent: List OAuth sessions
    question: Which OAuth sessions have been authorized on my account?
  phrasing_ops: 3
  slug: heroku-oauth-session-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OAuth Token API from Heroku — 2 operation(s) for oauth token.
  name: Heroku OAuth Token API
  phrasing_intents:
  - id: oauthTokenCreate
    intent: Create an OAuth token for a client
    question: How do I get an OAuth token for a Heroku client?
  - id: oauthTokenDelete
    intent: Revoke an OAuth access token
    question: How do I revoke an OAuth token I no longer need?
  phrasing_ops: 2
  slug: heroku-oauth-token-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OCI Image API from Heroku — 2 operation(s) for oci image.
  name: Heroku OCI Image API
  phrasing_intents:
  - id: ociImageInfo
    intent: Get an OCI image of an app
    question: What process types and buildpacks does an app's OCI image have?
  - id: ociImageCreate
    intent: Build an OCI image for an app
    question: How do I build an OCI image of an app from a Git commit?
  phrasing_ops: 2
  slug: heroku-oci-image-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The PasswordReset API from Heroku — 2 operation(s) for passwordreset.
  name: Heroku Password Reset API
  phrasing_intents:
  - id: passwordResetResetPassword
    intent: Send a password reset link
    question: How do I get a link to reset my forgotten Heroku password?
  - id: passwordResetCompleteResetPassword
    intent: Set a new password with a reset token
    question: How do I finish resetting my password with the token from the email?
  phrasing_ops: 2
  slug: heroku-passwordreset-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Peering API from Heroku — 3 operation(s) for peering.
  name: Heroku Peering API
  phrasing_intents:
  - id: peeringList
    intent: List peering connections of a space
    question: Which VPC peering connections exist for my private space?
  - id: peeringAccept
    intent: Accept a pending peering connection
    question: How do I accept a pending VPC peering connection with another space?
  - id: peeringDestroy
    intent: Destroy a peering connection
    question: How do I tear down an active VPC peering connection?
  - id: peeringInfo
    intent: Get a peering connection
    question: What is the status of a specific VPC peering connection?
  phrasing_ops: 4
  slug: heroku-peering-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Peering Info API from Heroku — 1 operation(s) for peering info.
  name: Heroku Peering Info API
  phrasing_intents:
  - id: peeringInfoInfo
    intent: Get AWS VPC peering info for a space
    question: What do I need to set up an AWS VPC peering connection to my private space?
  phrasing_ops: 1
  slug: heroku-peering-info-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Permission Entity API from Heroku — 1 operation(s) for permission entity.
  name: Heroku Permission Entity API
  phrasing_intents:
  - id: permissionEntityList
    intent: List permission entities for a team
    question: Which permission entities exist for a team?
  phrasing_ops: 1
  slug: heroku-permission-entity-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline API from Heroku — 1 operation(s) for pipeline.
  name: Heroku Pipeline API
  phrasing_intents:
  - id: pipelineInfo
    intent: Get a pipeline's details
    question: What is the status of a pipeline?
  phrasing_ops: 1
  slug: heroku-pipeline-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Build API from Heroku — 1 operation(s) for pipeline build.
  name: Heroku Pipeline Build API
  phrasing_intents:
  - id: pipelineBuildList
    intent: List the latest builds of each app in a pipeline
    question: What is the most recent build for each app in my pipeline?
  phrasing_ops: 1
  slug: heroku-pipeline-build-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Config Vars API from Heroku — 1 operation(s) for pipeline config vars.
  name: Heroku Pipeline Config Vars API
  phrasing_intents:
  - id: pipelineConfigVarInfoForApp
    intent: Get a pipeline stage's config vars
    question: What config vars are set on a pipeline stage?
  - id: pipelineConfigVarUpdate
    intent: Update a pipeline stage's config vars
    question: How do I change the environment variables on a pipeline stage?
  phrasing_ops: 2
  slug: heroku-pipeline-config-vars-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Coupling API from Heroku — 5 operation(s) for pipeline coupling.
  name: Heroku Pipeline Coupling API
  phrasing_intents:
  - id: pipelineCouplingListByCurrentUser
    intent: List my pipeline couplings
    question: Which Heroku Pipelines are connected to my apps?
  - id: pipelineCouplingList
    intent: List all pipeline couplings
    question: What pipeline couplings exist across the whole platform?
  - id: pipelineCouplingListByTeam
    intent: List a team's pipeline couplings
    question: Which apps in my team are connected to pipelines?
  - id: pipelineCouplingInfo
    intent: Get a pipeline coupling
    question: How is a specific pipeline coupling configured?
  - id: pipelineCouplingDelete
    intent: Delete a pipeline coupling
    question: How do I disconnect an app from its pipeline?
  - id: pipelineCouplingUpdate
    intent: Change which stage a pipeline coupling points to
    question: How do I move a pipeline coupling from one stage to another?
  - id: pipelineCouplingInfoByApp
    intent: Get an app's pipeline couplings
    question: Which pipelines is a given app connected to?
  phrasing_ops: 7
  slug: heroku-pipeline-coupling-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Deployment API from Heroku — 1 operation(s) for pipeline deployment.
  name: Heroku Pipeline Deployment API
  phrasing_intents:
  - id: pipelineDeploymentList
    intent: List the latest deployments in a pipeline
    question: Which apps in my pipeline were deployed most recently?
  phrasing_ops: 1
  slug: heroku-pipeline-deployment-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Promotion API from Heroku — 2 operation(s) for pipeline promotion.
  name: Heroku Pipeline Promotion API
  phrasing_intents:
  - id: pipelinePromotionCreate
    intent: Promote an app through a pipeline
    question: How do I promote an app from one stage to the next in a pipeline?
  - id: pipelinePromotionInfo
    intent: Get a pipeline promotion
    question: What stage did a particular pipeline promotion move an app to?
  phrasing_ops: 2
  slug: heroku-pipeline-promotion-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Promotion Target API from Heroku — 1 operation(s) for pipeline promotion target.
  name: Heroku Pipeline Promotion Target API
  phrasing_intents:
  - id: pipelinePromotionTargetList
    intent: List targets of a pipeline promotion
    question: Which apps are set as promotion targets for a pipeline promotion?
  phrasing_ops: 1
  slug: heroku-pipeline-promotion-target-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Release API from Heroku — 1 operation(s) for pipeline release.
  name: Heroku Pipeline Release API
  phrasing_intents:
  - id: pipelineReleaseList
    intent: List the latest release of each app in a pipeline
    question: What is the most recent release for each app in my pipeline?
  phrasing_ops: 1
  slug: heroku-pipeline-release-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Stack API from Heroku — 1 operation(s) for pipeline stack.
  name: Heroku Pipeline Stack API
  phrasing_intents:
  - id: pipelineStackDefaultStack
    intent: Get a pipeline's default stack
    question: Which stack does a pipeline use for CI and review apps?
  phrasing_ops: 1
  slug: heroku-pipeline-stack-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Transfer API from Heroku — 1 operation(s) for pipeline transfer.
  name: Heroku Pipeline Transfer API
  phrasing_intents:
  - id: pipelineTransferCreate
    intent: Transfer a pipeline to another owner
    question: How do I hand over a pipeline to a different owner?
  phrasing_ops: 1
  slug: heroku-pipeline-transfer-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Plan API from Heroku — 3 operation(s) for plan.
  name: Heroku Plan API
  phrasing_intents:
  - id: planInfo
    intent: Get a plan's details
    question: What does a particular plan include?
  - id: planInfoByAddOn
    intent: Get a plan for an add-on service
    question: What plans are available for a given add-on service?
  - id: planListByAddOn
    intent: List plans for an add-on service
    question: Which plans does an add-on service offer?
  phrasing_ops: 3
  slug: heroku-plan-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Private Spaces VPN API from Heroku — 2 operation(s) for private spaces vpn.
  name: Heroku Private Spaces VPN API
  phrasing_intents:
  - id: vpnConnectionCreate
    intent: Create a VPN connection to a private space
    question: How do I connect my on-premises network to a private space with a VPN?
  - id: vpnConnectionList
    intent: List a private space's VPN connections
    question: Which VPN connections are attached to my private space?
  - id: vpnConnectionDestroy
    intent: Remove a private space VPN connection
    question: How do I disconnect a PaaS private space from its VPN connection?
  - id: vpnConnectionInfo
    intent: Get a private space VPN connection
    question: What Virtual IP and routes does a PaaS private space VPN connection have?
  - id: vpnConnectionUpdate
    intent: Update a private space's VPN connection routes
    question: How do I add new CIDR ranges to a private space's VPN connection?
  phrasing_ops: 5
  slug: heroku-private-spaces-vpn-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Rate Limit API from Heroku — 1 operation(s) for rate limit.
  name: Heroku Rate Limit API
  phrasing_intents:
  - id: rateLimitInfo
    intent: Get my account's rate limits
    question: What are my account's rate limits?
  phrasing_ops: 1
  slug: heroku-rate-limit-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Region API from Heroku — 1 operation(s) for region.
  name: Heroku Region API
  phrasing_intents:
  - id: regionInfo
    intent: Get information about a region
    question: What is the status of a particular region?
  phrasing_ops: 1
  slug: heroku-region-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Release API from Heroku — 2 operation(s) for release.
  name: Heroku Release API
  phrasing_intents:
  - id: releaseInfo
    intent: Get an app's release
    question: What version of the app is deployed on a release?
  - id: releaseList
    intent: List an app's releases
    question: Which releases have been deployed to my app?
  - id: releaseRollback
    intent: Roll back an app to a release
    question: How do I roll back an app to an earlier release?
  phrasing_ops: 3
  slug: heroku-release-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Review App API from Heroku — 4 operation(s) for review app.
  name: Heroku Review App API
  phrasing_intents:
  - id: reviewAppCreate
    intent: Create a review app from a branch
    question: How do I spin up a review app for a pull request branch?
  - id: reviewAppGetReviewApp
    intent: Get a review app
    question: What is the status of a review app I created?
  - id: reviewAppDelete
    intent: Delete a review app
    question: How do I tear down a review app I no longer need?
  - id: reviewAppGetReviewAppByAppId
    intent: Get a review app from its app id
    question: Can I find the review app that a deployed app is a review of?
  - id: reviewAppList
    intent: List review apps in a pipeline
    question: Which review apps exist in a pipeline?
  phrasing_ops: 5
  slug: heroku-review-app-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Review App Configuration API from Heroku — 1 operation(s) for review app configuration.
  name: Heroku Review App Configuration API
  phrasing_intents:
  - id: reviewAppConfigEnable
    intent: Enable review apps for a pipeline
    question: How do I turn on review apps for a pull request?
  - id: reviewAppConfigInfo
    intent: Get a pipeline's review app settings
    question: Which repository does a pipeline use for review apps?
  - id: reviewAppConfigUpdate
    intent: Update a pipeline's review app settings
    question: Can I change the base name used for review app URLs?
  - id: reviewAppConfigDelete
    intent: Disable review apps for a pipeline
    question: How do I turn review apps off for a pipeline?
  phrasing_ops: 4
  slug: heroku-review-app-configuration-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Slug API from Heroku — 2 operation(s) for slug.
  name: Heroku Slug API
  phrasing_intents:
  - id: slugInfo
    intent: Get an app's slug
    question: What process types and stack does an app's slug use?
  - id: slugCreate
    intent: Deploy a new slug to an app
    question: How do I deploy a new slug to an app?
  phrasing_ops: 2
  slug: heroku-slug-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The SMS Number API from Heroku — 3 operation(s) for sms number.
  name: Heroku SMS Number API
  phrasing_intents:
  - id: smsNumberSMSNumber
    intent: Get my SMS recovery number
    question: Which phone number is set up for SMS recovery?
  - id: smsNumberRecover
    intent: Recover my account with an SMS code
    question: How do I recover my account using the SMS recovery code?
  - id: smsNumberConfirm
    intent: Confirm an SMS number change
    question: How do I confirm a new SMS number for my account?
  phrasing_ops: 3
  slug: heroku-sms-number-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The SNI Endpoint API from Heroku — 2 operation(s) for sni endpoint.
  name: Heroku SNI Endpoint API
  phrasing_intents:
  - id: sniEndpointCreate
    intent: Add an SNI endpoint to an app
    question: How do I add a custom domain certificate to an app with SNI?
  - id: sniEndpointList
    intent: List SNI endpoints on an app
    question: Which SNI endpoints are configured on my app?
  - id: sniEndpointDelete
    intent: Delete an SNI endpoint
    question: How do I remove a SNI endpoint from my app?
  - id: sniEndpointInfo
    intent: Get an SNI endpoint's details
    question: What certificate chain and expiry does a specific SNI endpoint use?
  - id: sniEndpointUpdate
    intent: Replace an SNI endpoint's certificate
    question: Can I rotate the certificate on an existing SNI endpoint?
  phrasing_ops: 5
  slug: heroku-sni-endpoint-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Source API from Heroku — 2 operation(s) for source.
  name: Heroku Source API
  phrasing_intents:
  - id: sourceCreate
    intent: Get upload and download URLs for source
    question: How do I get a URL to upload my app's source code?
  - id: sourceCreateDeprecated
    intent: Get source URLs for an app (deprecated)
    question: Is there an older endpoint that still creates source URLs for my app?
  phrasing_ops: 2
  slug: heroku-source-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space Access API from Heroku — 2 operation(s) for space access.
  name: Heroku Space Access API
  phrasing_intents:
  - id: spaceAppAccessInfo
    intent: Get one user's permissions on a space
    question: What permissions does a specific user have on a space?
  - id: spaceAppAccessUpdate
    intent: Change a user's permissions on a space
    question: How do I change a user's permissions on a space?
  - id: spaceAppAccessList
    intent: List all users and permissions on a space
    question: Who has access to a space and what are their permissions?
  phrasing_ops: 3
  slug: heroku-space-access-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space API from Heroku — 2 operation(s) for space.
  name: Heroku Space API
  phrasing_intents:
  - id: spaceList
    intent: List private spaces
    question: Which private spaces exist on my account?
  - id: spaceCreate
    intent: Create a private space
    question: How do I create a private space for my team?
  - id: spaceInfo
    intent: Get a private space's details
    question: What region and CIDR is a given private space in?
  - id: spaceUpdate
    intent: Rename a private space
    question: Can I rename an existing private space?
  - id: spaceDelete
    intent: Delete a private space
    question: How do I delete a private space I no longer use?
  phrasing_ops: 5
  slug: heroku-space-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space Network Address Translation API from Heroku — 1 operation(s) for space network address translation.
  name: Heroku Space Network Address Translation API
  phrasing_intents:
  - id: spaceNatInfo
    intent: Get NAT state for a space
    question: Is network address translation enabled on my space?
  phrasing_ops: 1
  slug: heroku-space-network-address-translation-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space Topology API from Heroku — 1 operation(s) for space topology.
  name: Heroku Space Topology API
  phrasing_intents:
  - id: spaceTopologyTopology
    intent: Get a space's network topology
    question: What does my space's network topology look like right now?
  phrasing_ops: 1
  slug: heroku-space-topology-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space Transfer API from Heroku — 1 operation(s) for space transfer.
  name: Heroku Space Transfer API
  phrasing_intents:
  - id: spaceTransferTransfer
    intent: Transfer a space to another team
    question: How do I hand over a space to a different enterprise team?
  phrasing_ops: 1
  slug: heroku-space-transfer-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Stack API from Heroku — 2 operation(s) for stack.
  name: Heroku Stack API
  phrasing_intents:
  - id: stackInfo
    intent: Get a stack's details
    question: What base image and language runtime does a given stack use?
  - id: stackListByApp
    intent: List stacks available to an app
    question: Which stacks can I set on an existing app?
  phrasing_ops: 2
  slug: heroku-stack-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Add-on API from Heroku — 1 operation(s) for team add-on.
  name: Heroku Team Add-on API
  phrasing_intents:
  - id: teamAddOnListForTeam
    intent: List add-ons used across a team's apps
    question: Which add-ons are used across all apps in my team?
  phrasing_ops: 1
  slug: heroku-team-add-on-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team API from Heroku — 3 operation(s) for team.
  name: Heroku Team API
  phrasing_intents:
  - id: teamList
    intent: List the teams I belong to
    question: Which teams am I a member of?
  - id: teamCreate
    intent: Create a team
    question: How do I create a new team?
  - id: teamInfo
    intent: Get a team's details
    question: What are the details of a team?
  - id: teamUpdate
    intent: Rename or set default a team
    question: Can I rename a team?
  - id: teamDelete
    intent: Delete a team
    question: How do I delete a team?
  - id: teamListByEnterpriseAccount
    intent: List teams in an enterprise account
    question: Which teams belong to an enterprise account?
  - id: teamCreateInEnterpriseAccount
    intent: Create a team in an enterprise account
    question: How do I create a team inside an enterprise account?
  phrasing_ops: 7
  slug: heroku-team-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team App API from Heroku — 3 operation(s) for team app.
  name: Heroku Team App API
  phrasing_intents:
  - id: teamAppCreate
    intent: Create an app in a team
    question: How do I create a new app in a team?
  - id: teamAppInfo
    intent: Get info about a team app
    question: What region and stack is a team app running on?
  - id: teamAppTransferToTeam
    intent: Transfer a team app to another team
    question: How do I move an existing app to a different team?
  - id: teamAppListByTeam
    intent: List apps in a team
    question: Which apps belong to a particular team?
  phrasing_ops: 4
  slug: heroku-team-app-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team App Collaborator API from Heroku — 3 operation(s) for team app collaborator.
  name: Heroku Team App Collaborator API
  phrasing_intents:
  - id: teamAppCollaboratorCreate
    intent: Add a user to a team app
    question: How do I add a teammate to an app owned by my team?
  - id: teamAppCollaboratorDelete
    intent: Remove a team app collaborator
    question: How do I remove a teammate from a team app?
  - id: teamAppCollaboratorInfo
    intent: Get a team app collaborator
    question: What permissions does a particular teammate have on a team app?
  - id: teamAppCollaboratorUpdate
    intent: Change a team app collaborator's permissions
    question: Can I change the permissions of a teammate on a team app?
  - id: teamAppCollaboratorList
    intent: List collaborators on a team app
    question: Who are the collaborators on a team app?
  phrasing_ops: 5
  slug: heroku-team-app-collaborator-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team App Permission API from Heroku — 1 operation(s) for team app permission.
  name: Heroku Team App Permission API
  phrasing_intents:
  - id: teamAppPermissionList
    intent: List team app permissions
    question: Which app permissions can a team have?
  phrasing_ops: 1
  slug: heroku-team-app-permission-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Daily Usage API from Heroku — 1 operation(s) for team daily usage.
  name: Heroku Team Daily Usage API
  phrasing_intents:
  - id: teamDailyUsageInfo
    intent: Get a team's daily usage for a date range
    question: How much has my team used each day over a date range?
  phrasing_ops: 1
  slug: heroku-team-daily-usage-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Delinquency API from Heroku — 1 operation(s) for team delinquency.
  name: Heroku Team Delinquency API
  phrasing_intents:
  - id: teamDelinquencyInfo
    intent: Get a team's delinquency status
    question: Is my team past due on its bill?
  phrasing_ops: 1
  slug: heroku-team-delinquency-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Feature API from Heroku — 2 operation(s) for team feature.
  name: Heroku Team Feature API
  phrasing_intents:
  - id: teamFeatureInfo
    intent: Get a team feature
    question: What does a particular team feature allow?
  - id: teamFeatureList
    intent: List a team's features
    question: Which features are enabled for a team?
  phrasing_ops: 2
  slug: heroku-team-feature-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Invitation API from Heroku — 5 operation(s) for team invitation.
  name: Heroku Team Invitation API
  phrasing_intents:
  - id: teamInvitationList
    intent: List pending team invitations
    question: Which team invitations are still open for a team?
  - id: teamInvitationCreate
    intent: Invite someone to a team
    question: How do I invite a teammate to a team by email?
  - id: teamInvitationRevoke
    intent: Revoke a team invitation
    question: Can I cancel an invitation that hasn't been accepted yet?
  - id: teamInvitationGet
    intent: Look up a team invitation by token
    question: Can I fetch a team invitation using its token?
  - id: teamInvitationAccept
    intent: Accept a team invitation
    question: How does a teammate accept an invitation to join a team?
  phrasing_ops: 5
  slug: heroku-team-invitation-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Invoice API from Heroku — 2 operation(s) for team invoice.
  name: Heroku Team Invoice API
  phrasing_intents:
  - id: teamInvoiceInfo
    intent: Get a team's invoice
    question: What charges are on a specific invoice for my team?
  - id: teamInvoiceList
    intent: List a team's invoices
    question: Which invoices has my team been charged on?
  phrasing_ops: 2
  slug: heroku-team-invoice-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Member API from Heroku — 3 operation(s) for team member.
  name: Heroku Team Member API
  phrasing_intents:
  - id: teamMemberCreateOrUpdate
    intent: Create or update a team member
    question: How do I add someone to a team and give them a role?
  - id: teamMemberCreate
    intent: Add a new member to a team
    question: How do I invite a new person to a team?
  - id: teamMemberUpdate
    intent: Change a team member's role
    question: Can I change an existing team member's role?
  - id: teamMemberList
    intent: List members of a team
    question: Who are the members of a given team?
  - id: teamMemberDelete
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  - id: teamMemberListByMember
    intent: List apps a team member has access to
    question: Which apps does a particular team member have access to?
  phrasing_ops: 6
  slug: heroku-team-member-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Monthly Usage API from Heroku — 1 operation(s) for team monthly usage.
  name: Heroku Team Monthly Usage API
  phrasing_intents:
  - id: teamMonthlyUsageInfo
    intent: Get a team's monthly usage
    question: How much has an enterprise team used each month?
  phrasing_ops: 1
  slug: heroku-team-monthly-usage-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Preferences API from Heroku — 1 operation(s) for team preferences.
  name: Heroku Team Preferences API
  phrasing_intents:
  - id: teamPreferencesList
    intent: Get a team's platform preferences
    question: What platform preferences are set for my team?
  - id: teamPreferencesUpdate
    intent: Update a team's platform preferences
    question: How do I change a team's platform preferences?
  phrasing_ops: 2
  slug: heroku-team-preferences-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Space API from Heroku — 1 operation(s) for team space.
  name: Heroku Team Space API
  phrasing_intents:
  - id: teamSpaceList
    intent: List spaces owned by a team
    question: Which spaces does a team own?
  phrasing_ops: 1
  slug: heroku-team-space-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Telemetry Drain API from Heroku — 4 operation(s) for telemetry drain.
  name: Heroku Telemetry Drain API
  phrasing_intents:
  - id: telemetryDrainCreate
    intent: Send app telemetry to an exporter
    question: How do I export my app's telemetry to a monitoring service?
  - id: telemetryDrainListByApp
    intent: List telemetry drains for an app
    question: Which telemetry drains are attached to my app?
  - id: telemetryDrainListBySpace
    intent: List telemetry drains for a space
    question: Which telemetry drains exist in a space?
  - id: telemetryDrainUpdate
    intent: Update a telemetry drain
    question: Can I change the exporter of an existing telemetry drain?
  - id: telemetryDrainDelete
    intent: Delete a telemetry drain
    question: How do I stop exporting telemetry from an app?
  - id: telemetryDrainInfo
    intent: Get a telemetry drain
    question: How do I see the exporter of a telemetry drain?
  phrasing_ops: 6
  slug: heroku-telemetry-drain-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Test Case API from Heroku — 1 operation(s) for test case.
  name: Heroku Test Case API
  phrasing_intents:
  - id: testCaseList
    intent: List test cases in a test run
    question: Which test cases were run in a test run?
  phrasing_ops: 1
  slug: heroku-test-case-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Test Node API from Heroku — 1 operation(s) for test node.
  name: Heroku Test Node API
  phrasing_intents:
  - id: testNodeList
    intent: List test nodes in a test run
    question: Which test nodes ran in a given test run?
  phrasing_ops: 1
  slug: heroku-test-node-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Test Run API from Heroku — 5 operation(s) for test run.
  name: Heroku Test Run API
  phrasing_intents:
  - id: testRunCreate
    intent: Start a test run on a branch
    question: How do I kick off a test run for a commit on a branch?
  - id: testRunInfo
    intent: Get a test run's status
    question: What is the status of a specific test run?
  - id: testRunList
    intent: List test runs in a pipeline
    question: Which test runs have run in a pipeline?
  - id: testRunInfoByPipeline
    intent: Get a test run of a pipeline
    question: What is the status of a specific test run in my pipeline?
  - id: testRunUpdate
    intent: Update a test run's status
    question: How do I mark a test run as failed with a message?
  phrasing_ops: 5
  slug: heroku-test-run-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The User Preferences API from Heroku — 1 operation(s) for user preferences.
  name: Heroku User Preferences API
  phrasing_intents:
  - id: userPreferencesList
    intent: List a user's preferences
    question: What timezone and default organization are set for a user?
  - id: userPreferencesUpdate
    intent: Update a user's preferences
    question: How do I change a user's default timezone?
  phrasing_ops: 2
  slug: heroku-user-preferences-api
artifact_total: 185
collections:
- collection_type: postman
  name: Heroku Platform Account API
  slug: postman-heroku-account-api
- collection_type: postman
  name: Heroku Platform Account Add-ons API
  slug: postman-heroku-add-ons-api
- collection_type: postman
  name: Heroku Platform Account Apps API
  slug: postman-heroku-apps-api
- collection_type: postman
  name: Heroku Platform Account Builds API
  slug: postman-heroku-builds-api
- collection_type: postman
  name: Heroku Platform Account Collaborators API
  slug: postman-heroku-collaborators-api
- collection_type: postman
  name: Heroku Platform Account Config Vars API
  slug: postman-heroku-config-vars-api
- collection_type: postman
  name: Heroku Platform Account Domains API
  slug: postman-heroku-domains-api
- collection_type: postman
  name: Heroku Platform Account Dynos API
  slug: postman-heroku-dynos-api
- collection_type: postman
  name: Heroku Platform Account Formation API
  slug: postman-heroku-formation-api
- collection_type: postman
  name: Heroku Platform Account Log Sessions API
  slug: postman-heroku-log-sessions-api
- collection_type: postman
  name: Heroku Platform Account Pipelines API
  slug: postman-heroku-pipelines-api
- collection_type: postman
  name: Heroku Platform Account Regions API
  slug: postman-heroku-regions-api
- collection_type: postman
  name: Heroku Platform Account Releases API
  slug: postman-heroku-releases-api
- collection_type: postman
  name: Heroku Platform Account Stacks API
  slug: postman-heroku-stacks-api
- collection_type: open
  name: Heroku Platform Account API
  slug: open-heroku-account-api
- collection_type: open
  name: Heroku Platform Account Add-ons API
  slug: open-heroku-add-ons-api
- collection_type: open
  name: Heroku App Webhooks
  slug: open-heroku-app-webhooks-asyncapi
- collection_type: open
  name: Heroku Platform Account Apps API
  slug: open-heroku-apps-api
- collection_type: open
  name: Heroku Platform Account Builds API
  slug: open-heroku-builds-api
- collection_type: open
  name: Heroku Platform Account Collaborators API
  slug: open-heroku-collaborators-api
- collection_type: open
  name: Heroku Platform Account Config Vars API
  slug: open-heroku-config-vars-api
- collection_type: open
  name: Heroku Platform Account Domains API
  slug: open-heroku-domains-api
- collection_type: open
  name: Heroku Platform Account Dynos API
  slug: open-heroku-dynos-api
- collection_type: open
  name: Heroku Platform Account Formation API
  slug: open-heroku-formation-api
- collection_type: open
  name: Heroku Platform Account Log Sessions API
  slug: open-heroku-log-sessions-api
- collection_type: open
  name: Heroku Platform Account Pipelines API
  slug: open-heroku-pipelines-api
- collection_type: open
  name: Heroku Platform API
  slug: open-heroku-platform-api
- collection_type: open
  name: Heroku Platform Account Regions API
  slug: open-heroku-regions-api
- collection_type: open
  name: Heroku Platform Account Releases API
  slug: open-heroku-releases-api
- collection_type: open
  name: Heroku Platform Account Stacks API
  slug: open-heroku-stacks-api
common:
- group: design
  href: https://artifacts.apis.io/heroku/rules/heroku-rules.yml
  title: ''
  type: Spectral
  url: rules/heroku-rules.yml
- group: design
  href: https://artifacts.apis.io/heroku/rules/heroku-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/heroku-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/heroku/json-ld/heroku-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heroku-context.jsonld
- group: design
  href: https://artifacts.apis.io/heroku/vocabulary/heroku-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heroku-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heroku/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heroku/data-model/heroku-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heroku-data-model.yml
- group: build
  href: https://artifacts.apis.io/heroku/cli/heroku-cli.yml
  title: ''
  type: CLI
  url: cli/heroku-cli.yml
- group: operate
  href: https://artifacts.apis.io/heroku/changelog/heroku-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heroku-changelog.yml
- group: design
  href: https://artifacts.apis.io/heroku/conventions/heroku-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heroku-conventions.yml
- group: auth
  href: https://artifacts.apis.io/heroku/scopes/heroku-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/heroku-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://devcenter.heroku.com/articles/api-compatibility-policy
- group: design
  href: https://artifacts.apis.io/heroku/lifecycle/heroku-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heroku-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/heroku/errors/heroku-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/heroku-error-codes.yml
- group: design
  href: https://artifacts.apis.io/heroku/errors/heroku-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heroku-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heroku/conformance/heroku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heroku-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heroku/llms/heroku-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heroku-llms.txt
- group: build
  href: https://artifacts.apis.io/heroku/mcp/heroku-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/heroku-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/heroku/mcp/heroku-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heroku-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heroku/well-known/heroku-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heroku-well-known.yml
- group: other
  href: https://artifacts.apis.io/heroku/hosts/heroku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heroku-hosts.yml
- group: build
  href: https://artifacts.apis.io/heroku/integrations/heroku-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heroku-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heroku/vendors/heroku-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heroku-vendors.yml
- group: build
  href: https://artifacts.apis.io/heroku/packages/heroku-packages.yml
  title: ''
  type: SDKs
  url: packages/heroku-packages.yml
- group: build
  href: https://artifacts.apis.io/heroku/packages/heroku-packages.yml
  title: ''
  type: Packages
  url: packages/heroku-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.heroku.com/policy/security/
- group: commercial
  href: https://artifacts.apis.io/heroku/plans/heroku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heroku-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heroku/rate-limits/heroku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heroku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heroku/finops/heroku-finops.yml
  title: ''
  type: FinOps
  url: finops/heroku-finops.yml
- group: other
  href: https://artifacts.apis.io/heroku/capabilities/heroku-capability-edges.yml
  title: Heroku Business Capability Map
  type: CapabilityMap
  url: capabilities/heroku-capability-edges.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/heroku/overview
- group: agent
  href: https://artifacts.apis.io/heroku/agentic-access/heroku-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heroku-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/heroku/security/heroku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heroku-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/heroku/authentication/heroku-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heroku-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heroku
- group: start
  title: ''
  type: Portal
  url: https://devcenter.heroku.com/
- group: company
  title: ''
  type: Website
  url: https://www.heroku.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://devcenter.heroku.com/start
- group: docs
  title: ''
  type: Documentation
  url: https://devcenter.heroku.com/
- group: start
  title: ''
  type: Signup
  url: https://signup.heroku.com/
- group: start
  title: ''
  type: Login
  url: https://id.heroku.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heroku.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.heroku.com/
- group: operate
  title: ''
  type: Support
  url: https://help.heroku.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heroku.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heroku
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heroku.com/policy/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heroku.com/policy/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://devcenter.heroku.com/articles/platform-api-reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://devcenter.heroku.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.heroku.com/developers/
- group: agent
  title: ''
  type: LlmsText
  url: https://heroku.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/heroku/heroku-claude-plugin
created: '2025-02-08'
description: Heroku is a cloud platform as a service (PaaS) that enables developers to build, run, and operate applications entirely in the cloud. The Heroku Platform API enables programmatic access to Heroku's features for app deployment, scaling, and management.
features:
- 'Eco Dynos: $5/mo for 1,000 dyno-hours pool (sleeps when idle)'
- 'Basic Dyno: $7/mo, never sleeps, 512 MB RAM'
- 'Standard-1X: $25/mo, 512 MB RAM, horizontal scaling'
- 'Standard-2X: $50/mo, 1 GB RAM'
- 'Performance-M/L/XL/2XL: $250-$1,500/mo, dedicated infra'
- 'Heroku Postgres Essential: $5-$9/mo (hobby)'
- 'Heroku Postgres Standard: $50-$200/mo (production)'
- 'Heroku Postgres Premium: $200-$350/mo (HA)'
- 'Heroku Key-Value Store (Redis-compatible): $3-$120/mo'
- 'Platform API: 4,500 req/hr/token rate limit'
- Buildpacks for languages (Node, Ruby, Python, Java, Go, etc.)
- Heroku Connect for Salesforce sync (separate)
- Heroku Add-ons marketplace
- Pipelines for staging→production promotion
- Review apps for PR previews
- Salesforce-owned with Salesforce integration
finops:
- has_sources: true
  method: derived
  name: Heroku Finops
  primary_unit: dyno
  service_category: ''
  slug: heroku-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heroku.png
json_schemas:
- name: Account
  property_count: 16
  slug: heroku-account
- name: Addon
  property_count: 12
  slug: heroku-addon
- name: App
  property_count: 20
  slug: heroku-app
- name: Build
  property_count: 11
  slug: heroku-build
- name: Collaborator
  property_count: 7
  slug: heroku-collaborator
- name: Domain
  property_count: 11
  slug: heroku-domain
- name: Dyno
  property_count: 11
  slug: heroku-dyno
- name: Formation
  property_count: 8
  slug: heroku-formation
- name: PipelineCoupling
  property_count: 6
  slug: heroku-pipeline-coupling
- name: Pipeline
  property_count: 5
  slug: heroku-pipeline
- name: PipelineCoupling
  property_count: 6
  slug: heroku-pipelinecoupling
- name: Release
  property_count: 11
  slug: heroku-release
json_structures:
- name: Heroku Structure
  property_count: 0
  slug: heroku-structure
jsonld:
- class_count: 90
  name: Heroku Context
  property_count: 268
  slug: heroku-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.heroku.com requiring OAuth; 32 tools listed.
  name: Heroku MCP Server
  slug: heroku-mcp-server
modified: '2026-11-25'
name: Heroku
nav: Providers
network: true
overview: 'Heroku publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 111 APIs, including Account API, Add-ons API, Apps API, and 108 more. Tagged areas include Application Deployment, Cloud Platform, DevOps, and Platform-as-a-Service.


  The Heroku catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Heroku''s developer surface includes CLI, changelog, authentication, developer portal, getting-started guide, documentation, signup flow, and 46 more developer resources.'
plans:
- name: Heroku Plans Pricing
  plan_count: 20
  slug: heroku-plans-pricing
- name: Heroku Price Estimates
  plan_count: 0
  slug: heroku-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: Heroku Rate Limits
  slug: heroku-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Heroku — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: heroku-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Heroku API Rules
  rule_count: 67
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 15
  slug: heroku-rules
scopes:
- name: Heroku Scopes
  scope_count: 6
  slug: heroku-scopes
  summary_line: 6 scopes
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.94
  coverage:
    artifact_dirs: 46
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 75.0
    discoverability: 66.7
    operational_transparency: 61.9
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 111
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/heroku/heroku-2026-06-20T182649.png
security:
- kind: authentication
  name: Heroku Authentication
  slug: heroku-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Heroku Domain Security
  slug: heroku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: heroku-deploy-app
  slug: heroku-deploy-app
  url: https://artifacts.apis.io/heroku/skills/heroku-deploy-app.md
- name: heroku-promote-pipeline
  slug: heroku-promote-pipeline
  url: https://artifacts.apis.io/heroku/skills/heroku-promote-pipeline.md
- name: heroku-rollback-release
  slug: heroku-rollback-release
  url: https://artifacts.apis.io/heroku/skills/heroku-rollback-release.md
slug: heroku
tags:
- Application Deployment
- Cloud Platform
- DevOps
- Platform-as-a-Service
website: https://www.heroku.com/
---
