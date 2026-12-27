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
  try_now: false
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 5
  name: HashiCorp Vault Agentic Access
  operation_count: 116
  slug: hvault-agentic-access
  summary_line: 116 operations · 74 acting · 5 human-in-the-loop
api_count: 4
apis:
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: AppRole auth method for machine-to-machine authentication
  name: HashiCorp Vault AppRole API
  phrasing_intents:
  - id: loginWithAppRole
    intent: Log in to Vault with an AppRole
    question: How do I authenticate to Vault using a role ID and secret ID?
  - id: readAppRole
    intent: Read an AppRole's properties
    question: What policies and TTLs are set on an AppRole?
  - id: createOrUpdateAppRole
    intent: Create or update an AppRole
    question: How do I create an AppRole that issues tokens with a limited lifetime?
  - id: deleteAppRole
    intent: Delete an AppRole
    question: How do I remove an AppRole I no longer use?
  - id: readAppRoleRoleId
    intent: Get an AppRole's role ID
    question: What is the role ID of an AppRole?
  - id: generateAppRoleSecretId
    intent: Generate a secret ID for an AppRole
    question: How do I issue a new secret ID for an AppRole?
  phrasing_ops: 6
  slug: hvault-approle-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Audit device management
  name: HashiCorp Vault Audit API
  phrasing_intents:
  - id: listAuditDevices
    intent: List enabled audit devices
    question: Which audit devices are currently enabled in Vault?
  - id: enableAuditDevice
    intent: Enable an audit device
    question: How do I start logging Vault audit events to a file?
  - id: disableAuditDevice
    intent: Disable an audit device
    question: How do I stop an audit device from writing logs?
  phrasing_ops: 3
  slug: hvault-audit-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Auth method management
  name: HashiCorp Vault Auth API
  phrasing_intents:
  - id: listAuthMethods
    intent: List enabled auth methods
    question: Which authentication methods are enabled in my Vault?
  - id: enableAuthMethod
    intent: Enable an auth method
    question: How do I turn on a new login method like LDAP or Kubernetes?
  - id: disableAuthMethod
    intent: Disable an auth method
    question: How do I turn off an auth method I no longer use?
  phrasing_ops: 3
  slug: hvault-auth-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: AWS dynamic credentials secrets engine
  name: HashiCorp Vault AWS API
  phrasing_intents:
  - id: generateAwsCredentials
    intent: Get temporary AWS credentials
    question: Can Vault issue temporary AWS credentials for a named role?
  - id: readAwsRole
    intent: Read an AWS role's configuration
    question: What IAM roles and policies are attached to an AWS role?
  - id: createOrUpdateAwsRole
    intent: Create or update an AWS role
    question: How do I create a new AWS role for dynamic credentials?
  - id: deleteAwsRole
    intent: Delete an AWS role
    question: How do I remove an AWS role I no longer use?
  phrasing_ops: 4
  slug: hvault-aws-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: General Vault configuration
  name: HashiCorp Vault Configuration API
  phrasing_intents:
  - id: listAuditRequestHeaders
    intent: List request headers audited
    question: Which request headers are being audited in Vault?
  - id: readRootGenerationProgress
    intent: Check root token generation progress
    question: Is the current root token generation attempt still in progress?
  - id: startRootGeneration
    intent: Start generating a root token
    question: How do I generate a new root token?
  - id: cancelRootGeneration
    intent: Cancel root token generation
    question: How do I cancel the current root token generation attempt?
  phrasing_ops: 4
  slug: hvault-configuration-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Database dynamic credentials secrets engine
  name: HashiCorp Vault Database API
  phrasing_intents:
  - id: generateDatabaseCredentials
    intent: Generate dynamic database credentials
    question: How do I generate temporary credentials for a database role?
  - id: readDatabaseRole
    intent: Read a database role's configuration
    question: What are the creation and revocation statements of a database role?
  - id: createOrUpdateDatabaseRole
    intent: Create or update a database role
    question: How do I create a role that issues database credentials?
  - id: deleteDatabaseRole
    intent: Delete a database role
    question: How do I remove a database role?
  phrasing_ops: 4
  slug: hvault-database-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Identity entity alias management
  name: HashiCorp Vault Entity Alias API
  phrasing_intents:
  - id: createEntityAlias
    intent: Create an entity alias
    question: How do I map an external identity to a Vault entity?
  - id: readEntityAlias
    intent: Read an entity alias
    question: What entity does a given alias point to?
  - id: updateEntityAlias
    intent: Update an entity alias
    question: Can I change the name or mount of an existing entity alias?
  - id: deleteEntityAlias
    intent: Delete an entity alias
    question: How do I remove an entity alias?
  phrasing_ops: 4
  slug: hvault-entity-alias-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Identity entity management
  name: HashiCorp Vault Entity API
  phrasing_intents:
  - id: createEntity
    intent: Create an identity entity
    question: How do I create a new identity entity for a user or machine?
  - id: listEntities
    intent: List identity entities
    question: Which identity entities exist in my Vault identity store?
  - id: readEntityById
    intent: Read an identity entity by ID
    question: What are the details of a specific identity entity?
  - id: updateEntityById
    intent: Update an identity entity by ID
    question: How do I change the policies on an existing entity?
  - id: deleteEntityById
    intent: Delete an identity entity by ID
    question: How do I remove an identity entity?
  - id: readEntityByName
    intent: Look up an identity entity by name
    question: Which Vault identity exists for a name like dev-identity?
  - id: updateEntityByName
    intent: Update an identity entity by name
    question: How do I rename an existing entity?
  - id: deleteEntityByName
    intent: Delete an identity entity by its name
    question: Can I permanently delete an identity entity when I only know its name?
  phrasing_ops: 10
  slug: hvault-entity-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: GitHub auth method for organization-based authentication
  name: HashiCorp Vault GitHub API
  phrasing_intents:
  - id: loginWithGithub
    intent: Log in to Vault with a GitHub token
    question: How do I authenticate to Vault using a GitHub personal access token?
  phrasing_ops: 1
  slug: hvault-github-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Identity group alias management
  name: HashiCorp Vault Group Alias API
  phrasing_intents:
  - id: createGroupAlias
    intent: Map an external group to a Vault group
    question: How do I map an external Active Directory group to a Vault identity group?
  - id: readGroupAlias
    intent: Look up a group alias
    question: What external group and mount does a given group alias point to?
  - id: updateGroupAlias
    intent: Change a group alias's mapping
    question: Can I point an existing group alias at a different canonical group?
  - id: deleteGroupAlias
    intent: Delete a group alias
    question: How do I remove a group alias mapping?
  phrasing_ops: 4
  slug: hvault-group-alias-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Identity group management
  name: HashiCorp Vault Group API
  phrasing_intents:
  - id: createGroup
    intent: Create an identity group
    question: How do I create a new group to organize my identities?
  - id: listGroups
    intent: List identity groups
    question: Which identity groups exist in my Vault identity store?
  - id: readGroupById
    intent: Read an identity group by ID
    question: What are the policies and members of a group with a given ID?
  - id: updateGroupById
    intent: Update an identity group by ID
    question: How do I change the policies on a group I already created?
  - id: deleteGroupById
    intent: Delete an identity group by ID
    question: How do I delete a group using its identity ID?
  - id: readGroupByName
    intent: Look up a named identity group
    question: Can I read an identity group by its display name, not its ID?
  - id: updateGroupByName
    intent: Update an identity group's policies or members
    question: Can I change the policies assigned to an existing identity group?
  - id: deleteGroupByName
    intent: Delete an identity group by its name
    question: How do I permanently delete a Vault identity group when I only know its name?
  phrasing_ops: 8
  slug: hvault-group-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Health and status endpoints
  name: HashiCorp Vault Health API
  phrasing_intents:
  - id: getSystemHealth
    intent: Check the health of the Vault server
    question: Is my Vault server up and responding?
  phrasing_ops: 1
  slug: hvault-health-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Vault initialization
  name: HashiCorp Vault Init API
  phrasing_intents:
  - id: getInitStatus
    intent: Check whether Vault is initialized
    question: Has the Vault server been initialized yet?
  - id: initializeVault
    intent: Initialize a new Vault server
    question: How do I initialize a new Vault server?
  phrasing_ops: 2
  slug: hvault-init-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: JWT/OIDC auth method for identity provider authentication
  name: HashiCorp Vault JWT/OIDC API
  phrasing_intents:
  - id: loginWithJwt
    intent: Log in with a JWT or OIDC token
    question: How do I authenticate to Vault using a signed JWT?
  phrasing_ops: 1
  slug: hvault-jwt-oidc-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Kubernetes auth method for pod authentication
  name: HashiCorp Vault Kubernetes API
  phrasing_intents:
  - id: loginWithKubernetes
    intent: Authenticate a pod with a Kubernetes JWT
    question: How does a Kubernetes pod get a Vault token using its service account JWT?
  - id: readKubernetesConfig
    intent: Read the Kubernetes auth method settings
    question: Which Kubernetes host and CA certificate does the Kubernetes auth method use?
  - id: configureKubernetesAuth
    intent: Configure the Kubernetes auth method
    question: How do I point Vault's Kubernetes auth method at my cluster's API server?
  - id: readKubernetesRole
    intent: Read a Kubernetes auth role
    question: What policies and TTL does a specific Kubernetes role grant?
  - id: createOrUpdateKubernetesRole
    intent: Create or update a Kubernetes auth role
    question: How do I let a pod in a namespace get a Vault token?
  - id: deleteKubernetesRole
    intent: Delete a Kubernetes auth role
    question: How do I revoke a Kubernetes role?
  phrasing_ops: 6
  slug: hvault-kubernetes-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Key/Value version 2 secrets engine
  name: HashiCorp Vault KV V2 API
  phrasing_intents:
  - id: readKvV2Config
    intent: Read the KV v2 secrets engine config
    question: What max versions and cas requirement does my KV v2 mount have?
  - id: updateKvV2Config
    intent: Configure the KV v2 secrets engine
    question: How do I raise the max versions on a KV v2 mount?
  - id: readKvV2Secret
    intent: Read a KV v2 secret
    question: What is the current value of a KV v2 secret?
  - id: createOrUpdateKvV2Secret
    intent: Create or update a KV v2 secret
    question: How do I store a new secret in a KV v2 mount?
  - id: deleteLatestKvV2Secret
    intent: Soft delete the latest version of a KV v2 secret
    question: How do I soft delete the newest version of a KV v2 secret?
  - id: deleteKvV2SecretVersions
    intent: Soft delete specific versions of a KV v2 secret
    question: How do I soft delete several old versions of a KV v2 secret?
  - id: undeleteKvV2SecretVersions
    intent: Restore soft-deleted versions of a KV v2 secret
    question: How do I restore versions of a KV v2 secret I soft deleted?
  - id: destroyKvV2SecretVersions
    intent: Permanently destroy versions of a KV v2 secret
    question: How do I permanently destroy old versions of a KV v2 secret?
  phrasing_ops: 12
  slug: hvault-kv-v2-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: LDAP auth method for directory-based authentication
  name: HashiCorp Vault LDAP API
  phrasing_intents:
  - id: loginWithLdap
    intent: Log in to Vault with LDAP credentials
    question: How do I authenticate to Vault using my LDAP account?
  phrasing_ops: 1
  slug: hvault-ldap-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: HA leader status
  name: HashiCorp Vault Leader API
  phrasing_intents:
  - id: readLeaderStatus
    intent: Read the Vault cluster leader status
    question: Which Vault node is currently the active leader?
  phrasing_ops: 1
  slug: hvault-leader-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Identity lookup operations
  name: HashiCorp Vault Lookup API
  phrasing_intents:
  - id: lookupEntity
    intent: Look up an identity entity
    question: How do I find a Vault identity entity by name or alias?
  - id: lookupGroup
    intent: Look up an identity group
    question: How do I find a Vault identity group by name or alias?
  phrasing_ops: 2
  slug: hvault-lookup-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Secrets engine mount management
  name: HashiCorp Vault Mounts API
  phrasing_intents:
  - id: listSecretsMounts
    intent: List mounted secrets engines
    question: Which secrets engines are mounted in my Vault?
  - id: enableSecretsEngine
    intent: Enable a secrets engine
    question: How do I mount a new secrets engine like kv or pki?
  - id: disableSecretsEngine
    intent: Disable a secrets engine
    question: How do I unmount a secrets engine I no longer need?
  phrasing_ops: 3
  slug: hvault-mounts-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: OIDC identity provider operations
  name: HashiCorp Vault OIDC API
  phrasing_intents:
  - id: readOidcToken
    intent: Generate an OIDC identity token for an entity
    question: How do I get an OIDC identity token for a named entity role?
  - id: readOidcWellKnownConfig
    intent: Get the OIDC discovery document
    question: Where do I find the OIDC discovery configuration for Vault's identity provider?
  - id: readOidcJwks
    intent: Get the OIDC public signing keys
    question: Where are the public keys used to verify Vault OIDC identity tokens?
  phrasing_ops: 3
  slug: hvault-oidc-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: PKI certificate management secrets engine
  name: HashiCorp Vault PKI API
  phrasing_intents:
  - id: issueCertificate
    intent: Issue a certificate from a PKI role
    question: How do I issue a certificate for a domain using Vault PKI?
  - id: readCaCertificate
    intent: Get the PKI CA certificate
    question: Where do I get the CA certificate for my Vault PKI backend?
  - id: readPkiRole
    intent: Read a PKI role's configuration
    question: What domains and TTL does a particular PKI role allow?
  - id: createOrUpdatePkiRole
    intent: Create or update a PKI role
    question: How do I create a PKI role that allows subdomains and a maximum TTL?
  phrasing_ops: 4
  slug: hvault-pki-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Policy management
  name: HashiCorp Vault Policy API
  phrasing_intents:
  - id: listPolicies
    intent: List all ACL policies
    question: Which ACL policies are configured in my Vault?
  - id: readPolicy
    intent: Read an ACL policy
    question: How do I view the rules of one ACL policy?
  - id: createOrUpdatePolicy
    intent: Create or update an ACL policy
    question: How do I create a new policy to grant access to a secret engine?
  - id: deletePolicy
    intent: Delete an ACL policy
    question: How do I remove a policy I no longer use?
  phrasing_ops: 4
  slug: hvault-policy-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Seal and unseal operations
  name: HashiCorp Vault Seal API
  phrasing_intents:
  - id: getSealStatus
    intent: Check whether Vault is sealed
    question: Is my Vault sealed or unsealed?
  - id: sealVault
    intent: Seal the Vault server
    question: How do I seal Vault so no one can read its secrets?
  - id: unsealVault
    intent: Unseal Vault with a master key share
    question: How do I unseal Vault after it was sealed?
  phrasing_ops: 3
  slug: hvault-seal-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: SSH certificate signing secrets engine
  name: HashiCorp Vault SSH API
  phrasing_intents:
  - id: signSshKey
    intent: Sign an SSH public key with a role
    question: How do I sign a public SSH key with an SSH role?
  phrasing_ops: 1
  slug: hvault-ssh-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Token auth method for token lifecycle management
  name: HashiCorp Vault Token API
  phrasing_intents:
  - id: createToken
    intent: Create a new Vault token
    question: How do I issue a new Vault token with a custom TTL?
  - id: createOrphanToken
    intent: Create an orphan token
    question: How do I create a token with no parent token?
  - id: createTokenWithRole
    intent: Create a token from a named role
    question: How do I issue a token based on a specific token role?
  - id: lookupToken
    intent: Look up a token's details
    question: What policies and TTL does a given token have?
  - id: lookupSelfToken
    intent: Look up my own token
    question: Which token did I use to make this request?
  - id: renewToken
    intent: Renew a token's lease
    question: How do I extend the lease on a token I am not using?
  - id: renewSelfToken
    intent: Renew my own token's lease
    question: How do I renew the token I am currently using?
  - id: revokeToken
    intent: Revoke a token and its children
    question: How do I revoke a token and all of its child tokens?
  phrasing_ops: 12
  slug: hvault-token-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Transit encryption-as-a-service secrets engine
  name: HashiCorp Vault Transit API
  phrasing_intents:
  - id: encryptData
    intent: Encrypt plaintext with a transit key
    question: How do I encrypt a secret with a Transit key?
  - id: decryptData
    intent: Decrypt ciphertext with a transit key
    question: How do I decrypt data I encrypted with Transit?
  - id: readTransitKey
    intent: Get information about a transit key
    question: What type and settings does a Transit key have?
  - id: createTransitKey
    intent: Create a Transit encryption key
    question: How do I create a new Transit key for encrypting secrets?
  - id: deleteTransitKey
    intent: Delete a Transit encryption key
    question: How do I delete a Transit key?
  phrasing_ops: 5
  slug: hvault-transit-api
