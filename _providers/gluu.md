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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 150
  human_in_the_loop: 7
  name: Gluu Agentic Access
  operation_count: 328
  slug: gluu-agentic-access
  summary_line: 328 operations · 150 acting · 7 human-in-the-loop
api_count: 12
apis:
- description: Gluu Flex is the commercial, self-hosted enterprise distribution of the Linux Foundation Janssen Project. It provides a cloud-native digital identity platform with OAuth 2.0, OpenID Connect, FIDO, SCI
  name: Gluu Flex
  slug: gluu-flex
- description: Gluu Solo is Gluu's hosted, serverless SaaS identity provider, running the Janssen stack on Google Cloud with customer-selected geographic locations, published per-location monthly and annual pricing,
  name: Gluu Solo
  slug: gluu-solo
- description: 'The Janssen Project is the upstream Linux Foundation open-source identity platform that powers Gluu Flex. It implements OAuth 2.0, OpenID Connect, FIDO 2.0, SCIM, UMA, and CIBA, providing a federated '
  name: Janssen Project
  slug: janssen-project
- description: Cedarling is an embeddable Policy Decision Point (PDP) built in Rust that runs anywhere and returns authorization decisions in under 50 microseconds based on declarative Cedar access policies. It vali
  name: Cedarling
  slug: cedarling
- description: Agama Lab is a developer portal for authoring Cedar schema and policies, building authentication workflows using the Agama domain specific language, and managing hosted Gluu infrastructure.
  name: Agama Lab
  slug: agama-lab
