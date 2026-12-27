---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 523
  human_in_the_loop: 7
  name: inference-sh Agentic Access
  operation_count: 863
  slug: inference-sh-agentic-access
  summary_line: 863 operations · 523 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The agent-runs API from inference-sh — 6 operation(s) for agent-runs.
  name: inference-sh Agent Runs API
  phrasing_intents:
  - id: getAgentRuns
    intent: List agent runs
    question: Which agent runs have been executed?
  - id: postAgentRunsList
    intent: Create a list of agent runs
    question: How do I create a list of agent runs?
  - id: getAgentRunsById
    intent: Get an agent run
    question: What happened in a specific agent run?
  - id: postAgentRunsByIdCancel
    intent: Cancel an agent run
    question: How do I stop an agent run that is still running?
  - id: getAgentRunsByIdInterrupts
    intent: List interrupts on an agent run
    question: Which interrupts were recorded for an agent run?
  - id: deleteAgentRunsByIdStream
    intent: Delete an agent run's stream
    question: How do I delete an agent run's stream?
  - id: getAgentRunsByIdStream
    intent: Stream an agent run's output
    question: How do I stream the output of an agent run?
  - id: headAgentRunsByIdStream
    intent: Check an agent run's stream
    question: Does an agent run have a stream?
  phrasing_ops: 12
  slug: inference-sh-agent-runs-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The agents API from inference-sh — 45 operation(s) for agents.
  name: inference-sh Agents API
  phrasing_intents:
  - id: getAgents
    intent: List agents
    question: Which agents have I created?
  - id: postAgents
    intent: Create an agent
    question: How do I create a new agent?
  - id: getAgentsHookEvents
    intent: List agent hook events
    question: What hook events have my agents fired?
  - id: getAgentsInternalTools
    intent: List agent internal tools
    question: Which internal tools does my agent have?
  - id: postAgentsList
    intent: Create an agents list
    question: How do I create a list of agents?
  - id: postAgentsMessage
    intent: Send a message to an agent
    question: How do I send a message to an agent?
  - id: postAgentsMessages
    intent: Send several messages to an agent
    question: Can I send a sequence of messages to an agent?
  - id: postAgentsRun
    intent: Run an agent
    question: How do I run an agent?
  phrasing_ops: 50
  slug: inference-sh-agents-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The api-keys API from inference-sh — 4 operation(s) for api-keys.
  name: inference-sh API Keys API
  phrasing_intents:
  - id: getApikeys
    intent: List API keys
    question: Which API keys have I created?
  - id: postApikeys
    intent: Create an API key
    question: How do I generate a new API key?
  - id: postApikeysList
    intent: Create a batch of API keys
    question: Can I create several API keys in one request?
  - id: deleteApikeysById
    intent: Delete an API key
    question: How do I revoke an API key I no longer need?
  - id: getScopes
    intent: List API scopes
    question: What scopes can an API key be granted?
  phrasing_ops: 5
  slug: inference-sh-api-keys-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The apps API from inference-sh — 21 operation(s) for apps.
  name: inference-sh Apps API
  phrasing_intents:
  - id: getApps
    intent: List apps
    question: Which apps have I created?
  - id: postApps
    intent: Create an app
    question: How do I create a new app?
  - id: postAppsList
    intent: Create an app list
    question: Can I create a list of apps?
  - id: postAppsRun
    intent: Run an app
    question: How do I run an app?
  - id: deleteAppsById
    intent: Delete an app
    question: How do I delete an app?
  - id: getAppsById
    intent: Get an app
    question: How do I look up one app by its ID?
  - id: patchAppsById
    intent: Update an app
    question: How do I update an existing app?
  - id: postAppsById
    intent: Create an app by ID
    question: Can I create an app using a specific ID?
  phrasing_ops: 26
  slug: inference-sh-apps-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The artifacts API from inference-sh — 31 operation(s) for artifacts.
  name: inference-sh Artifacts API
  phrasing_intents:
  - id: getArtifacts
    intent: List artifacts
    question: Which artifacts have I uploaded?
  - id: postArtifacts
    intent: Create an artifact
    question: How do I upload a new artifact?
  - id: getArtifactsGuidance
    intent: Get guidance for artifacts
    question: What guidance does the artifact service give?
  - id: postArtifactsList
    intent: Create an artifact list
    question: Can I create a list of artifacts?
  - id: deleteArtifactsById
    intent: Delete an artifact by id
    question: How do I delete an artifact?
  - id: getArtifactsById
    intent: Get an artifact by id
    question: How do I fetch one artifact by id?
  - id: postArtifactsById
    intent: Create an artifact with an id
    question: Can I create an artifact and choose its id?
  - id: getArtifactsByIdAssets
    intent: List an artifact's assets
    question: What assets belong to an artifact?
  phrasing_ops: 44
  slug: inference-sh-artifacts-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The auth API from inference-sh — 47 operation(s) for auth.
  name: inference-sh Auth API
  phrasing_intents:
  - id: getAuthCallbackByProvider
    intent: Get the OAuth callback URL for a provider
    question: What callback URL does my app need for a given OAuth provider?
  - id: postAuthCallbackByProvider
    intent: Create the OAuth callback URL for a provider
    question: How do I set up a callback URL for a new OAuth provider?
  - id: getAuthLinkAccount
    intent: Get the account linking URL
    question: Where do I send a user to link their account to another service?
  - id: postAuthLinkAccount
    intent: Create the account linking URL
    question: How do I generate a link-account URL for a user?
  - id: getAuthLoginByProvider
    intent: Get the login URL for a provider
    question: What login URL do I send a user to for a given provider?
  - id: postAuthLogout
    intent: Log out the current user
    question: How do I sign a user out of their session?
  - id: postAuthMagicLinkSend
    intent: Send a magic link to a user
    question: How do I send a magic link to a user's email?
  - id: getAuthMagicLinkVerify
    intent: Get the magic link verification URL
    question: What URL does a magic link open to verify the user?
  phrasing_ops: 53
  slug: inference-sh-auth-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The auth-providers API from inference-sh — 3 operation(s) for auth-providers.
  name: inference-sh Auth Providers API
  phrasing_intents:
  - id: getAuthProviders
    intent: List authentication providers
    question: Which authentication providers are configured for my account?
  - id: postAuthProviders
    intent: Create an authentication provider
    question: How do I add a new authentication provider?
  - id: getAuthProvidersHooks
    intent: List authentication provider hooks
    question: What hooks are set up for my auth providers?
  - id: deleteAuthProvidersById
    intent: Delete an authentication provider
    question: How do I remove an auth provider?
  - id: getAuthProvidersById
    intent: Get an authentication provider
    question: How do I look up one auth provider by id?
  - id: putAuthProvidersById
    intent: Replace an authentication provider
    question: How do I replace an existing auth provider?
  phrasing_ops: 6
  slug: inference-sh-auth-providers-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The billing API from inference-sh — 39 operation(s) for billing.
  name: inference-sh Billing API
  phrasing_intents:
  - id: getBilling
    intent: Get the account's billing overview
    question: What does my overall billing look like right now?
  - id: getBillingBalance
    intent: Get the account's billing balance
    question: How much money is left on my account balance?
  - id: postBillingCharge
    intent: Charge the account for a usage item
    question: How do I bill my account for a specific usage item?
  - id: postBillingCheckout
    intent: Start a billing checkout
    question: How do I start a billing checkout for a purchase?
  - id: postBillingCheckoutSuccess
    intent: Confirm a billing checkout was paid
    question: How do I confirm a billing checkout was paid?
  - id: deleteBillingPaymentMethod
    intent: Remove the billing payment method
    question: How do I remove my saved payment method?
  - id: postBillingPaymentMethodSetup
    intent: Start a payment method setup
    question: How do I set up a new payment method for billing?
  - id: postBillingPaymentMethodSuccess
    intent: Confirm a payment method setup was completed
    question: How do I confirm a payment method setup was completed?
  phrasing_ops: 43
  slug: inference-sh-billing-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The bounties API from inference-sh — 1 operation(s) for bounties.
  name: inference-sh Bounties API
  phrasing_intents:
  - id: getBounties
    intent: List bounties
    question: What bounties are open on inference.sh?
  phrasing_ops: 1
  slug: inference-sh-bounties-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The chats API from inference-sh — 27 operation(s) for chats.
  name: inference-sh Chats API
  phrasing_intents:
  - id: getChats
    intent: List my chat conversations
    question: Which chat conversations have I had?
  - id: postChats
    intent: Start a new chat conversation
    question: How do I start a new chat conversation?
  - id: postChatsList
    intent: Create a batch of chat conversations
    question: Can I create several chat conversations in one request?
  - id: deleteChatsMessagesByIdStream
    intent: Delete a chat's message stream
    question: Can I clear all messages from a chat conversation?
  - id: getChatsMessagesByIdStream
    intent: Stream the messages of a chat
    question: How do I read the messages of a chat conversation as they arrive?
  - id: headChatsMessagesByIdStream
    intent: Check a chat's message stream exists
    question: Is there a lightweight way to check a chat's message stream exists?
  - id: optionsChatsMessagesByIdStream
    intent: Describe a chat's message stream
    question: What methods does a chat's message stream support?
  - id: patchChatsMessagesByIdStream
    intent: Update a chat's message stream
    question: Can I edit the messages already sent in a chat?
  phrasing_ops: 46
  slug: inference-sh-chats-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The companies API from inference-sh — 2 operation(s) for companies.
  name: inference-sh Companies API
  phrasing_intents:
  - id: getCompanies
    intent: List companies
    question: Which companies are in the inference.sh database?
  - id: getCompaniesBySlug
    intent: Get a company by slug
    question: How do I look up a company by its slug?
  phrasing_ops: 2
  slug: inference-sh-companies-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The consent API from inference-sh — 2 operation(s) for consent.
  name: inference-sh Consent API
  phrasing_intents:
  - id: postConsentTerms
    intent: Create consent terms
    question: How do I define the terms users must accept before using my model?
  - id: getConsentTermsVersion
    intent: Get the consent terms version
    question: Which version of the consent terms are currently in effect?
  phrasing_ops: 2
  slug: inference-sh-consent-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The content API from inference-sh — 12 operation(s) for content.
  name: inference-sh Content API
  phrasing_intents:
  - id: getContentMedia
    intent: List content media
    question: What media assets have been uploaded to my content library?
  - id: postContentMediaList
    intent: Create a content media list
    question: How do I group several media files into a list for my content?
  - id: postContentMediaUpload
    intent: Upload content media
    question: How do I upload a new image or video to my content library?
  - id: deleteContentMediaById
    intent: Delete content media
    question: How do I remove a media file from my content library?
  - id: postContentMenus
    intent: Create content menus
    question: How do I create a navigation menu for my content?
  - id: deleteContentMenusById
    intent: Delete a content menu
    question: How do I remove a navigation menu?
  - id: postContentMenusById
    intent: Create a content menu at an id
    question: Can I create a menu at a specific id?
  - id: postContentPages
    intent: Create content pages
    question: How do I create a new content page?
  phrasing_ops: 14
  slug: inference-sh-content-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The credentials API from inference-sh — 12 operation(s) for credentials.
  name: inference-sh Credentials API
  phrasing_intents:
  - id: getCredentials
    intent: List my API credentials
    question: Which API keys and tokens have I stored?
  - id: postCredentials
    intent: Create an API credential
    question: How do I generate a new API key?
  - id: getCredentialsAvailable
    intent: List credentials available to me
    question: Which credentials can I use right now?
  - id: getCredentialsCapabilities
    intent: List credential capabilities
    question: What can each credential type do?
  - id: postCredentialsCheck
    intent: Check an API credential
    question: How do I verify an API key works?
  - id: getCredentialsConfigs
    intent: List credential configs
    question: What credential configurations are set up?
  - id: postCredentialsList
    intent: List credentials with a filter
    question: Can I list credentials that match a filter?
  - id: postCredentialsOauthComplete
    intent: Complete an OAuth credential flow
    question: How do I finish an OAuth login and save the token?
  phrasing_ops: 15
  slug: inference-sh-credentials-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The csp-reports API from inference-sh — 1 operation(s) for csp-reports.
  name: inference-sh Csp Reports API
  phrasing_intents:
  - id: postCspReports
    intent: Submit a Content Security Policy report
    question: How do I send a browser Content Security Policy violation report to inference.sh?
  phrasing_ops: 1
  slug: inference-sh-csp-reports-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The engines API from inference-sh — 24 operation(s) for engines.
  name: inference-sh Engines API
  phrasing_intents:
  - id: getEngines
    intent: List inference engines
    question: Which inference engines are available?
  - id: postEngines
    intent: Create an inference engine
    question: How do I create a new inference engine?
  - id: postEnginesEnroll
    intent: Enroll an engine for inference
    question: Can I enroll an engine so it can be used for inference?
  - id: postEnginesList
    intent: List engines via a POST request
    question: Is there a POST endpoint that returns a list of engines?
  - id: postEnginesRegister
    intent: Register an engine for inference
    question: How do I register an engine so it can be used for inference?
  - id: getEnginesReleases
    intent: List engine releases
    question: What engine releases are available?
  - id: postEnginesResources
    intent: Create engine resources
    question: Can I create resources for an engine?
  - id: deleteEnginesStream
    intent: Delete the engine stream
    question: Can I delete the engine stream?
  phrasing_ops: 39
  slug: inference-sh-engines-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The events API from inference-sh — 1 operation(s) for events.
  name: inference-sh Events API
  phrasing_intents:
  - id: deleteEvents
    intent: Delete all events
    question: How do I clear every event?
  - id: getEvents
    intent: List events
    question: What events have been recorded?
  - id: headEvents
    intent: Check whether events exist
    question: Are there any events recorded?
  - id: optionsEvents
    intent: Describe the events endpoint
    question: What methods does the events endpoint support?
  - id: patchEvents
    intent: Update events
    question: How do I update existing events?
  - id: postEvents
    intent: Create events
    question: How do I add new events?
  - id: putEvents
    intent: Replace all events
    question: How do I overwrite every event with a new set?
  phrasing_ops: 7
  slug: inference-sh-events-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The execs API from inference-sh — 5 operation(s) for execs.
  name: inference-sh Execs API
  phrasing_intents:
  - id: getExecs
    intent: List running execs
    question: Which long-running execs are currently running?
  - id: postExecsList
    intent: Create a list of execs
    question: How do I create a new list of execs?
  - id: getExecsById
    intent: Get an exec by id
    question: How do I fetch one running exec by its id?
  - id: getExecsByIdOutput
    intent: Get an exec's output
    question: How do I read the output of a running exec?
  - id: postExecsByIdSignal
    intent: Signal an exec
    question: How do I send a signal to stop a running exec?
  phrasing_ops: 5
  slug: inference-sh-execs-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The _f API from inference-sh — 1 operation(s) for _f.
  name: inference-sh F API
  phrasing_intents:
  - id: getFByVersion*
    intent: Get the f endpoint for a version
    question: How do I fetch the f endpoint for a specific version?
  phrasing_ops: 1
  slug: inference-sh-f-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The feedback API from inference-sh — 5 operation(s) for feedback.
  name: inference-sh Feedback API
  phrasing_intents:
  - id: getFeedback
    intent: List feedback items
    question: What feedback has been submitted on inference.sh?
  - id: postFeedback
    intent: Submit feedback
    question: How do I submit feedback on a model or prompt?
  - id: getFeedbackStats
    intent: Get feedback statistics
    question: What are the overall feedback statistics?
  - id: getFeedbackById
    intent: Get a feedback item
    question: Can I fetch one feedback item by its id?
  - id: postFeedbackByIdComments
    intent: Comment on a feedback item
    question: How do I comment on a feedback item?
  - id: postFeedbackByIdVote
    intent: Vote on a feedback item
    question: How do I upvote or downvote a feedback item?
  phrasing_ops: 6
  slug: inference-sh-feedback-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The files API from inference-sh — 4 operation(s) for files.
  name: inference-sh Files API
  phrasing_intents:
  - id: getFiles
    intent: List uploaded files
    question: Which files have I uploaded to inference.sh?
  - id: postFiles
    intent: Upload a file
    question: How do I upload a new file?
  - id: getFiles*
    intent: Get a stored file
    question: What is stored in a named file?
  - id: headFiles*
    intent: Check a stored file exists
    question: Is a file with a given name present?
  - id: putFiles*
    intent: Replace a stored file
    question: How do I overwrite a file's contents?
  - id: postFilesList
    intent: Create a file list
    question: How do I create a list of files?
  - id: deleteFilesById
    intent: Delete a file by id
    question: How do I delete a file I no longer need?
  phrasing_ops: 7
  slug: inference-sh-files-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The flows API from inference-sh — 27 operation(s) for flows.
  name: inference-sh Flows API
  phrasing_intents:
  - id: getFlowruns
    intent: List flow runs
    question: Which flow runs have been executed?
  - id: postFlowruns
    intent: Start a flow run
    question: How do I kick off a flow run?
  - id: postFlowrunsList
    intent: Start several flow runs at once
    question: Can I start many flow runs in one request?
  - id: deleteFlowrunsStream
    intent: Delete the flow runs stream
    question: How do I delete the flow runs stream?
  - id: getFlowrunsStream
    intent: Stream flow runs
    question: Can I stream flow runs as they happen?
  - id: headFlowrunsStream
    intent: Check the flow runs stream
    question: Is the flow runs stream set up?
  - id: optionsFlowrunsStream
    intent: Describe the flow runs stream
    question: What methods does the flow runs stream support?
  - id: patchFlowrunsStream
    intent: Update the flow runs stream
    question: Can I change the flow runs stream?
  phrasing_ops: 63
  slug: inference-sh-flows-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The forms API from inference-sh — 10 operation(s) for forms.
  name: inference-sh Forms API
  phrasing_intents:
  - id: getForms
    intent: List forms
    question: Which forms have I created?
  - id: postForms
    intent: Create a form
    question: How do I create a new form?
  - id: getFormsCount
    intent: Count forms
    question: How many forms do I have?
  - id: postFormsList
    intent: Create a list of forms
    question: Can I create a list of forms for bulk operations?
  - id: deleteFormsById
    intent: Delete a form by id
    question: How do I delete a form?
  - id: getFormsById
    intent: Get a form by id
    question: How do I fetch one form by its id?
  - id: patchFormsById
    intent: Update a form by id
    question: Can I change just one field of a form?
  - id: putFormsById
    intent: Replace a form by id
    question: How do I overwrite a form's definition?
  phrasing_ops: 15
  slug: inference-sh-forms-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The harnesses API from inference-sh — 1 operation(s) for harnesses.
  name: inference-sh Harnesses API
  phrasing_intents:
  - id: getHarnesses
    intent: List harnesses
    question: Which harnesses are available for my inference jobs?
  phrasing_ops: 1
  slug: inference-sh-harnesses-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The health API from inference-sh — 1 operation(s) for health.
  name: inference-sh Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the service health
    question: Is the inference.sh service up and responding?
  phrasing_ops: 1
  slug: inference-sh-health-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The integrations API from inference-sh — 2 operation(s) for integrations.
  name: inference-sh Integrations API
  phrasing_intents:
  - id: deleteIntegrations
    intent: Delete all integrations
    question: How do I remove every integration?
  - id: getIntegrations
    intent: List integrations
    question: Which integrations are configured?
  - id: headIntegrations
    intent: Check integrations
    question: Is there any integrations configured?
  - id: optionsIntegrations
    intent: Describe integrations
    question: What methods does the integrations endpoint support?
  - id: patchIntegrations
    intent: Update integrations
    question: How do I change an existing integration?
  - id: postIntegrations
    intent: Create integrations
    question: How do I add a new integration?
  - id: putIntegrations
    intent: Replace all integrations
    question: How do I overwrite every integration at once?
  - id: deleteIntegrations*
    intent: Delete integrations by path
    question: How do I remove integrations for a specific path?
  phrasing_ops: 14
  slug: inference-sh-integrations-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The interrupts API from inference-sh — 1 operation(s) for interrupts.
  name: inference-sh Interrupts API
  phrasing_intents:
  - id: postInterruptsByIdResolve
    intent: Resolve an interrupt by id
    question: How do I mark an interrupt as resolved by its id?
  phrasing_ops: 1
  slug: inference-sh-interrupts-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The knowledge API from inference-sh — 17 operation(s) for knowledge.
  name: inference-sh Knowledge API
  phrasing_intents:
  - id: getKnowledge
    intent: List knowledge entries
    question: What knowledge entries exist in my workspace?
  - id: postKnowledge
    intent: Create a knowledge entry
    question: How do I add a new knowledge entry?
  - id: postKnowledgeList
    intent: Create a knowledge list
    question: Can I create a list of knowledge items?
  - id: deleteKnowledgeById
    intent: Delete a knowledge entry
    question: How do I delete a knowledge entry?
  - id: getKnowledgeById
    intent: Get a knowledge entry by id
    question: How do I fetch one knowledge entry by its id?
  - id: patchKnowledgeById
    intent: Update a knowledge entry
    question: How do I edit an existing knowledge entry?
  - id: postKnowledgeById
    intent: Create a knowledge entry with an id
    question: Can I create a knowledge entry and choose its own id?
  - id: getKnowledgeByIdLineage
    intent: Get the lineage of a knowledge entry
    question: Where did a knowledge entry come from?
  phrasing_ops: 21
  slug: inference-sh-knowledge-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The marketplace API from inference-sh — 2 operation(s) for marketplace.
  name: inference-sh Marketplace API
  phrasing_intents:
  - id: getMarketplaceByTypeByNamespaceByName
    intent: Get a marketplace by type, namespace and name
    question: How do I look up a marketplace by its type, namespace and name?
  - id: postMarketplaceByTypeByNamespaceByNameReport
    intent: Report on a marketplace
    question: How do I file a report about a marketplace?
  phrasing_ops: 2
  slug: inference-sh-marketplace-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The _mcp API from inference-sh — 3 operation(s) for _mcp.
  name: inference-sh MCP API
  phrasing_intents:
  - id: getMcpSandbox
    intent: Get the MCP sandbox page
    question: Where is the MCP sandbox hosted?
  - id: getMcpSandboxJs
    intent: Get the MCP sandbox JavaScript
    question: Where do I get the MCP sandbox JavaScript file?
  - id: deleteMcp
    intent: Delete the MCP configuration
    question: How do I delete the MCP configuration?
  - id: getMcp
    intent: Get the MCP configuration
    question: What is the current MCP configuration?
  - id: headMcp
    intent: Check the MCP configuration exists
    question: Is there an MCP configuration?
  - id: optionsMcp
    intent: Describe the MCP endpoint
    question: What methods does the MCP endpoint support?
  - id: patchMcp
    intent: Update the MCP configuration
    question: How do I change just one field of the MCP configuration?
  - id: postMcp
    intent: Create an MCP configuration
    question: How do I create a new MCP configuration?
  phrasing_ops: 9
  slug: inference-sh-mcp-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The mcp-connections API from inference-sh — 2 operation(s) for mcp-connections.
  name: inference-sh MCP Connections API
  phrasing_intents:
  - id: getMcpConnections
    intent: List MCP connections
    question: Which MCP connections are configured?
  - id: postMcpConnections
    intent: Create an MCP connection
    question: How do I add a new MCP connection?
  - id: deleteMcpConnectionsById
    intent: Delete an MCP connection
    question: How do I remove an MCP connection?
  - id: getMcpConnectionsById
    intent: Get an MCP connection
    question: What are the details of one MCP connection?
  phrasing_ops: 4
  slug: inference-sh-mcp-connections-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The mcp-servers API from inference-sh — 16 operation(s) for mcp-servers.
  name: inference-sh MCP Servers API
  phrasing_intents:
  - id: getMcpServers
    intent: List MCP servers
    question: Which MCP servers are available?
  - id: postMcpServers
    intent: Create an MCP server
    question: How do I create a new MCP server?
  - id: postMcpServersList
    intent: Create a batch of MCP servers
    question: Can I create several MCP servers in one request?
  - id: deleteMcpServersById
    intent: Delete an MCP server
    question: How do I delete an MCP server?
  - id: getMcpServersById
    intent: Get an MCP server
    question: What are the details of one MCP server?
  - id: putMcpServersById
    intent: Replace an MCP server
    question: How do I replace an MCP server's configuration?
  - id: postMcpServersByIdRefresh
    intent: Refresh an MCP server
    question: How do I refresh an MCP server's state?
  - id: postMcpServersByIdVisibility
    intent: Set an MCP server's visibility
    question: How do I make an MCP server public or private?
  phrasing_ops: 25
  slug: inference-sh-mcp-servers-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The mcp-ui-pages API from inference-sh — 1 operation(s) for mcp-ui-pages.
  name: inference-sh MCP UI Pages API
  phrasing_intents:
  - id: getMcpUiPagesByHash
    intent: Get an MCP UI page by hash
    question: How do I load the MCP UI page for a given hash?
  phrasing_ops: 1
  slug: inference-sh-mcp-ui-pages-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The menus API from inference-sh — 4 operation(s) for menus.
  name: inference-sh Menus API
  phrasing_intents:
  - id: getMenus
    intent: List all menus
    question: Which menus are available to list?
  - id: postMenusList
    intent: Create a menu list
    question: How do I create a new menu list?
  - id: getMenusSlugBySlug
    intent: Get a menu by slug
    question: How do I fetch a menu using its slug?
  - id: getMenusById
    intent: Get a menu by ID
    question: How do I fetch a menu by its ID?
  phrasing_ops: 4
  slug: inference-sh-menus-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The models API from inference-sh — 2 operation(s) for models.
  name: inference-sh Models API
  phrasing_intents:
  - id: postModelsOpenaiChatCompletions
    intent: Send a chat completion request to OpenAI models
    question: How do I send a chat message to an OpenAI model through inference.sh?
  - id: getModelsOpenaiModels
    intent: List OpenAI-compatible models
    question: Which OpenAI models can I call through inference.sh?
  phrasing_ops: 2
  slug: inference-sh-models-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The notifications API from inference-sh — 2 operation(s) for notifications.
  name: inference-sh Notifications API
  phrasing_intents:
  - id: getNotificationsPreferences
    intent: Get my notification preferences
    question: Which notifications am I subscribed to?
  - id: postNotificationsPreferences
    intent: Set notification preferences
    question: How do I choose which notifications I receive?
  - id: postNotificationsUnsubscribe
    intent: Unsubscribe from notifications
    question: How do I stop receiving notifications?
  phrasing_ops: 3
  slug: inference-sh-notifications-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The oauth-callback API from inference-sh — 1 operation(s) for oauth-callback.
  name: inference-sh OAUTH Callback API
  phrasing_intents:
  - id: postOauthCallbackNotice
    intent: Notify of an OAuth callback
    question: How does a service report that an OAuth callback was received?
  phrasing_ops: 1
  slug: inference-sh-oauth-callback-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The openapi.json API from inference-sh — 1 operation(s) for openapi.json.
  name: inference-sh Openapi.json API
  phrasing_intents:
  - id: getOpenapiJson
    intent: Get the API's OpenAPI document
    question: Where can I download the OpenAPI spec for this API?
  phrasing_ops: 1
  slug: inference-sh-openapi-json-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The orgs API from inference-sh — 19 operation(s) for orgs.
  name: inference-sh Orgs API
  phrasing_intents:
  - id: postOrgs
    intent: Create an organization
    question: How do I create a new organization?
  - id: getOrgsByIdOrSlug
    intent: Look up an organization by slug
    question: How do I find an organization by its slug?
  - id: postOrgsById
    intent: Create an organization with a chosen id
    question: Can I create an organization with a specific id?
  - id: getOrgsByIdAdmins
    intent: List an organization's admins
    question: Who are the admins of an organization?
  - id: postOrgsByIdAdmins
    intent: Add an admin to an organization
    question: How do I make a user an admin of an organization?
  - id: deleteOrgsByIdAdminsByUserId
    intent: Remove an admin from an organization
    question: How do I remove a user from an organization's admins?
  - id: getOrgsByIdDomains
    intent: List an organization's domains
    question: Which domains are attached to an organization?
  - id: deleteOrgsByIdRules
    intent: Remove all rules from an organization
    question: How do I clear every rule from an organization?
  phrasing_ops: 29
  slug: inference-sh-orgs-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The pages API from inference-sh — 7 operation(s) for pages.
  name: inference-sh Pages API
  phrasing_intents:
  - id: getPages
    intent: List pages
    question: Which pages are published on inference.sh?
  - id: postPagesList
    intent: Create a pages list
    question: How do I generate a list of pages for a report?
  - id: getPagesPathByType*
    intent: Find pages by path type
    question: What pages exist under a given path type?
  - id: getPagesSlugBySlug
    intent: Get a page by slug
    question: How do I fetch a page when I know its slug?
  - id: getPagesById
    intent: Get a page by id
    question: How do I fetch a single page by its id?
  - id: getPagesByIdComments
    intent: List a page's comments
    question: What comments have been left on a page?
  - id: postPagesByIdCommentsList
    intent: Create a comments list for a page
    question: How do I generate a comments list for a page?
  phrasing_ops: 7
  slug: inference-sh-pages-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The pins API from inference-sh — 3 operation(s) for pins.
  name: inference-sh Pins API
  phrasing_intents:
  - id: getPins
    intent: List pinned items
    question: Which items are pinned right now?
  - id: putPinsByKind
    intent: Replace all pins of a kind
    question: How do I replace every pin of one kind?
  - id: deletePinsByKindById
    intent: Delete a pinned item
    question: How do I remove a pinned item?
  - id: putPinsByKindById
    intent: Replace one pin of a kind
    question: Can I replace a single pinned item by its kind and id?
  phrasing_ops: 4
  slug: inference-sh-pins-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The plans API from inference-sh — 1 operation(s) for plans.
  name: inference-sh Plans API
  phrasing_intents:
  - id: getPlans
    intent: List pricing plans
    question: What pricing plans does inference.sh offer?
  phrasing_ops: 1
  slug: inference-sh-plans-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The projects API from inference-sh — 3 operation(s) for projects.
  name: inference-sh Projects API
  phrasing_intents:
  - id: getProjects
    intent: List my projects
    question: Which projects do I have in inference.sh?
  - id: postProjects
    intent: Create a project
    question: How do I create a new project?
  - id: postProjectsList
    intent: Create a batch of projects
    question: Can I create several projects in one request?
  - id: deleteProjectsById
    intent: Delete a project
    question: How do I delete a project?
  - id: getProjectsById
    intent: Get a project
    question: What are the details of one project?
  - id: patchProjectsById
    intent: Update a project
    question: How do I rename or edit a project?
  - id: postProjectsById
    intent: Create a project at a given id
    question: Can I create a project with a specific id?
  phrasing_ops: 7
  slug: inference-sh-projects-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The publications API from inference-sh — 2 operation(s) for publications.
  name: inference-sh Publications API
  phrasing_intents:
  - id: getPublications
    intent: List publications
    question: Which publications are available on inference.sh?
  - id: postPublications
    intent: Create a publication
    question: How do I publish a new paper?
  - id: deletePublicationsById
    intent: Delete a publication
    question: How do I delete a publication?
  - id: getPublicationsById
    intent: Get a publication
    question: How do I fetch one publication by id?
  - id: patchPublicationsById
    intent: Update a publication
    question: How do I edit a single field on a publication?
  - id: putPublicationsById
    intent: Replace a publication
    question: How do I overwrite a publication record completely?
  phrasing_ops: 6
  slug: inference-sh-publications-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The ready API from inference-sh — 1 operation(s) for ready.
  name: inference-sh Ready API
  phrasing_intents:
  - id: getReady
    intent: Check the inference service readiness
    question: Is the inference service up and ready?
  phrasing_ops: 1
  slug: inference-sh-ready-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The ref-routes API from inference-sh — 1 operation(s) for ref-routes.
  name: inference-sh Ref Routes API
  phrasing_intents:
  - id: getRefRoutesSite
    intent: Get the referrer routes site
    question: Where can I see the referrer routes site?
  phrasing_ops: 1
  slug: inference-sh-ref-routes-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The relay API from inference-sh — 1 operation(s) for relay.
  name: inference-sh Relay API
  phrasing_intents:
  - id: postRelayReports
    intent: Create a relay report
    question: How do I send a report through the inference.sh relay?
  phrasing_ops: 1
  slug: inference-sh-relay-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The remotes API from inference-sh — 18 operation(s) for remotes.
  name: inference-sh Remotes API
  phrasing_intents:
  - id: getRemotes
    intent: List remotes
    question: Which remotes are registered with inference.sh?
  - id: postRemotes
    intent: Create a remote
    question: How do I register a new remote?
  - id: postRemotesList
    intent: Create a list of remotes
    question: Can I create a batch of remotes in one call?
  - id: deleteRemotesById
    intent: Delete a remote
    question: How do I remove a remote?
  - id: getRemotesById
    intent: Get a remote
    question: What are the details of one remote?
  - id: patchRemotesById
    intent: Update a remote
    question: Can I update an existing remote?
  - id: postRemotesById
    intent: Create a remote at an id
    question: Can I create a remote using a specific id?
  - id: postRemotesByIdExecs
    intent: Run a command on a remote
    question: Can I run a command on a remote?
  phrasing_ops: 25
  slug: inference-sh-remotes-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The rules API from inference-sh — 1 operation(s) for rules.
  name: inference-sh Rules API
  phrasing_intents:
  - id: getRulesSuggestions
    intent: Get suggestions for rules
    question: What rule suggestions does inference.sh offer?
  phrasing_ops: 1
  slug: inference-sh-rules-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The sandboxes API from inference-sh — 5 operation(s) for sandboxes.
  name: inference-sh Sandboxes API
  slug: inference-sh-sandboxes-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The search API from inference-sh — 3 operation(s) for search.
  name: inference-sh Search API
  phrasing_intents:
  - id: getSearch
    intent: Search the inference index
    question: How do I search the inference index for a query?
  - id: postSearch
    intent: Run a search against the inference index
    question: Can I send a search query to the inference index over POST?
  - id: getSuggest
    intent: Get search suggestions
    question: How do I get search suggestions for a partial query?
  - id: postSuggest
    intent: Submit a query for search suggestions
    question: Can I send a partial query to get suggestions from the inference index?
  - id: postSuggestConvert
    intent: Convert a suggestion into a search
    question: Can I turn a suggestion into a full search?
  phrasing_ops: 5
  slug: inference-sh-search-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The secrets API from inference-sh — 6 operation(s) for secrets.
  name: inference-sh Secrets API
  phrasing_intents:
  - id: getSecrets
    intent: List all secrets
    question: Which secrets are stored in my inference.sh account?
  - id: postSecrets
    intent: Create a secret
    question: How do I add a new secret to inference.sh?
  - id: postSecretsList
    intent: Create a secrets list
    question: Can I store several secrets in one request?
  - id: getSecretsRevealByKey
    intent: Reveal a secret by key
    question: How do I read the value of a secret when I only know its key?
  - id: getSecretsByIdReveal
    intent: Reveal a secret by ID
    question: Can I fetch a secret's value using its ID?
  - id: deleteSecretsByKey
    intent: Delete a secret by key
    question: How do I remove a secret from my account?
  - id: getSecretsByKey
    intent: Look up a secret by key
    question: Can I check whether a secret with a given key exists?
  - id: putSecretsByKey
    intent: Replace a secret by key
    question: How do I overwrite an existing secret's value?
  phrasing_ops: 9
  slug: inference-sh-secrets-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The session API from inference-sh — 1 operation(s) for session.
  name: inference-sh Session API
  phrasing_intents:
  - id: postSessionEnd
    intent: End a session
    question: How do I end a session?
  phrasing_ops: 1
  slug: inference-sh-session-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The sessions API from inference-sh — 3 operation(s) for sessions.
  name: inference-sh Sessions API
  phrasing_intents:
  - id: getSessions
    intent: List chat sessions
    question: What chat sessions have I started?
  - id: deleteSessionsById
    intent: Delete a chat session
    question: Can I delete a chat session I no longer need?
  - id: getSessionsById
    intent: Get a chat session
    question: How do I fetch one chat session by id?
  - id: postSessionsByIdKeepalive
    intent: Keep a chat session alive
    question: How do I keep a chat session from timing out?
  phrasing_ops: 4
  slug: inference-sh-sessions-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The skills API from inference-sh — 20 operation(s) for skills.
  name: inference-sh Skills API
  phrasing_intents:
  - id: getSkills
    intent: List all skills
    question: What skills are available in my workspace?
  - id: postSkills
    intent: Create a skill
    question: How do I create a new skill?
  - id: postSkillsImportGithub
    intent: Import skills from a GitHub repository
    question: Can I import skills from a GitHub repo?
  - id: postSkillsImportGithubDiscover
    intent: Discover skills in a GitHub repository
    question: What skills does a GitHub repo contain before I import them?
  - id: postSkillsImportGithubStream
    intent: Stream skills from a GitHub repository
    question: Can I stream skills from a GitHub repo as they are found?
  - id: postSkillsList
    intent: List skills with a search
    question: Can I search my skills with a query?
  - id: getSkillsResolve
    intent: Resolve a skill name to an ID
    question: How do I turn a skill name into its ID?
  - id: deleteSkillsById
    intent: Delete a skill
    question: How do I delete a skill?
  phrasing_ops: 24
  slug: inference-sh-skills-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The sockets API from inference-sh — 4 operation(s) for sockets.
  name: inference-sh Sockets API
  phrasing_intents:
  - id: getSockets
    intent: List sockets
    question: Which sockets are available for my inference sessions?
  - id: postSocketsList
    intent: Create a sockets list
    question: How do I create a list of sockets for a session?
  - id: deleteSocketsById
    intent: Delete a socket
    question: How do I delete a socket I no longer need?
  - id: getSocketsById
    intent: Get a socket
    question: How do I look up one socket by its ID?
  - id: postSocketsByIdAccess
    intent: Grant access to a socket
    question: How do I grant access to a specific socket?
  phrasing_ops: 5
  slug: inference-sh-sockets-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The store API from inference-sh — 33 operation(s) for store.
  name: inference-sh Store API
  phrasing_intents:
  - id: getStoreAgents
    intent: List agents in the store
    question: Which agents are available in the store?
  - id: postStoreAgentsList
    intent: Create a list of store agents
    question: How do I build a list of agents for the store?
  - id: getStoreApps
    intent: List apps in the store
    question: What apps are available in the store?
  - id: postStoreAppsList
    intent: Create a list of store apps
    question: How do I build a list of apps for the store?
  - id: getStoreAppsByAppId
    intent: Get a store app by id
    question: How do I look up one app in the store by its id?
  - id: postStoreAppsByAppIdEstimate
    intent: Estimate a store app's cost
    question: How much would a particular app cost to use?
  - id: getStoreAppsByAppIdPricing
    intent: Get a store app's pricing
    question: What pricing does a store app offer?
  - id: getStoreCategories
    intent: List store categories
    question: Which categories are used in the store?
  phrasing_ops: 36
  slug: inference-sh-store-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The _t API from inference-sh — 1 operation(s) for _t.
  name: inference-sh T API
  phrasing_intents:
  - id: getT
    intent: Get the t value
    question: What is the current value of t?
  phrasing_ops: 1
  slug: inference-sh-t-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The tasks API from inference-sh — 15 operation(s) for tasks.
  name: inference-sh Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List all tasks
    question: What tasks are queued or running on inference.sh?
  - id: getTasksFeatured
    intent: List featured tasks
    question: Which tasks are featured on the platform?
  - id: postTasksList
    intent: Create a tasks list
    question: How do I create a new list of tasks?
  - id: getTasksQueueStats
    intent: Get tasks queue statistics
    question: How many tasks are waiting in the queue?
  - id: deleteTasksStream
    intent: Delete the tasks stream
    question: How do I delete the tasks stream?
  - id: getTasksStream
    intent: Stream tasks
    question: Can I stream tasks as they arrive?
  - id: headTasksStream
    intent: Check the tasks stream
    question: Is the tasks stream up?
  - id: optionsTasksStream
    intent: Describe the tasks stream
    question: What methods does the tasks stream support?
  phrasing_ops: 30
  slug: inference-sh-tasks-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The teams API from inference-sh — 24 operation(s) for teams.
  name: inference-sh Teams API
  phrasing_intents:
  - id: postInvitesAccept
    intent: Accept a team invite
    question: How do I accept an invitation to join a team?
  - id: postInvitesDecline
    intent: Decline a team invite
    question: How do I turn down an invitation to join a team?
  - id: getInvitesInfo
    intent: Get info about my team invites
    question: What team invites have I received?
  - id: getInvitesMe
    intent: List my team invites
    question: Which team invites are waiting for me?
  - id: getTeams
    intent: List my teams
    question: Which teams am I a member of?
  - id: postTeams
    intent: Create a team
    question: How do I create a new team?
  - id: getTeamsCheckUsername
    intent: Check a team username is available
    question: Is a team username still available to use?
  - id: deleteTeamsById
    intent: Delete a team
    question: How do I delete a team?
  phrasing_ops: 42
  slug: inference-sh-teams-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The trigger-fires API from inference-sh — 3 operation(s) for trigger-fires.
  name: inference-sh Trigger Fires API
  phrasing_intents:
  - id: getTriggerFires
    intent: List trigger fires
    question: Which triggers have fired in my account?
  - id: postTriggerFiresList
    intent: Create a trigger fires list
    question: How do I create a trigger fires list?
  - id: getTriggerFiresById
    intent: Get a trigger fire
    question: What happened in one specific trigger fire?
  phrasing_ops: 3
  slug: inference-sh-trigger-fires-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The trigger-sources API from inference-sh — 1 operation(s) for trigger-sources.
  name: inference-sh Trigger Sources API
  phrasing_intents:
  - id: getTriggerSources
    intent: List trigger sources
    question: Which trigger sources are available for my inference jobs?
  phrasing_ops: 1
  slug: inference-sh-trigger-sources-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The triggers API from inference-sh — 6 operation(s) for triggers.
  name: inference-sh Triggers API
  phrasing_intents:
  - id: getTriggers
    intent: List triggers
    question: Which triggers are configured in my inference project?
  - id: postTriggers
    intent: Create a trigger
    question: How do I create a new trigger to fire on an event?
  - id: postTriggersList
    intent: Create a batch of triggers
    question: Can I create many triggers in one request?
  - id: deleteTriggersById
    intent: Delete a trigger
    question: How do I remove a trigger I no longer need?
  - id: getTriggersById
    intent: Get a trigger
    question: What are the settings of one specific trigger?
  - id: patchTriggersById
    intent: Update a trigger
    question: Can I change the settings of an existing trigger?
  - id: postTriggersById
    intent: Create a trigger with an ID
    question: Can I create a trigger and choose its own ID?
  - id: postTriggersByIdFire
    intent: Fire a trigger manually
    question: Can I fire a trigger on demand instead of waiting for its event?
  phrasing_ops: 11
  slug: inference-sh-triggers-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The users API from inference-sh — 22 operation(s) for users.
  name: inference-sh Users API
  phrasing_intents:
  - id: getMe
    intent: Get my user profile
    question: What are my user details on inference.sh?
  - id: postMeBounty
    intent: Claim a bounty for my account
    question: How do I claim a bounty for my own account?
  - id: postMeDelete
    intent: Request deletion of my account
    question: How do I delete my own account?
  - id: getMeDeleteWarnings
    intent: See warnings before deleting my account
    question: What warnings do I get before deleting my account?
  - id: getMeEntitlementRequests
    intent: List my entitlement requests
    question: What entitlement requests have I made?
  - id: postMeEntitlementRequests
    intent: Request an entitlement for my account
    question: How do I request an entitlement for my own account?
  - id: postMeEntitlementRequestsList
    intent: List entitlement requests on my account
    question: Can I get a list of entitlement requests on my account?
  - id: postMeEntitlementRequestsByIdWithdraw
    intent: Withdraw an entitlement request
    question: How do I withdraw an entitlement request I made?
  phrasing_ops: 34
  slug: inference-sh-users-api