- baseURL: https://vault.example.com/v1/sys
  baseurl_source: declared
  description: Username and password auth method
  name: HashiCorp Vault Userpass API
  phrasing_intents:
  - id: loginWithUserpass
    intent: Log in with a username and password
    question: How do I authenticate to Vault with a username and password?
  - id: readUserpassUser
    intent: Read a userpass user
    question: What policies and TTLs are set on a userpass user?
  - id: createOrUpdateUserpassUser
    intent: Create or update a userpass user
    question: How do I create a new userpass user with a password?
  - id: deleteUserpassUser
    intent: Delete a userpass user
    question: How do I remove a userpass user?
  phrasing_ops: 4
  slug: hvault-userpass-api
artifact_total: 108
collections:
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole API
  slug: open-hvault-approle-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Audit API
  slug: open-hvault-audit-api
- collection_type: open
  name: HashiCorp Vault Vault Methods AppRole Auth API
  slug: open-hvault-auth-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods API
  slug: open-hvault-auth-methods
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole AWS API
  slug: open-hvault-aws-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Configuration API
  slug: open-hvault-configuration-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Database API
  slug: open-hvault-database-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Entity Alias API
  slug: open-hvault-entity-alias-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Entity API
  slug: open-hvault-entity-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole GitHub API
  slug: open-hvault-github-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Group Alias API
  slug: open-hvault-group-alias-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Group API
  slug: open-hvault-group-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Health API
  slug: open-hvault-health-api
