---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 9
  name: Redis Agentic Access
  operation_count: 198
  slug: redis-agentic-access
  summary_line: 198 operations · 110 acting · 9 human-in-the-loop
api_count: 1
apis:
- description: Core Redis commands and data structure operations. Redis supports strings, hashes, lists, sets, sorted sets, streams, and more. The primary interface is the Redis Serialization Protocol (RESP) over TC
  name: Redis Core
  slug: redis-core
- description: The Redis Cloud REST API for managing subscriptions, databases, cloud accounts, access control, and logs on the Redis Cloud platform. Available at api.redislabs.com/v1 with API key authentication.
  name: Redis Cloud API
  slug: redis-cloud-api
- description: REST API for managing Redis Enterprise Software clusters. Provides endpoints for cluster configuration, database creation and management, user access control, and monitoring. Available at the cluster'
  name: Redis Enterprise API
  slug: redis-enterprise-api
- description: Redis Insight is a free GUI management tool for Redis. Provides database browsing, query execution, memory analysis, slow log inspection, and Redis Streams visualization. Available as a desktop app an
  name: Redis Insight
  slug: redis-insight
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: Current account details.
  name: Redis Account API
  phrasing_intents:
  - id: createCostReport
    intent: Generate a cost report for a time range
    question: How do I get a cost report for my usage over a specific period?
  - id: getAccountSessionLogs
    intent: Get session logs for the account
    question: Who logged in to my account and when?
  - id: getSupportedRegions
    intent: List regions available for Pro subscriptions
    question: Which cloud regions can I deploy Pro subscriptions into?
  - id: getSupportedSearchScalingFactors
    intent: List query performance scaling factors
    question: What scaling factors affect query performance?
  - id: getAccountPaymentMethods
    intent: List payment methods on the account
    question: What payment methods are on file for my account?
  - id: getAccountSystemLogs
    intent: Get system logs for the account
    question: What system events happened on my account?
  - id: getSupportedDatabaseModules
    intent: List advanced database modules
    question: Which Redis modules are available for my databases?
  - id: getDataPersistenceOptions
    intent: List data persistence options
    question: What data persistence options exist for my account?
  phrasing_ops: 10
  slug: redis-account-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Actuator API from Redis — 1 operation(s) for actuator.
  name: Redis Actuator API
  phrasing_intents:
  - id: get_actuator_health
    intent: Check the Redis server health
    question: Is my Redis server up and responding?
  phrasing_ops: 1
  slug: redis-actuator-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: All operations related to Agent Memory store lifecycle
  name: Redis Agent Memory - Stores API
  phrasing_intents:
  - id: listMemoryStores
    intent: List Agent Memory stores
    question: Which Agent Memory stores exist on my account?
  - id: createMemoryStore
    intent: Create an Agent Memory store
    question: How do I create a memory store backed by a specific database?
  - id: listMemoryStoreApiKeys
    intent: List API keys of a memory store
    question: What API keys exist for my Agent Memory store?
  - id: createMemoryStoreApiKey
    intent: Create an API key for a memory store
    question: How do I generate a new API key for a memory store?
  - id: getMemoryStore
    intent: Get an Agent Memory store
    question: What are the settings of one Agent Memory store?
  - id: deleteMemoryStore
    intent: Delete an Agent Memory store
    question: How do I delete an Agent Memory store?
  - id: updateMemoryStore
    intent: Update an Agent Memory store
    question: How do I rename an existing Agent Memory store?
  - id: emptyMemoryStore
    intent: Clear a memory store's session memory
    question: How do I clear only the session (working) memory of a store?
  phrasing_ops: 10
  slug: redis-agent-memory-stores-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Ai API from Redis — 1 operation(s) for ai.
  name: Redis AI API
  phrasing_intents:
  - id: get_ai_chat_string
    intent: Ask a question of the AI chat
    question: Can I ask a question through the AI chat endpoint?
  phrasing_ops: 1
  slug: redis-ai-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Bdbs API from Redis — 1 operation(s) for bdbs.
  name: Redis Bdbs API
  phrasing_intents:
  - id: get_v1_bdbs
    intent: List backup databases
    question: Which backup databases are available?
  phrasing_ops: 1
  slug: redis-bdbs-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Caches API from Redis — 5 operation(s) for caches.
  name: Redis Caches API
  phrasing_intents:
  - id: get_v1_caches_CACHE_ID_entries_search
    intent: Search cache entries
    question: Can I search the entries stored in a cache?
  - id: delete_v1_caches_cacheid_entries
    intent: Clear all entries from a cache
    question: How do I wipe every entry out of a cache?
  - id: post_v1_caches_cacheid_entries_search
    intent: Search a cache with a prompt
    question: Can I send a prompt to search a cache and get back matching entries?
  - id: delete_v1_caches_cacheid_entries_entryid
    intent: Delete one entry from a cache
    question: How do I remove a single entry from a cache?
  - id: post_v1_caches_cacheid_id
    intent: Store a prompt and response in a cache
    question: How do I store a prompt and its response in a cache?
  phrasing_ops: 5
  slug: redis-caches-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: All operations related to cloud accounts (AWS only).
  name: Redis Cloud Accounts API
  phrasing_intents:
  - id: getCloudAccountById
    intent: Get a cloud account
    question: What are the details of one cloud account?
  - id: updateCloudAccount
    intent: Update a cloud account
    question: How do I change the access keys or console password of a cloud account?
  - id: deleteCloudAccount
    intent: Delete a cloud account
    question: How do I remove a cloud account?
  - id: getCloudAccounts
    intent: List cloud accounts
    question: Which cloud accounts are configured?
  - id: createCloudAccount
    intent: Add a cloud account
    question: How do I add a cloud account for a provider like AWS?
  phrasing_ops: 5
  slug: redis-cloud-accounts-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: The Data Integration API from Redis — 3 operation(s) for data integration.
  name: Redis Data Integration API
  slug: redis-data-integration-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: All Essentials database operations.
  name: Redis Databases - Essentials API
  phrasing_intents:
  - id: getSubscriptionDatabaseByID_1
    intent: Get an Essentials database
    question: What are the settings of one database in my Essentials subscription?
  - id: deleteFixedDatabaseByID
    intent: Rename or update an Essentials database
    question: Can I rename an existing Essentials database?
  - id: deleteFixedDatabaseByID_1
    intent: Delete an Essentials database
    question: How do I delete a database from my Essentials subscription?
  - id: getTags_1
    intent: List tags on an Essentials database
    question: What tags are applied to my Essentials database?
  - id: updateTags_1
    intent: Replace all tags on an Essentials database
    question: Can I overwrite every tag on an Essentials database at once?
  - id: createTag_1
    intent: Add a tag to an Essentials database
    question: How do I add a single tag to an Essentials database?
  - id: updateTag_1
    intent: Change an Essentials database tag's value
    question: Can I change the value of an existing tag on an Essentials database?
  - id: deleteTag_1
    intent: Remove a tag from an Essentials database
    question: How do I remove a tag from an Essentials database?
  phrasing_ops: 20
  slug: redis-databases-essentials-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: All Pro database operations.
  name: Redis Databases - Pro API
  phrasing_intents:
  - id: getSubscriptionDatabaseByID
    intent: Get a Pro database
    question: What are the settings of one database in my Pro subscription?
  - id: updateDatabase
    intent: Update a Pro database
    question: Can I change the memory limit of an existing Pro database?
  - id: deleteDatabaseById
    intent: Delete a Pro database
    question: How do I delete a database from my Pro subscription?
  - id: getTags
    intent: List tags on a Pro database
    question: Which tags are attached to my Pro database?
  - id: updateTags
    intent: Replace all tags on a Pro database
    question: How do I overwrite every tag on a Pro database at once?
  - id: createTag
    intent: Add a tag to a Pro database
    question: Can I add a single tag to a Pro database?
  - id: updateTag
    intent: Change a Pro database tag's value
    question: How do I change the value of an existing tag on a Pro database?
  - id: deleteTag
    intent: Remove a tag from a Pro database
    question: How do I remove a tag from a Pro database?
  phrasing_ops: 23
  slug: redis-databases-pro-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Dedup API from Redis — 2 operation(s) for dedup.
  name: Redis Dedup API
  phrasing_intents:
  - id: get_api_dedup_stats
    intent: Get deduplication statistics
    question: How many deduplicated events has the deduplication service seen?
  - id: post_api_dedup_dedupid
    intent: Deduplicate an event
    question: How do I deduplicate an event by its dedup ID?
  phrasing_ops: 2
  slug: redis-dedup-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: Dynamic endpoint redirection operations.
  name: Redis Endpoint Redirections API
  phrasing_intents:
  - id: createEndpointsRedirection
    intent: Redirect a database endpoint to another
    question: How do I point an app's endpoint at a different database?
  - id: revertEndpointsRedirection
    intent: Revert an endpoint redirection
    question: How do I undo an endpoint redirect and restore the original?
  - id: getEndpointsRedirectionStatus
    intent: Check an endpoint redirection's status
    question: Has my endpoint redirection finished?
  phrasing_ops: 3
  slug: redis-endpoint-redirections-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Gpg API from Redis — 1 operation(s) for gpg.
  name: Redis Gpg API
  phrasing_intents:
  - id: get_gpg
    intent: Get the GPG key
    question: Where can I fetch the GPG key used to sign Redis releases?
  phrasing_ops: 1
  slug: redis-gpg-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Homebrew API from Redis — 1 operation(s) for homebrew.
  name: Redis Homebrew API
  phrasing_intents:
  - id: get_Homebrew_install_HEAD_install_sh
    intent: Download the Homebrew install script
    question: Where do I get the Homebrew install script?
  phrasing_ops: 1
  slug: redis-homebrew-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Images API from Redis — 1 operation(s) for images.
  name: Redis Images API
  phrasing_intents:
  - id: get_images_sy1jschh_production_productionid
    intent: Get a production image
    question: How do I fetch a production image by its ID?
  phrasing_ops: 1
  slug: redis-images-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Long Term Memory API from Redis — 1 operation(s) for long term memory.
  name: Redis Long Term Memory API
  phrasing_intents:
  - id: post_v1_long_term_memory
    intent: Save memories to long-term memory
    question: How do I store memories so they persist across sessions?
  phrasing_ops: 1
  slug: redis-long-term-memory-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Redis API API from Redis — 1 operation(s) for redis api.
  name: Redis Redis API
  phrasing_intents:
  - id: get
    intent: Ping the Redis server
    question: Is my Redis server up and responding?
  phrasing_ops: 1
  slug: redis-redis-api-api