- baseURL: https://api.inference.sh
  baseurl_source: declared
  description: The vaults API from inference-sh — 6 operation(s) for vaults.
  name: inference-sh Vaults API
  phrasing_intents:
  - id: getVaults
    intent: List my vaults
    question: Which secret vaults do I have?
  - id: postVaults
    intent: Create a vault
    question: How do I create a new vault for my secrets?
  - id: getVaultsDefault
    intent: Get my default vault
    question: What is my default vault?
  - id: postVaultsList
    intent: Create a vault list
    question: Can I create a list of vaults?
  - id: deleteVaultsById
    intent: Delete a vault
    question: How do I delete a vault?
  - id: getVaultsById
    intent: Get a vault
    question: How do I look up one vault by id?
  - id: patchVaultsById
    intent: Update a vault
    question: How do I change just one field on a vault?
  - id: putVaultsById
    intent: Replace a vault
    question: How do I overwrite a vault's settings?
  phrasing_ops: 14
  slug: inference-sh-vaults-api
artifact_total: 74
common:
- group: other
  href: https://artifacts.apis.io/inference-sh/capabilities/inference-sh-capability-edges.yml
  title: inference-sh Business Capability Map
  type: CapabilityMap
  url: capabilities/inference-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/inference-sh/agentic-access/inference-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inference-sh-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/inference-sh/rate-limits/inference-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inference-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inference-sh/plans/inference-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inference-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inference-sh/rules/inference-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/inference-sh-rules.yml
