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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: Crunchy Data Agentic Access
  operation_count: 82
  slug: crunchy-data-agentic-access
  summary_line: 82 operations · 49 acting · 1 human-in-the-loop
api_count: 23
apis:
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Access Token API from Crunchy Data — 2 operation(s) for access token.
  name: Crunchy Data Access Token API
  phrasing_intents:
  - id: createAccessToken
    intent: Create an access token
    question: How do I get an access token to call the Bridge API?
  - id: destroyAccessToken
    intent: Revoke an access token
    question: How do I revoke an access token I no longer need?
  phrasing_ops: 2
  slug: crunchy-data-access-token-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Account API from Crunchy Data — 1 operation(s) for account.
  name: Crunchy Data Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account details
    question: What account details are available for the user I'm authenticated as?
  - id: destroyAccount
    intent: Delete my account
    question: How do I delete my Crunchy Bridge account?
  phrasing_ops: 2
  slug: crunchy-data-account-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Changelog API from Crunchy Data — 1 operation(s) for changelog.
  name: Crunchy Data Changelog API
  phrasing_intents:
  - id: listChangelogEntries
    intent: List changelog entries
    question: What changes have been made to Crunchy Bridge?
  phrasing_ops: 1
  slug: crunchy-data-changelog-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Cluster API from Crunchy Data — 13 operation(s) for cluster.
  name: Crunchy Data Cluster API
  phrasing_intents:
  - id: listClusters
    intent: List PostgreSQL clusters
    question: Which PostgreSQL clusters do I have on Crunchy Bridge?
  - id: createCluster
    intent: Create a database cluster
    question: How do I spin up a new database cluster?
  - id: getCluster
    intent: Get a database cluster
    question: What are the details of one cluster?
  - id: updateCluster
    intent: Update a database cluster
    question: Can I change a cluster's settings after it's created?
  - id: destroyCluster
    intent: Delete a database cluster
    question: How do I delete a cluster I no longer need?
  - id: getClusterStatus
    intent: Check a cluster's backend status
    question: Is my cluster online according to the platform's state machine?
  - id: createClusterFork
    intent: Fork a cluster
    question: Can I create a copy of a cluster at a past point in time?
  - id: disableHighAvailability
    intent: Disable high availability on a cluster
    question: How do I turn off high availability for a cluster?
  phrasing_ops: 16
  slug: crunchy-data-cluster-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Cluster Backup API from Crunchy Data — 2 operation(s) for cluster backup.
  name: Crunchy Data Cluster Backup API
  phrasing_intents:
  - id: listBackups
    intent: List a cluster's backups
    question: What backups exist for my Crunchy Bridge cluster?
  - id: createBackupToken
    intent: Get a backup restore token
    question: How do I restore from a cluster's backups?
  phrasing_ops: 2
  slug: crunchy-data-cluster-backup-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Cluster Firewall Rule API from Crunchy Data — 2 operation(s) for cluster firewall rule.
  name: Crunchy Data Cluster Firewall Rule API
  phrasing_intents:
  - id: listFirewallRules
    intent: List a cluster's firewall rules (deprecated)
    question: How do I see the firewall rules on my cluster?
  - id: createFirewallRule
    intent: Add a firewall rule to a cluster (deprecated)
    question: How do I allow an IP range to connect to my cluster?
  - id: updateFirewallRule
    intent: Update a cluster firewall rule (deprecated)
    question: How do I change an existing firewall rule on a cluster?
  - id: destroyFirewallRule
    intent: Remove a cluster firewall rule (deprecated)
    question: How do I block an IP range by removing its firewall rule?
  phrasing_ops: 4
  slug: crunchy-data-cluster-firewall-rule-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Cluster Logger API from Crunchy Data — 2 operation(s) for cluster logger.
  name: Crunchy Data Cluster Logger API
  phrasing_intents:
  - id: listLoggers
    intent: List loggers on a cluster
    question: Which loggers are attached to my Crunchy Bridge cluster?
  - id: createLogger
    intent: Create a logger on a cluster
    question: How do I add a new logger to a cluster?
  - id: getLogger
    intent: Get a logger on a cluster
    question: What are the settings of one logger on my cluster?
  - id: updateLogger
    intent: Update a logger on a cluster
    question: How do I change an existing logger on a cluster?
  - id: destroyLogger
    intent: Delete a logger from a cluster
    question: How do I remove a logger from a cluster?
  phrasing_ops: 5
  slug: crunchy-data-cluster-logger-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Cluster Replica API from Crunchy Data — 2 operation(s) for cluster replica.
  name: Crunchy Data Cluster Replica API
  phrasing_intents:
  - id: createClusterReplica
    intent: Create a read-replica of a cluster
    question: How do I add a read-replica to an existing database cluster?
  - id: detachReplica
    intent: Detach a read-replica from a cluster
    question: How do I detach a replica from its cluster?
  phrasing_ops: 2
  slug: crunchy-data-cluster-replica-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Cluster Upgrade API from Crunchy Data — 1 operation(s) for cluster upgrade.
  name: Crunchy Data Cluster Upgrade API
  phrasing_intents:
  - id: getUpgradeStatus
    intent: Check a cluster's upgrade status
    question: Is my cluster upgrade still in progress?
  - id: upgradeCluster
    intent: Start a cluster upgrade
    question: How do I upgrade a cluster's major version or storage size?
  - id: updateUpgradeCluster
    intent: Reschedule a cluster upgrade
    question: Can I move a scheduled cluster upgrade to a different time?
  - id: cancelUpgrade
    intent: Cancel a cluster upgrade
    question: Can I cancel a cluster upgrade that is still in progress?
  phrasing_ops: 4
  slug: crunchy-data-cluster-upgrade-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Configuration Parameter API from Crunchy Data — 3 operation(s) for configuration parameter.
  name: Crunchy Data Configuration Parameter API
  phrasing_intents:
  - id: listSupportedClusterConfigurationParameters
    intent: List all configuration parameters supported for clusters
    question: Which configuration parameters can I set on a Crunchy Bridge cluster?
  - id: listClusterConfigurationParameters
    intent: List a cluster's configuration parameters
    question: What configuration parameters are set on my cluster right now?
  - id: updateClusterConfigurationParameters
    intent: Update a cluster's configuration parameters
    question: How do I change the configuration parameters on a cluster?
  - id: getAClusterConfigurationParameter
    intent: Get one cluster configuration parameter
    question: What is the current value of a specific cluster configuration parameter?
  phrasing_ops: 4
  slug: crunchy-data-configuration-parameter-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Event API from Crunchy Data — 2 operation(s) for event.
  name: Crunchy Data Event API
  phrasing_intents:
  - id: listEvents
    intent: List events
    question: What events have happened on my cluster?
  - id: getEvent
    intent: Get a specific event
    question: What happened in a particular event?
  phrasing_ops: 2
  slug: crunchy-data-event-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Metric View API from Crunchy Data — 1 operation(s) for metric view.
  name: Crunchy Data Metric View API
  phrasing_intents:
  - id: getMetricView
    intent: Get a metric view
    question: How do I read the definition of a metric view?
  phrasing_ops: 1
  slug: crunchy-data-metric-view-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Network API from Crunchy Data — 2 operation(s) for network.
  name: Crunchy Data Network API
  phrasing_intents:
  - id: listNetworks
    intent: List Bridge networks
    question: Which Bridge networks exist?
  - id: getNetwork
    intent: Get a Bridge network
    question: What are the details of one Bridge network?
  - id: updateNetwork
    intent: Update a Bridge network
    question: Can I rename or change a Bridge network?
  phrasing_ops: 3
  slug: crunchy-data-network-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Network Firewall Rule API from Crunchy Data — 2 operation(s) for network firewall rule.
  name: Crunchy Data Network Firewall Rule API
  phrasing_intents:
  - id: listFirewallRulesNetworkFirewallRule
    intent: List a network's firewall rules
    question: Which firewall rules are on a Bridge network?
  - id: createFirewallRuleNetworkFirewallRule
    intent: Add a firewall rule to a network
    question: How do I allow a new CIDR block into my Bridge network?
  - id: getFirewallRule
    intent: Get a firewall rule
    question: What source and destination does a specific firewall rule allow?
  - id: updateFirewallRuleNetworkFirewallRule
    intent: Update a firewall rule
    question: Can I change the source or destination of an existing firewall rule?
  - id: destroyFirewallRuleNetworkFirewallRule
    intent: Delete a firewall rule
    question: How do I remove a CIDR block from my network's firewall?
  phrasing_ops: 5
  slug: crunchy-data-network-firewall-rule-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Network Peering API from Crunchy Data — 2 operation(s) for network peering.
  name: Crunchy Data Network Peering API
  phrasing_intents:
  - id: listNetworkPeerings
    intent: List network peerings
    question: Which peerings exist on my network?
  - id: createNetworkPeering
    intent: Create a network peering
    question: How do I peer my network with another network?
  - id: getNetworkPeering
    intent: Get a network peering
    question: What are the details of one network peering?
  - id: destroyNetworkPeering
    intent: Delete a network peering
    question: How do I delete a network peering?
  phrasing_ops: 4
  slug: crunchy-data-network-peering-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Postgres Role API from Crunchy Data — 2 operation(s) for postgres role.
  name: Crunchy Data Postgres Role API
  phrasing_intents:
  - id: listRoles
    intent: List roles in a cluster
    question: Which Postgres roles exist in my cluster?
  - id: createRole
    intent: Create a Postgres role
    question: How do I add a new database user to my cluster?
  - id: getRole
    intent: Get a Postgres role
    question: What are the details of a role in my cluster?
  - id: updateRole
    intent: Create or update a Postgres role
    question: Can I create a role that doesn't exist yet and update it if it does?
  - id: deleteRole
    intent: Delete a Postgres role
    question: How do I remove a database user from my cluster?
  phrasing_ops: 5
  slug: crunchy-data-postgres-role-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Postgres Version API from Crunchy Data — 2 operation(s) for postgres version.
  name: Crunchy Data Postgres Version API
  phrasing_intents:
  - id: listPostgresVersions
    intent: List available PostgreSQL versions
    question: Which PostgreSQL versions can I deploy on Crunchy Bridge?
  - id: getPostgresVersion
    intent: Get a PostgreSQL version
    question: What does a specific PostgreSQL version include?
  phrasing_ops: 2
  slug: crunchy-data-postgres-version-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Private Link API from Crunchy Data — 1 operation(s) for private link.
  name: Crunchy Data Private Link API
  phrasing_intents:
  - id: getPrivateLink
    intent: Get a cluster's private link
    question: Does my cluster have a private link set up?
  - id: createPrivateLink
    intent: Create a private link for a cluster
    question: How do I enable private link access for a cluster?
  - id: destroyPrivateLink
    intent: Delete a cluster's private link
    question: How do I remove the private link from a cluster?
  phrasing_ops: 3
  slug: crunchy-data-private-link-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Private Link Connection API from Crunchy Data — 3 operation(s) for private link connection.
  name: Crunchy Data Private Link Connection API
  phrasing_intents:
  - id: listPrivateLinkConnections
    intent: List private link connections on a cluster
    question: Which private link connections are pending for my cluster?
  - id: approveAPrivateLinkConnection
    intent: Approve a pending private link connection
    question: How do I accept a VPC connection request for my cluster?
  - id: rejectAPrivateLinkConnection
    intent: Reject a private link connection
    question: Can I turn down a VPC connection request to my cluster?
  phrasing_ops: 3
  slug: crunchy-data-private-link-connection-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Provider API from Crunchy Data — 1 operation(s) for provider.
  name: Crunchy Data Provider API
  phrasing_intents:
  - id: listProviders
    intent: List cloud providers
    question: Which cloud providers can I deploy a cluster to?
  phrasing_ops: 1
  slug: crunchy-data-provider-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Query API from Crunchy Data — 1 operation(s) for query.
  name: Crunchy Data Query API
  phrasing_intents:
  - id: createQuery
    intent: Run a SQL query on a Bridge database
    question: How do I run a SQL query against my Crunchy Bridge database?
  phrasing_ops: 1
  slug: crunchy-data-query-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Team API from Crunchy Data — 2 operation(s) for team.
  name: Crunchy Data Team API
  phrasing_intents:
  - id: listTeams
    intent: List the teams I belong to
    question: Which teams am I a member of in Crunchy Bridge?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team?
  - id: getTeam
    intent: Get a team
    question: How do I look up one team by id?
  - id: updateTeam
    intent: Update a team
    question: How do I rename an existing team?
  - id: destroyTeam
    intent: Delete a team
    question: How do I delete a team?
  phrasing_ops: 5
  slug: crunchy-data-team-api