- collection_type: open
  name: HashiCorp Vault Vault Identity API
  slug: open-hvault-identity
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Init API
  slug: open-hvault-init-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole JWT/OIDC API
  slug: open-hvault-jwt-oidc-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Kubernetes API
  slug: open-hvault-kubernetes-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole KV V2 API
  slug: open-hvault-kv-v2-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole LDAP API
  slug: open-hvault-ldap-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Leader API
  slug: open-hvault-leader-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Lookup API
  slug: open-hvault-lookup-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Mounts API
  slug: open-hvault-mounts-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole OIDC API
  slug: open-hvault-oidc-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole PKI API
  slug: open-hvault-pki-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Policy API
  slug: open-hvault-policy-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Seal API
  slug: open-hvault-seal-api
- collection_type: open
  name: HashiCorp Vault Vault Secrets Engines API
  slug: open-hvault-secrets-engines
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole SSH API
  slug: open-hvault-ssh-api
- collection_type: open
  name: HashiCorp Vault Vault System Backend API
  slug: open-hvault-system-backend
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Token API
  slug: open-hvault-token-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Transit API
  slug: open-hvault-transit-api
- collection_type: open
  name: HashiCorp Vault Vault Auth Methods AppRole Userpass API
  slug: open-hvault-userpass-api