- baseURL: https://{host}
  baseurl_source: declared
  description: The Access Evaluation API from Gluu — 1 operation(s) for access evaluation.
  name: Gluu Access Evaluation API
  phrasing_intents:
  - id: post_access_evaluation
    intent: Evaluate whether a subject is authorized
    question: Is this user allowed to perform an action on a resource?
  phrasing_ops: 1
  slug: gluu-access-evaluation-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Admin UI - Cedarling API from Gluu — 3 operation(s) for admin ui - cedarling.
  name: Gluu Admin UI - Cedarling API
  phrasing_intents:
  - id: get-adminui-policy-store
    intent: List the policy store
    question: Which policy store is configured for the Admin UI?
  - id: create-adminui-policy-store
    intent: Create a policy store
    question: How do I upload a Cedar policy store for the Admin UI?
  - id: edit-adminui-policy-store
    intent: Edit a policy store
    question: Can I change the status of an existing policy store?
  - id: delete-adminui-policy-store
    intent: Delete a policy store
    question: How do I remove a policy store from the Admin UI?
  - id: sync-role-to-scopes-mappings
    intent: Sync role-to-scope mappings
    question: How do I reload the role-to-scope mappings from the policy store?
  phrasing_ops: 5
  slug: gluu-admin-ui-cedarling-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Admin UI - Configuration API from Gluu — 1 operation(s) for admin ui - configuration.
  name: Gluu Admin UI - Configuration API
  phrasing_intents:
  - id: get-adminui-conf
    intent: Get the Admin UI configuration
    question: What configuration does the Admin UI currently use?
  - id: edit-adminui-conf
    intent: Edit the Admin UI configuration
    question: How do I change the Admin UI session timeout?
  phrasing_ops: 2
  slug: gluu-admin-ui-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Admin UI - License API from Gluu — 8 operation(s) for admin ui - license.
  name: Gluu Admin UI - License API
  phrasing_intents:
  - id: activate-adminui-license
    intent: Activate the admin UI license
    question: How do I activate the admin UI license with a key?
  - id: license-config-delete
    intent: Delete admin UI license details
    question: How do I remove the admin UI license details from config?
  - id: get-adminui-license
    intent: Get the admin UI license details
    question: What license is installed on the admin UI?
  - id: is-license-active
    intent: Check whether the admin UI license is active
    question: Is the admin UI license currently active?
  - id: check-adminui-license-config
    intent: Check if admin UI license config is valid
    question: Is the admin UI license configuration valid?
  - id: retrieve-license
    intent: Retrieve the admin UI license from SCAN
    question: How do I fetch the admin UI license from SCAN?
  - id: adminui-post-ssa
    intent: Save SSA details in admin UI config
    question: How do I save SSA details in the admin UI configuration?
  - id: get-trial-license
    intent: Generate a trial admin UI license
    question: How do I generate a trial license for the admin UI?
  phrasing_ops: 8
  slug: gluu-admin-ui-license-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Admin UI - Permission API from Gluu — 2 operation(s) for admin ui - permission.
  name: Gluu Admin UI - Permission API
  phrasing_intents:
  - id: get-all-adminui-permissions
    intent: List admin UI permissions
    question: What permissions are defined for the admin UI?
  - id: edit-adminui-permission
    intent: Update an admin UI permission
    question: How do I change the description of an admin UI permission?
  - id: add-adminui-permission
    intent: Add an admin UI permission
    question: How do I add a new permission to the admin UI?
  - id: delete-adminui-permission
    intent: Delete an admin UI permission
    question: How do I remove a permission from the admin UI?
  - id: get-adminui-permission
    intent: Get an admin UI permission
    question: What does one admin UI permission grant?
  phrasing_ops: 5
  slug: gluu-admin-ui-permission-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Admin UI - Role API from Gluu — 2 operation(s) for admin ui - role.
  name: Gluu Admin UI - Role API
  phrasing_intents:
  - id: get-all-adminui-roles
    intent: List admin UI roles
    question: Which roles are defined for the admin UI?
  - id: edit-adminui-role
    intent: Edit an admin UI role
    question: How do I change the description of an admin UI role?
  - id: add-adminui-role
    intent: Add an admin UI role
    question: How do I create a new role for the admin UI?
  - id: get-adminui-role
    intent: Get an admin UI role
    question: What are the details of one admin UI role?
  - id: delete-adminui-role
    intent: Delete an admin UI role
    question: How do I remove a role from the admin UI?
  phrasing_ops: 5
  slug: gluu-admin-ui-role-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Admin UI - Role-Permissions Mapping API from Gluu — 2 operation(s) for admin ui - role-permissions mapping.
  name: Gluu Admin UI - Role-Permissions Mapping API
  phrasing_intents:
  - id: get-all-adminui-role-permissions
    intent: List all admin UI role-permission mappings
    question: Which admin UI roles have which permissions mapped?
  - id: map-permissions-to-role
    intent: Replace the permissions of an admin UI role
    question: How do I change which permissions an admin role has?
  - id: add-role-permissions-mapping
    intent: Add a new admin UI role-permission mapping
    question: Can I add a new role-permission mapping for an admin UI role?
  - id: get-adminui-role-permissions
    intent: Get an admin UI role's permission mapping
    question: What permissions does a particular admin UI role have?
  - id: remove-role-permissions-permission
    intent: Remove an admin UI role's permissions mapping
    question: How do I remove the admin UI permissions mapping for a role?
  phrasing_ops: 5
  slug: gluu-admin-ui-role-permissions-mapping-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Admin UI - Webhooks API from Gluu — 6 operation(s) for admin ui - webhooks.
  name: Gluu Admin UI - Webhooks API
  phrasing_intents:
  - id: get-all-webhooks
    intent: List admin UI webhooks
    question: Which admin UI webhooks are configured?
  - id: put-webhook
    intent: Update an admin UI webhook
    question: How do I change the URL of an existing admin webhook?
  - id: post-webhook
    intent: Create an admin UI webhook
    question: How do I send admin UI events to a URL?
  - id: delete-Webhook-by-inum
    intent: Delete an admin UI webhook
    question: How do I remove an admin UI webhook?
  - id: get-all-features
    intent: List admin UI features
    question: Which admin UI features exist?
  - id: get-features-by-webhook-id
    intent: List features mapped to a webhook
    question: Which admin UI features use a given webhook?
  - id: get-webhooks-by-feature-id
    intent: List webhooks mapped to a feature
    question: Which admin UI webhooks are mapped to a feature?
  - id: trigger-webhook
    intent: Trigger a webhook for a feature
    question: How do I fire a webhook for a feature right now?
  phrasing_ops: 8
  slug: gluu-admin-ui-webhooks-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Agama API from Gluu — 5 operation(s) for agama.
  name: Gluu Agama API
  phrasing_intents:
  - id: get-agama-prj-by-name
    intent: Get an Agama deployment by name
    question: How do I look up one Agama deployment by its name?
  - id: post-agama-prj
    intent: Add or replace an Agama deployment
    question: How do I deploy a new Agama project to the server?
  - id: delete-agama-prj
    intent: Undeploy an Agama deployment
    question: How do I undeploy an Agama project from the server?
  - id: get-agama-prj-configs
    intent: Get Agama project flow configurations
    question: How do I read the flow configurations for an Agama project?
  - id: put-agama-prj
    intent: Set Agama project flow configurations
    question: How do I set the flow configurations for an Agama project?
  - id: get-agama-prj
    intent: List deployed Agama deployments
    question: Which Agama deployments are currently deployed?
  - id: get-agama-project
    intent: Download an Agama project
    question: How do I download an Agama project by its download link?
  - id: get-agama-repositories
    intent: List Agama repositories
    question: What Agama repositories are available?
  phrasing_ops: 8
  slug: gluu-agama-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Agama - Configuration API from Gluu — 1 operation(s) for agama - configuration.
  name: Gluu Agama - Configuration API
  phrasing_intents:
  - id: agama-syntax-check
    intent: Check whether Agama code is valid
    question: Is this Agama text valid for a given flow name?
  phrasing_ops: 1
  slug: gluu-agama-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Archived JWK - Archived JSON Web Key (JWK) API from Gluu — 1 operation(s) for archived jwk - archived json web key (jwk).
  name: Gluu Archived JWK - Archived JSON Web Key (JWK) API
  phrasing_intents:
  - id: archived-jwk
    intent: Get a server-archived JWK
    question: Which archived JSON Web Key does the server use?
  phrasing_ops: 1
  slug: gluu-archived-jwk-archived-json-web-key-jwk-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Attribute API from Gluu — 2 operation(s) for attribute.
  name: Gluu Attribute API
  phrasing_intents:
  - id: get-attributes
    intent: List attributes
    question: Which attributes are defined in Jans?
  - id: put-attributes
    intent: Update an existing attribute
    question: How do I change the data type or edit type of an attribute I already have?
  - id: post-attributes
    intent: Add a new attribute
    question: How do I add a new custom attribute?
  - id: get-attributes-by-inum
    intent: Get an attribute by inum
    question: What are the settings of a specific attribute?
  - id: delete-attributes-by-inum
    intent: Delete an attribute
    question: How do I remove an attribute?
  - id: patch-attributes-by-inum
    intent: Partially modify an attribute
    question: Can I change just one field on an attribute?
  phrasing_ops: 6
  slug: gluu-attribute-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Auth Server Health - Check API from Gluu — 1 operation(s) for auth server health - check.
  name: Gluu Auth Server Health - Check API
  phrasing_intents:
  - id: get-auth-server-health
    intent: Check the auth server health status
    question: Is the Jans Auth Server up and responding?
  phrasing_ops: 1
  slug: gluu-auth-server-health-check-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Auth - Session Management API from Gluu — 4 operation(s) for auth - session management.
  name: Gluu Auth - Session Management API
  phrasing_intents:
  - id: get-session-by-id
    intent: Get a single session
    question: How do I look up one active session by its ID?
  - id: delete-session
    intent: End one session
    question: How do I end a single session?
  - id: revoke-user-session
    intent: End all sessions for a user
    question: How do I log out every session a user has?
  - id: get-sessions
    intent: List all sessions
    question: Which sessions are currently active?
  - id: search-session
    intent: Search sessions
    question: How do I find sessions matching a pattern?
  phrasing_ops: 5
  slug: gluu-auth-session-management-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Authorization API from Gluu — 3 operation(s) for authorization.
  name: Gluu Authorization API
  phrasing_intents:
  - id: get_authorize
    intent: Start the OAuth 2.0 authorization flow
    question: How do I send a user to the authorization endpoint with a redirect URI?
  - id: post_authorize
    intent: Submit an authorization request in the body
    question: Can I POST the authorization request body instead of sending it as query parameters?
  - id: post_par
    intent: Register a pushed authorization request
    question: Can I register a long-term push request for a client?
  - id: bc-authorize
    intent: Start backchannel user authentication
    question: How do I authenticate a user out of band through the backchannel endpoint?
  phrasing_ops: 4
  slug: gluu-authorization-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Authorization Challenge API from Gluu — 1 operation(s) for authorization challenge.
  name: Gluu Authorization Challenge API
  phrasing_intents:
  - id: post_authorize_challenge
    intent: Start an authorization challenge for a native app
    question: How does a native app get an authorization code through the authorization challenge?
  phrasing_ops: 1
  slug: gluu-authorization-challenge-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The AuthZEN Access Evaluation Discovery API from Gluu — 1 operation(s) for authzen access evaluation discovery.
  name: Gluu AuthZEN Access Evaluation Discovery API
  phrasing_intents:
  - id: authzen-configuration
    intent: Get AuthZEN access evaluation settings
    question: What configuration does AuthZEN access evaluation use?
  phrasing_ops: 1
  slug: gluu-authzen-access-evaluation-discovery-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Bulk API from Gluu — 1 operation(s) for bulk.
  name: Gluu Bulk API
  phrasing_intents:
  - id: postBulk
    intent: Send several SCIM resource operations in one request
    question: How do I create, update or delete many users or groups in a single SCIM request?
  phrasing_ops: 1
  slug: gluu-bulk-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Cache Configuration API from Gluu — 1 operation(s) for cache configuration.
  name: Gluu Cache Configuration API
  phrasing_intents:
  - id: get-config-cache
    intent: Get the cache configuration
    question: What cache settings are currently configured?
  - id: patch-config-cache
    intent: Update the cache configuration
    question: How do I change the cache settings?
  phrasing_ops: 2
  slug: gluu-cache-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Cache Configuration – in-Memory API from Gluu — 1 operation(s) for cache configuration – in-memory.
  name: Gluu Cache Configuration – in-Memory API
  phrasing_intents:
  - id: get-config-cache-in-memory
    intent: Get the in-memory cache configuration
    question: What are the current in-memory cache settings?
  - id: put-config-cache-in-memory
    intent: Replace the in-memory cache configuration
    question: How do I overwrite the in-memory cache settings?
  - id: patch-config-cache-in-memory
    intent: Patch the in-memory cache configuration
    question: Can I change just the default expiration of the in-memory cache?
  phrasing_ops: 3
  slug: gluu-cache-configuration-in-memory-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Cache Configuration – Memcached API from Gluu — 1 operation(s) for cache configuration – memcached.
  name: Gluu Cache Configuration – Memcached API
  phrasing_intents:
  - id: get-config-cache-memcached
    intent: Get the memcached cache config
    question: Which memcached servers and settings does the cache use?
  - id: put-config-cache-memcached
    intent: Replace the memcached cache config
    question: How do I set the memcached servers and default expiration?
  - id: patch-config-cache-memcached
    intent: Change the memcached cache configuration
    question: Can I change the memcached caching settings of the Jans config server?
  phrasing_ops: 3
  slug: gluu-cache-configuration-memcached-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Cache Configuration – Native-Persistence API from Gluu — 1 operation(s) for cache configuration – native-persistence.
  name: Gluu Cache Configuration – Native-Persistence API
  phrasing_intents:
  - id: get-config-cache-native-persistence
    intent: Get native persistence cache settings
    question: What default expiration and cleanup batch size does native persistence cache use?
  - id: put-config-cache-native-persistence
    intent: Replace native persistence cache settings
    question: How do I set the default put expiration for native persistence cache?
  - id: patch-config-cache-native-persistence
    intent: Change the native persistence cache config
    question: Can I patch the cache settings for native persistence storage?
  phrasing_ops: 3
  slug: gluu-cache-configuration-native-persistence-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Cache Configuration – Redis API from Gluu — 1 operation(s) for cache configuration – redis.
  name: Gluu Cache Configuration – Redis API
  phrasing_intents:
  - id: get-config-cache-redis
    intent: Get the Redis cache configuration
    question: What Redis servers and settings are configured for caching?
  - id: put-config-cache-redis
    intent: Replace the Redis cache configuration
    question: How do I set the Redis servers and password for caching?
  - id: patch-config-cache-redis
    intent: Configure the Redis cache
    question: How do I change the Redis cache settings?
  phrasing_ops: 3
  slug: gluu-cache-configuration-redis-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Client Authorization API from Gluu — 2 operation(s) for client authorization.
  name: Gluu Client Authorization API
  phrasing_intents:
  - id: delete-client-authorization
    intent: Revoke a client authorization
    question: How do I revoke a user's authorization to a client?
  - id: get-client-authorization
    intent: List a user's client authorizations
    question: Which clients has a user authorized?
  phrasing_ops: 2
  slug: gluu-client-authorization-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Client Info API from Gluu — 1 operation(s) for client info.
  name: Gluu Client Info API
  phrasing_intents:
  - id: get_clientinfo
    intent: Get claims about a registered client
    question: What claims does the authorization server return about a registered client?
  - id: post_clientinfo
    intent: Get client claims from a client token
    question: Can I get client claims by posting an access token to the client info endpoint?
  phrasing_ops: 2
  slug: gluu-client-info-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Client Registration API from Gluu — 1 operation(s) for client registration.
  name: Gluu Client Registration API
  phrasing_intents:
  - id: delete-register
    intent: Delete a registered client
    question: How do I unregister a client that was registered before?
  phrasing_ops: 1
  slug: gluu-client-registration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Configuration – Config API API from Gluu — 1 operation(s) for configuration – config api.
  name: Gluu Configuration – Config API
  phrasing_intents:
  - id: get-config-api-properties
    intent: Get the config-api configuration
    question: What properties does the config-api currently have?
  - id: patch-config-api-properties
    intent: Change config-api configuration properties
    question: How do I change some config-api properties without resending the whole config?
  phrasing_ops: 2
  slug: gluu-configuration-config-api-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Configuration – JWK - JSON Web Key (JWK) API from Gluu — 3 operation(s) for configuration – jwk - json web key (jwk).
  name: Gluu Configuration – JWK - JSON Web Key (JWK) API
  phrasing_intents:
  - id: get-jwk-by-kid
    intent: Get a JSON Web Key by key ID
    question: How do I fetch one JWK from the configuration by its kid?
  - id: delete-config-jwk-kid
    intent: Delete a JSON Web Key by key ID
    question: How do I remove a JWK from the configuration by its kid?
  - id: patch-config-jwk-kid
    intent: Patch a JSON Web Key by key ID
    question: Can I change a single field on one JWK in the configuration?
  - id: get-config-jwks
    intent: List JSON Web Keys in the configuration
    question: Which JWKs are configured on the server?
  - id: put-config-jwks
    intent: Replace the configuration JWK set
    question: How do I overwrite the entire set of JWKs in the configuration?
  - id: patch-config-jwks
    intent: Patch the configuration JWK set
    question: Can I add or change keys in the configuration without replacing the whole set?
  - id: post-config-jwks-key
    intent: Add a JSON Web Key to the configuration
    question: How do I add a new signing key to the configuration?
  phrasing_ops: 7
  slug: gluu-configuration-jwk-json-web-key-jwk-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Configuration – Logging API from Gluu — 1 operation(s) for configuration – logging.
  name: Gluu Configuration – Logging API
  phrasing_intents:
  - id: get-config-logging
    intent: Get the logging settings
    question: What log level and layout is Jans Authorization Server using?
  - id: put-config-logging
    intent: Change the logging settings
    question: How do I turn on HTTP request logging?
  phrasing_ops: 2
  slug: gluu-configuration-logging-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Configuration – Properties API from Gluu — 3 operation(s) for configuration – properties.
  name: Gluu Configuration – Properties API
  phrasing_intents:
  - id: get-properties
    intent: Get the authorization server config
    question: What configuration properties are set on my Jans authorization server?
  - id: patch-properties
    intent: Update the authorization server config
    question: How do I change one property of the Jans authorization server config?
  - id: get-feature-flag-type
    intent: Get the feature flag type
    question: Which feature flag type is configured for the auth server?
  - id: get-properties-persistence
    intent: Get the persistence type
    question: Which persistence type is the authorization server using?
  phrasing_ops: 4
  slug: gluu-configuration-properties-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Configuration – SMTP API from Gluu — 2 operation(s) for configuration – smtp.
  name: Gluu Configuration – SMTP API
  phrasing_intents:
  - id: get-config-smtp
    intent: Get the SMTP server configuration
    question: What SMTP host, port and authentication settings are configured for sending emails?
  - id: put-config-smtp
    intent: Update the SMTP server configuration
    question: How do I change the SMTP host or port my server uses?
  - id: post-config-smtp
    intent: Add an SMTP server configuration
    question: How do I set up a new SMTP server for sending emails?
  - id: delete-config-smtp
    intent: Delete the SMTP server configuration
    question: How do I remove the SMTP server configuration entirely?
  - id: test-config-smtp
    intent: Send a test email to the SMTP server
    question: How do I send a test email to confirm my SMTP settings work?
  phrasing_ops: 5
  slug: gluu-configuration-smtp-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Configuration – User Management API from Gluu — 2 operation(s) for configuration – user management.
  name: Gluu Configuration – User Management API
  phrasing_intents:
  - id: get-user
    intent: List configuration users
    question: Which users are configured in the user management system?
  - id: put-user
    intent: Update a configuration user
    question: How do I change a user's password in the configuration user store?
  - id: post-user
    intent: Create a configuration user
    question: How do I add a new user to the configuration user store?
  - id: get-user-by-inum
    intent: Get a configuration user by inum
    question: What are the details of one configuration user?
  - id: delete-user
    intent: Delete a configuration user
    question: How do I remove a user from the configuration user store?
  - id: patch-user-by-inum
    intent: Update one user's custom attributes by inum
    question: Can I set custom attributes on a user using their inum?
  phrasing_ops: 6
  slug: gluu-configuration-user-management-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Custom Scripts API from Gluu — 7 operation(s) for custom scripts.
  name: Gluu Custom Scripts API
  phrasing_intents:
  - id: get-config-scripts
    intent: List custom scripts
    question: Which custom scripts are configured in my Jans configuration?
  - id: put-config-scripts
    intent: Update a custom script
    question: How do I change the script text of an existing custom script?
  - id: post-config-scripts
    intent: Add a custom script
    question: How do I add a new custom script to Jans?
  - id: delete-config-scripts-by-inum
    intent: Delete a custom script
    question: How do I remove a custom script by its inum?
  - id: patch-config-scripts-by-inum
    intent: Patch a custom script
    question: Can I partially update a custom script without resending it all?
  - id: get-config-scripts-by-inum
    intent: Get a custom script by inum
    question: How do I fetch one custom script when I know its inum?
  - id: get-custom-script-by-name
    intent: Fetch a custom script by its name
    question: How do I look up a Jans custom script when I only know its name and not its inum?
  - id: get-custom-script-type
    intent: List script types (legacy endpoint)
    question: What script types does the older custom script types endpoint return?
  phrasing_ops: 10
  slug: gluu-custom-scripts-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Database API from Gluu — 1 operation(s) for database.
  name: Gluu Database API
  phrasing_intents:
  - id: get-schema
    intent: Get the configuration database schema
    question: What schema objects are defined in the configuration database?
  phrasing_ops: 1
  slug: gluu-database-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Database - LDAP configuration API from Gluu — 3 operation(s) for database - ldap configuration.
  name: Gluu Database - LDAP configuration API
  phrasing_intents:
  - id: get-config-database-ldap
    intent: List LDAP configurations
    question: Which LDAP configurations are defined for the database?
  - id: put-config-database-ldap
    intent: Update the LDAP configuration
    question: How do I change the LDAP bind DN or password?
  - id: post-config-database-ldap
    intent: Add an LDAP configuration
    question: How do I add a new LDAP server to the database?
  - id: get-config-database-ldap-by-name
    intent: Get an LDAP configuration
    question: What servers and base DNs does one LDAP config use?
  - id: delete-config-database-ldap-by-name
    intent: Delete an LDAP configuration
    question: How do I remove an LDAP configuration?
  - id: patch-config-database-ldap-by-name
    intent: Patch an LDAP configuration
    question: Can I change just the enabled flag of an LDAP config?
  - id: post-config-database-ldap-test
    intent: Test an LDAP configuration
    question: How do I test an LDAP config before saving it?
  phrasing_ops: 7
  slug: gluu-database-ldap-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Default Authentication Method API from Gluu — 1 operation(s) for default authentication method.
  name: Gluu Default Authentication Method API
  phrasing_intents:
  - id: get-acrs
    intent: Get the default authentication method
    question: Which authentication method is set as the default?
  - id: put-acrs
    intent: Set the default authentication method
    question: How do I change the default authentication method?
  phrasing_ops: 2
  slug: gluu-default-authentication-method-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Endpoints to facilitate discovery of SCIM service provider features
  name: Gluu Discovery API
  phrasing_intents:
  - id: get-service-provider-config
    intent: Get SCIM service provider config
    question: Which SCIM features does the server support?
  - id: get-resource-types
    intent: List SCIM resource types
    question: Which resource types can I create, read, update or delete?
  - id: get-resource-type-by-id
    intent: Get a SCIM resource type
    question: What schemas and extensions does a particular resource type support?
  - id: get-schemas
    intent: List SCIM schemas
    question: What schemas are supported for users and groups?
  - id: get-schema-by-uri
    intent: Get a SCIM schema
    question: What attributes does a user schema contain?
  phrasing_ops: 5
  slug: gluu-discovery-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The FIDO2 Assertion API from Gluu — 2 operation(s) for fido2 assertion.
  name: Gluu FIDO2 Assertion API
  phrasing_intents:
  - id: options
    intent: Start a FIDO2 assertion for a user
    question: How do I start a FIDO2 assertion for a user on a web page?
  - id: result
    intent: Parse and validate a FIDO2 assertion response
    question: How do I validate a FIDO2 assertion response from the client?
  phrasing_ops: 2
  slug: gluu-fido2-assertion-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The FIDO2 Attestation API from Gluu — 2 operation(s) for fido2 attestation.
  name: Gluu FIDO2 Attestation API
  phrasing_intents:
  - id: attestation-options
    intent: Start a new FIDO2 registration
    question: How do I register a new FIDO2 security key for a user?
  - id: attestation-result
    intent: Submit a FIDO2 attestation result
    question: How do I submit the attestation response from a security key?
  phrasing_ops: 2
  slug: gluu-fido2-attestation-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Fido2 - Configuration API from Gluu — 2 operation(s) for fido2 - configuration.
  name: Gluu Fido2 - Configuration API
  phrasing_intents:
  - id: get-properties-fido2
    intent: Get the FIDO2 configuration properties
    question: What FIDO2 configuration properties are set on my Jans server?
  - id: put-properties-fido2
    intent: Update the FIDO2 configuration properties
    question: How do I change the FIDO2 issuer or base endpoint?
  - id: get-fido2-configuration
    intent: Get the FIDO2 configuration
    question: What is the current FIDO2 configuration?
  phrasing_ops: 3
  slug: gluu-fido2-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Endpoints for management of Fido2 devices
  name: Gluu fido2 devices API
  phrasing_intents:
  - id: get-fido2-devices
    intent: List FIDO2 security keys
    question: Which FIDO2 security keys have my users enrolled?
  - id: get-fido2-device-by-id
    intent: Get a FIDO2 device
    question: What is the status of one FIDO2 device?
  - id: update-fido2-device-by-id
    intent: Rename or deactivate a FIDO2 device
    question: How do I rename a FIDO2 device for a user?
  - id: delete-fido2-device-by-id
    intent: Remove a FIDO2 security key
    question: How do I remove a FIDO2 security key record?
  - id: search-fido2-device
    intent: Search FIDO2 devices with a query
    question: Can I run a SCIM search query to page through FIDO2 devices sorted by an attribute?
  phrasing_ops: 5
  slug: gluu-fido2-devices-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Fido2 - Metrics API from Gluu — 28 operation(s) for fido2 - metrics.
  name: Gluu Fido2 - Metrics API
  phrasing_intents:
  - id: get-fido2-adoption-metrics
    intent: Get FIDO2 adoption metrics over a time range
    question: How many users adopted FIDO2 authentication over a given period?
  - id: get-fido2-metrics-analytics-attestation-rejections
    intent: Break down FIDO2 attestation rejections by trust diagnostic
    question: Which trust diagnostic codes caused the most FIDO2 attestation rejections?
  - id: get-fido2-metrics-analytics-devices
    intent: Get FIDO2 device analytics over a time range
    question: How many FIDO2 devices were registered over a period?
  - id: get-fido2-metrics-analytics-errors
    intent: Get FIDO2 error analysis over a time range
    question: What FIDO2 errors happened most often between two dates?
  - id: get-fido2-metrics-aggregated
    intent: Get FIDO2 aggregated metrics over a time range
    question: Can I get FIDO2 metrics aggregated by day, week or month?
  - id: get-fido2-aggregation-summary-metrics
    intent: Summarize FIDO2 aggregated metrics over a time range
    question: What are the totals and average success rates for FIDO2 metrics?
  - id: get-fido2-metrics
    intent: List FIDO2 metrics over a time range
    question: What FIDO2 events happened between two dates?
  - id: get-fido2-metrics-by-user
    intent: List FIDO2 metrics for one user
    question: How has a specific user performed with FIDO2 over a time range?
  phrasing_ops: 28
  slug: gluu-fido2-metrics-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Fido2 - Registration API from Gluu — 3 operation(s) for fido2 - registration.
  name: Gluu Fido2 - Registration API
  phrasing_intents:
  - id: get-fido2-by-id
    intent: Get one FIDO2 registration entry
    question: How do I look up a single FIDO2 registration entry by its ID?
  - id: delete-fido2-data
    intent: Delete a FIDO2 registration entry
    question: How do I remove a FIDO2 registration entry by its device UID?
  - id: get-registration-entries-fido2
    intent: List FIDO2 devices registered to a user
    question: Which FIDO2 security keys has a user registered?
  - id: search-fido2-registration-data
    intent: Search FIDO2 registration entries
    question: Can I find FIDO2 registration entries matching a pattern?
  phrasing_ops: 4
  slug: gluu-fido2-registration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Fido2 - Trust API from Gluu — 4 operation(s) for fido2 - trust.
  name: Gluu Fido2 - Trust API
  phrasing_intents:
  - id: get-fido2-trust-attestation-config
    intent: Get the FIDO2 attestation trust config
    question: What attestation policy is the FIDO2 server actually enforcing?
  - id: get-fido2-trust-mds-health
    intent: Check FIDO2 Metadata Service health
    question: Is the FIDO2 Metadata Service up and loaded?
  - id: get-trust-attestation-config
    intent: Get the attestation trust config (legacy)
    question: Which attestation policy does the older FIDO2 REST v1 endpoint enforce?
  - id: get-trust-mds-health
    intent: Check the FIDO metadata service health
    question: Is the FIDO metadata service currently loading and valid?
  phrasing_ops: 4
  slug: gluu-fido2-trust-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Search from service root
  name: Gluu global search API
  phrasing_intents:
  - id: search-resources
    intent: Search users, groups and devices from the system root
    question: How do I search for users, groups or FIDO devices from the system root?
  phrasing_ops: 1
  slug: gluu-global-search-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Global Token Revocation API from Gluu — 1 operation(s) for global token revocation.
  name: Gluu Global Token Revocation API
  phrasing_intents:
  - id: global-token-revocation
    intent: Revoke all tokens for a user
    question: How do I revoke every token issued to a user at once?
  phrasing_ops: 1
  slug: gluu-global-token-revocation-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Endpoints for management of Group resources
  name: Gluu Group API
  phrasing_intents:
  - id: get-groups
    intent: List identity groups
    question: Which user groups exist in my identity server?
  - id: create-group
    intent: Create a group
    question: How do I create a new group for my users?
  - id: get-group-by-id
    intent: Get a group
    question: What are the details of one group?
  - id: update-group-by-id
    intent: Replace a group's members
    question: How do I replace every member of a group at once?
  - id: delete-group-by-id
    intent: Delete a group
    question: How do I delete a group?
  - id: patch-group-by-id
    intent: Add or remove group members
    question: How do I add a single member to a group without replacing the rest?
  - id: search-group
    intent: Search group resources
    question: How do I find groups matching a filter in SCIM?
  phrasing_ops: 7
  slug: gluu-group-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Health - Check API from Gluu — 6 operation(s) for health - check.
  name: Gluu Health - Check API
  phrasing_intents:
  - id: get-app-version
    intent: Get the Jans config application version
    question: Which version of the Jans config application is running?
  - id: get-config-health
    intent: Check the Jans config application health
    question: Is the Jans config application healthy?
  - id: get-config-health-live
    intent: Check the Jans config liveness
    question: Is the Jans config application alive?
  - id: get-config-health-ready
    intent: Check the Jans config readiness
    question: Is the Jans config application ready to serve requests?
  - id: get-server-stat
    intent: Get the Jans config server status
    question: What is the current server status of the Jans config application?
  - id: get-service-status
    intent: Check a Jans config service status
    question: Is a particular Jans config service up?
  phrasing_ops: 6
  slug: gluu-health-check-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Internal Statistic API from Gluu — 1 operation(s) for internal statistic.
  name: Gluu Internal Statistic API
  phrasing_intents:
  - id: get-internal-stat
    intent: Get internal usage statistics
    question: How many users and sessions did Janssen have last month?
  phrasing_ops: 1
  slug: gluu-internal-statistic-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Jans Assets API from Gluu — 8 operation(s) for jans assets.
  name: Gluu Jans Assets API
  phrasing_intents:
  - id: get-asset-by-inum
    intent: Get a Jans asset by inum
    question: How do I fetch a Jans asset when I know its inum?
  - id: delete-asset
    intent: Delete a Jans asset
    question: How do I delete an asset from Jans?
  - id: get-asset-by-name
    intent: Get a Jans asset by name
    question: How do I find a Jans asset by its name?
  - id: get-asset-dir-mapping
    intent: List valid Jans asset types
    question: Which asset types are valid for Jans?
  - id: get-all-assets
    intent: List Jans assets
    question: How do I list all Jans assets?
  - id: get-asset-services
    intent: List services that use Jans assets
    question: Which services use Jans assets?
  - id: get-asset-types
    intent: List asset types available for Jans Config
    question: What asset types can I attach to Jans Config objects?
  - id: load-service-asset
    intent: Load assets for a service
    question: How do I load Jans assets onto a service?
  phrasing_ops: 10
  slug: gluu-jans-assets-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Jans Link - Configuration API from Gluu — 1 operation(s) for jans link - configuration.
  name: Gluu Jans Link - Configuration API
  phrasing_intents:
  - id: get-jans-link-properties
    intent: Get Jans Link configuration
    question: What Jans Link configuration is currently set?
  - id: put-jans-link-properties
    intent: Update Jans Link configuration
    question: How do I change the LDAP search size limit for Jans Link?
  phrasing_ops: 2
  slug: gluu-jans-link-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The JWK - JSON Web Key Set (JWKs) API from Gluu — 1 operation(s) for jwk - json web key set (jwks).
  name: Gluu JWK - JSON Web Key Set (JWKs) API
  phrasing_intents:
  - id: jwks
    intent: Get the server's JSON Web Key Set
    question: Which JSON Web Key Set does the server publish for verifying tokens?
  phrasing_ops: 1
  slug: gluu-jwk-json-web-key-set-jwks-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Audit API from Gluu — 8 operation(s) for lock - audit.
  name: Gluu Lock - Audit API
  phrasing_intents:
  - id: request-lock-health-records-event-range
    intent: Search health audit records for a date range
    question: How do I pull health audit records for a specific time window?
  - id: request-lock-telemetry-records-event-range
    intent: Search telemetry records for a date range
    question: How do I get telemetry records for a given date range?
  - id: bulk-save-health-data
    intent: Bulk save health audit records
    question: How do I send many health audit records in one request?
  - id: bulk-save-log-data
    intent: Bulk save log audit records
    question: How do I bulk load audit log entries?
  - id: bulk-save-telemetry-data
    intent: Bulk save telemetry records
    question: How do I bulk load telemetry data?
  - id: save-health-data
    intent: Save one health audit record
    question: How do I record a single health status event?
  - id: save-log-data
    intent: Save one audit log record
    question: How do I record a single audit log entry?
  - id: save-telemetry-data
    intent: Save one telemetry record
    question: How do I record a single telemetry event?
  phrasing_ops: 8
  slug: gluu-lock-audit-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Audit Health API from Gluu — 2 operation(s) for lock - audit health.
  name: Gluu Lock - Audit Health API
  phrasing_intents:
  - id: processBulkHealthRequest
    intent: Save health data for several entries
    question: How do I save health data for many audit entries at once?
  - id: processHealthRequest
    intent: Save health data for one entry
    question: How do I record the health status of a single audit entry?
  phrasing_ops: 2
  slug: gluu-lock-audit-health-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Audit Log API from Gluu — 2 operation(s) for lock - audit log.
  name: Gluu Lock - Audit Log API
  phrasing_intents:
  - id: processBulkLogRequest
    intent: Save audit log entries in bulk
    question: How do I send many audit log entries to Jans at once?
  - id: processLogRequest
    intent: Save one audit log entry
    question: How do I record a single audit event, like a login or token request?
  phrasing_ops: 2
  slug: gluu-lock-audit-log-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Audit Telemetry API from Gluu — 2 operation(s) for lock - audit telemetry.
  name: Gluu Lock - Audit Telemetry API
  phrasing_intents:
  - id: processBulkTelemetryRequest
    intent: Send telemetry data in bulk
    question: How do I push telemetry data from many servers at once?
  - id: processTelemetryRequest
    intent: Save audit telemetry for one node
    question: How do I report a service status or error counters for one node?
  phrasing_ops: 2
  slug: gluu-lock-audit-telemetry-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Configuration API from Gluu — 1 operation(s) for lock - configuration.
  name: Gluu Lock - Configuration API
  phrasing_intents:
  - id: get-lock-properties
    intent: Get the Lock server configuration
    question: What base DN and issuer URL does the Lock server use?
  - id: put-lock-properties
    intent: Replace the Lock server configuration
    question: How do I set the Lock server's base endpoint and protection mode?
  - id: patch-lock-properties
    intent: Change the Lock configuration
    question: Can I change the configuration of the server lock?
  phrasing_ops: 3
  slug: gluu-lock-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Log API from Gluu — 1 operation(s) for lock - log.
  name: Gluu Lock - Log API
  phrasing_intents:
  - id: request-lock-log-records-event-range
    intent: Search lock audit log records for a date range
    question: Which lock events happened between two dates?
  phrasing_ops: 1
  slug: gluu-lock-log-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Policy API from Gluu — 2 operation(s) for lock - policy.
  name: Gluu Lock - Policy API
  phrasing_intents:
  - id: getPoliciesUriList
    intent: List lock policies
    question: Which lock policies are configured in Jans?
  - id: getPolicyByUri
    intent: Get a lock policy
    question: How do I read one lock policy by its URI?
  phrasing_ops: 2
  slug: gluu-lock-policy-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Server Configuration API from Gluu — 2 operation(s) for lock - server configuration.
  name: Gluu Lock - Server Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Request the well-known lock server configuration
    question: Where can I get the well-known configuration for the lock server?
  - id: doGet
    intent: Get the lock server configuration
    question: Where do I find the well-known lock server configuration for the lock server?
  phrasing_ops: 2
  slug: gluu-lock-server-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Lock - Stat API from Gluu — 1 operation(s) for lock - stat.
  name: Gluu Lock - Stat API
  phrasing_intents:
  - id: statGet
    intent: Get lock statistics for a month
    question: How many locks were created last month?
  - id: statPost
    intent: Request lock statistics for a date range
    question: Can I request lock statistics for a range of months?
  phrasing_ops: 2
  slug: gluu-lock-stat-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Logs API from Gluu — 1 operation(s) for logs.
  name: Gluu Logs API
  phrasing_intents:
  - id: get-audit-data
    intent: Search the audit log
    question: How do I find failed login attempts in the audit log?
  phrasing_ops: 1
  slug: gluu-logs-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Message Configuration API from Gluu — 1 operation(s) for message configuration.
  name: Gluu Message Configuration API
  phrasing_intents:
  - id: get-config-message
    intent: Get the message configuration
    question: What message configuration is currently set for my Jans configuration?
  - id: patch-config-message
    intent: Update the message configuration
    question: How do I change the message configuration?
  phrasing_ops: 2
  slug: gluu-message-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Message Configuration – Postgres API from Gluu — 1 operation(s) for message configuration – postgres.
  name: Gluu Message Configuration – Postgres API
  phrasing_intents:
  - id: get-config-message-postgres
    intent: Get the Postgres message configuration
    question: What Postgres connection settings does the message queue use?
  - id: put-config-message-postgres
    intent: Replace the Postgres message configuration
    question: How do I set the Postgres connection URI for the message queue?
  - id: patch-config-message-postgres
    intent: Patch the Postgres message config
    question: Can I change the Postgres message configuration through the REST API?
  phrasing_ops: 3
  slug: gluu-message-configuration-postgres-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Message Configuration – Redis API from Gluu — 1 operation(s) for message configuration – redis.
  name: Gluu Message Configuration – Redis API
  phrasing_intents:
  - id: get-config-message-redis
    intent: Get the Redis message configuration
    question: What Redis servers and settings does Jans use for message storage?
  - id: put-config-message-redis
    intent: Replace the Redis message configuration
    question: How do I set the Redis servers and password for message storage?
  - id: patch-config-message-redis
    intent: Patch the Redis message configuration
    question: Can I change just the message Redis password without resending everything?
  phrasing_ops: 3
  slug: gluu-message-configuration-redis-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Metric API from Gluu — 4 operation(s) for metric.
  name: Gluu Metric API
  phrasing_intents:
  - id: get-metric-aggregations
    intent: Get aggregated metrics over a time range
    question: How many authentication attempts happened per day last month?
  - id: get-metric-app-types
    intent: List application types that report metrics
    question: Which applications are sending metrics to Jans?
  - id: get-metric-entries
    intent: Get raw metric entries over a time range
    question: What raw authentication success entries were recorded between two dates?
  - id: get-metric-types
    intent: List metric types and subtypes
    question: What metric types are reported by the applications?
  phrasing_ops: 4
  slug: gluu-metric-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The OAuth - OpenID Connect - Clients API from Gluu — 2 operation(s) for oauth - openid connect - clients.
  name: Gluu OAuth - OpenID Connect - Clients API
  phrasing_intents:
  - id: get-oauth-openid-clients
    intent: List OpenID Connect clients
    question: Which OAuth clients are registered in Jans?
  - id: put-oauth-openid-client
    intent: Update an OpenID Connect client
    question: How do I change the redirect URIs of an existing OpenID Connect client?
  - id: post-oauth-openid-client
    intent: Create an OpenID Connect client
    question: How do I register a new OAuth client for OpenID Connect?
  - id: get-oauth-openid-clients-by-inum
    intent: Get an OpenID Connect client
    question: What redirect URIs and scopes does a given OpenID Connect client have?
  - id: delete-oauth-openid-client-by-inum
    intent: Delete an OpenID Connect client
    question: How do I remove an OpenID Connect client I no longer use?
  - id: patch-oauth-openid-client-by-inum
    intent: Partially update an OpenID client
    question: Can I change an OpenID Connect client's redirect URIs without resending everything?
  phrasing_ops: 6
  slug: gluu-oauth-openid-connect-clients-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The OAuth - Scopes API from Gluu — 4 operation(s) for oauth - scopes.
  name: Gluu OAuth - Scopes API
  phrasing_intents:
  - id: get-oauth-scopes
    intent: List OAuth scopes
    question: Which OAuth scopes are configured in Jans?
  - id: put-oauth-scopes
    intent: Update an OAuth scope
    question: How do I change the claims or expiration of an existing scope?
  - id: post-oauth-scopes
    intent: Create an OAuth scope
    question: How do I create a new OAuth scope for my clients?
  - id: get-oauth-scopes-by-inum
    intent: Get an OAuth scope by inum
    question: What claims and type does a given scope have?
  - id: delete-oauth-scopes-by-inum
    intent: Delete an OAuth scope
    question: How do I remove an OAuth scope definition?
  - id: patch-oauth-scopes-by-id
    intent: Update an OAuth scope
    question: How do I rename or change an OAuth scope?
  - id: get-scope-by-creator
    intent: List scopes created by a user or client
    question: Which scopes did a particular user create?
  - id: get-scope-by-type
    intent: Look up an OAuth scope by type
    question: What scope types exist and what does each grant?
  phrasing_ops: 8
  slug: gluu-oauth-scopes-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The OAuth - UMA Resources API from Gluu — 3 operation(s) for oauth - uma resources.
  name: Gluu OAuth - UMA Resources API
  phrasing_intents:
  - id: get-oauth-uma-resources
    intent: List UMA resources
    question: Which resources are registered for UMA scopes?
  - id: put-oauth-uma-resources
    intent: Update a UMA resource
    question: How do I change the scopes or icon of an existing resource?
  - id: post-oauth-uma-resources
    intent: Create a UMA resource
    question: How do I register a new resource for UMA authorization?
  - id: get-oauth-uma-resources-by-id
    intent: Get a UMA resource
    question: What scopes and icon does a particular resource have?
  - id: delete-oauth-uma-resources-by-id
    intent: Delete a UMA resource
    question: How do I remove a resource from UMA authorization?
  - id: patch-oauth-uma-resources-by-id
    intent: Patch a UMA resource
    question: Can I change just the icon URI of a resource without resending everything?
  - id: get-oauth-uma-resources-by-clientid
    intent: List resources a client can access
    question: Which resources can a given client request access to?
  phrasing_ops: 7
  slug: gluu-oauth-uma-resources-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Organization Configuration API from Gluu — 1 operation(s) for organization configuration.
  name: Gluu Organization Configuration API
  phrasing_intents:
  - id: get-organization-config
    intent: Get the organization configuration
    question: What organization configuration is currently set?
  - id: patch-organization-config
    intent: Update the organization configuration
    question: How do I change the organization configuration?
  phrasing_ops: 2
  slug: gluu-organization-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Plugins API from Gluu — 2 operation(s) for plugins.
  name: Gluu Plugins API
  phrasing_intents:
  - id: get-plugins
    intent: List deployed plugins
    question: Which plugins are deployed in Jans?
  - id: get-plugin-by-name
    intent: Check whether a plugin is deployed
    question: Is a particular plugin deployed?
  phrasing_ops: 2
  slug: gluu-plugins-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Registration API from Gluu — 2 operation(s) for registration.
  name: Gluu Registration API
  phrasing_intents:
  - id: bc-deviceRegistration
    intent: Register a backchannel device
    question: How do I register a device with the authorization server using an ID token hint?
  - id: post-register
    intent: Register a client dynamically
    question: How do I register a new OAuth client with redirect URIs?
  - id: put-register
    intent: Update a registered client's metadata
    question: How do I change the redirect URIs of a client I already registered?
  - id: get-register
    intent: Get a registered client's metadata
    question: What redirect URIs and contacts does a previously registered client have?
  phrasing_ops: 4
  slug: gluu-registration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The SCIM - Config Management API from Gluu — 1 operation(s) for scim - config management.
  name: Gluu SCIM - Config Management API
  phrasing_intents:
  - id: get-scim-config
    intent: Get the SCIM app configuration
    question: What SCIM configuration is currently set on the server?
  - id: patch-scim-config
    intent: Patch the SCIM app configuration
    question: How do I change the SCIM configuration without replacing it?
  phrasing_ops: 2
  slug: gluu-scim-config-management-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Server Configuration API from Gluu — 1 operation(s) for server configuration.
  name: Gluu Server Configuration API
  phrasing_intents:
  - id: well-known-gluu-configuration
    intent: Get Janssen server discovery configuration
    question: Where do I find the Janssen server's OpenID Connect discovery metadata?
  phrasing_ops: 1
  slug: gluu-server-configuration-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Session Management API from Gluu — 2 operation(s) for session management.
  name: Gluu Session Management API
  phrasing_intents:
  - id: session_status
    intent: Check the current session status
    question: Is the current user still logged in to the authorization server?
  - id: end_session
    intent: End the current session
    question: How do I log the current user out of the authorization server?
  phrasing_ops: 2
  slug: gluu-session-management-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Software Statement Assertion (SSA) API from Gluu — 1 operation(s) for software statement assertion (ssa).
  name: Gluu Software Statement Assertion (SSA) API
  phrasing_intents:
  - id: revoke-ssa
    intent: Revoke a software statement assertion
    question: How do I revoke a software statement assertion by its JWT ID?
  phrasing_ops: 1
  slug: gluu-software-statement-assertion-ssa-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The SSA API from Gluu — 3 operation(s) for ssa.
  name: Gluu SSA API
  phrasing_intents:
  - id: post-register-ssa
    intent: Register a service signing agent
    question: How do I register a service signing agent for my organization?
  - id: get-ssa
    intent: List service signing agent registrations
    question: Which service signing agent registrations exist for my organization?
  - id: delete-ssa
    intent: Revoke a service signing agent registration
    question: How do I revoke a single service signing agent registration?
  - id: validate-ssa
    intent: Validate a service signing agent registration
    question: Is a given service signing agent registration still valid?
  - id: get-jwt-ssa
    intent: Get the JWT of a service signing agent
    question: Where do I get the JWT for a service signing agent registration?
  phrasing_ops: 5
  slug: gluu-ssa-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Statistics API from Gluu — 1 operation(s) for statistics.
  name: Gluu Statistics API
  phrasing_intents:
  - id: get-lock-stat
    intent: Get lock statistics
    question: How many locks are held in the directory?
  phrasing_ops: 1
  slug: gluu-statistics-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Statistics - User API from Gluu — 1 operation(s) for statistics - user.
  name: Gluu Statistics - User API
  phrasing_intents:
  - id: get-stat
    intent: Get server usage statistics
    question: How many users signed up last month?
  phrasing_ops: 1
  slug: gluu-statistics-user-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Status List Aggregation API from Gluu — 1 operation(s) for status list aggregation.
  name: Gluu Status List Aggregation API
  phrasing_intents:
  - id: get-status-list-aggregation
    intent: Get aggregated status list aggregation
    question: What does the status list aggregation endpoint return?
  phrasing_ops: 1
  slug: gluu-status-list-aggregation-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Status List API from Gluu — 1 operation(s) for status list.
  name: Gluu Status List API
  phrasing_intents:
  - id: get-status-list
    intent: Get the status list
    question: Is the authorization server up and responding?
  phrasing_ops: 1
  slug: gluu-status-list-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Token API from Gluu — 7 operation(s) for token.
  name: Gluu Token API
  phrasing_intents:
  - id: get-introspection
    intent: Introspect an access token
    question: Is this access token still valid?
  - id: post-introspection
    intent: Introspect an access token via POST
    question: Can I introspect a token with a POST body instead of a query string?
  - id: revoke
    intent: Revoke an access or refresh token
    question: How do I invalidate a leaked access token?
  - id: post-token
    intent: Exchange a grant for an access token
    question: How do I get an access token using the authorization code flow?
  - id: get-token-by-client
    intent: Get tokens issued to a client
    question: Which tokens were issued to a particular client?
  - id: get-token-by-id
    intent: Get a token by its identifier
    question: What are the details of one specific token?
  - id: revoke-token
    intent: Revoke a client token by code
    question: How do I revoke a token by its token code?
  - id: search-token
    intent: Search tokens
    question: Can I search tokens by a pattern?
  phrasing_ops: 8
  slug: gluu-token-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The Token Introspection API from Gluu — 1 operation(s) for token introspection.
  name: Gluu Token Introspection API
  phrasing_intents:
  - id: get-rpt-status
    intent: Introspect a refresh token
    question: How do I check whether a refresh token is still valid?
  - id: post-rpt-status
    intent: Introspect a refresh token via POST
    question: Can I send a refresh token in a POST body to check its status?
  phrasing_ops: 2
  slug: gluu-token-introspection-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The UMA 2 Resource API from Gluu — 3 operation(s) for uma 2 resource.
  name: Gluu UMA 2 Resource API
  phrasing_intents:
  - id: post-host-rsrc-resource_set
    intent: Register a resource set
    question: How do I register a new resource set for UMA resource discovery?
  - id: put-host-rsrc-resource_set{rsid}
    intent: Update a registered resource set
    question: How do I change the scopes on a resource set I already registered?
  - id: get-host-rsrc-resource_set
    intent: Look up a registered resource set
    question: What scopes are allowed by a registered resource set?
  - id: delete-host-rsrc-resource_set
    intent: Delete a registered resource set
    question: How do I remove a resource set I registered?
  - id: get-host-rsrc-resource_set/{rsid}
    intent: Read a registered resource set
    question: What scopes and description does a particular resource set have?
  phrasing_ops: 5
  slug: gluu-uma-2-resource-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The UMA Scope API from Gluu — 1 operation(s) for uma scope.
  name: Gluu UMA Scope API
  phrasing_intents:
  - id: get-uma_scopes
    intent: Get a UMA scope by ID
    question: What does a particular UMA scope cover?
  phrasing_ops: 1
  slug: gluu-uma-scope-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The UMA (User Managed Access) API from Gluu — 3 operation(s) for uma (user managed access).
  name: Gluu UMA (User Managed Access) API
  phrasing_intents:
  - id: get-uma-gather_claims
    intent: Start UMA claims gathering
    question: How do I collect user claims for a UMA resource request?
  - id: post-uma-gather_claims
    intent: Submit claims for a UMA resource request
    question: Can I post claims back to the UMA server for a resource request?
  - id: uma2-configuration
    intent: Get UMA configuration data
    question: What UMA configuration data does the server publish?
  - id: host-rsrc_pr
    intent: Register a permission for a resource
    question: How do I register a permission for a resource I want to access?
  phrasing_ops: 4
  slug: gluu-uma-user-managed-access-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Endpoints for management of User resources
  name: Gluu User API
  phrasing_intents:
  - id: get-users
    intent: List users
    question: How do I list all users in the directory?
  - id: create-user
    intent: Create a user
    question: How do I provision a new user with a password?
  - id: get-user-by-id
    intent: Get a user
    question: How do I look up one user by id?
  - id: update-user-by-id
    intent: Update a SCIM user
    question: How do I change an existing user's email address or phone number through SCIM?
  - id: delete-user-by-id
    intent: Delete a user
    question: How do I delete a user from the directory?
  - id: patch-user-by-id
    intent: Patch a user's attributes
    question: How do I change just a user's email address without resending the whole profile?
  - id: search-user
    intent: Search users with a POST body
    question: How do I search users with a POST body filter?
  - id: user-tokens
    intent: List tokens for a user
    question: How do I see the tokens issued to a user?
  phrasing_ops: 10
  slug: gluu-user-api