- baseURL: https://api.crunchybridge.com
  baseurl_source: declared
  description: The Team Member API from Crunchy Data — 2 operation(s) for team member.
  name: Crunchy Data Team Member API
  phrasing_intents:
  - id: listTeamMembers
    intent: List all members of a team
    question: Who are the members of a Crunchy Bridge team?
  - id: createTeamMember
    intent: Add a user to a team
    question: How do I add a new user to a team?
  - id: getTeamMember
    intent: Get a team member
    question: What role does a specific user hold on a team?
  - id: updateTeamMember
    intent: Add or change a team member's role
    question: How do I change a team member's role?
  - id: removeTeamMember
    intent: Remove a user from a team
    question: How do I remove a user from a team?
  phrasing_ops: 5
  slug: crunchy-data-team-member-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/crunchy-data/agentic-access/crunchy-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crunchy-data-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/crunchy-data/finops/crunchy-data-finops.yml
  title: ''
  type: FinOps
  url: finops/crunchy-data-finops.yml
- group: auth
  href: https://artifacts.apis.io/crunchy-data/well-known/crunchy-data-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crunchy-data-www-security.txt
- group: build
  href: https://artifacts.apis.io/crunchy-data/integrations/crunchy-data-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crunchy-data-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/crunchy-data/authentication/crunchy-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crunchy-data-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/crunchy-data/plans/crunchy-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crunchy-data-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/crunchy-data/packages/crunchy-data-packages.yml
  title: ''
  type: SDKs
  url: packages/crunchy-data-packages.yml