common:
- group: other
  href: https://artifacts.apis.io/hvault/vendors/hvault-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hvault-vendors.yml
- group: design
  href: https://artifacts.apis.io/hvault/rules/hvault-rules.yml
  title: ''
  type: Spectral
  url: rules/hvault-rules.yml
- group: design
  href: https://artifacts.apis.io/hvault/rules/hvault-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hvault-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hvault/vocabulary/hvault-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hvault-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hvault/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hvault/data-model/hvault-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hvault-data-model.yml
- group: design
  href: https://artifacts.apis.io/hvault/errors/hvault-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hvault-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hvault/conformance/hvault-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hvault-conformance.yml
- group: other
  href: https://artifacts.apis.io/hvault/overlays/hvault-approle-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hvault-approle-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hvault/hosts/hvault-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hvault-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hashicorp.com/
- group: commercial
  href: https://artifacts.apis.io/hvault/plans/hvault-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hvault-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hvault/rate-limits/hvault-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hvault-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hvault/finops/hvault-finops.yml
  title: ''
  type: FinOps
  url: finops/hvault-finops.yml
- group: other
  href: https://artifacts.apis.io/hvault/capabilities/hvault-capability-edges.yml
  title: HashiCorp Vault Business Capability Map
  type: CapabilityMap
  url: capabilities/hvault-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hvault/agentic-access/hvault-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hvault-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hvault/security/hvault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hvault-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hvault/authentication/hvault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hvault-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hashicorp