- baseURL: https://{host}
  baseurl_source: declared
  description: The User Info API from Gluu — 1 operation(s) for user info.
  name: Gluu User Info API
  phrasing_intents:
  - id: get-userinfo
    intent: Get claims about the signed-in user
    question: How do I get the claims of the user behind an access token?
  - id: post-userinfo
    intent: Get claims about the signed-in user from a POST body
    question: Can I send an access token in the POST body to get user claims?
  phrasing_ops: 2
  slug: gluu-user-info-api
artifact_total: 109
asyncapis:
- description: ''
  name: Gluu Webhooks
  slug: gluu-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/gluu/finops/gluu-finops.yml
  title: ''
  type: FinOps
  url: finops/gluu-finops.yml
- group: other
  href: https://artifacts.apis.io/gluu/capabilities/gluu-capability-edges.yml
  title: Gluu Business Capability Map
  type: CapabilityMap
  url: capabilities/gluu-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gluu/overlays/gluu-jans-auth-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gluu-jans-auth-server-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gluu/overlays/gluu-jans-config-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gluu-jans-config-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gluu/overlays/gluu-jans-scim-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gluu-jans-scim-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://gluu.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.jans.io/stable/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gluu.org/stable/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jans.io/stable/janssen-server/reference/openapi/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gluu.org/stable/install/