- baseURL: https://packages.redis.io
  baseurl_source: spec
  description: The Redis Cli API from Redis — 1 operation(s) for redis cli.
  name: Redis Redis Cli API
  phrasing_intents:
  - id: get_redis_cli_install_sh
    intent: Download the redis-cli install script
    question: Where do I get the install script for redis-cli?
  phrasing_ops: 1
  slug: redis-redis-cli-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: All operations for [Role-based Access Control](https://redis.io/docs/latest/operate/rc/security/access-control/data-access-control/role-based-access-control/) (RBAC).
  name: Redis Role-based Access Control (RBAC) API
  phrasing_intents:
  - id: getUserByID
    intent: Get an access control user
    question: What role and password does a specific ACL user have?
  - id: updateUser_1
    intent: Change an access control user's role or password
    question: How do I rotate the database password of an existing ACL user?
  - id: deleteUser
    intent: Delete an access control user
    question: How do I remove an access control user from my account?
  - id: updateRole
    intent: Change a database access role's permissions
    question: How do I change the Redis ACL rules assigned to a database access role?
  - id: deleteAclRole
    intent: Delete a database access role
    question: How do I delete a database access role I no longer use?
  - id: updateRedisRule
    intent: Change a Redis ACL rule
    question: How do I change the pattern of an existing Redis ACL rule?
  - id: deleteRedisRule
    intent: Delete a Redis ACL rule
    question: How do I delete a Redis ACL rule?
  - id: getAllUsers_1
    intent: List access control users
    question: Which access control users exist on my account?
  phrasing_ops: 13
  slug: redis-role-based-access-control-rbac-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: All Essentials subscription operations.
  name: Redis Subscriptions - Essentials API
  phrasing_intents:
  - id: getSubscriptionById_1
    intent: Get an Essentials subscription
    question: What plan and payment method does a specific Essentials subscription use?
  - id: updateSubscription_1
    intent: Change an Essentials subscription
    question: How do I change the plan on an existing Essentials subscription?
  - id: deleteSubscriptionById_1
    intent: Delete an Essentials subscription
    question: How do I delete an Essentials subscription?
  - id: getAllSubscriptions_1
    intent: List Essentials subscriptions
    question: Which Essentials subscriptions exist in my account?
  - id: createSubscription_1
    intent: Create an Essentials subscription
    question: How do I create a new Essentials subscription?
  - id: getRedisVersions_1
    intent: List Redis versions for a subscription
    question: Which Redis database versions can I choose for an Essentials subscription?
  - id: getAllFixedSubscriptionsPlans
    intent: List Essentials plans
    question: What Essentials plans are available?
  - id: getFixedSubscriptionsPlanById
    intent: Get an Essentials plan
    question: What does a particular Essentials plan include?
  phrasing_ops: 9
  slug: redis-subscriptions-essentials-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: All Pro subscription operations.
  name: Redis Subscriptions - Pro API
  phrasing_intents:
  - id: getSubscriptionById
    intent: Get a Pro subscription
    question: What are the details of a Pro subscription?
  - id: updateSubscription
    intent: Update a Pro subscription
    question: Can I change the plan on my Pro subscription?
  - id: deleteSubscriptionById
    intent: Delete a Pro subscription
    question: How do I delete a Pro subscription?
  - id: updateSubscriptionResourceTags
    intent: Update a Pro subscription's resource tags
    question: Can I change the resource tags on a Pro subscription?
  - id: getSubscriptionMaintenanceWindows
    intent: Get a Pro subscription's maintenance windows
    question: When are the maintenance windows for my Pro subscription?
  - id: updateSubscriptionMaintenanceWindows
    intent: Update a Pro subscription's maintenance windows
    question: Can I change the maintenance windows on a Pro subscription?
  - id: getCidrWhiteList
    intent: Get a Pro subscription's CIDR whitelist
    question: Which IP ranges are allowed on my Pro subscription?
  - id: updateSubscriptionCidrWhiteList
    intent: Update a Pro subscription's CIDR whitelist
    question: Can I add or change the IP ranges allowed on a Pro subscription?
  phrasing_ops: 15
  slug: redis-subscriptions-pro-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: All Pro subscription connectivity operations.
  name: Redis Subscriptions - Pro - Connectivity API
  phrasing_intents:
  - id: updateTgwAttachmentCidrs
    intent: Update CIDRs on a transit gateway attachment
    question: How do I change the CIDRs on an existing transit gateway attachment?
  - id: createTgwAttachment
    intent: Attach a transit gateway to a subscription
    question: How do I attach an AWS transit gateway to my Redis subscription?
  - id: deleteTgwAttachment
    intent: Detach a transit gateway from a subscription
    question: How do I detach a transit gateway I already connected to my subscription?
  - id: rejectTgwResourceShare
    intent: Reject a transit gateway resource share
    question: How do I decline an inbound transit gateway resource share?
  - id: acceptTgwResourceShare
    intent: Accept a transit gateway resource share
    question: How do I accept an inbound transit gateway resource share?
  - id: updateActiveActiveTgwAttachmentCidrs
    intent: Update CIDRs for a transit gateway attachment
    question: How do I change the CIDRs on one region's transit gateway attachment in an Active-Active subscription?
  - id: createActiveActiveTgwAttachment
    intent: Attach a transit gateway to one region of a subscription
    question: How do I attach a transit gateway to a specific region in an Active-Active subscription?
  - id: deleteActiveActiveTgwAttachment
    intent: Detach a transit gateway from one region of a subscription
    question: How do I detach a transit gateway from a single region of an Active-Active subscription?
  phrasing_ops: 54
  slug: redis-subscriptions-pro-connectivity-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: Tracks asynchronous background operations. See [API request lifecycle](https://redis.io/docs/latest/operate/rc/api/get-started/process-lifecycle/) for more information.
  name: Redis Tasks API
  phrasing_intents:
  - id: getAllTasks
    intent: List running tasks
    question: Which tasks are currently running on my account?
  - id: getTaskById
    intent: Get a running task's status
    question: What is the status of a specific task?
  phrasing_ops: 2
  slug: redis-tasks-api
- baseURL: https://api.redislabs.com
  baseurl_source: spec
  description: Data and operations related to account's users
  name: Redis Users API
  phrasing_intents:
  - id: getUserById
    intent: Get a single user
    question: How do I look up one Redis user by ID?
  - id: updateUser
    intent: Update a user's name or role
    question: Can I change a user's name or role?
  - id: deleteUserById
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: getAllUsers
    intent: List all account users
    question: Who are all the users on my account?
  - id: post_users
    intent: Create a user with interests and expertise
    question: How do I add a new user with their interests and expertise?
  - id: get_users_userid
    intent: Retrieve a user by ID
    question: Can I fetch a user's profile by ID?
  - id: get_users_userid_matches
    intent: Find matching users for a user
    question: Who else matches a given user within a radius?
  phrasing_ops: 7
  slug: redis-users-api
artifact_total: 75
common:
- group: other
  href: https://artifacts.apis.io/redis/capabilities/redis-capability-edges.yml
  title: Redis Business Capability Map
  type: CapabilityMap
  url: capabilities/redis-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/redis/plans/redis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/redis/rate-limits/redis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redis/finops/redis-finops.yml
  title: ''
  type: FinOps
  url: finops/redis-finops.yml
- group: auth
  href: https://artifacts.apis.io/redis/security/redis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/redis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/redis/security/redis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redis/security/redis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redis-domain-security.yml
- group: company
  title: Redis Website
  type: Website
  url: https://redis.io/
- group: docs
  title: Redis Documentation
  type: Documentation
  url: https://redis.io/docs/
- group: build
  title: Redis GitHub Organization
  type: GitHubOrg
  url: https://github.com/redis
- group: company
  title: Redis Blog
  type: Blog
  url: https://redis.io/blog/
- group: operate
  title: Redis Community
  type: Community
  url: https://redis.io/community/
- group: company
  title: Redis on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/redis/
- group: other
  title: Redis on X
  type: X
  url: https://twitter.com/redisinc
- group: learn
  title: Redis YouTube
  type: YouTube
  url: https://www.youtube.com/c/Redisinc
- group: operate
  title: Redis Status
  type: StatusPage
  url: https://status.redis.com/
- group: operate
  title: Redis Support
  type: Support
  url: https://redis.io/support/
- group: commercial
  title: Redis Terms of Service
  type: TermsOfService
  url: https://redis.io/legal/terms/
- group: commercial
  title: Redis Privacy Policy
  type: PrivacyPolicy
  url: https://redis.io/legal/privacy/
- group: docs
  title: Redis Command Reference
  type: Documentation
  url: https://redis.io/docs/latest/commands/
- group: build
  title: Redis Client Libraries
  type: SDKs
  url: https://redis.io/docs/latest/develop/connect/clients/
- group: build
  title: Redis npm Package
  type: npm
  url: https://www.npmjs.com/package/redis
- group: other
  title: Redis PyPI Package
  type: PyPI
  url: https://pypi.org/project/redis/
- group: build
  title: ''
  type: Integrations
  url: https://redis.io/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://redis.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redis/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redis/docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redis/agent-filesystem
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redis/redis-vl-python
created: '2024-01-01'
description: Redis is an open source, in-memory data structure store used as a database, cache, message broker, and streaming engine. It supports strings, hashes, lists, sets, sorted sets, streams, JSON, and more. Redis is used by millions of developers for caching, session management, leaderboards, pub/sub messaging, real-time analytics, and event streaming. The Redis project is governed by the Redis Community and maintained by Redis Inc.
examples:
- key_count: 2
  name: Redis Hash Example
  slug: redis-hash-example
- key_count: 2
  name: Redis Set Get Example
  slug: redis-set-get-example
- key_count: 2
  name: Redis Sorted Set Example
  slug: redis-sorted-set-example
features:
- 'Free: 30 MB shared cloud DB'
- 'Essentials from $0.007/hr ($5/mo min): 250 MB-100 GB DB, SSO/RBAC'
- 'Pro from $0.014/hr ($200/mo min): dedicated, multi-region active-active'
- 'Enterprise: self-managed Redis Enterprise Software, hybrid, on-prem'
- 'Multi-cloud: AWS, GCP, Azure'
- Cloud API for cluster management at 60 req/min
- 'Redis Stack modules: RediSearch, RedisJSON, RedisGraph, RedisTimeSeries, RedisBloom'
- Vector similarity search (RediSearch)
- Redis Flex (RAM:Flash ratio for cost reduction)
- Auto-tiering for hot/cold data
- Active-active geo-distribution (Pro)
- Up to 99.999% uptime (Pro)
- Encryption in transit and at rest (Essentials+)
- Private connectivity (Pro)
- OAuth + API keys
- Open-source self-managed Redis OSS alternative
finops:
- has_sources: true
  method: generated
  name: Redis Finops
  primary_unit: ''
  service_category: Database / Cache
  slug: redis-finops
  template: false
image: https://redis.io/images/redis-logo.png
json_schemas:
- name: Redis Command
  property_count: 8
  slug: redis-command
- name: GetApiDedupStatsResponse
  property_count: 6
  slug: redis-get-api-dedup-stats-response
- name: GetUsersUseridResponse
  property_count: 5
  slug: redis-get-users-userid-response
- name: Redis Key-Value Entry
  property_count: 5
  slug: redis-key-value
- name: PostApiDedupDedupidRequest
  property_count: 4
  slug: redis-post-api-dedup-dedupid-request
- name: PostApiDedupDedupidResponse
  property_count: 6
  slug: redis-post-api-dedup-dedupid-response
- name: PostUsersRequest
  property_count: 4
  slug: redis-post-users-request
- name: PostV1LongTermMemoryRequest
  property_count: 1
  slug: redis-post-v1-long-term-memory-request
- name: Redis Server Info
  property_count: 19
  slug: redis-server-info
json_structures:
- name: Redis Key Value Structure
  property_count: 0
  slug: redis-key-value-structure
- name: Redis Server Info Structure
  property_count: 0
  slug: redis-server-info-structure
jsonld:
- class_count: 0
  name: Redis Context
  property_count: 3
  slug: redis-context
layout: provider
mcp_servers:
- description: Remote MCP server at redis.io over HTTP; 3 tools listed.
  name: Redis MCP Server
  slug: redis
modified: '2026-05-04'
name: Redis
nav: Providers
network: true
overview: 'Redis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Account API, Actuator API, Agent Memory - Stores API, and 25 more. Tagged areas include Cache, Database, In-Memory, Key-Value Store, and NoSQL.


  The Redis catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Redis'' developer surface includes documentation, engineering blog, YouTube channel, support, and 25 more developer resources.'
plans:
- name: Redis Plans Pricing
  plan_count: 4
  slug: redis-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: Redis Rate Limits
  slug: redis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Redis — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: redis-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Redis API Rules
  rule_count: 20
  severity_counts:
    error: 13
    hint: 0
    info: 4
    warn: 3
  slug: redis-rules
score:
  band: developing
  composite: 49.5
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
    base: 47.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.48
  coverage:
    artifact_dirs: 38
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 48.5
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 35.7
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 52.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/redis/redis-2026-06-20T192736.png
security:
- kind: authentication
  name: Redis Authentication
  slug: redis-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Redis Domain Security
  slug: redis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Redis Vulnerability Disclosure
  slug: redis-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Redis Trust Center
  slug: redis-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, GDPR, CSA STAR, FIPS 140
skill_count: 5
skills:
- name: redis-cloud-accounts-manage
  slug: redis-cloud-accounts-manage
  url: https://artifacts.apis.io/redis/skills/redis-cloud-accounts-manage.md
- name: redis-create-and-fetch-database
  slug: redis-create-and-fetch-database
  url: https://artifacts.apis.io/redis/skills/redis-create-and-fetch-database.md
- name: redis-create-and-retrieve-pro-database
  slug: redis-create-and-retrieve-pro-database
  url: https://artifacts.apis.io/redis/skills/redis-create-and-retrieve-pro-database.md
- name: redis-data-integration-list-and-proxy
  slug: redis-data-integration-list-and-proxy
  url: https://artifacts.apis.io/redis/skills/redis-data-integration-list-and-proxy.md
- name: redis-generate-cost-report
  slug: redis-generate-cost-report
  url: https://artifacts.apis.io/redis/skills/redis-generate-cost-report.md
slug: redis
tags:
- Cache
- Database
- In-Memory
- Key-Value Store
- NoSQL
- Open Source
- Streaming
website: https://redis.io/
---