- group: company
  title: ''
  type: Website
  url: https://www.vaultproject.io/
- group: docs
  title: ''
  type: X-documentation
  url: https://developer.hashicorp.com/vault/docs
- group: docs
  title: ''
  type: X-api-documentation
  url: https://developer.hashicorp.com/vault/api-docs
- group: build
  title: ''
  type: X-github
  url: https://github.com/hashicorp/vault
- group: learn
  title: ''
  type: X-tutorials
  url: https://developer.hashicorp.com/vault/tutorials
- group: operate
  title: ''
  type: X-support
  url: https://support.hashicorp.com/
- group: commercial
  title: ''
  type: X-terms-of-service
  url: https://www.hashicorp.com/terms-of-service
- group: commercial
  title: ''
  type: X-privacy-policy
  url: https://www.hashicorp.com/privacy
- group: commercial
  title: ''
  type: X-pricing
  url: https://www.hashicorp.com/products/vault/pricing
- group: company
  title: ''
  type: X-blog
  url: https://www.hashicorp.com/blog
- group: operate
  title: ''
  type: X-status
  url: https://status.hashicorp.com/
- group: design
  href: https://artifacts.apis.io/hvault/json-ld/hvault-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hvault-context.jsonld
- group: docs
  href: https://artifacts.apis.io/hvault/json-schema/hvault-secret-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hvault-secret-schema.json