- group: company
  title: ''
  type: Blog
  url: https://gluu.org/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.gluu.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GluuFederation
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/GluuFederation/flex/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/GluuFederation/flex/releases
- group: operate
  href: https://artifacts.apis.io/gluu/changelog/gluu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gluu-changelog.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://gluu.org/gluu-flex-roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://gluu.org/solo/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.gluu.org/agama-lab
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gluu.org/gluu-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gluu.org/gluu-privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://gluu.org/security/
- group: operate
  title: ''
  type: Contact
  url: https://gluu.org/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gluufederation
- group: build
  title: ''
  type: Integrations
  url: https://gluu.org/partners/
- group: agent
  href: https://artifacts.apis.io/gluu/agentic-access/gluu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gluu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gluu/authentication/gluu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gluu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gluu/scopes/gluu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gluu-scopes.yml
- group: design
  href: https://artifacts.apis.io/gluu/conventions/gluu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gluu-conventions.yml
- group: design
  href: https://artifacts.apis.io/gluu/errors/gluu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gluu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gluu/conformance/gluu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gluu-conformance.yml
- group: design
  href: https://artifacts.apis.io/gluu/lifecycle/gluu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gluu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gluu/data-model/gluu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gluu-data-model.yml
- group: build
  href: https://artifacts.apis.io/gluu/packages/gluu-packages.yml
  title: ''
  type: Packages
  url: packages/gluu-packages.yml