- group: agent
  href: https://artifacts.apis.io/inference-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/inference-sh/cli/inference-sh-cli.yml
  title: ''
  type: CLI
  url: cli/inference-sh-cli.yml
- group: design
  href: https://artifacts.apis.io/inference-sh/conventions/inference-sh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inference-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/inference-sh/conventions/inference-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inference-sh-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://inference.sh/trust
- group: auth
  href: https://artifacts.apis.io/inference-sh/authentication/inference-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inference-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/inference-sh/errors/inference-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inference-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inference-sh/conformance/inference-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inference-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inference-sh/llms/inference-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inference-sh-llms.txt
- group: auth
  href: https://artifacts.apis.io/inference-sh/well-known/inference-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inference-sh-security.txt
- group: agent
  href: https://artifacts.apis.io/inference-sh/well-known/inference-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inference-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/inference-sh/hosts/inference-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inference-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/inference-sh/vendors/inference-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inference-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/inference-sh/packages/inference-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/inference-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/inference-sh/packages/inference-sh-packages.yml
  title: ''
  type: Packages
  url: packages/inference-sh-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://inference.sh/security
- group: start
  title: ''
  type: Login
  url: https://app.inference.sh/login
- group: auth
  href: https://artifacts.apis.io/inference-sh/security/inference-sh-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inference-sh-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inference-sh/security/inference-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inference-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inference-sh/security/inference-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inference-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inference.sh/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://inference.sh/apps