- group: docs
  href: https://artifacts.apis.io/hvault/json-schema/hvault-entity-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hvault-entity-schema.json
- group: docs
  href: https://artifacts.apis.io/hvault/json-schema/hvault-entity-alias-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hvault-entity-alias-schema.json
- group: docs
  href: https://artifacts.apis.io/hvault/json-schema/hvault-token-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hvault-token-schema.json
- group: docs
  href: https://artifacts.apis.io/hvault/json-schema/hvault-policy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hvault-policy-schema.json
- group: docs
  href: https://artifacts.apis.io/hvault/json-schema/hvault-group-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hvault-group-schema.json
coverage:
  checked: '2026-12-09'
  detail: Vault API docs are served as HTML pages without a discoverable OpenAPI/GraphQL spec; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 200
    url: https://developer.hashicorp.com/vault/api-docs
  - status: 404
    url: https://developer.hashicorp.com/vault/api-docs/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-15'
description: HashiCorp Vault secures, stores, and tightly controls access to tokens, passwords, certificates, API keys, and other secrets in modern computing. Vault handles leasing, key revocation, key rolling, and auditing. Through a unified API, users can access an encrypted Key/Value store and network encryption-as-a-service, or generate AWS IAM/STS credentials, SQL/NoSQL databases, X.509 certificates, SSH credentials, and more.
finops:
- has_sources: true
  method: generated
  name: HashiCorp Vault Finops
  primary_unit: ''
  service_category: Security & Identity
  slug: hvault-finops
  template: false
image: https://www.vaultproject.io/img/logo-hashicorp.svg
json_schemas:
- name: AppRole
  property_count: 14
  slug: hvault-app-role
- name: AuditDevice
  property_count: 5
  slug: hvault-audit-device
- name: AuthMount
  property_count: 8
  slug: hvault-auth-mount
- name: AuthResponse
  property_count: 5
  slug: hvault-auth-response
- name: AwsCredentialsResponse
  property_count: 4
  slug: hvault-aws-credentials-response
- name: AwsRole
  property_count: 6
  slug: hvault-aws-role
- name: CertificateResponse
  property_count: 1
  slug: hvault-certificate-response
- name: CreateTokenRequest
  property_count: 14
  slug: hvault-create-token-request
- name: DatabaseCredentialsResponse
  property_count: 4
  slug: hvault-database-credentials-response