- group: build
  href: https://artifacts.apis.io/crunchy-data/packages/crunchy-data-packages.yml
  title: ''
  type: Packages
  url: packages/crunchy-data-packages.yml
- group: operate
  href: https://artifacts.apis.io/crunchy-data/rate-limits/crunchy-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crunchy-data-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/crunchy-data/rules/crunchy-data-rules.yml
  title: ''
  type: Spectral
  url: rules/crunchy-data-rules.yml
- group: design
  href: https://artifacts.apis.io/crunchy-data/vocabulary/crunchy-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crunchy-data-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/crunchy-data/cli/crunchy-data-cli.yml
  title: ''
  type: CLI
  url: cli/crunchy-data-cli.yml
- group: operate
  href: https://artifacts.apis.io/crunchy-data/changelog/crunchy-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crunchy-data-changelog.yml
- group: design
  href: https://artifacts.apis.io/crunchy-data/conventions/crunchy-data-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crunchy-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/crunchy-data/conventions/crunchy-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crunchy-data-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.crunchybridge.com/api/changelog
- group: design
  href: https://artifacts.apis.io/crunchy-data/lifecycle/crunchy-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crunchy-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crunchy-data/errors/crunchy-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crunchy-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crunchy-data/conformance/crunchy-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crunchy-data-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crunchy-data/well-known/crunchy-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crunchy-data-well-known.yml