- group: build
  href: https://artifacts.apis.io/gluu/packages/gluu-packages.yml
  title: ''
  type: SDKs
  url: packages/gluu-packages.yml
- group: build
  href: https://artifacts.apis.io/gluu/cli/gluu-cli.yml
  title: ''
  type: CLI
  url: cli/gluu-cli.yml
- group: start
  href: https://artifacts.apis.io/gluu/sandbox/gluu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gluu-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/gluu/mcp/gluu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gluu-mcp.yml
- group: build
  href: https://artifacts.apis.io/gluu/mcp/gluu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gluu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gluu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gluu/llms/gluu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gluu-llms.txt
- group: other
  href: https://artifacts.apis.io/gluu/grpc/gluu-jans-lock-audit.proto
  title: ''
  type: Protobuf
  url: grpc/gluu-jans-lock-audit.proto
- group: design
  href: https://artifacts.apis.io/gluu/asyncapi/gluu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gluu-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/gluu/rate-limits/gluu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gluu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gluu/plans/gluu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gluu-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/gluu/security/gluu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gluu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gluu/security/gluu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gluu-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/gluu/terms/gluu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gluu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gluu/privacy/gluu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gluu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gluu/eligibility/gluu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gluu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gluu/data-license/gluu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gluu-data-license.yml