- name: DatabaseRole
  property_count: 5
  slug: hvault-database-role
- name: EntityAliasRequest
  property_count: 4
  slug: hvault-entity-alias-request
- name: Vault Entity Alias
  property_count: 9
  slug: hvault-entity-alias
- name: EntityRequest
  property_count: 4
  slug: hvault-entity-request
- name: Vault Identity Entity
  property_count: 10
  slug: hvault-entity
- name: GroupAliasRequest
  property_count: 3
  slug: hvault-group-alias-request
- name: GroupAlias
  property_count: 8
  slug: hvault-group-alias
- name: GroupRequest
  property_count: 6
  slug: hvault-group-request
- name: Vault Identity Group
  property_count: 10
  slug: hvault-group
- name: HealthResponse
  property_count: 10
  slug: hvault-health-response
- name: InitResponse
  property_count: 3
  slug: hvault-init-response
- name: KubernetesRole
  property_count: 10
  slug: hvault-kubernetes-role
- name: KvV2Config
  property_count: 3
  slug: hvault-kv-v2-config
- name: KvV2MetadataResponse
  property_count: 1
  slug: hvault-kv-v2-metadata-response
- name: KvV2ReadResponse
  property_count: 1
  slug: hvault-kv-v2-read-response
- name: KvV2VersionMetadata
  property_count: 5
  slug: hvault-kv-v2-version-metadata
- name: LeaderResponse
  property_count: 7
  slug: hvault-leader-response
- name: PkiRole
  property_count: 9
  slug: hvault-pki-role
- name: Vault ACL Policy
  property_count: 2
  slug: hvault-policy
- name: SealStatusResponse
  property_count: 14
  slug: hvault-seal-status-response
- name: Vault Secret
  property_count: 2
  slug: hvault-secret
- name: SecretsMount
  property_count: 9
  slug: hvault-secrets-mount
- name: TokenLookupResponse
  property_count: 1
  slug: hvault-token-lookup-response
- name: TokenRole
  property_count: 9
  slug: hvault-token-role
- name: Vault Token
  property_count: 17
  slug: hvault-token
- name: TransitKey
  property_count: 1
  slug: hvault-transit-key
jsonld:
- class_count: 0
  name: Hvault Context
  property_count: 10
  slug: hvault-context
layout: provider
modified: '2026-05-19'
name: HashiCorp Vault
nav: Providers
network: true
overview: 'HashiCorp Vault publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including AppRole API, Audit API, Auth API, and 25 more. Tagged areas include Encryption, Identity, Infrastructure, Secrets Management, and Security.


  The HashiCorp Vault catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  HashiCorp Vault''s developer surface includes documentation, authentication, and 35 more developer resources.'
plans:
- name: HashiCorp Vault Plans Pricing
  plan_count: 4
  slug: hvault-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: HashiCorp Vault Rate Limits
  slug: hvault-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: HashiCorp Vault — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hvault-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: HashiCorp Vault API Rules
  rule_count: 69
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 9
  slug: hvault-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 33.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.5
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 22.7
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hvault/hvault-2026-10-11T190546.png
security:
- kind: authentication
  name: HashiCorp Vault Authentication
  slug: hvault-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HashiCorp Vault Domain Security
  slug: hvault-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: hvault-create-and-revoke-token
  slug: hvault-create-and-revoke-token
  url: https://artifacts.apis.io/hvault/skills/hvault-create-and-revoke-token.md
- name: hvault-generate-database-credentials
  slug: hvault-generate-database-credentials
  url: https://artifacts.apis.io/hvault/skills/hvault-generate-database-credentials.md
- name: hvault-read-kv-v2-secret
  slug: hvault-read-kv-v2-secret
  url: https://artifacts.apis.io/hvault/skills/hvault-read-kv-v2-secret.md
- name: hvault-transit-encrypt-decrypt
  slug: hvault-transit-encrypt-decrypt
  url: https://artifacts.apis.io/hvault/skills/hvault-transit-encrypt-decrypt.md
slug: hvault
tags:
- Encryption
- Identity
- Infrastructure
- Secrets Management
- Security
- DevOps
website: https://www.vaultproject.io/
---