- group: other
  href: https://artifacts.apis.io/crunchy-data/hosts/crunchy-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crunchy-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/crunchy-data/vendors/crunchy-data-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crunchy-data-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.crunchydata.com/security
- group: company
  title: ''
  type: Website
  url: https://www.crunchydata.com
- group: auth
  href: https://artifacts.apis.io/crunchy-data/security/crunchy-data-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crunchy-data-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crunchy-data/security/crunchy-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crunchy-data-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.crunchydata.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crunchybridge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://access.crunchydata.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.crunchybridge.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.crunchybridge.com/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.crunchybridge.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.crunchydata.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CrunchyData
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crunchydata.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.crunchydata.com/
- group: start
  title: ''
  type: SignUp
  url: https://access.crunchydata.com/register
- group: start
  title: ''
  type: Login
  url: https://crunchybridge.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crunchydata.com/developers/terms-of-use
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.snowflake.com/en/legal/other/crunchy-bridge/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.snowflake.com/en/legal/privacy/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crunchybridge.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.crunchydata.com/news
- group: build
  title: ''
  type: CLI
  url: https://github.com/CrunchyData/bridge-cli
- group: commercial
  href: https://artifacts.apis.io/crunchy-data/terms/crunchy-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crunchy-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crunchy-data/eligibility/crunchy-data-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crunchy-data-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crunchy-data/data-license/crunchy-data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crunchy-data-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.crunchydata.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Crunchy Data is a PostgreSQL company offering Crunchy Bridge, a fully managed cloud Postgres service on AWS, Azure and GCP, Crunchy Postgres for Kubernetes (the PGO operator), Crunchy Data Warehouse and supported Postgres distributions. Crunchy Bridge exposes a REST platform API at api.crunchybridge.com for managing clusters, networks, teams, backups, replicas and roles. Crunchy Data was acquired by Snowflake in 2025; crunchydata.com still serves its own site, while its privacy and Bridge terms links now point to snowflake.com.