created: '2025-08-14'
description: Gluu is a technology company that specializes in providing identity and access management solutions for businesses. Their platform allows organizations to centrally manage the authentication and authorization of users across various applications and systems, ensuring secure access to sensitive data and resources. Gluu leads the Linux Foundation Janssen Project, whose OAuth 2.0 / OpenID Connect authorization server, SCIM 2.0 service, FIDO2 server, Config API and Cedarling policy decision point are the components Gluu packages commercially as Gluu Flex and hosts as Gluu Solo.
finops:
- has_sources: true
  method: derived
  name: Gluu Finops
  primary_unit: location
  service_category: ''
  slug: gluu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gluu.png
layout: provider
mcp_servers:
- description: 'The Janssen Project ships one real MCP server: the Janssen Tarp MCP server, which lets an AI assistant inside the Tarp browser extension register an OIDC client and drive an authorization-code flow ag'
  name: Gluu MCP Server
  slug: jans-tarp-mcp-server
modified: '2026-09-16'
name: Gluu
nav: Providers
network: true
overview: 'Gluu publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 93 APIs, including Access Evaluation API, Admin UI - Cedarling API, Admin UI - Configuration API, and 90 more. Tagged areas include Identity and Access Management, Authentication, Authorization, Cedar, and FIDO2.


  The Gluu catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gluu''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, pricing, and 44 more developer resources.'