- group: docs
  title: ''
  type: Documentation
  url: https://inference.sh/docs
- group: docs
  title: ''
  type: APIReference
  url: https://inference.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://inference.sh/docs/getting-started/introduction.md
- group: company
  title: ''
  type: Blog
  url: https://inference.sh/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inference-sh
- group: commercial
  title: ''
  type: Pricing
  url: https://inference.sh/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inference.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inference.sh/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inference-sh/skills
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.inference.sh/openapi.json
  - status: 401
    url: https://api.inference.sh/mcp
  - status: 200
    url: https://inference.sh/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Inference Shell Inc. provides a cloud platform that lets developers run any AI model through a single unified API. The service offers durable execution, human‑in‑the‑loop approval, real‑time observability, and hundreds of integrations. It includes a free tier, pricing plans, comprehensive documentation, and open‑source SDKs, enabling rapid building of production‑grade AI agents.
finops:
- has_sources: true
  method: derived
  name: inference-sh Finops
  primary_unit: ''
  service_category: ''
  slug: inference-sh-finops
  template: true
image: https://cloud.inference.sh/web/assets/logo.svg
layout: provider
modified: '2026-10-30'
name: inference-sh
nav: Providers
network: true
overview: 'inference-sh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Agent Runs API, Agents API, API Keys API, and 62 more. Tagged areas include Artificial Intelligence, Machine Learning, Platform, and Inference.


  The inference-sh catalog on APIs.io includes 1 Spectral governance ruleset.


  inference-sh''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: inference-sh Plans Pricing
  plan_count: 4
  slug: inference-sh-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: inference-sh Rate Limits
  slug: inference-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: inference-sh API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 2
  slug: inference-sh-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.52
  coverage:
    artifact_dirs: 34
    catalog_earned: 60.5
    catalog_earned_first_party: 24.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 45.9
    developer_ergonomics: 73.7
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 65
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inference-sh/inference-sh-2026-11-03T133750.png
security:
- kind: authentication
  name: inference-sh Authentication
  slug: inference-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: inference-sh Domain Security
  slug: inference-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: inference-sh Vulnerability Disclosure
  slug: inference-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: inference-sh Trust Center
  slug: inference-sh-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: inference-sh
tags:
- Artificial Intelligence
- Machine Learning
- Platform
- Inference
website: https://inference.sh/
---