finops:
- has_sources: true
  method: derived
  name: Crunchy Data Finops
  primary_unit: instance (2 cores, .5gb memory)
  service_category: ''
  slug: crunchy-data-finops
  template: false
image: https://www.crunchydata.com/build/_assets/home-og-KEZ7GSVN.png
layout: provider
modified: '2026-10-13'
name: Crunchy Data
nav: Providers
network: true
overview: 'Crunchy Data is listed with 23 APIs on the [APIs.io](https://apis.io/) network, including Access Token API, Account API, Changelog API, and 20 more. Tagged areas include Company, Database, PostgreSQL, Managed Database, and Cloud.


  The Crunchy Data catalog on APIs.io includes 1 Spectral governance ruleset.


  Crunchy Data''s developer surface includes authentication, CLI, changelog, documentation, API reference, getting-started guide, engineering blog, and 40 more developer resources.'
plans:
- name: Crunchy Data Plans Pricing
  plan_count: 18
  slug: crunchy-data-plans-pricing
- name: Crunchy Data Price Estimates
  plan_count: 0
  slug: crunchy-data-price-estimates
random_paper: 19
rate_limits:
- limit_count: 1
  name: Crunchy Data Rate Limits
  slug: crunchy-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Crunchy Data API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: crunchy-data-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.37
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 18.3
    developer_ergonomics: 67.4
    discoverability: 83.9
    operational_transparency: 69.0
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 24
      marker_coverage: 100.0
      total: 24
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crunchy-data/crunchy-data-2026-11-03T125704.png
security:
- kind: authentication
  name: Crunchy Data Authentication
  slug: crunchy-data-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Crunchy Data Domain Security
  slug: crunchy-data-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Crunchy Data Vulnerability Disclosure
  slug: crunchy-data-vulnerability-disclosure
  summary_line: no policy recorded
slug: crunchy-data
tags:
- Company
- Database
- PostgreSQL
- Managed Database
- Cloud
- Kubernetes
- Database-as-a-Service
website: https://www.crunchydata.com
---