plans:
- name: Gluu Plans Pricing
  plan_count: 6
  slug: gluu-plans-pricing
- name: Gluu Price Estimates
  plan_count: 0
  slug: gluu-price-estimates
random_paper: 5
rate_limits:
- limit_count: 0
  name: Gluu Rate Limits
  slug: gluu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Gluu API Rules
  rule_count: 59
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 18
  slug: gluu-rules
scopes:
- name: Gluu Scopes
  scope_count: 162
  slug: gluu-scopes
  summary_line: 162 scopes · clientCredentials
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.24
  coverage:
    artifact_dirs: 42
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 55.6
    developer_ergonomics: 80.8
    discoverability: 68.3
    operational_transparency: 40.5
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 21.6
      derived: 0
      marker_coverage: 0.0
      total: 88
    mcp: first-party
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
    score: 0.0
screenshot: https://apis.io/screenshots/gluu/gluu-2026-06-20T181925.png
security:
- kind: authentication
  name: Gluu Authentication
  slug: gluu-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Gluu Domain Security
  slug: gluu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gluu Vulnerability Disclosure
  slug: gluu-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: gluu-admin-webhooks
  slug: gluu-admin-webhooks
  url: https://artifacts.apis.io/gluu/skills/gluu-admin-webhooks.md
- name: gluu-fido2-passkey-enrollment
  slug: gluu-fido2-passkey-enrollment
  url: https://artifacts.apis.io/gluu/skills/gluu-fido2-passkey-enrollment.md
- name: gluu-oauth-client-lifecycle
  slug: gluu-oauth-client-lifecycle
  url: https://artifacts.apis.io/gluu/skills/gluu-oauth-client-lifecycle.md
- name: gluu-scim-user-provisioning
  slug: gluu-scim-user-provisioning
  url: https://artifacts.apis.io/gluu/skills/gluu-scim-user-provisioning.md
slug: gluu
tags:
- Identity and Access Management
- Authentication
- Authorization
- Cedar
- FIDO2
- Identities
- OAuth
- Open Source
- OpenID Connect
- SCIM
- Identity Federation
website: https://gluu.org/
---
