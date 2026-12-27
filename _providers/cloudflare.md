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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 69.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2606
  human_in_the_loop: 93
  name: Cloudflare Agentic Access
  operation_count: 5254
  slug: cloudflare-agentic-access
  summary_line: 5254 operations · 2606 acting · 93 human-in-the-loop
api_count: 25
apis:
- description: The Cloudflare Load Balancing API enables developers to distribute traffic across endpoints to reduce strain and latency. It provides endpoints for managing load balancers, pools, monitors, and health
  name: Cloudflare Load Balancing API
  slug: cloudflare-load-balancing-api
- description: The Cloudflare Web Application Firewall API checks incoming web and API requests and filters undesired traffic using rulesets. It supports managed rules, custom rules, rate limiting rules, and provide
  name: Cloudflare WAF API
  slug: cloudflare-waf-api
- description: The Cloudflare GraphQL Analytics API provides flexible access to analytics data across Cloudflare products including HTTP requests, firewall events, and load balancing metrics. Developers can query sp
  name: Cloudflare GraphQL Analytics API
  slug: cloudflare-graphql-analytics-api
- description: The Cloudflare Magic Transit API provides endpoints for managing network security and performance for on-premises, cloud-hosted, and hybrid networks. It supports managing sites, site ACLs, static rout
  name: Cloudflare Magic Transit API
  slug: cloudflare-magic-transit-api
- description: The Cloudflare Email Routing API enables developers to create and manage custom email addresses and routing rules for their domains. It supports forwarding emails to destination addresses, creating ca
  name: Cloudflare Email Routing API
  slug: cloudflare-email-routing-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cloudflare Waiting Room API allows developers to manage virtual waiting rooms that route excess visitors to a customizable queue during high traffic. It provides endpoints for creating waiting roo
  name: Cloudflare Waiting Room API
  phrasing_intents:
  - id: waiting-room-list-waiting-rooms-account
    intent: List waiting rooms for an account
    question: Which waiting rooms are configured across my whole account?
  - id: waiting-room-list-waiting-rooms
    intent: List waiting rooms on a zone
    question: Which waiting rooms are configured for my zone?
  - id: waiting-room-create-waiting-room
    intent: Create a waiting room
    question: How do I queue visitors to a host while it's under load?
  - id: waiting-room-create-a-custom-waiting-room-page-preview
    intent: Preview a custom waiting room page
    question: Can I preview a custom waiting room page before saving it?
  - id: waiting-room-get-zone-settings
    intent: Get zone-level waiting room settings
    question: What zone-level waiting room settings are configured?
  - id: waiting-room-patch-zone-settings
    intent: Patch zone-level waiting room settings
    question: Can I allow search engines to bypass waiting rooms without touching the other settings?
  - id: waiting-room-update-zone-settings
    intent: Replace zone-level waiting room settings
    question: How do I turn on search engine bypass for all waiting rooms on a zone?
  - id: waiting-room-delete-waiting-room
    intent: Delete a waiting room
    question: How do I remove a waiting room I no longer need?
  phrasing_ops: 24
  slug: cloudflare-waiting-room-api
- description: Cloudflare Spectrum extends Cloudflare's DDoS protection and performance benefits to any TCP or UDP application. The API enables developers to manage Spectrum applications, configure origin connection
  name: Cloudflare Spectrum API
  slug: cloudflare-spectrum-api
- description: 'Cloudflare API Shield provides API discovery, schema validation, and security features to protect APIs from abuse. It includes API Gateway capabilities for routing, authentication, and rate limiting, '
  name: Cloudflare API Shield API
  slug: cloudflare-api-shield-api
- description: The Cloudflare Zero Trust API enables developers to manage secure access to applications and networks without a traditional VPN. It includes Access policies, Gateway DNS and HTTP filtering, Tunnel man
  name: Cloudflare Zero Trust API
  slug: cloudflare-zero-trust-api
- description: The Cloudflare Registrar API allows developers to manage domain registrations at cost. It provides endpoints for listing domains, updating domain contacts, configuring DNSSEC, and managing domain tran
  name: Cloudflare Registrar API
  slug: cloudflare-registrar-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Cloudflare Workflows enables developers to build durable, multi-step applications on Workers that automatically retry failed tasks and persist state for minutes, hours, or weeks. The API provides endp
  name: Cloudflare Workflows API
  phrasing_intents:
  - id: wor-delete-script-triggers
    intent: Delete a Worker script's event triggers
    question: How do I remove all event triggers from a Worker script?
  - id: wor-get-script-triggers
    intent: Get a Worker script's event triggers
    question: Which event triggers are declared on a Worker script?
  - id: wor-add-script-triggers
    intent: Add event triggers to a Worker script
    question: How do I add new event triggers to a Worker script without touching the existing ones?
  - id: wor-replace-script-triggers
    intent: Replace a Worker script's event triggers
    question: How do I overwrite all event triggers on a Worker script?
  - id: wor-list-workflows
    intent: List Workflows in an account
    question: Which Workflows are configured in my account?
  - id: wor-get-workflow-settings
    intent: Get account Workflows settings
    question: What default instance retention does my account use for Workflows?
  - id: wor-update-workflow-settings
    intent: Update account Workflows settings
    question: How do I change the default instance retention for Workflows?
  - id: wor-delete-workflow
    intent: Delete a Workflow
    question: How do I delete a Workflow?
  phrasing_ops: 27
  slug: cloudflare-workflows-api
- description: The Cloudflare Browser Rendering API enables developers to control headless browser instances on Cloudflare's global network. The REST API provides endpoints for capturing screenshots, extracting HTML
  name: Cloudflare Browser Rendering API
  slug: cloudflare-browser-rendering-api
- description: The Cloudflare Realtime API provides WebRTC infrastructure for building real-time audio and video applications. It includes a Selective Forwarding Unit (SFU) for media routing across Cloudflare's glob
  name: Cloudflare Realtime API
  slug: cloudflare-realtime-api
- description: The Cloudflare Containers API allows developers to run container workloads on Cloudflare's global network, managed directly from Workers code. Containers support full isolation, on-demand scaling, GPU
  name: Cloudflare Containers API
  slug: cloudflare-containers-api
- description: The Cloudflare AI Search API provides fully managed retrieval-augmented generation (RAG) pipelines. Developers upload documents to R2 and AI Search handles embeddings, indexing, retrieval, and respons
  name: Cloudflare AI Search API
  slug: cloudflare-ai-search-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cloudflare Agents SDK enables developers to build and deploy AI-powered agents that autonomously perform tasks, communicate with clients in real time, call AI models, persist state, schedule tasks
  name: Cloudflare Agents API
  slug: cloudflare-agents-api
- description: The Cloudflare Pipelines API enables developers to ingest events via HTTP endpoints or Worker bindings, transform data with SQL, and deliver it to R2 as Apache Iceberg tables or Parquet and JSON files
  name: Cloudflare Pipelines API
  slug: cloudflare-pipelines-api
- description: The Cloudflare DDoS Protection API provides managed rulesets for mitigating DDoS attacks at both the application and network layers. Developers can configure HTTP and network-layer attack protection o
  name: Cloudflare DDoS Protection API
  slug: cloudflare-ddos-protection-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cloudflare Zaraz API allows developers to load and manage third-party tools in the cloud instead of the browser. It provides a unified web API with track, set, and ecommerce methods for sending ev
  name: Cloudflare Zaraz API
  phrasing_intents:
  - id: get-zones-zone_identifier-zaraz-config
    intent: Get the current Zaraz config
    question: Which Zaraz configuration is currently published on my zone?
  - id: put-zones-zone_identifier-zaraz-config
    intent: Update a zone's Zaraz configuration
    question: How do I change the data layer or debug key in Zaraz?
  - id: get-zones-zone_identifier-zaraz-default
    intent: Get the default Zaraz config
    question: What does a new zone's Zaraz configuration look like by default?
  - id: get-zones-zone_identifier-zaraz-export
    intent: Export the full published Zaraz config
    question: Can I export my Zaraz config with secret variables included?
  - id: get-zones-zone_identifier-zaraz-history
    intent: List Zaraz configuration history
    question: Which Zaraz configurations have been published on my zone?
  - id: put-zones-zone_identifier-zaraz-history
    intent: Restore a Zaraz configuration by ID
    question: How do I roll back to an earlier Zaraz configuration?
  - id: get-zones-zone_identifier-zaraz-config-history
    intent: Get Zaraz configs by ID
    question: Can I fetch several Zaraz configurations by their IDs at once?
  - id: post-zones-zone_identifier-zaraz-publish
    intent: Publish the Zaraz preview config
    question: How do I publish my Zaraz preview configuration?
  phrasing_ops: 10
  slug: cloudflare-zaraz-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cloudflare Secrets Store API enables developers to securely encrypt and store sensitive information as secrets that are reusable across a Cloudflare account. It provides endpoints for managing sto
  name: Cloudflare Secrets Store API
  phrasing_intents:
  - id: secrets-store-quota
    intent: View secret usage in a store
    question: How many secrets are used in my Secrets Store account?
  - id: secrets-store-list
    intent: List stores in an account
    question: Which secret stores exist in my account?
  - id: secrets-store-create
    intent: Create a secret store
    question: How do I create a new Secrets Store in my account?
  - id: secrets-store-delete-by-id
    intent: Delete a secret store
    question: How do I delete a Secrets Store?
  - id: secrets-store-get-store-by-id
    intent: Get a secret store
    question: What are the details of one Secrets Store?
  - id: secrets-store-delete-bulk
    intent: Delete several secrets from a store
    question: How do I delete multiple secrets from a Secrets Store at once?
  - id: secrets-store-secrets-list
    intent: List secrets in a store
    question: Which secrets are stored in a Secrets Store?
  - id: secrets-store-secret-create
    intent: Create a secret in a store
    question: How do I add a secret to a Secrets Store?
  phrasing_ops: 12
  slug: cloudflare-secrets-store-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: 'The Cloudflare Web Analytics API provides privacy-first real user measurement (RUM) analytics for websites. It uses a lightweight JavaScript beacon to collect performance data via the Performance API '
  name: Cloudflare Web Analytics API
  phrasing_intents:
  - id: web-analytics-create-site
    intent: Create a web analytics site
    question: How do I set up web performance analytics for a hosted site?
  - id: web-analytics-list-sites
    intent: List web analytics sites
    question: Which sites have web analytics enabled for my account?
  - id: web-analytics-list-site-tags
    intent: List web analytics site tags
    question: What site tags exist across all my web analytics sites?
  - id: web-analytics-validate-site-hostname
    intent: Validate a web analytics site hostname
    question: Is a hostname I want to use for web analytics well-formed and valid?
  - id: web-analytics-list-zone-tags
    intent: List web analytics zone tags
    question: Which zone tags are available for web analytics sites?
  - id: web-analytics-delete-site
    intent: Delete a Web Analytics site
    question: How do I stop collecting Web Analytics data for a site?
  - id: web-analytics-get-site
    intent: Get a web analytics site
    question: Can I see the settings of one analytics site?
  - id: web-analytics-update-site
    intent: Update a web analytics site
    question: Can I change the hostname of an existing analytics site?
  phrasing_ops: 15
  slug: cloudflare-web-analytics-api
- description: 'The Cloudflare Cache API enables developers to manage CDN caching behavior across Cloudflare''s global network. It provides endpoints for purging cached content by URL, prefix, cache tag, or hostname, '
  name: Cloudflare Cache API
  slug: cloudflare-cache-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Cloudflare Argo Smart Routing API enables developers to manage intelligent traffic routing that detects real-time network congestion and routes web traffic across the fastest network paths. It pro
  name: Cloudflare Argo Smart Routing API
  phrasing_intents:
  - id: argo-smart-routing-get-count-zones-enabled-for-account
    intent: Count zones with Argo Smart Routing enabled
    question: How many of my zones have Argo Smart Routing turned on?
  - id: argo-smart-routing-get-count-zones-enabled-for-user
    intent: Count zones with Argo Smart Routing enabled for me
    question: How many of my zones have Argo Smart Routing enabled?
  - id: argo-smart-routing-get-argo-smart-routing-setting
    intent: Check Argo Smart Routing on a zone
    question: Is Argo Smart Routing enabled on a particular zone?
  - id: argo-smart-routing-patch-argo-smart-routing-setting
    intent: Turn Argo Smart Routing on or off for a zone
    question: How do I turn Argo Smart Routing on for a zone?
  phrasing_ops: 4
  slug: cloudflare-argo-smart-routing-api
- description: The Cloudflare Page Shield API enables developers to monitor and manage client-side resources loaded by website visitors. It provides endpoints for detecting scripts, connections, and cookies, with ma
  name: Cloudflare Page Shield API
  slug: cloudflare-page-shield-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cloudflare Workers for Platforms API enables SaaS providers to deploy and manage customer code at scale using dispatch namespaces. It provides endpoints for creating namespaces, uploading user wor
  name: Cloudflare Workers for Platforms API
  phrasing_intents:
  - id: namespace-worker-list
    intent: List Workers for Platforms dispatch namespaces
    question: Which dispatch namespaces exist for my Workers for Platforms account?
  - id: namespace-worker-create
    intent: Create a Workers for Platforms dispatch namespace
    question: How do I create a new dispatch namespace for Workers for Platforms?
  - id: namespace-worker-delete-namespace
    intent: Delete a Workers for Platforms dispatch namespace
    question: How do I delete a Workers for Platforms dispatch namespace?
  - id: namespace-worker-get-namespace
    intent: Get a Workers for Platforms dispatch namespace
    question: What are the settings of one Workers for Platforms dispatch namespace?
  - id: namespace-worker-patch-namespace
    intent: Patch a Workers for Platforms dispatch namespace
    question: Can I change just the name of a Workers for Platforms dispatch namespace?
  - id: namespace-worker-put-namespace
    intent: Update a Workers for Platforms dispatch namespace
    question: How do I rename a Workers for Platforms dispatch namespace?
  - id: namespace-worker-delete-scripts
    intent: Delete scripts in a Workers for Platforms namespace
    question: How do I delete several dispatch scripts tagged with a certain name?
  - id: namespace-worker-list-scripts
    intent: List scripts in a Workers for Platforms dispatch namespace
    question: Which scripts are uploaded to my Workers for Platforms dispatch namespace?
  phrasing_ops: 27
  slug: cloudflare-workers-for-platforms-api
- description: The Cloudflare 1.1.1.1 DNS Resolver is a fast and privacy-focused public DNS resolver. It supports DNS over HTTPS (DoH) and DNS over TLS (DoT) for encrypted DNS queries, with WARP integration for devi
  name: Cloudflare 1.1.1.1 DNS Resolver API
  slug: cloudflare-1111-dns-resolver-api
- description: 'The Cloudflare R2 SQL API enables developers to query data stored in R2 using standard SQL syntax including JOINs, subqueries, and multi-table queries (added May 2026). It provides a serverless query '
  name: Cloudflare R2 SQL API
  slug: cloudflare-r2-sql-api
- description: Cloudflare Workers VPC allows Workers to connect to private APIs, services, and databases in external clouds (AWS, Azure, GCP, on-premise) that are not accessible from the public Internet. As of May 2
  name: Cloudflare Workers VPC API
  slug: cloudflare-workers-vpc-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: Cloudflare Artifacts is a versioned file storage system that speaks Git, enabling programmatic repository creation and access via Workers, REST API, and Git clients. Recent additions (May 2026) includ
  name: Cloudflare Artifacts API
  phrasing_intents:
  - id: artifacts_namespaces_list
    intent: List Artifacts namespaces in an account
    question: Which Artifacts namespaces exist in my account?
  - id: artifacts_namespaces_create
    intent: Create an Artifacts namespace
    question: How do I create a new empty namespace for my artifacts?
  - id: artifacts_namespaces_delete
    intent: Delete an empty Artifacts namespace
    question: How do I delete an empty artifact namespace?
  - id: artifacts_namespaces_get
    intent: Get an Artifacts namespace
    question: What jurisdiction and settings does an artifact namespace have?
  - id: artifacts_repos_list
    intent: List repositories in an artifact namespace
    question: Which Git-compatible repositories are in my artifact namespace?
  - id: artifacts_repos_create
    intent: Create a Git-compatible repository in an artifact namespace
    question: How do I create a new Git repo inside an artifact namespace?
  - id: artifacts_repos_delete
    intent: Delete an artifact repository
    question: How do I delete an artifact repository and clean up its data?
  - id: artifacts_repos_get
    intent: Get an artifact repository's metadata
    question: What is the description and read-only status of an artifact repository?
  phrasing_ops: 19
  slug: cloudflare-artifacts-api
- description: Claude Managed Agents on Cloudflare is a partnership offering announced May 19, 2026 that exposes Anthropic-managed Claude agents running on Cloudflare's Agents SDK / Durable Objects substrate. It int
  name: Claude Managed Agents on Cloudflare API
  slug: cloudflare-agents-managed-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 64
  description: The Accounts API from Cloudflare — 441 operation(s) for accounts.
  name: Cloudflare Accounts API
  phrasing_intents:
  - id: accounts-list-accounts
    intent: List the accounts I can access
    question: Which Cloudflare accounts do I own or have verified access to?
  - id: accounts-account-details
    intent: Get an account's details
    question: What information is stored about a specific account I belong to?
  - id: accounts-update-account
    intent: Rename or reconfigure an account
    question: How do I rename an existing account?
  - id: ip-address-management-address-maps-list-address-maps
    intent: List an account's address maps
    question: Which address maps does my account own?
  - id: ip-address-management-address-maps-create-address-map
    intent: Create an address map
    question: How do I create a new address map for my IPs?
  - id: ip-address-management-address-maps-delete-address-map
    intent: Delete an address map
    question: How do I delete an address map I no longer need?
  - id: ip-address-management-address-maps-address-map-details
    intent: Get one address map
    question: What IPs, zones and settings are on a particular address map?
  - id: ip-address-management-address-maps-update-address-map
    intent: Update an address map
    question: Can I change the default SNI on an existing address map?
  phrasing_ops: 740
  slug: cloudflare-accounts-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Execute AI models for text generation, embeddings, image classification, and other machine learning tasks.
  name: Cloudflare AI Inference API
  phrasing_intents:
  - id: executeAiModel
    intent: Run a Workers AI model
    question: How do I run a text generation model like Llama on Cloudflare's network?
  phrasing_ops: 1
  slug: cloudflare-ai-inference-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Create, list, and delete R2 storage buckets.
  name: Cloudflare Buckets API
  phrasing_intents:
  - id: listR2Buckets
    intent: List R2 storage buckets
    question: What R2 buckets do I have in my account?
  - id: createR2Bucket
    intent: Create an R2 storage bucket
    question: How do I create a new object storage bucket in R2?
  - id: getR2Bucket
    intent: Get details of an R2 bucket
    question: How do I see the details of one R2 bucket?
  - id: deleteR2Bucket
    intent: Delete an empty R2 bucket
    question: How do I delete an R2 bucket?
  phrasing_ops: 4
  slug: cloudflare-buckets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Certificates API from Cloudflare — 2 operation(s) for certificates.
  name: Cloudflare Certificates API
  phrasing_intents:
  - id: origin-ca-list-certificates
    intent: List Origin CA certificates for a zone
    question: Which Origin CA certificates have been issued for my zone?
  - id: origin-ca-create-certificate
    intent: Issue an Origin CA certificate
    question: How do I get an Origin CA certificate for my origin server?
  - id: origin-ca-revoke-certificate
    intent: Revoke an Origin CA certificate
    question: How do I revoke an origin certificate whose private key was exposed?
  - id: origin-ca-get-certificate
    intent: Get an Origin CA certificate
    question: How do I fetch one origin certificate by its serial number?
  phrasing_ops: 4
  slug: cloudflare-certificates-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Configure bucket settings including CORS, lifecycle rules, and public access.
  name: Cloudflare Configuration API
  phrasing_intents:
  - id: getR2BucketConfiguration
    intent: View an R2 bucket's CORS and lifecycle configuration
    question: What CORS and lifecycle rules are currently set on my R2 bucket?
  - id: updateR2BucketConfiguration
    intent: Change an R2 bucket's configuration settings
    question: How do I change the CORS or lifecycle settings on an R2 bucket?
  phrasing_ops: 2
  slug: cloudflare-configuration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: Create, list, update, and delete Hyperdrive configurations that connect Workers to databases.
  name: Cloudflare Configurations API
  phrasing_intents:
  - id: listHyperdriveConfigs
    intent: List Hyperdrive configurations
    question: What Hyperdrive database connections have I set up in my account?
  - id: createHyperdriveConfig
    intent: Create a Hyperdrive configuration for a database
    question: How do I put Hyperdrive in front of my existing Postgres database?
  - id: getHyperdriveConfig
    intent: Get a Hyperdrive configuration's details
    question: How can I check the origin and caching settings of one Hyperdrive config?
  - id: updateHyperdriveConfig
    intent: Update a Hyperdrive configuration
    question: How do I point an existing Hyperdrive config at a new database origin?
  - id: deleteHyperdriveConfig
    intent: Delete a Hyperdrive configuration
    question: How do I remove a Hyperdrive configuration I'm not using anymore?
  phrasing_ops: 5
  slug: cloudflare-configurations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: Access DNS query analytics for a zone with aggregated and time-grouped metrics.
  name: Cloudflare DNS Analytics API
  phrasing_intents:
  - id: dns-analytics-table
    intent: Get aggregated DNS query analytics for a zone
    question: How many DNS queries did my zone get in total?
  - id: dns-analytics-by-time
    intent: Get DNS analytics broken down over time
    question: How has my zone's DNS query volume changed hour by hour?
  phrasing_ops: 2
  slug: cloudflare-dns-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: Manage DNSSEC settings for a zone to protect against DNS spoofing.
  name: Cloudflare DNSSEC API
  phrasing_intents:
  - id: dnssec-delete-dnssec-records
    intent: Remove DNSSEC from a zone
    question: How do I delete the DNSSEC configuration from a zone?
  - id: dnssec-dnssec-details
    intent: View a zone's DNSSEC status and DS record
    question: Is DNSSEC turned on for my domain?
  - id: dnssec-edit-dnssec-status
    intent: Enable or disable DNSSEC on a zone
    question: Can I switch DNSSEC on for my zone?
  phrasing_ops: 3
  slug: cloudflare-dnssec-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: Attach and detach custom domains to Worker scripts.
  name: Cloudflare Domains API
  phrasing_intents:
  - id: workers.domains.list
    intent: List custom domains on Workers
    question: Which custom domains are attached to my Worker scripts?
  - id: workers.domains.update
    intent: Attach a custom domain to a Worker
    question: How do I serve a Worker on my own custom domain?
  phrasing_ops: 2
  slug: cloudflare-domains-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: Create, list, update, and delete AI Gateway instances.
  name: Cloudflare Gateways API
  phrasing_intents:
  - id: listAiGateways
    intent: List AI Gateways
    question: Which AI Gateways have I set up in Cloudflare?
  - id: createAiGateway
    intent: Create an AI Gateway
    question: How do I set up a new AI Gateway in front of my model calls?
  - id: getAiGateway
    intent: Get an AI Gateway's configuration
    question: What caching and rate-limit settings does one of my AI Gateways use?
  - id: updateAiGateway
    intent: Update an AI Gateway's settings
    question: How do I change the cache TTL on an existing AI Gateway?
  - id: deleteAiGateway
    intent: Delete an AI Gateway
    question: How do I delete an AI Gateway I no longer need?
  phrasing_ops: 5
  slug: cloudflare-gateways-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: Upload, list, update, and delete image assets.
  name: Cloudflare Images API
  slug: cloudflare-images-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: Create, list, update, and delete vector indexes.
  name: Cloudflare Indexes API
  phrasing_intents:
  - id: listVectorizeIndexes
    intent: List Vectorize indexes
    question: Which vector indexes exist in my Vectorize account?
  - id: createVectorizeIndex
    intent: Create a Vectorize vector index
    question: How do I create a vector index for storing embeddings?
  - id: getVectorizeIndex
    intent: Get a Vectorize index's details
    question: What dimensions and distance metric does one of my Vectorize indexes use?
  - id: updateVectorizeIndex
    intent: Update a Vectorize index's description
    question: Can I change the description of a Vectorize index after it's created?
  - id: deleteVectorizeIndex
    intent: Delete a Vectorize index and its vectors
    question: How do I delete a vector index I no longer need?
  phrasing_ops: 5
  slug: cloudflare-indexes-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: List and manage keys within a namespace.
  name: Cloudflare Keys API
  slug: cloudflare-keys-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: Manage live streaming inputs for RTMPS and SRT ingestion.
  name: Cloudflare Live Inputs API
  phrasing_intents:
  - id: listLiveInputs
    intent: List live stream inputs
    question: What live inputs are set up for streaming in my account?
  - id: createLiveInput
    intent: Create a live input for RTMPS or SRT streaming
    question: How do I get an RTMPS or SRT endpoint to broadcast a live stream to?
  phrasing_ops: 2
  slug: cloudflare-live-inputs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Access request logs and analytics for AI Gateway traffic.
  name: Cloudflare Logs API
  phrasing_intents:
  - id: listAiGatewayLogs
    intent: List AI Gateway request logs
    question: What requests have gone through my AI Gateway?
  phrasing_ops: 1
  slug: cloudflare-logs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Memberships API from Cloudflare — 2 operation(s) for memberships.
  name: Cloudflare Memberships API
  phrasing_intents:
  - id: user'-s-account-memberships-list-memberships
    intent: List the accounts I'm a member of
    question: Which Cloudflare accounts do I have access to?
  - id: user'-s-account-memberships-delete-membership
    intent: Leave an account by removing a membership
    question: Can I remove myself from an account I no longer need access to?
  - id: user'-s-account-memberships-membership-details
    intent: Get the details of one account membership
    question: What status is a specific membership of mine in?
  - id: user'-s-account-memberships-update-membership
    intent: Accept or reject an account invitation
    question: How do I accept an invitation to join a Cloudflare account?
  phrasing_ops: 4
  slug: cloudflare-memberships-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: Manage Durable Object namespaces that group related object instances.
  name: Cloudflare Namespaces API
  phrasing_intents:
  - id: listDurableObjectNamespaces
    intent: List Durable Object namespaces
    question: Which Durable Object namespaces exist in my Cloudflare account?
  phrasing_ops: 1
  slug: cloudflare-namespaces-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: OpenAI-compatible endpoints for chat completions, text completions, embeddings, and responses.
  name: Cloudflare OpenAI Compatible API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I send a list of chat messages to a Workers AI model and get a reply?
  - id: createTextCompletion
    intent: Complete a text prompt
    question: How do I have a model continue a plain text prompt rather than a chat?
  - id: createEmbeddings
    intent: Create text embeddings
    question: How do I turn text into vectors for semantic search?
  - id: createResponse
    intent: Generate a model response
    question: Is there a responses endpoint that supports tool use and structured output?
  phrasing_ops: 4
  slug: cloudflare-openai-compatible-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Organizations API from Cloudflare — 1 operation(s) for organizations.
  name: Cloudflare Organizations API
  phrasing_intents:
  - id: audit-logs-get-organization-audit-logs
    intent: Review an organization's audit logs
    question: How do I see who changed what across my organization?
  phrasing_ops: 1
  slug: cloudflare-organizations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 10
  description: The Radar API from Cloudflare — 169 operation(s) for radar.
  name: Cloudflare Radar API
  phrasing_intents:
  - id: radar-get-annotations-outages
    intent: List recent Internet outages and anomalies
    question: Where can I see the latest Internet outages Cloudflare Radar has recorded?
  - id: radar-get-annotations-outages-top
    intent: Count outages per location
    question: Which countries have had the most Internet outages lately?
  - id: radar-get-dns-as112-timeseries-by-dnssec
    intent: Summarize AS112 DNS queries by DNSSEC support
    question: What share of queries reaching AS112 ask for DNSSEC?
  - id: radar-get-dns-as112-timeseries-by-edns
    intent: Summarize AS112 DNS queries by EDNS support
    question: What percentage of AS112 queries use EDNS?
  - id: radar-get-dns-as112-timeseries-by-ip-version
    intent: Summarize AS112 DNS queries by IP version
    question: How much AS112 DNS traffic arrives over IPv6 compared to IPv4?
  - id: radar-get-dns-as112-timeseries-by-protocol
    intent: Summarize AS112 DNS queries by transport protocol
    question: What share of AS112 lookups travel over UDP versus TCP?
  - id: radar-get-dns-as112-timeseries-by-query-type
    intent: Summarize AS112 DNS queries by record type
    question: Which DNS record types are most commonly queried at AS112?
  - id: radar-get-dns-as112-timeseries-by-response-codes
    intent: Summarize AS112 DNS responses by response code
    question: What share of AS112 answers are NXDOMAIN?
  phrasing_ops: 169
  slug: cloudflare-radar-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Manage signing keys for signed video URLs.
  name: Cloudflare Signing Keys API
  phrasing_intents:
  - id: listSigningKeys
    intent: List Stream signing keys
    question: Which signing keys do I have for creating signed video URLs?
  - id: createSigningKey
    intent: Create a Stream signing key
    question: How do I generate a new key so I can sign video URLs myself?
  phrasing_ops: 2
  slug: cloudflare-signing-keys-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 9
  description: The User API from Cloudflare — 28 operation(s) for user.
  name: Cloudflare User API
  phrasing_intents:
  - id: user-user-details
    intent: Get my user profile details
    question: What personal details does my Cloudflare user profile hold?
  - id: user-edit-user
    intent: Edit my user profile
    question: How do I change the name on my user profile?
  - id: audit-logs-get-user-audit-logs
    intent: List audit logs for my user account
    question: Who changed settings on my account, and when?
  - id: user-billing-history-(-deprecated)-billing-history-details
    intent: View my billing history
    question: Where can I see my past charges and billing history?
  - id: user-billing-profile-(-deprecated)-billing-profile-details
    intent: View my billing profile
    question: What billing profile and payment details are on file for my user?
  - id: ip-access-rules-for-a-user-list-ip-access-rules
    intent: List my user-level IP Access rules
    question: Which IP addresses have I blocked or allowed across all my zones?
  - id: ip-access-rules-for-a-user-create-an-ip-access-rule
    intent: Create an IP Access rule for all my zones
    question: How do I block an IP address across every zone I own?
  - id: ip-access-rules-for-a-user-delete-an-ip-access-rule
    intent: Delete a user-level IP Access rule
    question: How do I remove an IP block that applies to all my zones?
  phrasing_ops: 46
  slug: cloudflare-user-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Insert, upsert, query, get, and delete vectors within an index.
  name: Cloudflare Vectors API
  phrasing_intents:
  - id: insertVectors
    intent: Insert new vectors into an index
    question: How do I add new embeddings to a Vectorize index?
  - id: upsertVectors
    intent: Insert or replace vectors in an index
    question: Can I overwrite vectors that already exist in my index?
  - id: queryVectors
    intent: Find the nearest vectors to a query vector
    question: How do I run a similarity search against a Vectorize index?
  - id: getVectorsByIds
    intent: Fetch specific vectors by their IDs
    question: Can I fetch particular vectors if I know their IDs?
  - id: deleteVectorsByIds
    intent: Delete specific vectors by their IDs
    question: How do I remove particular vectors from an index?
  phrasing_ops: 5
  slug: cloudflare-vectors-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Verify Turnstile challenge tokens on the server side.
  name: Cloudflare Verification API
  phrasing_intents:
  - id: verifyTurnstileToken
    intent: Verify a Turnstile token server-side
    question: How do I check on my server that a visitor actually passed the Turnstile challenge?
  phrasing_ops: 1
  slug: cloudflare-verification-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Manage immutable snapshots of Worker code and configuration.
  name: Cloudflare Versions API
  phrasing_intents:
  - id: listWorkerVersions
    intent: List a Worker's versions
    question: What versions of my Worker's code have been uploaded?
  - id: createWorkerVersion
    intent: Create a new Worker version
    question: How do I snapshot my Worker's current code and configuration as a new version?
  phrasing_ops: 2
  slug: cloudflare-versions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Upload, list, update, and delete video assets.
  name: Cloudflare Videos API
  phrasing_intents:
  - id: listStreamVideos
    intent: List videos in a Stream account
    question: How do I see all the videos uploaded to my Stream account?
  - id: uploadStreamVideo
    intent: Upload a video to Stream from a URL
    question: How can I get Stream to fetch and ingest a video that's already hosted at a public URL?
  - id: getStreamVideo
    intent: Get a video's status and playback details
    question: Has my uploaded video finished processing yet?
  - id: updateStreamVideo
    intent: Update a video's metadata and playback settings
    question: How do I change the metadata on a video that's already in Stream?
  - id: deleteStreamVideo
    intent: Delete a video from Stream
    question: How do I permanently remove a video and its data from Stream?
  - id: createDirectUpload
    intent: Create a one-time direct upload URL for a video
    question: How can my users upload videos straight from their browser without going through my server?
  phrasing_ops: 6
  slug: cloudflare-videos-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Configure webhooks for video processing notifications.
  name: Cloudflare Webhooks API
  phrasing_intents:
  - id: getStreamWebhook
    intent: Get the Stream video webhook URL
    question: Which URL receives my Cloudflare Stream video processing notifications?
  - id: updateStreamWebhook
    intent: Set the Stream video webhook URL
    question: How do I get notified when a Stream video finishes processing?
  - id: deleteStreamWebhook
    intent: Remove the Stream video webhook
    question: How do I stop receiving Stream video processing webhooks?
  phrasing_ops: 3
  slug: cloudflare-webhooks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Create, list, update, and delete Turnstile widget configurations.
  name: Cloudflare Widgets API
  phrasing_intents:
  - id: listTurnstileWidgets
    intent: List Turnstile widgets
    question: Which Turnstile widgets are configured in my Cloudflare account?
  - id: createTurnstileWidget
    intent: Create a Turnstile widget
    question: How do I create a new Turnstile widget for my website?
  - id: getTurnstileWidget
    intent: Get a Turnstile widget's configuration
    question: What domains and mode is a particular Turnstile widget set to?
  - id: updateTurnstileWidget
    intent: Update a Turnstile widget's settings
    question: How do I add another allowed domain to an existing Turnstile widget?
  - id: deleteTurnstileWidget
    intent: Delete a Turnstile widget
    question: How do I remove a Turnstile widget I'm not using anymore?
  - id: rotateTurnstileSecret
    intent: Rotate a Turnstile widget's secret key
    question: How do I rotate the secret key for a Turnstile widget?
  phrasing_ops: 6
  slug: cloudflare-widgets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: Manage Worker resources including creating, updating, and deleting Workers.
  name: Cloudflare Workers API
  phrasing_intents:
  - id: listWorkers
    intent: List all Workers in an account
    question: Which Workers are deployed in my Cloudflare account?
  - id: createWorker
    intent: Create a new Worker
    question: How do I create a new Worker with a name and entry module?
  - id: deleteWorker
    intent: Delete a Worker and its resources
    question: Can I delete a Worker along with everything attached to it?
  - id: getWorker
    intent: Get the details of one Worker
    question: What are the details of a particular Worker?
  - id: editWorker
    intent: Edit some of a Worker's fields
    question: Can I rename a Worker without touching its other fields?
  - id: updateWorker
    intent: Replace all of a Worker's properties
    question: How do I fully replace a Worker's properties in one request?
  phrasing_ops: 6
  slug: cloudflare-workers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Zones API from Cloudflare — 265 operation(s) for zones.
  name: Cloudflare Zones API
  phrasing_intents:
  - id: zones-get
    intent: List and filter my zones
    question: How do I see every domain I have added to Cloudflare?
  - id: zones-post
    intent: Add a new domain as a zone
    question: How do I add a new domain to my account so it can be proxied?
  - id: zone-level-access-applications-list-access-applications
    intent: List Access applications in a zone
    question: What Access applications are protecting this zone?
  - id: zone-level-access-applications-add-a-bookmark-application
    intent: Add an Access application to a zone
    question: How do I put a new application behind Access on my zone?
  - id: zone-level-access-applications-delete-an-access-application
    intent: Delete an Access application
    question: How do I stop protecting an app with Access and remove it from my zone?
  - id: zone-level-access-applications-get-an-access-application
    intent: Get one Access application's details
    question: Where can I see the configuration of a single Access app on my zone?
  - id: zone-level-access-applications-update-a-bookmark-application
    intent: Update an Access application
    question: How do I change the configuration of an existing Access application?
  - id: zone-level-access-applications-revoke-service-tokens
    intent: Revoke all tokens issued for an app
    question: How do I force everyone to log in again to one Access application?
  phrasing_ops: 508
  slug: cloudflare-zones-api
- description: The canonical Cloudflare REST API at https://api.cloudflare.com/client/v4 covering account management, DNS and zones, SSL/TLS certificates, WAF and firewall rules, Workers and KV, R2 object storage, P
  name: Cloudflare API (canonical)
  slug: canonical
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Ips API from Cloudflare — 1 operation(s) for ips.
  name: Cloudflare Ips API
  phrasing_intents:
  - id: cloudflare-i-ps-cloudflare-ip-details
    intent: List the IP ranges Cloudflare uses
    question: What IP ranges should I allowlist on my origin firewall for Cloudflare traffic?
  phrasing_ops: 1
  slug: cloudflare-ips-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Access application-scoped policies API from Cloudflare — 3 operation(s) for access application-scoped policies.
  name: Cloudflare Access application-scoped policies API
  phrasing_intents:
  - id: access-policies-list-access-app-policies
    intent: List policies for an application
    question: Which Access policies apply to a single application?
  - id: access-policies-create-an-access-policy
    intent: Create an application-scoped policy
    question: How do I restrict who can reach one application?
  - id: access-policies-delete-an-access-policy
    intent: Delete an application policy
    question: How do I remove a policy from one application?
  - id: access-policies-get-an-access-policy
    intent: Get an application policy
    question: What does a specific policy on my application allow?
  - id: access-policies-update-an-access-policy
    intent: Update an application policy
    question: How do I change who can reach an application?
  - id: access-policies-convert-reusable
    intent: Convert an app policy to reusable
    question: Can I turn an application-scoped policy into a reusable one?
  phrasing_ops: 6
  slug: cloudflare-access-application-scoped-policies-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access applications API from Cloudflare — 5 operation(s) for access applications.
  name: Cloudflare Access applications API
  phrasing_intents:
  - id: access-applications-list-access-applications
    intent: List Access applications
    question: Which applications are protected by Access in my account?
  - id: access-applications-add-an-application
    intent: Add an application to Access
    question: Can I add a new web application so that my users can log in through Cloudflare Access?
  - id: access-applications-delete-an-access-application
    intent: Delete an Access application
    question: How do I remove an application from Access?
  - id: access-applications-get-an-access-application
    intent: Get an Access application
    question: What are the settings of one Access application?
  - id: access-applications-update-an-access-application
    intent: Update an Access application
    question: How do I change an existing Access application?
  - id: access-applications-revoke-service-tokens
    intent: Revoke all tokens for an application
    question: How do I invalidate every token issued for an application?
  - id: access-applications-patch-update-access-application-settings
    intent: Patch an Access application's settings
    question: Can I change just one setting on an application without resending the rest?
  - id: access-applications-put-update-access-application-settings
    intent: Update an Access application's settings
    question: How do I allow an application to be loaded in an iframe?
  phrasing_ops: 9
  slug: cloudflare-access-applications-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Access authentication logs API from Cloudflare — 1 operation(s) for access authentication logs.
  name: Cloudflare Access authentication logs API
  phrasing_intents:
  - id: access-authentication-logs-get-access-authentication-logs
    intent: List Access authentication audit logs
    question: Who tried to access a Cloudflare Access-protected app and was blocked?
  phrasing_ops: 1
  slug: cloudflare-access-authentication-logs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access Authenticator Device AAGUIDs API from Cloudflare — 1 operation(s) for access authenticator device aaguids.
  name: Cloudflare Access Authenticator Device AAGUIDs API
  phrasing_intents:
  - id: access-authenticator-device-aaguids-list
    intent: List authenticator device AAGUIDs
    question: Which authenticator device AAGUIDs are configured for MFA?
  phrasing_ops: 1
  slug: cloudflare-access-authenticator-device-aaguids-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access Bookmark applications (Deprecated) API from Cloudflare — 2 operation(s) for access bookmark applications (deprecated).
  name: Cloudflare Access Bookmark applications (Deprecated) API
  phrasing_intents:
  - id: access-bookmark-applications-(-deprecated)-list-bookmark-applications
    intent: List bookmark applications
    question: Which bookmark applications are configured for my account?
  - id: access-bookmark-applications-(-deprecated)-delete-a-bookmark-application
    intent: Delete a bookmark application
    question: How do I remove a bookmark application I no longer use?
  - id: access-bookmark-applications-(-deprecated)-get-a-bookmark-application
    intent: Get a bookmark application
    question: How do I view one bookmark application's settings?
  - id: access-bookmark-applications-(-deprecated)-create-a-bookmark-application
    intent: Create a bookmark application
    question: How do I add a new bookmarked application to my account?
  - id: access-bookmark-applications-(-deprecated)-update-a-bookmark-application
    intent: Update a bookmark application
    question: Can I change the URL of an existing bookmark application?
  phrasing_ops: 5
  slug: cloudflare-access-bookmark-applications-deprecated-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access custom pages API from Cloudflare — 3 operation(s) for access custom pages.
  name: Cloudflare Access custom pages API
  phrasing_intents:
  - id: access-custom-pages-list-custom-pages
    intent: List custom pages
    question: Which custom pages have I created for my account?
  - id: access-custom-pages-create-a-custom-page
    intent: Create a custom page
    question: How do I add a custom login page for my Access apps?
  - id: access-custom-pages-validate-a-custom-page-template
    intent: Validate a custom page template
    question: Can I check a custom page template for Liquid errors before saving it?
  - id: access-custom-pages-delete-a-custom-page
    intent: Delete a custom page
    question: How do I remove a custom page I no longer use?
  - id: access-custom-pages-get-a-custom-page
    intent: Get a custom page
    question: What HTML does a specific custom page contain?
  - id: access-custom-pages-update-a-custom-page
    intent: Update a custom page
    question: How do I change the HTML of an existing custom page?
  phrasing_ops: 6
  slug: cloudflare-access-custom-pages-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access groups API from Cloudflare — 2 operation(s) for access groups.
  name: Cloudflare Access groups API
  phrasing_intents:
  - id: access-groups-list-access-groups
    intent: List Access groups
    question: Which groups are configured for my account's Access policies?
  - id: access-groups-create-an-access-group
    intent: Create an Access group
    question: How do I create a group that restricts who can access my protected apps?
  - id: access-groups-delete-an-access-group
    intent: Delete an Access group
    question: How do I remove an Access group I no longer need?
  - id: access-groups-get-an-access-group
    intent: Get an Access group
    question: What rules does a specific Access group use?
  - id: access-groups-update-an-access-group
    intent: Update an Access group
    question: Can I change the rules of an existing Access group?
  phrasing_ops: 5
  slug: cloudflare-access-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access identity providers API from Cloudflare — 7 operation(s) for access identity providers.
  name: Cloudflare Access identity providers API
  phrasing_intents:
  - id: access-identity-providers-list-access-identity-providers
    intent: List identity providers for Access
    question: Which identity providers are configured for my Access applications?
  - id: access-identity-providers-add-an-access-identity-provider
    intent: Add an identity provider to Access
    question: How do I add a new identity provider to my Access applications?
  - id: access-identity-providers-delete-an-access-identity-provider
    intent: Delete an Access identity provider
    question: How do I remove an identity provider from Access?
  - id: access-identity-providers-get-an-access-identity-provider
    intent: Get an Access identity provider
    question: What are the settings of one identity provider in my Access setup?
  - id: access-identity-providers-update-an-access-identity-provider
    intent: Update an Access identity provider
    question: How do I change the settings of an existing identity provider?
  - id: access-identity-providers-create-saml-certificate-for-identity-provider
    intent: Create a SAML encryption certificate for an IdP
    question: How do I set up SAML encryption for an Access identity provider?
  - id: access-identity-providers-list-scim-group-resources
    intent: List SCIM groups synced to an identity provider
    question: Which SCIM groups are synced to my identity provider?
  - id: access-identity-providers-delete-scim-group-resource
    intent: Delete a SCIM group from an identity provider
    question: How do I remove a synced group from my identity provider?
  phrasing_ops: 12
  slug: cloudflare-access-identity-providers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access IdP federation grants API from Cloudflare — 2 operation(s) for access idp federation grants.
  name: Cloudflare Access IdP federation grants API
  phrasing_intents:
  - id: access-idp-federation-grants-list
    intent: List IdP federation grants
    question: Which identity providers have I federated for federation to other accounts?
  - id: access-idp-federation-grants-create
    intent: Federate an identity provider
    question: How do I let other accounts in my organization federate my identity provider?
  - id: access-idp-federation-grants-delete
    intent: Revoke an IdP federation grant
    question: How do I stop other accounts from federating my identity provider?
  - id: access-idp-federation-grants-get
    intent: Get an IdP federation grant
    question: What does a specific IdP federation grant contain?
  phrasing_ops: 4
  slug: cloudflare-access-idp-federation-grants-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Access JIT request logs API from Cloudflare — 2 operation(s) for access jit request logs.
  name: Cloudflare Access JIT request logs API
  phrasing_intents:
  - id: access-jit-request-logs-list
    intent: List Just-in-Time access knock requests
    question: Who knocked to get into my applications through Just-in-Time access?
  - id: access-jit-request-logs-get
    intent: Get a Just-in-Time access knock request
    question: What happened during one specific JIT access knock?
  phrasing_ops: 2
  slug: cloudflare-access-jit-request-logs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access key configuration API from Cloudflare — 2 operation(s) for access key configuration.
  name: Cloudflare Access key configuration API
  phrasing_intents:
  - id: access-key-configuration-get-the-access-key-configuration
    intent: Get Access key rotation settings
    question: How often are Access keys rotated for my account?
  - id: access-key-configuration-update-the-access-key-configuration
    intent: Change the Access key rotation interval
    question: How do I rotate Access keys more or less often?
  - id: access-key-configuration-rotate-access-keys
    intent: Rotate Access keys now
    question: How do I force an immediate rotation of Access keys?
  phrasing_ops: 3
  slug: cloudflare-access-key-configuration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Access mTLS authentication API from Cloudflare — 3 operation(s) for access mtls authentication.
  name: Cloudflare Access mTLS authentication API
  phrasing_intents:
  - id: access-mtls-authentication-list-mtls-certificates
    intent: List mTLS root certificates
    question: Which root certificates are configured for mTLS in my account?
  - id: access-mtls-authentication-add-an-mtls-certificate
    intent: Add an mTLS root certificate
    question: How do I add a root certificate for mTLS client authentication?
  - id: access-mtls-authentication-list-mtls-certificates-hostname-settings
    intent: List mTLS hostname settings
    question: Which hostnames are configured for mTLS in my account?
  - id: access-mtls-authentication-update-an-mtls-certificate-settings
    intent: Update mTLS hostname settings
    question: How do I change which hostnames use a given mTLS certificate?
  - id: access-mtls-authentication-delete-an-mtls-certificate
    intent: Delete an mTLS certificate
    question: How do I remove an mTLS root certificate?
  - id: access-mtls-authentication-get-an-mtls-certificate
    intent: Get an mTLS certificate
    question: What certificate and hostnames does a specific mTLS certificate have?
  - id: access-mtls-authentication-update-an-mtls-certificate
    intent: Update an mTLS certificate
    question: How do I change the hostnames a configured mTLS certificate applies to?
  phrasing_ops: 7
  slug: cloudflare-access-mtls-authentication-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Access policy tester API from Cloudflare — 3 operation(s) for access policy tester.
  name: Cloudflare Access policy tester API
  phrasing_intents:
  - id: access-policy-tests
    intent: Start an Access policy test
    question: How do I test a set of Access policies against a user?
  - id: access-policy-tests-get-an-update
    intent: Check an Access policy test
    question: Has my Access policy test finished yet?
  - id: access-policy-tests-get-a-user-page
    intent: List users in an Access policy test
    question: Which users passed or failed an Access policy test?
  phrasing_ops: 3
  slug: cloudflare-access-policy-tester-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access reusable policies API from Cloudflare — 2 operation(s) for access reusable policies.
  name: Cloudflare Access reusable policies API
  phrasing_intents:
  - id: access-policies-list-access-reusable-policies
    intent: List reusable Access policies
    question: Which reusable Access policies are defined for my account?
  - id: access-policies-create-an-access-reusable-policy
    intent: Create a reusable Access policy
    question: How do I create a reusable policy that requires MFA?
  - id: access-policies-delete-an-access-reusable-policy
    intent: Delete a reusable Access policy
    question: How do I delete a reusable policy?
  - id: access-policies-get-an-access-reusable-policy
    intent: Get a reusable Access policy
    question: What rules does a specific reusable policy use?
  - id: access-policies-update-an-access-reusable-policy
    intent: Update a reusable Access policy
    question: Can I change the session duration of an existing reusable policy?
  phrasing_ops: 5
  slug: cloudflare-access-reusable-policies-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access SAML encryption certificates API from Cloudflare — 4 operation(s) for access saml encryption certificates.
  name: Cloudflare Access SAML encryption certificates API
  phrasing_intents:
  - id: access-saml-certificates-list-certificate-sets
    intent: List SAML encryption certificate sets
    question: Which SAML encryption certificate sets does my organization have?
  - id: access-saml-certificates-get-certificate-set
    intent: Get a SAML certificate set
    question: What are the current and previous certificates in a SAML set?
  - id: access-saml-certificates-get-pem
    intent: Download the current SAML certificate as PEM
    question: How do I get the current SAML encryption certificate in PEM format for my IdP?
  - id: access-saml-certificates-rotate-certificate
    intent: Rotate a SAML encryption certificate
    question: How do I rotate the SAML encryption certificate in a set?
  phrasing_ops: 4
  slug: cloudflare-access-saml-encryption-certificates-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Access SCIM update logs API from Cloudflare — 1 operation(s) for access scim update logs.
  name: Cloudflare Access SCIM update logs API
  phrasing_intents:
  - id: access-scim-update-logs-list-access-scim-update-logs
    intent: List SCIM sync update logs
    question: Which SCIM sync updates failed for a user?
  phrasing_ops: 1
  slug: cloudflare-access-scim-update-logs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access service tokens API from Cloudflare — 4 operation(s) for access service tokens.
  name: Cloudflare Access service tokens API
  phrasing_intents:
  - id: access-service-tokens-list-service-tokens
    intent: List service tokens
    question: Which service tokens exist for my account?
  - id: access-service-tokens-create-a-service-token
    intent: Create a service token
    question: How do I generate a service token for an API client?
  - id: access-service-tokens-delete-a-service-token
    intent: Delete a service token
    question: How do I revoke a service token?
  - id: access-service-tokens-get-a-service-token
    intent: Get a service token
    question: What are the details of one service token?
  - id: access-service-tokens-update-a-service-token
    intent: Update a service token
    question: Can I rename a service token?
  - id: access-service-tokens-refresh-a-service-token
    intent: Extend a service token's expiry
    question: Can I push back the expiry of a service token?
  - id: access-service-tokens-rotate-a-service-token
    intent: Rotate a service token's client secret
    question: How do I rotate a service token's client secret?
  phrasing_ops: 7
  slug: cloudflare-access-service-tokens-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access short-lived certificate CAs API from Cloudflare — 2 operation(s) for access short-lived certificate cas.
  name: Cloudflare Access short-lived certificate CAs API
  phrasing_intents:
  - id: access-short-lived-certificate-c-as-list-short-lived-certificate-c-as
    intent: List all short-lived certificate CAs
    question: Which short-lived certificate CAs exist across my Cloudflare Access account?
  - id: access-short-lived-certificate-c-as-delete-a-short-lived-certificate-ca
    intent: Delete a short-lived certificate CA
    question: Can I revoke the short-lived certificate CA on an app?
  - id: access-short-lived-certificate-c-as-get-a-short-lived-certificate-ca
    intent: Get a short-lived certificate CA
    question: What public key does my short-lived certificate CA hold?
  - id: access-short-lived-certificate-c-as-create-a-short-lived-certificate-ca
    intent: Generate a short-lived certificate CA
    question: How do I issue a new short-lived certificate CA for an app?
  phrasing_ops: 4
  slug: cloudflare-access-short-lived-certificate-cas-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access tags API from Cloudflare — 2 operation(s) for access tags.
  name: Cloudflare Access tags API
  phrasing_intents:
  - id: access-tags-list-tags
    intent: List Access tags
    question: Which tags are defined for my Access applications?
  - id: access-tags-create-tag
    intent: Create an Access tag
    question: How do I create a new tag for Access applications?
  - id: access-tags-delete-a-tag
    intent: Delete an Access tag
    question: How do I delete an Access tag?
  - id: access-tags-get-a-tag
    intent: Get an Access tag
    question: What are the details of one Access tag?
  - id: access-tags-update-a-tag
    intent: Rename an Access tag
    question: How do I rename an existing Access tag?
  phrasing_ops: 5
  slug: cloudflare-access-tags-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Access user populations API from Cloudflare — 2 operation(s) for access user populations.
  name: Cloudflare Access user populations API
  phrasing_intents:
  - id: access-user-populations-list-user-populations
    intent: List user populations
    question: Which user populations exist in my account?
  - id: access-user-populations-create-user-population
    intent: Create a user population
    question: How do I create a user population to group users?
  - id: access-user-populations-delete-user-population
    intent: Delete a user population
    question: Can I delete a user population that is still attached to an application?
  - id: access-user-populations-get-user-population
    intent: Get a user population
    question: What is the name of a user population?
  - id: access-user-populations-update-user-population
    intent: Rename a user population
    question: Can I rename an existing user population?
  phrasing_ops: 5
  slug: cloudflare-access-user-populations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account API from Cloudflare — 2 operation(s) for account.
  name: Cloudflare Account API
  phrasing_intents:
  - id: aig-config-get-logging-state
    intent: Check AI Gateway logging state
    question: Is AI Gateway logging still enabled for my account?
  - id: aig-config-patch-logging-state
    intent: Migrate AI Gateway logging to Workers Observability
    question: How do I move my AI Gateway logs to Workers Observability?
  - id: getAccountLimits
    intent: Check build-minute allowance
    question: Have I used up my account's build-minute allowance?
  phrasing_ops: 3
  slug: cloudflare-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Account Billing API from Cloudflare — 10 operation(s) for account billing.
  name: Cloudflare Account Billing API
  phrasing_intents:
  - id: account-billing-get-bad-debt
    intent: Get an account's bad debt
    question: How much bad debt does my account owe?
  - id: account-billing-get-credits
    intent: Get an account's credit balance
    question: How many credits are left on my account?
  - id: account-billing-create-payment-intent
    intent: Create a payment intent for the billing profile
    question: How do I add a payment method to my account's billing profile?
  - id: account-billing-get-unpaid-invoices
    intent: List unpaid invoices for an account
    question: Which invoices on my account are still unpaid?
  - id: account-billing-create-setup-intent
    intent: Create a setup intent for a payment method
    question: How do I add a payment method to my account?
  - id: account-billing-toggle-pdf-invoices
    intent: Turn PDF invoice generation on or off
    question: Can I stop receiving PDF invoices for my account?
  - id: account-billing-pay-invoice
    intent: Pay an outstanding invoice
    question: How do I pay a specific unpaid invoice?
  - id: account-billing-get-receipt-pdf
    intent: Download a receipt as a PDF
    question: Can I download a receipt as a PDF?
  phrasing_ops: 10
  slug: cloudflare-account-billing-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Account Billing History API from Cloudflare — 1 operation(s) for account billing history.
  name: Cloudflare Account Billing History API
  phrasing_intents:
  - id: account-billing-history-get-billing-history
    intent: Get an account's billing history
    question: What invoices and payments has my account had?
  phrasing_ops: 1
  slug: cloudflare-account-billing-history-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Account Billing Profile API from Cloudflare — 1 operation(s) for account billing profile.
  name: Cloudflare Account Billing Profile API
  phrasing_intents:
  - id: account-billing-profile-delete-billing-profile
    intent: Delete an account's billing profile
    question: How do I remove the billing profile from an account?
  - id: account-billing-profile-get-billing-profile
    intent: Get an account's billing profile
    question: What billing address and email are on file for my account?
  - id: account-billing-profile-update-billing-email
    intent: Change an account's billing email
    question: How do I change the primary billing email on an account?
  - id: account-billing-profile-create-billing-profile
    intent: Create a billing profile for an account
    question: How do I set up a billing profile for a new account?
  - id: account-billing-profile-update-billing-profile
    intent: Update an account's billing profile
    question: How do I change the billing address on an account?
  phrasing_ops: 5
  slug: cloudflare-account-billing-profile-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account Entitlements API from Cloudflare — 1 operation(s) for account entitlements.
  name: Cloudflare Account Entitlements API
  phrasing_intents:
  - id: entitlements-get-account-entitlements
    intent: List an account's entitlements
    question: Which features and allocations does my account have?
  phrasing_ops: 1
  slug: cloudflare-account-entitlements-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Account-Level Custom Nameservers API from Cloudflare — 2 operation(s) for account-level custom nameservers.
  name: Cloudflare Account-Level Custom Nameservers API
  phrasing_intents:
  - id: account-level-custom-nameservers-list-account-custom-nameservers
    intent: List an account's custom nameservers
    question: Which custom nameservers are set on my account?
  - id: account-level-custom-nameservers-add-account-custom-nameserver
    intent: Add a custom nameserver to an account
    question: How do I add a custom nameserver to my account?
  - id: account-level-custom-nameservers-delete-account-custom-nameserver
    intent: Remove a custom nameserver from an account
    question: How do I remove a custom nameserver from my account?
  phrasing_ops: 3
  slug: cloudflare-account-level-custom-nameservers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account-Level Custom Nameservers Usage for a Zone API from Cloudflare — 1 operation(s) for account-level custom nameservers usage for a zone.
  name: Cloudflare Account-Level Custom Nameservers Usage for a Zone API
  phrasing_intents:
  - id: account-level-custom-nameservers-usage-for-a-zone-get-account-custom-nameserver-related-zone-metadata
    intent: Get account custom nameserver metadata for a zone
    question: Which account-level custom nameservers are set on my zone?
  - id: account-level-custom-nameservers-usage-for-a-zone-set-account-custom-nameserver-related-zone-metadata
    intent: Set account custom nameserver metadata for a zone
    question: How do I turn on account-level custom nameservers for a zone?
  phrasing_ops: 2
  slug: cloudflare-account-level-custom-nameservers-usage-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account Load Balancer Monitor Groups API from Cloudflare — 3 operation(s) for account load balancer monitor groups.
  name: Cloudflare Account Load Balancer Monitor Groups API
  phrasing_intents:
  - id: account-load-balancer-monitor-groups-list-monitor-groups
    intent: List load balancer monitor groups
    question: Which monitor groups are configured for my load balancers?
  - id: account-load-balancer-monitor-groups-create-monitor-group
    intent: Create a load balancer monitor group
    question: How do I group several load balancer monitors together?
  - id: account-load-balancer-monitor-groups-delete-monitor-group
    intent: Delete a load balancer monitor group
    question: How do I remove a monitor group I no longer use?
  - id: account-load-balancer-monitor-groups-monitor-group-details
    intent: Get a load balancer monitor group
    question: What monitors are in a particular monitor group?
  - id: account-load-balancer-monitor-groups-patch-monitor-group
    intent: Patch a load balancer monitor group
    question: Can I change just the description of a monitor group?
  - id: account-load-balancer-monitor-groups-update-monitor-group
    intent: Replace a load balancer monitor group
    question: How do I overwrite a monitor group's members and description?
  - id: account-load-balancer-monitor-groups-list-monitor-group-references
    intent: List resources that reference a monitor group
    question: Which load balancers use a given monitor group?
  phrasing_ops: 7
  slug: cloudflare-account-load-balancer-monitor-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Account Load Balancer Monitors API from Cloudflare — 5 operation(s) for account load balancer monitors.
  name: Cloudflare Account Load Balancer Monitors API
  phrasing_intents:
  - id: account-load-balancer-monitors-list-monitors
    intent: List load balancer health monitors
    question: Which health monitors are configured for my load balancers?
  - id: account-load-balancer-monitors-create-monitor
    intent: Create a load balancer health monitor
    question: How do I add a health check for a load balancer origin?
  - id: account-load-balancer-monitors-delete-monitor
    intent: Delete a load balancer monitor
    question: How do I remove a load balancer health check?
  - id: account-load-balancer-monitors-monitor-details
    intent: Get a load balancer monitor
    question: What type and interval does one load balancer monitor use?
  - id: account-load-balancer-monitors-patch-monitor
    intent: Patch a load balancer monitor
    question: Can I change just the timeout on a load balancer health check?
  - id: account-load-balancer-monitors-update-monitor
    intent: Replace a load balancer monitor
    question: How do I overwrite a load balancer health check's settings?
  - id: account-load-balancer-monitors-preview-monitor
    intent: Preview a load balancer monitor
    question: How do I test a load balancer health check against my pools before saving it?
  - id: account-load-balancer-monitors-list-monitor-references
    intent: List resources using a monitor
    question: Which load balancers reference a particular health check?
  phrasing_ops: 9
  slug: cloudflare-account-load-balancer-monitors-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account Load Balancer Pools API from Cloudflare — 5 operation(s) for account load balancer pools.
  name: Cloudflare Account Load Balancer Pools API
  phrasing_intents:
  - id: account-load-balancer-pools-list-pools
    intent: List load balancer pools
    question: Which load balancer pools are configured in my account?
  - id: account-load-balancer-pools-patch-pools
    intent: Update several pools at once
    question: Can I change the notification email on many pools in one request?
  - id: account-load-balancer-pools-create-pool
    intent: Create a load balancer pool
    question: How do I add a new pool to balance traffic across my origins?
  - id: account-load-balancer-pools-delete-pool
    intent: Delete a load balancer pool
    question: How do I remove a load balancer pool I no longer use?
  - id: account-load-balancer-pools-pool-details
    intent: Get a load balancer pool
    question: What origins and settings does one load balancer pool have?
  - id: account-load-balancer-pools-patch-pool
    intent: Partially update a load balancer pool
    question: Can I change just the origins on a pool without resending everything?
  - id: account-load-balancer-pools-update-pool
    intent: Replace a load balancer pool
    question: How do I fully replace a pool's settings with a new name and origins?
  - id: account-load-balancer-pools-pool-health-details
    intent: Get a pool's latest health status
    question: Is my load balancer pool healthy right now?
  phrasing_ops: 10
  slug: cloudflare-account-load-balancer-pools-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Account Load Balancer Search API from Cloudflare — 1 operation(s) for account load balancer search.
  name: Cloudflare Account Load Balancer Search API
  phrasing_intents:
  - id: account-load-balancer-search-search-resources
    intent: Search load balancer resources
    question: How do I find load balancers in my account?
  phrasing_ops: 1
  slug: cloudflare-account-load-balancer-search-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Account Load Balancers API from Cloudflare — 3 operation(s) for account load balancers.
  name: Cloudflare Account Load Balancers API
  phrasing_intents:
  - id: account-load-balancers-list-account-load-balancers
    intent: List account load balancers
    question: Which account-scoped load balancers are configured for my account?
  - id: account-load-balancers-create-account-load-balancer
    intent: Create an account load balancer
    question: How do I set up a new account-scoped load balancer?
  - id: account-load-balancers-list-load-balancer-usage
    intent: Check account load balancer usage
    question: How many load balancers and pools am I using across my account?
  - id: account-load-balancers-delete-account-load-balancer
    intent: Delete an account load balancer
    question: How do I remove an account-scoped load balancer I no longer use?
  - id: account-load-balancers-account-load-balancer-details
    intent: Get an account load balancer
    question: What pools and steering policy does one of my account load balancers use?
  - id: account-load-balancers-patch-account-load-balancer
    intent: Change selected fields of an account load balancer
    question: Can I turn off session affinity on an account load balancer without touching the rest of it?
  - id: account-load-balancers-update-account-load-balancer
    intent: Replace an account load balancer
    question: How do I overwrite all settings of an existing account load balancer?
  phrasing_ops: 7
  slug: cloudflare-account-load-balancers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account Members API from Cloudflare — 2 operation(s) for account members.
  name: Cloudflare Account Members API
  phrasing_intents:
  - id: account-members-list-members
    intent: List members of an account
    question: Who are the members of my Cloudflare account?
  - id: account-members-add-member
    intent: Add a member to an account
    question: How do I invite a teammate to my account?
  - id: account-members-remove-member
    intent: Remove a member from an account
    question: How do I remove someone from my account?
  - id: account-members-member-details
    intent: Get an account member's details
    question: What role and status does a specific member have?
  - id: account-members-update-member
    intent: Change an account member's role
    question: How do I change a member's role in my account?
  phrasing_ops: 5
  slug: cloudflare-account-members-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Account Owned API Tokens API from Cloudflare — 5 operation(s) for account owned api tokens.
  name: Cloudflare Account Owned API Tokens API
  phrasing_intents:
  - id: account-api-tokens-list-tokens
    intent: List account-owned API tokens
    question: Which API tokens have I created for my account?
  - id: account-api-tokens-create-token
    intent: Create an account-owned API token
    question: How do I create a new API token for my account?
  - id: account-api-tokens-list-permission-groups
    intent: List permission groups for account tokens
    question: What permission groups can I choose from when creating an account token?
  - id: account-api-tokens-verify-token
    intent: Test an account API token
    question: Is my account-level API token still valid?
  - id: account-api-tokens-delete-token
    intent: Delete an account token
    question: How do I permanently destroy an account-owned API token?
  - id: account-api-tokens-token-details
    intent: Get an account token's details
    question: What policies and status does a specific account token have?
  - id: account-api-tokens-update-token
    intent: Update an account token
    question: Can I rename an existing account-owned API token?
  - id: account-api-tokens-roll-token
    intent: Rotate an account token's secret
    question: How do I rotate the secret on an account-owned API token?
  phrasing_ops: 8
  slug: cloudflare-account-owned-api-tokens-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Account Payment Methods API from Cloudflare — 3 operation(s) for account payment methods.
  name: Cloudflare Account Payment Methods API
  phrasing_intents:
  - id: account-billing-list-payment-methods
    intent: List payment methods on an account
    question: Which credit cards and bank accounts are on file for my account?
  - id: account-billing-create-payment-method
    intent: Add a payment method to an account
    question: How do I add a new credit card to my account?
  - id: account-billing-delete-payment-method
    intent: Remove a payment method
    question: How do I remove an old card from my account?
  - id: account-billing-get-payment-method
    intent: Get one payment method
    question: What are the details of a specific payment method?
  - id: account-billing-update-payment-method
    intent: Update a payment method
    question: How do I change the billing address on an existing card?
  - id: account-billing-set-default-payment-method
    intent: Make a payment method the default
    question: How do I make a new card the default payment method?
  phrasing_ops: 6
  slug: cloudflare-account-payment-methods-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account Permission Groups API from Cloudflare — 2 operation(s) for account permission groups.
  name: Cloudflare Account Permission Groups API
  phrasing_intents:
  - id: account-permission-group-list
    intent: List permission groups in an account
    question: Which permission groups exist in my account?
  - id: account-permission-group-details
    intent: Get a permission group's details
    question: What permissions does a specific permission group grant?
  phrasing_ops: 2
  slug: cloudflare-account-permission-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Account Request Tracer API from Cloudflare — 1 operation(s) for account request tracer.
  name: Cloudflare Account Request Tracer API
  phrasing_intents:
  - id: account-request-tracer-request-trace
    intent: Trace a simulated request through the edge
    question: How do I see how firewall rules would handle a request without sending real traffic?
  phrasing_ops: 1
  slug: cloudflare-account-request-tracer-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account Resource Groups API from Cloudflare — 2 operation(s) for account resource groups.
  name: Cloudflare Account Resource Groups API
  phrasing_intents:
  - id: account-resource-group-list
    intent: List resource groups in an account
    question: Which resource groups exist in my account?
  - id: account-resource-group-create
    intent: Create a resource group
    question: How do I group resources together for policy assignments?
  - id: account-resource-group-delete
    intent: Remove a resource group
    question: How do I delete a resource group?
  - id: account-resource-group-details
    intent: Get a resource group
    question: What scope does a particular resource group cover?
  - id: account-resource-group-update
    intent: Update a resource group
    question: Can I rename an existing resource group?
  phrasing_ops: 5
  slug: cloudflare-account-resource-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account Roles API from Cloudflare — 2 operation(s) for account roles.
  name: Cloudflare Account Roles API
  phrasing_intents:
  - id: account-roles-list-roles
    intent: List the roles available in an account
    question: Which roles can I assign to users in my account?
  - id: account-roles-role-details
    intent: Get details of a role in an account
    question: What permissions does a particular account role grant?
  phrasing_ops: 2
  slug: cloudflare-account-roles-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Account Rulesets API from Cloudflare — 10 operation(s) for account rulesets.
  name: Cloudflare Account Rulesets API
  phrasing_intents:
  - id: listAccountRulesets
    intent: List account-level rulesets
    question: Which account-level rulesets exist for my account?
  - id: createAccountRuleset
    intent: Create an account ruleset
    question: How do I create a new account-level ruleset?
  - id: getAccountEntrypointRuleset
    intent: Get an account phase entry point ruleset
    question: What rules are in the entry point ruleset for a phase?
  - id: updateAccountEntrypointRuleset
    intent: Update an account phase entry point ruleset
    question: How do I change the rules in an account entry point ruleset?
  - id: listAccountEntrypointRulesetVersions
    intent: List versions of an account entry point ruleset
    question: Which versions exist for an account entry point ruleset?
  - id: getAccountEntrypointRulesetVersion
    intent: Get a version of an account entry point ruleset
    question: Can I fetch one specific version of an account entry point ruleset?
  - id: deleteAccountRuleset
    intent: Delete an account ruleset
    question: How do I delete an account ruleset and all its versions?
  - id: getAccountRuleset
    intent: Get an account ruleset
    question: What are the rules in a specific account ruleset?
  phrasing_ops: 16
  slug: cloudflare-account-rulesets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Account Settings API from Cloudflare — 2 operation(s) for account settings.
  name: Cloudflare Account Settings API
  phrasing_intents:
  - id: account-settings-list-transformations
    intent: List image resizing configurations
    question: Which image resizing configurations are set on my zones?
  - id: account-settings-get-ut-billing-setting
    intent: Get Unique Transformations billing setting
    question: Is Unique Transformations billing enabled for my account?
  - id: account-settings-change-ut-billing-setting
    intent: Turn Unique Transformations billing on
    question: How do I enable Unique Transformations billing?
  phrasing_ops: 3
  slug: cloudflare-account-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Account Subscriptions API from Cloudflare — 6 operation(s) for account subscriptions.
  name: Cloudflare Account Subscriptions API
  phrasing_intents:
  - id: account-subscriptions-bulk-create-subscription
    intent: Create many subscriptions at once
    question: Can I create several subscriptions for an account in one request?
  - id: account-subscriptions-list-subscriptions
    intent: List an account's subscriptions
    question: Which subscriptions does an account have?
  - id: account-subscriptions-create-subscription
    intent: Create a subscription
    question: How do I subscribe an account to a rate plan?
  - id: account-subscriptions-cancel-delayed-downgrade
    intent: Cancel pending subscription downgrades
    question: Can I stop a subscription from downgrading later?
  - id: account-subscriptions-delete-subscription
    intent: Delete a subscription
    question: How do I cancel a subscription?
  - id: account-subscriptions-get-subscription
    intent: Get a subscription
    question: What rate plan and price is a subscription on?
  - id: account-subscriptions-update-subscription
    intent: Update a subscription
    question: Can I change the price of an existing subscription?
  - id: account-subscriptions-action-append-subscription
    intent: Apply a subscription into a subscription's lifecycle
    question: What does the append action do on a subscription?
  phrasing_ops: 10
  slug: cloudflare-account-subscriptions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Account User Group Members API from Cloudflare — 2 operation(s) for account user group members.
  name: Cloudflare Account User Group Members API
  phrasing_intents:
  - id: account-user-group-member-list
    intent: List members of an IAM user group
    question: Who are the members of a user group in my account?
  - id: account-user-group-member-create
    intent: Add members to a user group
    question: How do I add new members to a user group?
  - id: account-user-group-members-update
    intent: Replace all members of a user group
    question: How do I overwrite the whole membership of a user group?
  - id: account-user-group-member-delete
    intent: Remove a member from a user group
    question: How do I remove someone from a user group?
  - id: account-user-group-member-get
    intent: Get a user group member
    question: What are the details of one member in a user group?
  phrasing_ops: 5
  slug: cloudflare-account-user-group-members-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Account User Groups API from Cloudflare — 2 operation(s) for account user groups.
  name: Cloudflare Account User Groups API
  phrasing_intents:
  - id: account-user-group-list
    intent: List user groups in an account
    question: Which user groups exist in my account?
  - id: account-user-group-create
    intent: Create a user group
    question: How do I create a new user group for a team?
  - id: account-user-group-delete
    intent: Delete a user group
    question: How do I remove a user group from an account?
  - id: account-user-group-details
    intent: Get a user group's details
    question: What policies are attached to a user group?
  - id: account-user-group-update
    intent: Update a user group
    question: How do I rename an existing user group?
  phrasing_ops: 5
  slug: cloudflare-account-user-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Active session API from Cloudflare — 6 operation(s) for active session.
  name: Cloudflare Active session API
  phrasing_intents:
  - id: GetActiveSession
    intent: Get the active session of a meeting
    question: Is anyone currently in a meeting's active session?
  - id: KickPartcipants
    intent: Kick participants from a meeting's active session
    question: How do I remove a disruptive participant from a live meeting?
  - id: KickAllParticipants
    intent: Kick everyone out of a Realtime Kit meeting
    question: Can I kick every participant out of a Realtime Kit meeting at once?
  - id: MuteParticipants
    intent: Mute participants in a meeting's active session
    question: How do I silence a noisy participant in a live meeting?
  - id: MuteAllParticipants
    intent: Mute everyone in a Realtime Kit meeting
    question: Can I mute every attendee in a Realtime Kit meeting?
  - id: CreatePoll
    intent: Create a poll in a meeting's active session
    question: How do I run a poll in a live meeting?
  phrasing_ops: 6
  slug: cloudflare-active-session-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Audit API from Cloudflare — 2 operation(s) for ai audit.
  name: Cloudflare AI Audit API
  phrasing_intents:
  - id: ai-audit-get-robots
    intent: Get robots.txt rules for a subdomain
    question: How do I parse the robots.txt file for a subdomain?
  - id: ai-audit-bulk-get-robots
    intent: Parse robots.txt for several domains at once
    question: Can I fetch robots.txt for many domains in one request?
  phrasing_ops: 2
  slug: cloudflare-ai-audit-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 5
  description: The AI Gateway API from Cloudflare — 11 operation(s) for ai gateway.
  name: Cloudflare AI Gateway API
  phrasing_intents:
  - id: aig-billing-get-credit-balance
    intent: Check my AI Gateway credit balance
    question: How many AI Gateway credits do I have left?
  - id: aig-billing-get-invoice-history
    intent: List past AI Gateway invoices
    question: What AI Gateway invoices have I been charged on?
  - id: aig-billing-get-invoice-preview
    intent: Preview my upcoming AI Gateway invoice
    question: What will my next AI Gateway invoice include?
  - id: aig-billing-delete-spending-limit
    intent: Remove the AI Gateway spending limit (deprecated)
    question: Can I remove the spending limit from my AI Gateway account?
  - id: aig-billing-get-spending-limit
    intent: Get the AI Gateway spending limit (deprecated)
    question: Is there still a spending limit on my AI Gateway account?
  - id: aig-billing-set-spending-limit
    intent: Set an AI Gateway spending limit (deprecated)
    question: Can I still set a spending limit on my AI Gateway account?
  - id: aig-billing-create-topup
    intent: Buy more AI Gateway credits
    question: How do I add more credits to my AI Gateway account?
  - id: aig-billing-delete-topup-config
    intent: Turn off auto top-up
    question: Can I stop auto top-up for my AI Gateway account?
  phrasing_ops: 15
  slug: cloudflare-ai-gateway-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Gateway Custom Domains API from Cloudflare — 2 operation(s) for ai gateway custom domains.
  name: Cloudflare AI Gateway Custom Domains API
  phrasing_intents:
  - id: aig-config-list-custom-domain
    intent: List custom domains on an AI Gateway
    question: Which custom domains are attached to my AI Gateway?
  - id: aig-config-create-custom-domain
    intent: Add a custom domain to an AI Gateway
    question: How do I point my own domain at an AI Gateway?
  - id: aig-config-delete-custom-domain
    intent: Remove a custom domain from an AI Gateway
    question: How do I stop using a custom domain on my AI Gateway?
  - id: aig-config-fetch-custom-domain
    intent: Get a custom domain on an AI Gateway
    question: What is the CNAME target for a custom domain on my AI Gateway?
  phrasing_ops: 4
  slug: cloudflare-ai-gateway-custom-domains-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Gateway Custom Provider Costs API from Cloudflare — 2 operation(s) for ai gateway custom provider costs.
  name: Cloudflare AI Gateway Custom Provider Costs API
  phrasing_intents:
  - id: aig-config-list-account-provider-cost
    intent: List custom provider pricing rules
    question: Which models have custom per-token pricing set for a custom provider?
  - id: aig-config-create-account-provider-cost
    intent: Set custom provider per-token costs
    question: How do I set a per-token cost for a model on a custom provider?
  - id: aig-config-delete-account-provider-cost
    intent: Delete a custom provider pricing rule
    question: What happens to requests for a model when its custom provider cost rule is deleted?
  - id: aig-config-fetch-account-provider-cost
    intent: Get a custom provider pricing rule
    question: What model rule and token prices does a custom provider cost rule use?
  - id: aig-config-update-account-provider-cost
    intent: Update a custom provider pricing rule
    question: Can I change the input cost of an existing custom provider pricing rule?
  phrasing_ops: 5
  slug: cloudflare-ai-gateway-custom-provider-costs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Gateway Custom Providers API from Cloudflare — 2 operation(s) for ai gateway custom providers.
  name: Cloudflare AI Gateway Custom Providers API
  phrasing_intents:
  - id: aig-config-list-account-provider
    intent: List AI Gateway custom providers
    question: Which custom AI providers have I configured for AI Gateway?
  - id: aig-config-create-account-provider
    intent: Create an AI Gateway custom provider
    question: How do I forward AI Gateway requests to my own model server?
  - id: aig-config-delete-account-provider
    intent: Delete an AI Gateway custom provider
    question: How do I remove a custom provider and its pricing rules?
  - id: aig-config-fetch-account-provider
    intent: Get an AI Gateway custom provider
    question: What base URL and headers does a custom provider use?
  - id: aig-config-update-account-provider
    intent: Update an AI Gateway custom provider
    question: Can I change the base URL of an existing custom provider?
  phrasing_ops: 5
  slug: cloudflare-ai-gateway-custom-providers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Gateway Datasets API from Cloudflare — 2 operation(s) for ai gateway datasets.
  name: Cloudflare AI Gateway Datasets API
  phrasing_intents:
  - id: aig-config-list-dataset
    intent: List an AI Gateway's datasets
    question: Which datasets are defined for my AI Gateway?
  - id: aig-config-create-dataset
    intent: Create an AI Gateway dataset
    question: How do I create a dataset to filter AI Gateway logs for evaluation?
  - id: aig-config-delete-dataset
    intent: Delete an AI Gateway dataset
    question: How do I delete a dataset from an AI Gateway?
  - id: aig-config-fetch-dataset
    intent: Get an AI Gateway dataset
    question: What filters does a particular AI Gateway dataset use?
  - id: aig-config-update-dataset
    intent: Update an AI Gateway dataset
    question: How do I change the filters on an existing AI Gateway dataset?
  phrasing_ops: 5
  slug: cloudflare-ai-gateway-datasets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 3
  description: The AI Gateway Dynamic Routes API from Cloudflare — 5 operation(s) for ai gateway dynamic routes.
  name: Cloudflare AI Gateway Dynamic Routes API
  phrasing_intents:
  - id: aig-config-list-gateway-dynamic-routes
    intent: List dynamic routes on an AI Gateway
    question: Which dynamic routes are configured on my AI Gateway?
  - id: aig-config-post-gateway-dynamic-route
    intent: Create a dynamic route on an AI Gateway
    question: How do I create a dynamic route on an AI Gateway from routing elements?
  - id: aig-config-delete-gateway-dynamic-route
    intent: Delete a dynamic route from an AI Gateway
    question: How do I remove a dynamic route from an AI Gateway?
  - id: aig-config-get-gateway-dynamic-route
    intent: Get a dynamic route on an AI Gateway
    question: What routing elements and deployment status does one dynamic route have?
  - id: aig-config-update-gateway-dynamic-route
    intent: Rename a dynamic route on an AI Gateway
    question: Can I rename a dynamic route without changing its routing behaviour?
  - id: aig-config-list-gateway-dynamic-route-deployments
    intent: List deployment history of a dynamic route
    question: When were the versions of a dynamic route deployed?
  - id: aig-config-post-gateway-dynamic-route-deployment
    intent: Deploy a version of a dynamic route
    question: How do I deploy a saved version of a dynamic route so it serves traffic?
  - id: aig-config-list-gateway-dynamic-route-versions
    intent: List saved versions of a dynamic route
    question: Which versions of a dynamic route have I saved?
  phrasing_ops: 10
  slug: cloudflare-ai-gateway-dynamic-routes-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The AI Gateway Evaluations API from Cloudflare — 3 operation(s) for ai gateway evaluations.
  name: Cloudflare AI Gateway Evaluations API
  phrasing_intents:
  - id: aig-config-list-evaluators
    intent: List AI Gateway evaluator types
    question: Which evaluator types can I use to score AI Gateway responses?
  - id: aig-config-list-evaluations
    intent: List evaluations on an AI Gateway
    question: What evaluations have been run on my AI Gateway?
  - id: aig-config-create-evaluations
    intent: Create an AI Gateway evaluation
    question: How do I score AI Gateway logs against an evaluator type?
  - id: aig-config-delete-evaluations
    intent: Delete an AI Gateway evaluation
    question: How do I remove an evaluation and its results from an AI Gateway?
  - id: aig-config-fetch-evaluations
    intent: Get an AI Gateway evaluation
    question: What results did a specific AI Gateway evaluation return?
  phrasing_ops: 5
  slug: cloudflare-ai-gateway-evaluations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The AI Gateway Gateways API from Cloudflare — 3 operation(s) for ai gateway gateways.
  name: Cloudflare AI Gateway Gateways API
  phrasing_intents:
  - id: aig-config-list-gateway
    intent: List AI Gateways
    question: Which AI Gateways are configured in my account?
  - id: aig-config-create-gateway
    intent: Create an AI Gateway
    question: How do I create a new AI Gateway with caching and rate limiting?
  - id: aig-config-get-gateway-url
    intent: Get an AI Gateway's endpoint URL
    question: What endpoint URL does my AI Gateway use for a given provider?
  - id: aig-config-delete-gateway
    intent: Delete an AI Gateway
    question: How do I permanently delete an AI Gateway and its stored logs?
  - id: aig-config-fetch-gateway
    intent: Get an AI Gateway's configuration
    question: What caching, rate limiting and authentication settings does my AI Gateway have?
  - id: aig-config-update-gateway
    intent: Update an AI Gateway's settings
    question: How do I change the rate limiting on an existing AI Gateway?
  phrasing_ops: 6
  slug: cloudflare-ai-gateway-gateways-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The AI Gateway Logs API from Cloudflare — 4 operation(s) for ai gateway logs.
  name: Cloudflare AI Gateway Logs API
  phrasing_intents:
  - id: aig-config-delete-gateway-logs
    intent: Delete AI Gateway logs
    question: How do I clear old AI Gateway logs?
  - id: aig-config-list-gateway-logs
    intent: List AI Gateway request and response logs
    question: How do I see the requests and responses my AI Gateway handled?
  - id: aig-config-get-gateway-log-detail
    intent: Get an AI Gateway log entry
    question: What was the full request and response for one AI Gateway log entry?
  - id: aig-config-patch-gateway-log
    intent: Update metadata on an AI Gateway log
    question: How do I add a score or feedback to an AI Gateway log entry?
  - id: aig-config-get-gateway-log-request
    intent: Get the request behind a gateway log entry
    question: What prompt did my AI Gateway actually receive for a log entry?
  - id: aig-config-get-gateway-log-response
    intent: Get the response from a gateway log entry
    question: What did the AI Gateway reply for a log entry?
  phrasing_ops: 6
  slug: cloudflare-ai-gateway-logs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Gateway Provider Configs API from Cloudflare — 2 operation(s) for ai gateway provider configs.
  name: Cloudflare AI Gateway Provider Configs API
  phrasing_intents:
  - id: aig-config-list-providers
    intent: List AI Gateway provider keys
    question: Which AI provider keys are stored on my AI Gateway?
  - id: aig-config-create-providers
    intent: Store an AI provider key
    question: How do I add an OpenAI or Anthropic key to my AI Gateway?
  - id: aig-config-delete-providers
    intent: Delete an AI Gateway provider key
    question: How do I remove a provider key from my AI Gateway?
  - id: aig-config-fetch-providers
    intent: Get an AI Gateway provider key configuration
    question: Which provider key is configured on my AI Gateway?
  - id: aig-config-update-providers
    intent: Rotate an AI Gateway provider key
    question: How do I rotate the API key behind a provider configuration?
  phrasing_ops: 5
  slug: cloudflare-ai-gateway-provider-configs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The AI Search Account Search API from Cloudflare — 2 operation(s) for ai search account search.
  name: Cloudflare AI Search Account Search API
  phrasing_intents:
  - id: ai-search-namespace-multi-instance-chat-completion
    intent: Chat with multiple AI Search instances in parallel
    question: Can I send a chat prompt to several AI Search instances at once and merge their answers?
  - id: ai-search-namespace-multi-instance-search
    intent: Search multiple AI Search instances in parallel
    question: Can I run a semantic search across several AI Search instances and rank the results together?
  phrasing_ops: 2
  slug: cloudflare-ai-search-account-search-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Search Instances API from Cloudflare — 11 operation(s) for ai search instances.
  name: Cloudflare AI Search Instances API
  phrasing_intents:
  - id: ai-search-list-instances
    intent: List deprecated AI Search instances
    question: Which older endpoint lists all AI Search instances in an account?
  - id: ai-search-create-instance
    intent: Create a deprecated AI Search instance
    question: How do I create an AI Search instance through the older endpoint?
  - id: ai-search-delete-instance
    intent: Delete a deprecated AI Search instance
    question: How do I permanently delete a deprecated AI Search instance?
  - id: ai-search-fetch-instance
    intent: Get a deprecated AI Search instance
    question: What does the older endpoint return for a single deprecated AI Search instance?
  - id: ai-search-update-instance
    intent: Update a deprecated AI Search instance
    question: How do I pause a deprecated AI Search instance with the older endpoint?
  - id: ai-search-instance-chat-completion
    intent: Chat with a deprecated AI Search instance
    question: Can I send a chat completion to a deprecated AI Search instance?
  - id: ai-search-instance-search
    intent: Search a deprecated AI Search instance
    question: How do I search an older AI Search instance with a simple text query?
  - id: ai-search-stats
    intent: Get stats for a deprecated AI Search instance
    question: What usage and indexing stats does the older endpoint return for an instance?
  phrasing_ops: 17
  slug: cloudflare-ai-search-instances-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The AI Search Instances Items API from Cloudflare — 5 operation(s) for ai search instances items.
  name: Cloudflare AI Search Instances Items API
  phrasing_intents:
  - id: getAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdItems
    intent: List items in an AI Search instance
    question: Which documents are indexed in my AI Search instance?
  - id: postAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdItems
    intent: Upload a file to an AI Search instance
    question: How do I upload a file to a managed AI Search instance?
  - id: putAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdItems
    intent: Create or update an indexed item
    question: How do I add a new document to an AI Search instance by its key?
  - id: deleteAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdItemsByItemId
    intent: Delete an item from an AI Search instance
    question: How do I remove a file from an AI Search instance?
  - id: getAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdItemsByItemId
    intent: Get an indexed item
    question: What are the details of one item in my AI Search instance?
  - id: patchAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdItemsByItemId
    intent: Sync an item to the index
    question: How do I force an item to be re-synced into the AI Search index?
  - id: getAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdItemsByItemIdChunks
    intent: List chunks of an indexed item
    question: What text chunks make up an indexed item?
  - id: getAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdItemsByItemIdDownload
    intent: Download an indexed item's raw content
    question: How do I download the original file behind an indexed item?
  phrasing_ops: 9
  slug: cloudflare-ai-search-instances-items-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The AI Search Instances Jobs API from Cloudflare — 6 operation(s) for ai search instances jobs.
  name: Cloudflare AI Search Instances Jobs API
  phrasing_intents:
  - id: ai-search-instance-list-jobs
    intent: List indexing jobs on an AI Search instance (legacy)
    question: How do I see the indexing jobs on an AI Search instance using the older instance-level path?
  - id: ai-search-instance-create-job
    intent: Start an indexing job on an AI Search instance (legacy)
    question: How do I kick off a new indexing job on an AI Search instance with the older instance-level path?
  - id: ai-search-instance-get-job
    intent: Get an indexing job on an AI Search instance (legacy)
    question: How do I check the status of one indexing job on an AI Search instance with the older instance-level path?
  - id: ai-search-instance-change-job-status
    intent: Cancel an indexing job on an AI Search instance (legacy)
    question: How do I cancel an indexing job on an AI Search instance with the older instance-level path?
  - id: ai-search-instance-list-job-logs
    intent: List an AI Search job's logs
    question: How do I see the logs of a prior AI Search index build job?
  - id: getAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdJobs
    intent: List indexing jobs on an AI Search instance
    question: How do I list indexing jobs for an AI Search instance in a namespace?
  - id: postAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdJobs
    intent: Start an indexing job on an AI Search instance
    question: How do I start a new indexing job on an AI Search instance in a namespace?
  - id: getAccountsByAccountIdAiSearchNamespacesByNameInstancesByIdJobsByJobId
    intent: Get an indexing job on an AI Search instance
    question: How do I check the status of one indexing job on an AI Search instance in a namespace?
  phrasing_ops: 10
  slug: cloudflare-ai-search-instances-jobs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Search Namespaces API from Cloudflare — 3 operation(s) for ai search namespaces.
  name: Cloudflare AI Search Namespaces API
  phrasing_intents:
  - id: ai-search-list-namespaces
    intent: List AI Search namespaces
    question: Which AI Search namespaces exist in my account?
  - id: ai-search-create-namespace
    intent: Create an AI Search namespace
    question: How do I group my AI Search instances into a namespace?
  - id: ai-search-delete-namespace
    intent: Delete an AI Search namespace
    question: How do I permanently remove an empty AI Search namespace?
  - id: ai-search-fetch-namespace
    intent: Get an AI Search namespace
    question: What description does a given namespace have?
  - id: ai-search-update-namespace
    intent: Update an AI Search namespace
    question: Can I change the description of an existing namespace?
  - id: patchAccountsByAccountIdAiSearchNamespacesByNameInstancesById
    intent: Move an AI Search instance to another namespace
    question: Can I move an AI Search instance into a different namespace?
  phrasing_ops: 6
  slug: cloudflare-ai-search-namespaces-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Search Tokens API from Cloudflare — 2 operation(s) for ai search tokens.
  name: Cloudflare AI Search Tokens API
  phrasing_intents:
  - id: ai-search-list-tokens
    intent: List AI Search credentials
    question: Which AI Search credentials are stored in my account?
  - id: ai-search-create-tokens
    intent: Create an AI Search credential
    question: How do I store a Cloudflare API key for an AI Search instance?
  - id: ai-search-delete-tokens
    intent: Delete an AI Search credential
    question: How do I permanently remove an AI Search credential?
  - id: ai-search-fetch-tokens
    intent: Get an AI Search credential
    question: What API key and ID does a stored AI Search credential hold?
  - id: ai-search-update-tokens
    intent: Replace an AI Search credential
    question: How do I rotate the API key on an AI Search credential?
  phrasing_ops: 5
  slug: cloudflare-ai-search-tokens-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Security for Apps API from Cloudflare — 2 operation(s) for ai security for apps.
  name: Cloudflare AI Security for Apps API
  phrasing_intents:
  - id: ai-security-custom-topics-get
    intent: List a zone's custom AI topics
    question: Which custom topic categories are defined for my zone's AI Security for Apps?
  - id: ai-security-custom-topics-put
    intent: Set a zone's custom AI topics
    question: How do I overwrite all custom topic categories in a zone?
  - id: ai-security-settings-get
    intent: Check a zone's AI Security for Apps status
    question: Is AI Security for Apps enabled on my zone?
  - id: ai-security-settings-put
    intent: Enable or disable a zone's AI Security for Apps
    question: How do I turn AI Security for Apps on or off for a zone?
  phrasing_ops: 4
  slug: cloudflare-ai-security-for-apps-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Analytics API from Cloudflare — 1 operation(s) for analytics.
  name: Cloudflare Analytics API
  phrasing_intents:
  - id: get-org-analytics
    intent: Get day-wise session and recording analytics for an App
    question: How many sessions and recordings did my App have each day?
  phrasing_ops: 1
  slug: cloudflare-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Analytics Engine API from Cloudflare — 1 operation(s) for analytics engine.
  name: Cloudflare Analytics Engine API
  phrasing_intents:
  - id: analytics-engine-sql-query-get
    intent: Run an Analytics Engine SQL query via URL
    question: How do I run a Workers Analytics Engine query by passing SQL as a URL parameter?
  - id: analytics-engine-sql-query-post
    intent: Run a Workers Analytics Engine SQL query
    question: How do I query Workers Analytics Engine data with a long SQL statement sent in the request body?
  phrasing_ops: 2
  slug: cloudflare-analytics-engine-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Analytics SQL API from Cloudflare — 4 operation(s) for analytics sql.
  name: Cloudflare Analytics SQL API
  phrasing_intents:
  - id: sql-api-query-get
    intent: Query analytics datasets with SQL
    question: How do I run a SQL query against my analytics datasets?
  - id: sql-api-query-post
    intent: Run a SQL query with a POST body
    question: Can I send a SQL query in a JSON body instead of the URL?
  - id: sql-api-introspection
    intent: List available analytics datasets
    question: What analytics datasets are available to me?
  - id: getAccountsByAccountTagAnalyticsSql
    intent: Run an account-scoped SQL query
    question: How do I run a SQL query against my account's analytics datasets?
  - id: postAccountsByAccountTagAnalyticsSql
    intent: Run an account-scoped SQL query with a POST body
    question: Can I send an account-scoped SQL query in a POST body?
  - id: getAccountsByAccountTagAnalyticsSqlIntrospection
    intent: List analytics datasets for an account
    question: What analytics datasets are available in my account?
  phrasing_ops: 6
  slug: cloudflare-analytics-sql-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Analyze Certificate API from Cloudflare — 1 operation(s) for analyze certificate.
  name: Cloudflare Analyze Certificate API
  phrasing_intents:
  - id: analyze-certificate-analyze-certificate
    intent: Analyze a zone's SSL certificate
    question: What signature algorithm and expiration date does my zone's certificate use?
  phrasing_ops: 1
  slug: cloudflare-analyze-certificate-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The API Shield API Discovery API from Cloudflare — 3 operation(s) for api shield api discovery.
  name: Cloudflare API Shield API Discovery API
  phrasing_intents:
  - id: api-shield-api-discovery-retrieve-discovered-operations-on-a-zone-as-openapi
    intent: Export discovered API operations as OpenAPI
    question: Can I export the discovered API operations on my zone as OpenAPI schemas?
  - id: api-shield-api-discovery-retrieve-discovered-operations-on-a-zone
    intent: List discovered web and API operations
    question: Which web and API operations has API Shield discovered for my zone?
  - id: api-shield-api-patch-discovered-operations
    intent: Change the state of discovered operations
    question: How do I approve or reject several discovered operations at once?
  - id: api-shield-api-discovery-retrieve-discovered-operation-by-id
    intent: Get one discovered operation
    question: What host, method and path did API Shield discover for a specific operation?
  - id: api-shield-api-patch-discovered-operation
    intent: Change one discovered operation's state
    question: How do I approve a single discovered operation?
  phrasing_ops: 5
  slug: cloudflare-api-shield-api-discovery-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The API Shield Client Certificates for a Zone API from Cloudflare — 3 operation(s) for api shield client certificates for a zone.
  name: Cloudflare API Shield Client Certificates for a Zone API
  phrasing_intents:
  - id: client-certificate-for-a-zone-list-hostname-associations
    intent: List hostname associations for a certificate
    question: Which hostnames are associated with a given mTLS certificate?
  - id: client-certificate-for-a-zone-put-hostname-associations
    intent: Replace hostname associations for a certificate
    question: How do I change which hostnames a certificate is associated with?
  - id: client-certificate-for-a-zone-list-client-certificates
    intent: List API Shield client certificates
    question: What mTLS client certificates do I have for API Shield?
  - id: client-certificate-for-a-zone-create-client-certificate
    intent: Create an API Shield client certificate
    question: How do I generate a client certificate for API Shield mTLS?
  - id: client-certificate-for-a-zone-delete-client-certificate
    intent: Revoke an API Shield client certificate
    question: How do I revoke a client certificate for API Shield?
  - id: client-certificate-for-a-zone-client-certificate-details
    intent: Get a client certificate's details
    question: What are the details of one API Shield client certificate?
  - id: client-certificate-for-a-zone-edit-client-certificate
    intent: Reactivate a revoked client certificate
    question: Can I undo revoking a client certificate?
  phrasing_ops: 7
  slug: cloudflare-api-shield-client-certificates-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The API Shield Endpoint Management API from Cloudflare — 4 operation(s) for api shield endpoint management.
  name: Cloudflare API Shield Endpoint Management API
  phrasing_intents:
  - id: api-shield-endpoint-management-delete-multiple-operations
    intent: Delete many tracked operations at once
    question: Can I remove several tracked operations from a zone in a single request?
  - id: api-shield-endpoint-management-retrieve-information-about-all-operations-on-a-zone
    intent: List tracked web and API operations
    question: Which web and API operations are tracked for my zone?
  - id: api-shield-endpoint-management-add-operations-to-a-zone
    intent: Track many web and API operations at once
    question: Can I register a batch of web and API operations in one request?
  - id: api-shield-endpoint-management-add-operation-to-a-zone
    intent: Track one web or API operation
    question: How do I register a single web or API operation for tracking?
  - id: api-shield-endpoint-management-delete-an-operation
    intent: Stop tracking an operation
    question: How do I stop tracking a web or API operation?
  - id: api-shield-endpoint-management-retrieve-information-about-an-operation
    intent: Get a tracked operation
    question: What schema validation settings does a tracked operation have?
  - id: api-shield-endpoint-management-retrieve-operations-and-features-as-open-api-schemas
    intent: Export tracked operations as OpenAPI schemas
    question: Can I export tracked operations as OpenAPI schemas?
  phrasing_ops: 7
  slug: cloudflare-api-shield-endpoint-management-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The API Shield Labels API from Cloudflare — 8 operation(s) for api shield labels.
  name: Cloudflare API Shield Labels API
  phrasing_intents:
  - id: api-shield-labels-get-labels
    intent: List managed and user labels for API operations
    question: Which managed and user-defined labels are available for classifying my API operations?
  - id: api-shield-labels-get-managed-label
    intent: Get a managed API operation label
    question: What web and API operations are attached to a managed label?
  - id: api-shield-labels-replace-operations-attached-to-managed-label
    intent: Replace operations on a managed label
    question: How do I change which web and API operations a managed label covers?
  - id: api-shield-labels-delete-user-labels
    intent: Delete user-defined API operation labels
    question: How do I delete user-defined labels I no longer use?
  - id: api-shield-labels-create-user-labels
    intent: Create user-defined API operation labels
    question: How do I create my own labels to group API operations?
  - id: api-shield-delete-user-label
    intent: Delete a user-defined label
    question: How do I delete one user-defined label by name?
  - id: api-shield-labels-get-user-label
    intent: Get a user-defined API operation label
    question: What operations are attached to a user-defined label?
  - id: api-shield-patch-user-label
    intent: Edit a user-defined label's description or metadata
    question: Can I change just the description of a user-defined label?
  phrasing_ops: 16
  slug: cloudflare-api-shield-labels-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 3
  description: The API Shield Schema Validation 2.0 API from Cloudflare — 7 operation(s) for api shield schema validation 2.0.
  name: Cloudflare API Shield Schema Validation 2.0 API
  phrasing_intents:
  - id: api-shield-schema-validation-update-multiple-operation-level-settings
    intent: Update several operation-level schema validation settings
    question: Can I change the schema validation settings for many API operations at once?
  - id: api-shield-schema-validation-retrieve-operation-level-settings
    intent: Get one operation's schema validation settings
    question: What validation action does a single API operation use?
  - id: api-shield-schema-validation-update-operation-level-settings
    intent: Update one operation's schema validation settings
    question: How do I change the validation action for just one API operation?
  - id: api-shield-schema-validation-retrieve-zone-level-settings
    intent: Get zone-wide schema validation settings
    question: What default schema validation action does my zone use?
  - id: api-shield-schema-validation-patch-zone-level-settings
    intent: Patch zone-wide schema validation settings
    question: Can I change just the default schema validation action for my zone?
  - id: api-shield-schema-validation-update-zone-level-settings
    intent: Update zone-wide schema validation settings
    question: How do I change the default schema validation action for my zone?
  - id: api-shield-schema-validation-retrieve-information-about-all-schemas
    intent: List all uploaded OpenAPI schemas
    question: Which OpenAPI schemas have I uploaded to API Shield?
  - id: api-shield-schema-validation-post-schema
    intent: Upload an OpenAPI schema
    question: How do I upload an OpenAPI schema to validate my API requests?
  phrasing_ops: 13
  slug: cloudflare-api-shield-schema-validation-2-0-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The API Shield Settings API from Cloudflare — 1 operation(s) for api shield settings.
  name: Cloudflare API Shield Settings API
  phrasing_intents:
  - id: api-shield-settings-retrieve-information-about-specific-configuration-properties
    intent: Get API session identifier settings
    question: Which header, cookie or JWT claim values identify API sessions in my zone?
  - id: api-shield-settings-set-configuration-properties
    intent: Set API session identifier settings
    question: How do I change which header, cookie or JWT claim identifies API sessions?
  phrasing_ops: 2
  slug: cloudflare-api-shield-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The API Shield WAF Expression Templates API from Cloudflare — 1 operation(s) for api shield waf expression templates.
  name: Cloudflare API Shield WAF Expression Templates API
  phrasing_intents:
  - id: api-shield-expression-templates-fallthrough
    intent: Generate a WAF fallthrough expression template
    question: Can I generate a WAF expression that matches fallthrough traffic for my API hosts?
  phrasing_ops: 1
  slug: cloudflare-api-shield-waf-expression-templates-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Applications API from Cloudflare — 9 operation(s) for applications.
  name: Cloudflare Applications API
  phrasing_intents:
  - id: listApplications
    intent: List Containers applications
    question: Which Containers applications are deployed in my account?
  - id: createApplication
    intent: Create a Containers application
    question: How do I create a new Containers application with a scheduler-backed policy?
  - id: deleteApplication
    intent: Delete a Containers application
    question: How do I remove a Containers application?
  - id: getApplication
    intent: Get a Containers application
    question: What image and scheduling policy does a Containers application use?
  - id: modifyApplication
    intent: Update a Containers application
    question: Can I change the max instance count of a Containers application?
  - id: listApplicationVersions
    intent: List versions of a Containers application
    question: What versions exist for my Containers application?
  - id: list_applications_v2
    intent: List applications from the one endpoint
    question: Which applications are available through the one endpoint?
  - id: get_application_v2
    intent: Get one application details
    question: What use cases and permissions does a one application have?
  phrasing_ops: 15
  slug: cloudflare-applications-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Approvals API from Cloudflare — 4 operation(s) for approvals.
  name: Cloudflare Approvals API
  phrasing_intents:
  - id: cloudforce-one-list-rule-approvals
    intent: List rule approvals
    question: Which Cloudflare One rule approvals are still pending?
  - id: cloudforce-one-get-rule-approval
    intent: Get a rule approval
    question: What is the current state of a specific rule approval?
  - id: cloudforce-one-cancel-rule-approval
    intent: Cancel a pending rule approval
    question: Can I cancel a rule approval I submitted?
  - id: cloudforce-one-resubmit-rule-approval
    intent: Resubmit a rejected rule approval
    question: Can I revise and resubmit a rule approval that was rejected?
  phrasing_ops: 4
  slug: cloudflare-approvals-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Apps API from Cloudflare — 4 operation(s) for apps.
  name: Cloudflare Apps API
  phrasing_intents:
  - id: flagship_list_apps
    intent: List Flagship apps
    question: Which Flagship apps exist in my account?
  - id: flagship_create_app
    intent: Create a Flagship app
    question: How do I create a Flagship app to manage feature flags?
  - id: flagship_delete_app
    intent: Delete a Flagship app
    question: How do I delete a Flagship app and its flags?
  - id: flagship_get_app
    intent: Get a Flagship app
    question: What name and audit fields does a Flagship app have?
  - id: flagship_update_app
    intent: Rename a Flagship app
    question: Can I rename a Flagship app after creating it?
  - id: get_apps
    intent: List Realtime Kit apps
    question: Which Realtime Kit apps exist in my account?
  - id: create_app
    intent: Create a Realtime Kit app
    question: How do I create a Realtime Kit app for my account?
  - id: get_app
    intent: Get a Realtime Kit app
    question: What details does a Realtime Kit app have?
  phrasing_ops: 8
  slug: cloudflare-apps-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Argo Analytics for Geolocation API from Cloudflare — 1 operation(s) for argo analytics for geolocation.
  name: Cloudflare Argo Analytics for Geolocation API
  phrasing_intents:
  - id: argo-analytics-for-geolocation-argo-analytics-for-a-zone-at-different-po-ps
    intent: See Argo Smart Routing latency by PoP
    question: How much better is Argo routing for my zone in each location?
  phrasing_ops: 1
  slug: cloudflare-argo-analytics-for-geolocation-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Argo Analytics for Zone API from Cloudflare — 1 operation(s) for argo analytics for zone.
  name: Cloudflare Argo Analytics for Zone API
  phrasing_intents:
  - id: argo-analytics-for-zone-argo-analytics-for-a-zone
    intent: Get Argo Smart Routing analytics for a zone
    question: How much latency did Argo Smart Routing save for my zone?
  phrasing_ops: 1
  slug: cloudflare-argo-analytics-for-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ART Analytics API from Cloudflare — 3 operation(s) for art analytics.
  name: Cloudflare ART Analytics API
  phrasing_intents:
  - id: art-analytics-query-summary
    intent: Get summary stats for a dataset
    question: How many requests did my account make to a dataset this month?
  - id: art-analytics-query-timeseries
    intent: Get time-bucketed analytics data
    question: Can I see how a dataset's values trend over time in buckets?
  - id: art-analytics-query-top-n
    intent: Get the top N results for a dataset
    question: Who or what is responsible for the most requests in a dataset?
  phrasing_ops: 3
  slug: cloudflare-art-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ASN Intelligence API from Cloudflare — 2 operation(s) for asn intelligence.
  name: Cloudflare ASN Intelligence API
  phrasing_intents:
  - id: asn-intelligence-get-asn-overview
    intent: Get an overview of an ASN
    question: Which subnets belong to a given ASN?
  - id: asn-intelligence-get-asn-subnets
    intent: List the subnets of an ASN
    question: What IP ranges are routed under a particular ASN?
  phrasing_ops: 2
  slug: cloudflare-asn-intelligence-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Attacker API from Cloudflare — 1 operation(s) for attacker.
  name: Cloudflare Attacker API
  phrasing_intents:
  - id: get_AttackerList
    intent: List threat attackers across datasets
    question: Which threat actors are tracked in Cloudforce One for my account?
  phrasing_ops: 1
  slug: cloudflare-attacker-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Audit Logs API from Cloudflare — 7 operation(s) for audit logs.
  name: Cloudflare Audit Logs API
  phrasing_intents:
  - id: audit-logs-get-account-audit-logs
    intent: List an account's audit logs (legacy)
    question: Who changed what in my account over a date range?
  - id: audit-logs-v2-get-account-audit-logs
    intent: List account audit log entries
    question: Which API call gets the audit log for my account?
  - id: audit-logs-v2-list-account-product-categories
    intent: List audit log product categories (v2)
    question: Which product categories can I filter account audit logs by?
  - id: audit-logs-v2-get-account-audit-log-history
    intent: See an account resource's audit history
    question: What changed on the account resource that an audit log entry refers to?
  - id: audit-logs-v2-get-organization-audit-logs
    intent: List an organization's audit logs (v2)
    question: Who made changes across my organization's zones?
  - id: audit-logs-v2-get-organization-audit-log-history
    intent: Get change history for an org audit log entry's resource
    question: How can I trace every edit to whatever an organization-level audit log entry touched?
  - id: audit-logs-get-user-audit-logs
    intent: List my user audit logs
    question: What has my own user account changed recently?
  phrasing_ops: 7
  slug: cloudflare-audit-logs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Automatic SSL/TLS API from Cloudflare — 1 operation(s) for automatic ssl/tls.
  name: Cloudflare Automatic SSL/TLS API
  phrasing_intents:
  - id: ssl-detector-automatic-mode-get-enrollment
    intent: Check automatic SSL/TLS enrollment
    question: Is automatic SSL/TLS enrollment on for my zone?
  - id: ssl-detector-automatic-mode-patch-enrollment
    intent: Turn automatic SSL/TLS enrollment on or off
    question: How do I turn automatic SSL/TLS enrollment on for a zone?
  phrasing_ops: 2
  slug: cloudflare-automatic-ssl-tls-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The AutoRAG Jobs API from Cloudflare — 3 operation(s) for autorag jobs.
  name: Cloudflare AutoRAG Jobs API
  phrasing_intents:
  - id: autorag-config-list-jobs
    intent: List jobs for an AutoRAG
    question: What jobs have run on my AutoRAG?
  - id: autorag-config-get-job
    intent: Get an AutoRAG job
    question: How do I see the details of one AutoRAG job?
  - id: autorag-config-list-job-logs
    intent: List logs for an AutoRAG job
    question: Where do I see the logs for an AutoRAG job?
  phrasing_ops: 3
  slug: cloudflare-autorag-jobs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The AutoRAG RAG API from Cloudflare — 2 operation(s) for autorag rag.
  name: Cloudflare AutoRAG RAG API
  phrasing_intents:
  - id: autorag-config-files
    intent: List files indexed by an AutoRAG
    question: Which documents has my AutoRAG indexed?
  - id: autorag-config-sync
    intent: Start synchronization for an AutoRAG
    question: How do I re-sync the documents in an AutoRAG?
  phrasing_ops: 2
  slug: cloudflare-autorag-rag-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The AutoRAG RAG Search API from Cloudflare — 2 operation(s) for autorag rag search.
  name: Cloudflare AutoRAG RAG Search API
  phrasing_intents:
  - id: autorag-config-ai-search
    intent: Ask an AutoRAG a question with an LLM
    question: Can I ask an AutoRAG a question using a large language model?
  - id: autorag-config-search
    intent: Search an AutoRAG
    question: Can I search an AutoRAG without using an LLM?
  phrasing_ops: 2
  slug: cloudflare-autorag-rag-search-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Available Page Rules settings API from Cloudflare — 1 operation(s) for available page rules settings.
  name: Cloudflare Available Page Rules settings API
  phrasing_intents:
  - id: available-page-rules-settings-list-available-page-rules-settings
    intent: List Page Rules settings
    question: Which Page Rules settings can I apply to requests?
  phrasing_ops: 1
  slug: cloudflare-available-page-rules-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Basin Catalog Management API from Cloudflare — 5 operation(s) for basin catalog management.
  name: Cloudflare Basin Catalog Management API
  phrasing_intents:
  - id: basin-list-catalogs
    intent: List R2 buckets enabled as Basin catalogs
    question: Which R2 buckets in my account are enabled as Apache Iceberg catalogs?
  - id: basin-get-catalog-details
    intent: Get details of one Basin catalog
    question: Is a particular R2 bucket currently a Basin catalog?
  - id: basin-delete-catalog
    intent: Delete a Basin catalog's metadata
    question: How do I remove the catalog metadata from a bucket without deleting its objects?
  - id: basin-disable-catalog
    intent: Disable a Basin catalog
    question: How do I stop using an R2 bucket as a Basin catalog without deleting its data?
  - id: basin-enable-catalog
    intent: Enable an R2 bucket as a Basin catalog
    question: How do I turn an R2 bucket into an Apache Iceberg catalog?
  phrasing_ops: 5
  slug: cloudflare-basin-catalog-management-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Billable Usage API from Cloudflare — 2 operation(s) for billable usage.
  name: Cloudflare Billable Usage API
  phrasing_intents:
  - id: billable-usage-get-v1-account-usage
    intent: Get billable usage for an account
    question: How much of my account's billable usage has been used this billing period?
  - id: billable-usage-get-v1-account-usage-info
    intent: Get billable usage coverage and subscription info
    question: What is my account's billable usage coverage and subscription?
  phrasing_ops: 2
  slug: cloudflare-billable-usage-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Billable Usage V2 API from Cloudflare — 3 operation(s) for billable usage v2.
  name: Cloudflare Billable Usage V2 API
  phrasing_intents:
  - id: billable-usage-v2-get-account-usage
    intent: Get daily billable usage for an account
    question: How much did my account use each day last month?
  - id: billable-usage-v2-query-account-usage
    intent: Filter an account's billable usage
    question: Can I filter an account's billable usage by metric?
  - id: billable-usage-v2-get-account-billable-metrics
    intent: List billable metrics for an account
    question: Which billable metrics does my account have?
  - id: billable-usage-v2-get-organization-usage
    intent: Get billable usage across an organization
    question: Can I see billable usage for every account in my organization?
  phrasing_ops: 4
  slug: cloudflare-billable-usage-v2-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The BinDB API from Cloudflare — 2 operation(s) for bindb.
  name: Cloudflare Bin DB API
  phrasing_intents:
  - id: post_BinDBPost
    intent: Upload a binary to Cloudforce One
    question: How do I upload a malware sample to Cloudforce One for analysis?
  - id: get_BinDBGetBinary
    intent: Download a binary from Cloudforce One
    question: How do I download a binary file from Cloudforce One by hash?
  phrasing_ops: 2
  slug: cloudflare-bindb-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Bot Settings API from Cloudflare — 1 operation(s) for bot settings.
  name: Cloudflare Bot Settings API
  phrasing_intents:
  - id: bot-management-for-a-zone-get-config
    intent: Get a zone's Bot Management config
    question: What Bot Fight Mode and Super Bot Fight Mode settings does my zone currently use?
  - id: bot-management-for-a-zone-update-config
    intent: Update a zone's Bot Management config
    question: How do I turn on Super Bot Fight Mode for a zone?
  phrasing_ops: 2
  slug: cloudflare-bot-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Botnet Threat Feed API from Cloudflare — 4 operation(s) for botnet threat feed.
  name: Cloudflare Botnet Threat Feed API
  phrasing_intents:
  - id: botnet-threat-feed-get-day-report
    intent: Get a daily botnet threat report for an ASN
    question: What botnet activity has been seen from my ASN on a specific day?
  - id: botnet-threat-feed-get-full-report
    intent: Get the full botnet threat report for an ASN
    question: How much botnet threat data is stored for my ASN?
  - id: botnet-threat-feed-list-asn
    intent: List ASNs registered for the botnet feed
    question: Which Autonomous Systems am I registered for the botnet threat feed?
  - id: botnet-threat-feed-delete-asn
    intent: Remove an ASN from the botnet feed
    question: How do I stop tracking a botnet threat feed for an ASN?
  phrasing_ops: 4
  slug: cloudflare-botnet-threat-feed-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Brand Protection API from Cloudflare — 40 operation(s) for brand protection.
  name: Cloudflare Brand Protection API
  phrasing_intents:
  - id: get_DomainMatchList
    intent: List domain matches for a brand query
    question: Which domains match my brand protection queries?
  - id: post_BulkDismissMatches
    intent: Dismiss or undismiss multiple domain matches
    question: How do I dismiss several brand protection domain matches in a single request?
  - id: get_GetDomainQueries
    intent: List saved domain protection queries
    question: What domain protection queries are saved in my account?
  - id: post_InsertDomainQuery
    intent: Save a domain protection query
    question: How do I save a new brand protection query that matches domains by string?
  - id: delete_DeleteDomainQuery
    intent: Delete a domain protection query
    question: How do I delete a saved brand protection domain query?
  - id: patch_UpdateDomainQuery
    intent: Update a domain protection query
    question: Can I change the string matches on an existing domain query?
  - id: post_DomainTrial
    intent: Scan domains for brand impersonation
    question: Can AI scan all domains for phishing or impersonation of a brand?
  - id: post_LetterGenerate
    intent: Generate a takedown letter
    question: How do I generate a takedown letter from a template?
  phrasing_ops: 56
  slug: cloudflare-brand-protection-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The brapi API from Cloudflare — 26 operation(s) for brapi.
  name: Cloudflare Brapi API
  phrasing_intents:
  - id: brapi-post_AccessibilityTree-browser-rendering-deprecated
    intent: Get the accessibility tree of a rendered page
    question: How do I get the accessibility tree of a page rendered through browser rendering?
  - id: brapi-post_Content-browser-rendering-deprecated
    intent: Get the rendered HTML content of a page
    question: How do I fetch the rendered HTML of a URL through browser rendering?
  - id: brapi-post_Crawl-browser-rendering-deprecated
    intent: Start a website crawl job
    question: How do I start a crawl of a website and all its child pages?
  - id: brapi-delete_CancelCrawl-browser-rendering-deprecated
    intent: Cancel a crawl job
    question: How do I stop a crawl job that is still running?
  - id: brapi-get_CrawlResult-browser-rendering-deprecated
    intent: Get the result of a crawl job
    question: What did a crawl job find for each URL?
  - id: brapi-post_DevtoolsAcquire-browser-rendering-deprecated
    intent: Get a browser session ID for debugging
    question: How do I get a browser session ID to debug a page?
  - id: brapi-delete_DevtoolsBrowserDelete-browser-rendering-deprecated
    intent: Close a browser debugging session
    question: How do I close a browser session I opened for debugging?
  - id: brapi-get_DevtoolsJson-browser-rendering-deprecated
    intent: List targets in a browser session
    question: Which tabs and pages are open in my browser session?
  phrasing_ops: 27
  slug: cloudflare-brapi-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Browser Extension Config API from Cloudflare — 2 operation(s) for browser extension config.
  name: Cloudflare Browser Extension Config API
  phrasing_intents:
  - id: accounts-browser-extension-config-delete
    intent: Delete the browser extension config
    question: How do I remove the browser extension configuration from an account?
  - id: accounts-browser-extension-config-get
    intent: Get the browser extension config
    question: What browser extension configuration is set for my account?
  - id: accounts-browser-extension-config-post
    intent: Create the browser extension config
    question: How do I create a browser extension configuration for an account?
  - id: accounts-browser-extension-config-put
    intent: Replace the browser extension config
    question: How do I overwrite the browser extension configuration for an account?
  - id: accounts-browser-extension-config-extension-events-search
    intent: Search browser extension event logs
    question: What events have happened in the browser extension for my account?
  phrasing_ops: 5
  slug: cloudflare-browser-extension-config-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Browser Extension Inventories API from Cloudflare — 2 operation(s) for browser extension inventories.
  name: Cloudflare Browser Extension Inventories API
  phrasing_intents:
  - id: accounts-browser-extension-inventories-list
    intent: List browser extension inventories
    question: Which browser extension devices are installed in my account?
  - id: accounts-browser-extension-inventories-get
    intent: Get a browser extension inventory
    question: What extensions are installed on one browser extension device?
  phrasing_ops: 2
  slug: cloudflare-browser-extension-inventories-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Build Tokens API from Cloudflare — 2 operation(s) for build tokens.
  name: Cloudflare Build Tokens API
  phrasing_intents:
  - id: listBuildTokens
    intent: List build tokens
    question: Which build tokens are stored for my account?
  - id: createBuildToken
    intent: Create a build token
    question: How do I add a new build authentication token?
  - id: deleteBuildToken
    intent: Delete a build token
    question: Can I remove a stored build token?
  phrasing_ops: 3
  slug: cloudflare-build-tokens-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Builds API from Cloudflare — 5 operation(s) for builds.
  name: Cloudflare Builds API
  phrasing_intents:
  - id: getBuildsByVersionIds
    intent: Get builds for Worker versions
    question: Which builds were created for my Worker versions?
  - id: getLatestBuildsByScripts
    intent: Get the latest builds for worker scripts
    question: What is the most recent build for each of my worker scripts?
  - id: getBuildByUuid
    intent: Get a Workers build
    question: What is the outcome and timestamps of a specific build?
  - id: cancelBuildByUuid
    intent: Cancel a queued or running build
    question: Can I stop a build that is still queued or running?
  - id: getBuildLogs
    intent: Get the logs for a build
    question: What did my build log say while it ran?
  phrasing_ops: 5
  slug: cloudflare-builds-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cache Reserve Clear API from Cloudflare — 1 operation(s) for cache reserve clear.
  name: Cloudflare Cache Reserve Clear API
  phrasing_intents:
  - id: smart-shield-settings-get-cache-reserve-clear
    intent: Check the cache reserve clear status
    question: Has the cache reserve clear finished for my zone?
  - id: smart-shield-settings-start-cache-reserve-clear
    intent: Clear the cache reserve
    question: How do I clear the cache reserve on a zone?
  phrasing_ops: 2
  slug: cloudflare-cache-reserve-clear-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Catalog Sync API from Cloudflare — 4 operation(s) for catalog sync.
  name: Cloudflare Catalog Sync API
  phrasing_intents:
  - id: catalog-syncs-list
    intent: List catalog syncs
    question: Which catalog syncs exist for my account?
  - id: catalog-syncs-create
    intent: Create a catalog sync
    question: How do I keep my resources in sync with a catalog?
  - id: catalog-syncs-prebuilt-policies-list
    intent: List prebuilt catalog sync policies
    question: What prebuilt policies can I use for a catalog sync?
  - id: catalog-syncs-delete
    intent: Delete a catalog sync
    question: How do I delete a catalog sync?
  - id: catalog-syncs-read
    intent: Read a catalog sync
    question: What destination and update mode does a catalog sync use?
  - id: catalog-syncs-patch
    intent: Patch a catalog sync
    question: Can I change just the name or description of a catalog sync?
  - id: catalog-syncs-update
    intent: Replace a catalog sync
    question: How do I overwrite a catalog sync's policy and update mode?
  - id: catalog-syncs-refresh
    intent: Run a catalog sync now
    question: How do I force a catalog sync to run against the latest resource catalog?
  phrasing_ops: 8
  slug: cloudflare-catalog-sync-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Category API from Cloudflare — 7 operation(s) for category.
  name: Cloudflare Category API
  phrasing_intents:
  - id: get_CategoryList
    intent: List threat event categories across datasets
    question: Which threat event categories are configured for classifying threat events?
  - id: get_CategoryListComplete
    intent: List all threat event categories
    question: What is the full catalog of threat event categories?
  - id: post_CategoryCreate
    intent: Create a threat event category
    question: How do I add a new category for organizing threat events?
  - id: delete_LegacyCategoryDelete
    intent: Delete a deprecated threat event category
    question: How do I delete a threat event category with the older endpoint?
  - id: get_LegacyCategoryRead
    intent: Read a deprecated threat event category
    question: How do I read a threat event category with the older endpoint?
  - id: patch_LegacyCategoryUpdate
    intent: Rename a Cloud Force One event category
    question: How do I change the name of a Cloud Force One event category?
  - id: post_LegacyCategoryUpdate
    intent: Update a deprecated threat event category
    question: How do I update a threat event category with the older endpoint?
  - id: delete_CategoryDelete
    intent: Delete a threat event category
    question: How do I remove a threat event category?
  phrasing_ops: 13
  slug: cloudflare-category-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Certificate Packs API from Cloudflare — 4 operation(s) for certificate packs.
  name: Cloudflare Certificate Packs API
  phrasing_intents:
  - id: certificate-packs-list-certificate-packs
    intent: List active certificate packs
    question: Which certificate packs are active on my zone?
  - id: certificate-packs-order-advanced-certificate-manager-certificate-pack
    intent: Order an advanced certificate pack
    question: How do I order an advanced certificate pack for a zone?
  - id: certificate-packs-get-certificate-pack-quotas
    intent: Get certificate pack quotas
    question: What are my certificate pack quotas for a zone?
  - id: certificate-packs-delete-advanced-certificate-manager-certificate-pack
    intent: Delete an advanced certificate pack
    question: How do I delete an advanced certificate pack?
  - id: certificate-packs-get-certificate-pack
    intent: Get a certificate pack
    question: What is the status of one of my certificate packs?
  - id: certificate-packs-restart-validation-for-advanced-certificate-manager-certificate-pack
    intent: Restart validation or add branding to a pack
    question: How do I restart validation on a certificate pack that timed out?
  phrasing_ops: 6
  slug: cloudflare-certificate-packs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Changelog API from Cloudflare — 1 operation(s) for changelog.
  name: Cloudflare Changelog API
  phrasing_intents:
  - id: flagship_get_flag_changelog
    intent: List a flag's audit history
    question: Who changed a Flagship flag and when?
  phrasing_ops: 1
  slug: cloudflare-changelog-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Client-Side Security API from Cloudflare — 9 operation(s) for client-side security.
  name: Cloudflare Client-Side Security API
  phrasing_intents:
  - id: page-shield-get-settings
    intent: Get client-side security settings
    question: Is client-side security enabled on my zone?
  - id: page-shield-update-settings
    intent: Update client-side security settings
    question: How do I turn client-side security on for a zone?
  - id: page-shield-list-connections
    intent: List outbound connections detected on pages
    question: Which outbound connections are my webpages making?
  - id: page-shield-get-connection
    intent: Get one detected connection
    question: What exactly did Page Shield detect for a single connection?
  - id: page-shield-list-cookies
    intent: List cookies detected on pages
    question: Which cookies are my webpages setting?
  - id: page-shield-get-cookie
    intent: Get one detected cookie
    question: What are the details of a single cookie Page Shield detected?
  - id: page-shield-list-policies
    intent: List content security rules
    question: What client-side security policies are configured for my zone?
  - id: page-shield-create-policy
    intent: Create a content security rule
    question: How do I block a script that matches a firewall expression?
  phrasing_ops: 13
  slug: cloudflare-client-side-security-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Client Versions API from Cloudflare — 2 operation(s) for client versions.
  name: Cloudflare Client Versions API
  phrasing_intents:
  - id: list-client-versions
    intent: List WARP client versions for a target environment
    question: Which WARP client versions are available for Windows on the beta track?
  - id: list-client-target-environments
    intent: List target environments for WARP client versions
    question: Which target environments are available for WARP client versions?
  phrasing_ops: 2
  slug: cloudflare-client-versions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cloud Integrations API from Cloudflare — 5 operation(s) for cloud integrations.
  name: Cloudflare Cloud Integrations API
  phrasing_intents:
  - id: providers-list
    intent: List cloud integrations
    question: Which cloud integrations are set up for my account?
  - id: providers-create
    intent: Create a cloud integration
    question: How do I connect my AWS account to Magic Transit?
  - id: providers-discover-all
    intent: Run discovery across all cloud integrations
    question: Can Magic Transit scan every cloud integration in my account at once?
  - id: providers-delete
    intent: Delete a cloud integration
    question: How do I disconnect a cloud integration from Magic Transit?
  - id: providers-read
    intent: Read a cloud integration
    question: What cloud type and status does a specific cloud integration have?
  - id: providers-patch
    intent: Patch a cloud integration's settings
    question: Can I change just the friendly name of a cloud integration?
  - id: providers-update
    intent: Replace a cloud integration's settings
    question: How do I change the AWS ARN on a cloud integration?
  - id: providers-discover
    intent: Run discovery on one cloud integration
    question: How do I refresh the resources Magic Transit sees for one cloud integration?
  phrasing_ops: 9
  slug: cloudflare-cloud-integrations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Cloudflare Images API from Cloudflare — 8 operation(s) for cloudflare images.
  name: Cloudflare Cloudflare Images API
  phrasing_intents:
  - id: cloudflare-images-list-images
    intent: List images in an account (v1)
    question: How do I list the images stored in my account with the older v1 endpoint?
  - id: cloudflare-images-upload-an-image-via-url
    intent: Upload an image to an account
    question: How do I upload an image to Cloudflare Images from a URL?
  - id: cloudflare-images-create-authenticated-direct-upload-url-v-1
    intent: Create a direct upload URL (v1)
    question: How can a web app upload images without an API key?
  - id: cloudflare-images-images-usage-statistics
    intent: Get image storage usage
    question: How much storage is my account using for images?
  - id: cloudflare-images-delete-image
    intent: Delete an image
    question: How do I delete an image from my account?
  - id: cloudflare-images-image-details
    intent: Get an image's details
    question: What are the details of a specific image?
  - id: cloudflare-images-update-image
    intent: Update an image's metadata or access
    question: How do I change the creator or metadata of an image?
  - id: cloudflare-images-base-image
    intent: Download an image
    question: How do I download an image from Cloudflare Images?
  phrasing_ops: 11
  slug: cloudflare-cloudflare-images-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cloudflare Images Keys API from Cloudflare — 2 operation(s) for cloudflare images keys.
  name: Cloudflare Cloudflare Images Keys API
  phrasing_intents:
  - id: cloudflare-images-keys-list-signing-keys
    intent: List image signing keys
    question: Which signing keys are set up for my Cloudflare Images account?
  - id: cloudflare-images-keys-delete-signing-key
    intent: Delete an image signing key
    question: How do I remove an image signing key?
  - id: cloudflare-images-keys-add-signing-key
    intent: Create an image signing key
    question: How do I add a new signing key for Cloudflare Images?
  phrasing_ops: 3
  slug: cloudflare-cloudflare-images-keys-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Cloudflare Images Sourcing Kit API from Cloudflare — 10 operation(s) for cloudflare images sourcing kit.
  name: Cloudflare Cloudflare Images Sourcing Kit API
  phrasing_intents:
  - id: cloudflare-images-sourcingkit-list-migrations
    intent: List image sourcing kit migrations
    question: Which image imports have I set up for Cloudflare Images?
  - id: cloudflare-images-sourcingkit-create-migration
    intent: Start an image import from a source
    question: How do I import images from my S3 bucket into Cloudflare Images?
  - id: cloudflare-images-sourcingkit-delete-migration
    intent: Delete an image import
    question: Can I delete an import that failed or was aborted?
  - id: cloudflare-images-sourcingkit-get-migration
    intent: Get an image import's status
    question: Has my image import finished yet?
  - id: cloudflare-images-sourcingkit-get-migration-progress
    intent: Get an import's progress
    question: How many images has my import processed so far?
  - id: cloudflare-images-sourcingkit-abort-migration
    intent: Abort a running image import
    question: Can I stop an import that is still running?
  - id: cloudflare-images-sourcingkit-start-migration
    intent: Start a pending image import
    question: How do I kick off an import that is still pending?
  - id: cloudflare-images-sourcingkit-list-migration-logs
    intent: List logs for an image import
    question: What errors did my image import hit?
  phrasing_ops: 15
  slug: cloudflare-cloudflare-images-sourcing-kit-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Cloudflare Images Variants API from Cloudflare — 3 operation(s) for cloudflare images variants.
  name: Cloudflare Cloudflare Images Variants API
  phrasing_intents:
  - id: cloudflare-images-variants-list-variants
    intent: List image variants
    question: Which image variants are defined for my account?
  - id: cloudflare-images-variants-create-a-variant
    intent: Create an image variant
    question: How do I resize images for different screen sizes?
  - id: cloudflare-images-variants-delete-a-variant
    intent: Delete an image variant
    question: Does deleting an image variant purge its cached images?
  - id: cloudflare-images-variants-variant-details
    intent: Get an image variant
    question: What resize options does a particular variant use?
  - id: cloudflare-images-variants-update-a-variant
    intent: Update an image variant
    question: Can I change the resize options of an existing variant?
  - id: cloudflare-images-variants-variant-details-flat
    intent: Get an image variant with flat properties
    question: Is there a flat version of an image variant's details?
  phrasing_ops: 6
  slug: cloudflare-cloudflare-images-variants-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Cloudflare IPs API from Cloudflare — 1 operation(s) for cloudflare ips.
  name: Cloudflare Cloudflare IPs API
  phrasing_intents:
  - id: cloudflare-ips-cloudflare-ip-details
    intent: Get Cloudflare or JD Cloud IPs
    question: Which IP ranges does Cloudflare use?
  phrasing_ops: 1
  slug: cloudflare-cloudflare-ips-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 4
  description: The Cloudflare Tunnel API from Cloudflare — 13 operation(s) for cloudflare tunnel.
  name: Cloudflare Cloudflare Tunnel API
  phrasing_intents:
  - id: cloudflare-tunnel-list-cloudflare-tunnels
    intent: List Cloudflare Tunnels
    question: Which Cloudflare Tunnels are running in my account?
  - id: cloudflare-tunnel-create-a-cloudflare-tunnel
    intent: Create a Cloudflare Tunnel
    question: How do I create a new Cloudflare Tunnel?
  - id: cloudflare-tunnel-delete-a-cloudflare-tunnel
    intent: Delete a Cloudflare Tunnel
    question: How do I permanently delete a Cloudflare Tunnel?
  - id: cloudflare-tunnel-get-a-cloudflare-tunnel
    intent: Get a Cloudflare Tunnel
    question: What are the details of one Cloudflare Tunnel?
  - id: cloudflare-tunnel-update-a-cloudflare-tunnel
    intent: Rename or rotate a Cloudflare Tunnel secret
    question: How do I rename a Cloudflare Tunnel?
  - id: cloudflare-tunnel-clean-up-cloudflare-tunnel-connections
    intent: Remove a connector from a Cloudflare Tunnel
    question: How do I disconnect one device from a Cloudflare Tunnel?
  - id: cloudflare-tunnel-list-cloudflare-tunnel-connections
    intent: List connections to a Cloudflare Tunnel
    question: Which devices are connected to my Cloudflare Tunnel?
  - id: cloudflare-tunnel-get-cloudflare-tunnel-connector
    intent: Get a Cloudflare Tunnel connector
    question: What version and location is a specific Cloudflare Tunnel connector running?
  phrasing_ops: 20
  slug: cloudflare-cloudflare-tunnel-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Cloudflare Tunnel Configuration API from Cloudflare — 2 operation(s) for cloudflare tunnel configuration.
  name: Cloudflare Cloudflare Tunnel Configuration API
  phrasing_intents:
  - id: cloudflare-tunnel-configuration-get-configuration
    intent: Get a Cloudflare Tunnel's configuration
    question: What ingress rules and origin settings does my Cloudflare Tunnel use?
  - id: cloudflare-tunnel-configuration-put-configuration
    intent: Replace a Cloudflare Tunnel's configuration
    question: How do I change the ingress rules of a remotely managed tunnel?
  - id: cloudflare-tunnel-configuration-get-warp-connector-configuration
    intent: Get a Mesh node's high-availability configuration
    question: What high-availability settings does my Mesh node have?
  - id: cloudflare-tunnel-configuration-update-warp-connector-configuration
    intent: Set a Mesh node's high-availability mode
    question: How do I enable high availability for a Mesh node?
  phrasing_ops: 4
  slug: cloudflare-cloudflare-tunnel-configuration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The CNIs API from Cloudflare — 2 operation(s) for cnis.
  name: Cloudflare CNIs API
  phrasing_intents:
  - id: list_cnis
    intent: List Cloud Network Interconnects
    question: Which Cloud Network Interconnects are configured on my account?
  - id: create_cni
    intent: Request a Cloud Network Interconnect
    question: How do I get a dedicated private link to Cloudflare?
  - id: delete_cni
    intent: Delete a Cloud Network Interconnect
    question: How do I permanently remove a CNI?
  - id: get_cni
    intent: Get a Cloud Network Interconnect
    question: What are the connection status and parameters of one CNI?
  - id: update_cni
    intent: Update a Cloud Network Interconnect
    question: Can I change the customer IP on an existing CNI?
  phrasing_ops: 5
  slug: cloudflare-cnis-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Collections API from Cloudflare — 7 operation(s) for collections.
  name: Cloudflare Collections API
  phrasing_intents:
  - id: get_CollectionList
    intent: List collections in an account
    question: Which collections exist in my CloudForce One account?
  - id: post_CollectionCreate
    intent: Create a collection from a file
    question: How do I create a collection from a CSV or JSON file?
  - id: delete_CollectionDelete
    intent: Delete a collection and its items
    question: How do I delete a collection and all of its items?
  - id: get_CollectionGet
    intent: Get a collection's schema and metadata
    question: What schema does a collection have, and what metadata is attached?
  - id: patch_CollectionUpdate
    intent: Rename a collection or update its metadata
    question: Can I rename a collection after creating it?
  - id: post_ColumnAdd
    intent: Add a column to a collection
    question: How do I add a new column to an existing collection?
  - id: delete_ColumnDelete
    intent: Delete a column from a collection
    question: How do I remove a column from a collection's schema?
  - id: patch_ColumnUpdate
    intent: Rename, reorder or change a column's type
    question: Can I change a column's type after the collection is created?
  phrasing_ops: 13
  slug: cloudflare-collections-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Collections - Items API from Cloudflare — 2 operation(s) for collections - items.
  name: Cloudflare Collections - Items API
  phrasing_intents:
  - id: post_ItemCreate
    intent: Create items in a CloudForce One collection
    question: How do I add a new record to a CloudForce One collection?
  - id: post_ItemSearch
    intent: Search items in a CloudForce One collection
    question: Can I search CloudForce One items with advanced filters?
  phrasing_ops: 2
  slug: cloudflare-collections-items-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Communication Preferences API from Cloudflare — 1 operation(s) for communication preferences.
  name: Cloudflare Communication Preferences API
  phrasing_intents:
  - id: user-communication-preferences-get
    intent: Get my communication preferences
    question: Am I opted in to marketing emails?
  - id: user-communication-preferences-update
    intent: Update my communication preferences
    question: How do I opt out of marketing emails?
  phrasing_ops: 2
  slug: cloudflare-communication-preferences-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Connectivity Services API from Cloudflare — 2 operation(s) for connectivity services.
  name: Cloudflare Connectivity Services API
  phrasing_intents:
  - id: connectivity-services-list
    intent: List VPC connectivity services
    question: Which VPC connectivity services exist in my Workers account?
  - id: connectivity-services-post
    intent: Create a VPC connectivity service
    question: How do I create a new VPC connectivity service for my Workers account?
  - id: connectivity-services-delete
    intent: Delete a VPC connectivity service
    question: How do I remove a VPC connectivity service from my account?
  - id: connectivity-services-get
    intent: Get a VPC connectivity service
    question: What are the settings of one VPC connectivity service?
  - id: connectivity-services-put
    intent: Update a VPC connectivity service
    question: How do I change the settings of an existing VPC connectivity service?
  phrasing_ops: 5
  slug: cloudflare-connectivity-services-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Container Images API from Cloudflare — 1 operation(s) for container images.
  name: Cloudflare Container Images API
  phrasing_intents:
  - id: prepareContainerImage
    intent: Prepare a managed container image for the network
    question: How do I get a container image ready to run on Cloudflare's network?
  phrasing_ops: 1
  slug: cloudflare-container-images-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Container Instances API from Cloudflare — 3 operation(s) for container instances.
  name: Cloudflare Container Instances API
  phrasing_intents:
  - id: listContainerInstances
    intent: List container instances (deprecated)
    question: How do I list the instances of a container application with the older endpoint?
  - id: listContainerInstances_v2
    intent: List container instances
    question: Which endpoint returns the current list of container instances for an application?
  - id: getContainerInstance
    intent: Get a container instance
    question: How do I look up one container instance by its ID?
  phrasing_ops: 3
  slug: cloudflare-container-instances-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The content API from Cloudflare — 1 operation(s) for content.
  name: Cloudflare Content API
  phrasing_intents:
  - id: ListContentAssets
    intent: List data content findings
    question: Which data content findings did my DLP profile identify?
  phrasing_ops: 1
  slug: cloudflare-content-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Content Scanning API from Cloudflare — 5 operation(s) for content scanning.
  name: Cloudflare Content Scanning API
  phrasing_intents:
  - id: waf-content-scanning-disable
    intent: Disable content scanning on a zone
    question: How do I stop Cloudflare from scanning content uploaded to my zone?
  - id: waf-content-scanning-enable
    intent: Enable content scanning on a zone
    question: How do I turn on malware scanning of content uploaded to my zone?
  - id: waf-content-scanning-list-custom-scan-expressions
    intent: List custom content scan expressions
    question: Which custom expressions does my zone use to find content for scanning?
  - id: waf-content-scanning-add-custom-scan-expressions
    intent: Add custom content scan expressions
    question: How do I teach the scanner to find content in a JSON body that's Base64-encoded?
  - id: waf-content-scanning-delete-custom-scan-expressions
    intent: Delete a custom content scan expression
    question: How do I remove a content scan expression from a zone?
  - id: waf-content-scanning-update-custom-scan-expression
    intent: Update a custom content scan expression
    question: How do I change the content extraction expression a zone uses?
  - id: waf-content-scanning-get-status
    intent: Get content scanning status for a zone
    question: Is content scanning enabled on my zone right now?
  - id: waf-content-scanning-update-settings
    intent: Enable or disable content scanning for a zone
    question: Can I set content scanning to enabled or disabled in one call instead of calling enable and disable?
  phrasing_ops: 8
  slug: cloudflare-content-scanning-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Country API from Cloudflare — 1 operation(s) for country.
  name: Cloudflare Country API
  phrasing_intents:
  - id: get_CountryRead
    intent: List countries in Cloudforce One threat data
    question: Which countries are referenced in Cloudforce One threat intelligence?
  phrasing_ops: 1
  slug: cloudflare-country-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Credential Management API from Cloudflare — 4 operation(s) for credential management.
  name: Cloudflare Credential Management API
  phrasing_intents:
  - id: basin-store-credentials
    intent: Store credentials for a Basin catalog
    question: How do I store credentials for a Basin catalog so it can access R2?
  - id: basin-get-credential-status
    intent: Check credentials for a Basin catalog
    question: Are the credentials configured for my Basin catalog valid?
  - id: store-credentials
    intent: Store credentials for an R2 catalog
    question: How do I store credentials for an R2 catalog?
  - id: get-credential-status
    intent: Check credentials for an R2 catalog
    question: Are the credentials configured for my R2 catalog valid?
  phrasing_ops: 4
  slug: cloudflare-credential-management-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Credential Sets API from Cloudflare — 2 operation(s) for credential sets.
  name: Cloudflare Credential Sets API
  phrasing_intents:
  - id: list-credential-sets
    intent: List credential sets for a vulnerability scanner
    question: Which credential sets are saved for my account's vulnerability scanner?
  - id: create-credential-set
    intent: Create a credential set
    question: How do I add a new credential set for my vulnerability scanner?
  - id: delete-credential-set
    intent: Delete a credential set
    question: How do I remove a credential set and its credentials?
  - id: get-credential-set
    intent: Get a credential set
    question: What credentials are stored in a particular credential set?
  - id: edit-credential-set
    intent: Rename a credential set
    question: Can I rename a credential set without touching its credentials?
  - id: update-credential-set
    intent: Replace a credential set
    question: How do I overwrite a credential set with a new name?
  phrasing_ops: 6
  slug: cloudflare-credential-sets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Credentials API from Cloudflare — 2 operation(s) for credentials.
  name: Cloudflare Credentials API
  phrasing_intents:
  - id: list-credentials
    intent: List credentials in a credential set
    question: Which credentials are stored in a credential set for my vulnerability scanner?
  - id: create-credential
    intent: Add a credential to a credential set
    question: How do I add a new API key or session token to a credential set?
  - id: delete-credential
    intent: Delete a credential from a credential set
    question: How do I remove a credential from a credential set?
  - id: get-credential
    intent: Get a credential from a credential set
    question: What value is stored for one credential in a credential set?
  - id: edit-credential
    intent: Edit a credential in a credential set
    question: Can I rotate just the value of a credential without touching the rest?
  - id: update-credential
    intent: Replace a credential in a credential set
    question: How do I overwrite a credential's value in a credential set?
  phrasing_ops: 6
  slug: cloudflare-credentials-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The CSAM Scanner Settings API from Cloudflare — 1 operation(s) for csam scanner settings.
  name: Cloudflare CSAM Scanner Settings API
  phrasing_intents:
  - id: csam-scanner-get-setting
    intent: Get the CSAM Scanner setting
    question: Is CSAM scanning enabled on my zone?
  - id: csam-scanner-update-setting
    intent: Enable or disable CSAM scanning
    question: How do I turn on child sexual abuse material scanning for a zone?
  phrasing_ops: 2
  slug: cloudflare-csam-scanner-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The CT Alerting API from Cloudflare — 1 operation(s) for ct alerting.
  name: Cloudflare CT Alerting API
  phrasing_intents:
  - id: ct-alerting-get-subscription
    intent: Get Certificate Transparency alert settings
    question: Is Certificate Transparency monitoring turned on for my zone?
  - id: ct-alerting-update-subscription
    intent: Turn Certificate Transparency alerts on or off
    question: How do I get email alerts when certificates are issued for my domain?
  phrasing_ops: 2
  slug: cloudflare-ct-alerting-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Custom assets for a zone API from Cloudflare — 2 operation(s) for custom assets for a zone.
  name: Cloudflare Custom assets for a zone API
  phrasing_intents:
  - id: custom-assets-for-a-zone-list-custom-assets
    intent: List custom assets for a zone
    question: Which custom assets are uploaded to my zone?
  - id: custom-assets-for-a-zone-create-a-custom-asset
    intent: Create a custom asset for a zone
    question: How do I upload a custom asset to a zone?
  - id: custom-assets-for-a-zone-delete-a-custom-asset
    intent: Delete a custom asset from a zone
    question: How do I remove a custom asset from a zone?
  - id: custom-assets-for-a-zone-get-a-custom-asset
    intent: Get a custom asset for a zone
    question: Where is a particular custom asset fetching its content from?
  - id: custom-assets-for-a-zone-update-a-custom-asset
    intent: Update a custom asset for a zone
    question: How do I change where a custom asset is fetched from?
  phrasing_ops: 5
  slug: cloudflare-custom-assets-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Custom assets for an account API from Cloudflare — 2 operation(s) for custom assets for an account.
  name: Cloudflare Custom assets for an account API
  phrasing_intents:
  - id: custom-assets-for-an-account-list-custom-assets
    intent: List custom assets on an account
    question: Which custom assets are uploaded to my account?
  - id: custom-assets-for-an-account-create-a-custom-asset
    intent: Upload a custom asset to an account
    question: How do I upload a custom asset to an account?
  - id: custom-assets-for-an-account-delete-a-custom-asset
    intent: Delete a custom asset
    question: How do I remove a custom asset from an account?
  - id: custom-assets-for-an-account-get-a-custom-asset
    intent: Get a custom asset
    question: What URL does a custom asset fetch from?
  - id: custom-assets-for-an-account-update-a-custom-asset
    intent: Update a custom asset
    question: How do I change the URL a custom asset fetches from?
  phrasing_ops: 5
  slug: cloudflare-custom-assets-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Custom CSRs for a Zone API from Cloudflare — 2 operation(s) for custom csrs for a zone.
  name: Cloudflare Custom CSRs for a Zone API
  phrasing_intents:
  - id: custom-csrs-for-a-zone-list-custom-csrs
    intent: List a zone's custom CSRs
    question: Which custom Certificate Signing Requests have I uploaded for a zone?
  - id: custom-csrs-for-a-zone-create-custom-csr
    intent: Generate a custom CSR for a zone
    question: How do I generate a custom CSR so I can get a signed certificate from a CA?
  - id: custom-csrs-for-a-zone-delete-custom-csr
    intent: Delete a custom CSR
    question: How do I delete a custom CSR and its private key?
  - id: custom-csrs-for-a-zone-custom-csr-details
    intent: Get a custom CSR's details
    question: What details are stored for one of my custom CSRs?
  phrasing_ops: 4
  slug: cloudflare-custom-csrs-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Custom CSRs for an Account API from Cloudflare — 2 operation(s) for custom csrs for an account.
  name: Cloudflare Custom CSRs for an Account API
  phrasing_intents:
  - id: custom-csrs-for-an-account-list-custom-csrs
    intent: List custom Certificate Signing Requests
    question: Which custom CSRs have I uploaded for my account?
  - id: custom-csrs-for-an-account-create-custom-csr
    intent: Generate a custom CSR
    question: How do I generate a custom Certificate Signing Request for a domain?
  - id: custom-csrs-for-an-account-delete-custom-csr
    intent: Delete a custom CSR
    question: How do I delete a custom Certificate Signing Request and its private key?
  - id: custom-csrs-for-an-account-custom-csr-details
    intent: Get a custom CSR's details
    question: What details are stored for one of my custom CSRs?
  phrasing_ops: 4
  slug: cloudflare-custom-csrs-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Custom Hostname Fallback Origin for a Zone API from Cloudflare — 1 operation(s) for custom hostname fallback origin for a zone.
  name: Cloudflare Custom Hostname Fallback Origin for a Zone API
  phrasing_intents:
  - id: custom-hostname-fallback-origin-for-a-zone-delete-fallback-origin-for-custom-hostnames
    intent: Remove the custom hostname fallback origin
    question: How do I stop custom hostname traffic from falling back to an origin?
  - id: custom-hostname-fallback-origin-for-a-zone-get-fallback-origin-for-custom-hostnames
    intent: Get the custom hostname fallback origin
    question: Which origin does my custom hostname traffic fall back to when host-specific origins fail?
  - id: custom-hostname-fallback-origin-for-a-zone-update-fallback-origin-for-custom-hostnames
    intent: Set the custom hostname fallback origin
    question: How do I change the origin that custom hostname traffic falls back to?
  phrasing_ops: 3
  slug: cloudflare-custom-hostname-fallback-origin-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Custom Hostname for a Zone API from Cloudflare — 4 operation(s) for custom hostname for a zone.
  name: Cloudflare Custom Hostname for a Zone API
  phrasing_intents:
  - id: custom-hostname-for-a-zone-list-custom-hostnames
    intent: List custom hostnames for a zone
    question: Which custom hostnames are set up on my zone?
  - id: custom-hostname-for-a-zone-create-custom-hostname
    intent: Add a custom hostname and request an SSL certificate
    question: How do I point a custom hostname at my origin and get an SSL certificate?
  - id: custom-hostname-for-a-zone-get-custom-hostname-quota
    intent: Check custom hostname quota usage
    question: How many custom hostnames am I using versus my quota?
  - id: custom-hostname-for-a-zone-delete-custom-hostname-(-and-any-issued-ssl-certificates)
    intent: Delete a custom hostname and its SSL certificates
    question: How do I remove a custom hostname and revoke its SSL certificate?
  - id: custom-hostname-for-a-zone-custom-hostname-details
    intent: Get details of one custom hostname
    question: What is the SSL certificate status of a specific custom hostname?
  - id: custom-hostname-for-a-zone-edit-custom-hostname
    intent: Edit a custom hostname's SSL settings
    question: How do I change the SSL configuration of an existing custom hostname?
  - id: custom-hostname-for-a-zone-delete_single_certificate_and_key_in_a_custom_hostname
    intent: Delete one certificate from a custom hostname's bundle
    question: How do I remove a single certificate from a bundled certificate pack on a custom hostname?
  - id: custom-hostname-for-a-zone-edit-custom-certificate-custom-hostname
    intent: Replace a custom certificate in a custom hostname
    question: How do I upload a new custom certificate to a custom hostname?
  phrasing_ops: 8
  slug: cloudflare-custom-hostname-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Custom Indicator Feeds API from Cloudflare — 10 operation(s) for custom indicator feeds.
  name: Cloudflare Custom Indicator Feeds API
  phrasing_intents:
  - id: custom-indicator-feeds-get-indicator-feeds
    intent: List custom threat indicator feeds
    question: Which custom threat indicator feeds have I created?
  - id: custom-indicator-feeds-create-indicator-feeds
    intent: Create a custom threat indicator feed
    question: How do I share threat intelligence as a custom indicator feed?
  - id: custom-indicator-feeds-add-permission
    intent: Grant access to an indicator feed
    question: How do I share an indicator feed with another account?
  - id: custom-indicator-feeds-create-provider
    intent: Create an indicator feed provider
    question: How do I set up my account as a provider of indicator feeds?
  - id: custom-indicator-feeds-remove-permission
    intent: Revoke access to an indicator feed
    question: How do I stop sharing an indicator feed with another account?
  - id: custom-indicator-feeds-view-permissions
    intent: List indicator feed access permissions
    question: Who currently has access to my indicator feeds?
  - id: custom-indicator-feeds-get-indicator-feed-metadata
    intent: Get an indicator feed's details
    question: What name and description does a specific indicator feed have?
  - id: custom-indicator-feeds-update-indicator-feed-metadata
    intent: Update an indicator feed's details
    question: How do I rename an indicator feed?
  phrasing_ops: 12
  slug: cloudflare-custom-indicator-feeds-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Custom Nameserver Sets for an Account API from Cloudflare — 2 operation(s) for custom nameserver sets for an account.
  name: Cloudflare Custom Nameserver Sets for an Account API
  phrasing_intents:
  - id: dns-settings-for-an-account-list-custom-nameserver-sets
    intent: List custom nameserver sets
    question: What custom nameserver sets exist on my account?
  - id: dns-settings-for-an-account-create-custom-nameserver-set
    intent: Create a custom nameserver set
    question: How do I create a custom nameserver set for my account?
  - id: dns-settings-for-an-account-delete-custom-nameserver-set
    intent: Delete a custom nameserver set
    question: Can I delete a custom nameserver set that is still assigned to zones?
  - id: dns-settings-for-an-account-get-custom-nameserver-set
    intent: Get a custom nameserver set
    question: What nameservers are in a custom nameserver set?
  phrasing_ops: 4
  slug: cloudflare-custom-nameserver-sets-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Custom Origin Trust Store API from Cloudflare — 2 operation(s) for custom origin trust store.
  name: Cloudflare Custom Origin Trust Store API
  phrasing_intents:
  - id: custom-origin-trust-store-list-details
    intent: List custom origin trust store certificates
    question: Which root CA certificates are in my custom origin trust store?
  - id: custom-origin-trust-store-create
    intent: Upload a root CA certificate to the trust store
    question: How do I trust a custom origin certificate by uploading its root CA?
  - id: custom-origin-trust-store-delete
    intent: Remove a custom trust store certificate
    question: How do I stop trusting a custom origin certificate?
  - id: custom-origin-trust-store-details
    intent: Get a custom trust store certificate
    question: When does a specific trust store certificate expire?
  phrasing_ops: 4
  slug: cloudflare-custom-origin-trust-store-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Custom pages for a zone API from Cloudflare — 3 operation(s) for custom pages for a zone.
  name: Cloudflare Custom pages for a zone API
  phrasing_intents:
  - id: custom-pages-for-a-zone-list-custom-pages
    intent: List a zone's custom pages
    question: Which custom pages are configured for my zone?
  - id: custom-pages-for-a-zone-create-preview-token
    intent: Create a preview token for a custom page
    question: How do I preview a zone-level custom page before publishing?
  - id: custom-pages-for-a-zone-get-a-custom-page
    intent: Get a zone custom page
    question: What URL is a particular custom page type pointing to in my zone?
  - id: custom-pages-for-a-zone-update-a-custom-page
    intent: Update a zone custom page
    question: How do I change the URL of a custom page in my zone?
  phrasing_ops: 4
  slug: cloudflare-custom-pages-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Custom pages for an account API from Cloudflare — 3 operation(s) for custom pages for an account.
  name: Cloudflare Custom pages for an account API
  phrasing_intents:
  - id: custom-pages-for-an-account-list-custom-pages
    intent: List account-level custom pages
    question: Which custom pages are configured at my account level?
  - id: custom-pages-for-an-account-create-preview-token
    intent: Create a preview token for an account custom page
    question: How do I preview an account-level custom page before publishing it?
  - id: custom-pages-for-an-account-get-a-custom-page
    intent: Get an account-level custom page
    question: What is the configuration of one account-level custom page?
  - id: custom-pages-for-an-account-update-a-custom-page
    intent: Update an account-level custom page
    question: How do I change the URL of an account-level custom page?
  phrasing_ops: 4
  slug: cloudflare-custom-pages-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Custom SSL for a Zone API from Cloudflare — 3 operation(s) for custom ssl for a zone.
  name: Cloudflare Custom SSL for a Zone API
  phrasing_intents:
  - id: custom-ssl-for-a-zone-list-ssl-configurations
    intent: List custom SSL certificates for a zone
    question: Which custom SSL certificates are installed on my zone?
  - id: custom-ssl-for-a-zone-create-ssl-configuration
    intent: Upload a custom SSL certificate
    question: How do I upload my own SSL certificate to a zone?
  - id: custom-ssl-for-a-zone-re-prioritize-ssl-certificates
    intent: Set the priority order of SSL certificates
    question: How do I choose which custom SSL certificate takes precedence?
  - id: custom-ssl-for-a-zone-delete-ssl-configuration
    intent: Remove a custom SSL certificate
    question: How do I remove a custom SSL certificate from a zone?
  - id: custom-ssl-for-a-zone-ssl-configuration-details
    intent: Get a custom SSL certificate's details
    question: What bundle method and geographic restrictions does a custom certificate have?
  - id: custom-ssl-for-a-zone-edit-ssl-configuration
    intent: Replace a custom SSL certificate's key or certificate
    question: How do I rotate the private key on a custom SSL certificate?
  phrasing_ops: 6
  slug: cloudflare-custom-ssl-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The D1 API from Cloudflare — 8 operation(s) for d1.
  name: Cloudflare D1 API
  phrasing_intents:
  - id: d1-list-databases
    intent: List D1 databases
    question: Which D1 databases exist in my account?
  - id: d1-create-database
    intent: Create a D1 database
    question: How do I create a new D1 database?
  - id: d1-delete-database
    intent: Delete a D1 database
    question: How do I delete a D1 database?
  - id: d1-get-database
    intent: Get a D1 database
    question: What are the details of one D1 database?
  - id: d1-update-partial-database
    intent: Partially update a D1 database
    question: Can I change just the read replication of a D1 database?
  - id: d1-update-database
    intent: Replace a D1 database's read replication
    question: How do I change a D1 database's read replication configuration?
  - id: d1-export-database
    intent: Export a D1 database as SQL
    question: How do I export the SQL contents of a D1 database?
  - id: d1-import-database
    intent: Import an SQL file into a D1 database
    question: How do I load an SQL dump into a D1 database?
  phrasing_ops: 12
  slug: cloudflare-d1-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Dashboard Assets API from Cloudflare — 3 operation(s) for dashboard assets.
  name: Cloudflare Dashboard Assets API
  phrasing_intents:
  - id: get_DashboardAssetList
    intent: List file assets in a request
    question: Which files have been uploaded to an RFI request?
  - id: post_DashboardAssetUpload
    intent: Upload a file to an RFI request
    question: How do I attach a file to an RFI request?
  - id: get_DashboardAssetDownload
    intent: Download an asset from an RFI request
    question: How do I download a file from an RFI request?
  phrasing_ops: 3
  slug: cloudflare-dashboard-assets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Dashboard - Users API from Cloudflare — 1 operation(s) for dashboard - users.
  name: Cloudflare Dashboard - Users API
  phrasing_intents:
  - id: get_UserGetSelf
    intent: Get the current user's profile
    question: Which user is signed in to this RFI project?
  phrasing_ops: 1
  slug: cloudflare-dashboard-users-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Data Security API from Cloudflare — 3 operation(s) for data security.
  name: Cloudflare Data Security API
  phrasing_intents:
  - id: data-security-content-findings-top-n
    intent: Rank integrations by content findings
    question: Which integrations have the most content findings in my account?
  - id: data-security-findings-summary
    intent: Summarize CASB findings
    question: How many CASB findings did my account have this period versus last period?
  - id: data-security-findings-timeseries
    intent: Chart CASB findings over time
    question: How have CASB findings trended over time?
  phrasing_ops: 3
  slug: cloudflare-data-security-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Dataset API from Cloudflare — 3 operation(s) for dataset.
  name: Cloudflare Dataset API
  phrasing_intents:
  - id: get_DatasetList
    intent: List threat event datasets
    question: Which threat event datasets are configured in my Cloudforce One account?
  - id: post_DatasetCreate
    intent: Create a threat event dataset
    question: How do I create a new dataset to group related threat events?
  - id: delete_DatasetDelete
    intent: Soft-delete a threat event dataset
    question: How do I soft-delete a threat event dataset?
  - id: get_DatasetRead
    intent: Get a threat event dataset
    question: What are the details of one threat event dataset?
  - id: patch_DatasetUpdate
    intent: Partially update a threat event dataset
    question: Can I change just the name or public setting of a threat event dataset?
  - id: post_DatasetUpdate
    intent: Replace a threat event dataset
    question: How do I overwrite a threat event dataset's name and public setting?
  phrasing_ops: 6
  slug: cloudflare-dataset-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Datasets API from Cloudflare — 1 operation(s) for datasets.
  name: Cloudflare Datasets API
  phrasing_intents:
  - id: post_DatasetPopulate
    intent: Populate lookup tables from Cloud Force One events
    question: How do I rebuild dataset lookup tables from events?
  phrasing_ops: 1
  slug: cloudflare-datasets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DCV Delegation API from Cloudflare — 1 operation(s) for dcv delegation.
  name: Cloudflare DCV Delegation API
  phrasing_intents:
  - id: dcv-delegation-uuid-get
    intent: Get the DCV delegation identifier
    question: What CNAME target does DCV delegation use for my zone?
  phrasing_ops: 1
  slug: cloudflare-dcv-delegation-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Definitions API from Cloudflare — 1 operation(s) for definitions.
  name: Cloudflare Definitions API
  phrasing_intents:
  - id: flagship_get_definitions
    intent: Get Flagship flag definitions
    question: How do I download the flag definitions a Flagship app uses for local evaluation?
  phrasing_ops: 1
  slug: cloudflare-definitions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Deploy Hooks API from Cloudflare — 3 operation(s) for deploy hooks.
  name: Cloudflare Deploy Hooks API
  phrasing_intents:
  - id: listDeployHooks
    intent: List branch deploy hooks for a Worker
    question: Which branches have deploy hooks configured for my Worker?
  - id: createDeployHook
    intent: Create a deploy hook for a Worker branch
    question: How do I start a Worker build from a Git branch push?
  - id: deleteDeployHook
    intent: Delete a Worker deploy hook
    question: How do I stop a deploy hook from triggering builds?
  - id: getDeployHook
    intent: Get a Worker deploy hook
    question: What branch and timestamps does a Worker deploy hook have?
  - id: updateDeployHook
    intent: Rename or re-target a Worker deploy hook
    question: Can I point an existing Worker deploy hook at a different branch?
  - id: triggerDeployHook
    intent: Trigger a Worker build with a deploy hook
    question: Can I kick off a Worker build by calling a deploy hook UUID?
  phrasing_ops: 6
  slug: cloudflare-deploy-hooks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Deployment Groups API from Cloudflare — 2 operation(s) for deployment groups.
  name: Cloudflare Deployment Groups API
  phrasing_intents:
  - id: list-deployment-groups
    intent: List device deployment groups
    question: Which deployment groups exist for my account?
  - id: create-deployment-group
    intent: Create a device deployment group
    question: How do I target a WARP client version at specific devices?
  - id: delete-deployment-group
    intent: Delete a device deployment group
    question: What happens to devices when I delete a deployment group?
  - id: get-deployment-group
    intent: Get a device deployment group
    question: What version config does a deployment group have?
  - id: update-deployment-group
    intent: Update a device deployment group
    question: Can I change the version config of an existing deployment group?
  phrasing_ops: 5
  slug: cloudflare-deployment-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Destinations API from Cloudflare — 2 operation(s) for destinations.
  name: Cloudflare Destinations API
  phrasing_intents:
  - id: destination.list
    intent: List Workers Observability destinations
    question: Which telemetry destinations are set up for my Workers Observability?
  - id: destination.create
    intent: Create a Workers Observability destination
    question: How do I send Workers telemetry to a new destination?
  - id: destinations.delete
    intent: Delete a Workers Observability destination
    question: How do I remove a telemetry destination?
  - id: destination.update
    intent: Update a Workers Observability destination
    question: Can I change the configuration of an existing telemetry destination?
  phrasing_ops: 4
  slug: cloudflare-destinations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Device Managed Networks API from Cloudflare — 2 operation(s) for device managed networks.
  name: Cloudflare Device Managed Networks API
  phrasing_intents:
  - id: device-managed-networks-list-device-managed-networks
    intent: List device managed networks
    question: Which managed networks are configured for my account?
  - id: device-managed-networks-create-device-managed-network
    intent: Create a device managed network
    question: How do I create a managed network that WARP can detect?
  - id: device-managed-networks-delete-device-managed-network
    intent: Delete a device managed network
    question: How do I delete a managed network?
  - id: device-managed-networks-device-managed-network-details
    intent: Get a device managed network
    question: What config does a specific managed network use?
  - id: device-managed-networks-update-device-managed-network
    intent: Update a device managed network
    question: Can I rename an existing managed network?
  phrasing_ops: 5
  slug: cloudflare-device-managed-networks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Device Posture Integrations API from Cloudflare — 2 operation(s) for device posture integrations.
  name: Cloudflare Device Posture Integrations API
  phrasing_intents:
  - id: device-posture-integrations-list-device-posture-integrations
    intent: List device posture integrations
    question: Which third-party posture integrations are configured for my account?
  - id: device-posture-integrations-create-device-posture-integration
    intent: Create a device posture integration
    question: How do I connect a third-party posture service to device posture checks?
  - id: device-posture-integrations-delete-device-posture-integration
    intent: Delete a device posture integration
    question: How do I remove a posture integration I no longer use?
  - id: device-posture-integrations-device-posture-integration-details
    intent: Get a device posture integration
    question: What config and interval does one posture integration use?
  - id: device-posture-integrations-update-device-posture-integration
    intent: Update a device posture integration
    question: Can I change the interval of an existing posture integration?
  phrasing_ops: 5
  slug: cloudflare-device-posture-integrations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Device posture rules API from Cloudflare — 2 operation(s) for device posture rules.
  name: Cloudflare Device posture rules API
  phrasing_intents:
  - id: device-posture-rules-list-device-posture-rules
    intent: List device posture rules
    question: Which posture rules are configured for my Zero Trust account?
  - id: device-posture-rules-create-device-posture-rule
    intent: Create a device posture rule
    question: How do I require a device to have a specific file before it can connect?
  - id: device-posture-rules-delete-device-posture-rule
    intent: Delete a device posture rule
    question: How do I delete a device posture rule?
  - id: device-posture-rules-device-posture-rules-details
    intent: Get a device posture rule
    question: What conditions does a specific posture rule check?
  - id: device-posture-rules-update-device-posture-rule
    intent: Update a device posture rule
    question: Can I change the schedule of an existing posture rule?
  phrasing_ops: 5
  slug: cloudflare-device-posture-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 6
  description: The Devices API from Cloudflare — 15 operation(s) for devices.
  name: Cloudflare Devices API
  phrasing_intents:
  - id: devices-list-devices
    intent: List WARP devices (deprecated)
    question: Can I still list WARP devices with the deprecated endpoint?
  - id: devices-list-device-settings-policies
    intent: List device settings profiles
    question: Which device settings profiles exist for my account?
  - id: devices-get-default-device-settings-policy
    intent: Get the default device settings profile
    question: What are the settings of the default device profile?
  - id: devices-update-default-device-settings-policy
    intent: Update the default device settings profile
    question: How do I change the settings of the default device profile?
  - id: devices-create-device-settings-policy
    intent: Create a device settings profile
    question: How do I create a device settings profile for my account?
  - id: devices-delete-split-tunnel-exclude-list
    intent: Reset the Split Tunnel exclude list
    question: How do I restore the default Split Tunnel exclude list?
  - id: devices-get-split-tunnel-exclude-list
    intent: Get the Split Tunnel exclude list
    question: Which routes are excluded from the WARP tunnel?
  - id: devices-set-split-tunnel-exclude-list
    intent: Set the Split Tunnel exclude list
    question: How do I exclude specific routes from the WARP tunnel?
  phrasing_ops: 30
  slug: cloudflare-devices-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Devices Resilience API from Cloudflare — 1 operation(s) for devices resilience.
  name: Cloudflare Devices Resilience API
  phrasing_intents:
  - id: devices-resilience-retrieve-global-warp-override
    intent: Get the Global WARP disconnect state
    question: Is Global WARP disconnect currently enabled on my account?
  - id: devices-resilience-set-global-warp-override
    intent: Set the Global WARP disconnect state
    question: How do I disconnect all devices on my account from WARP?
  phrasing_ops: 2
  slug: cloudflare-devices-resilience-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The DEX Remote Commands API from Cloudflare — 4 operation(s) for dex remote commands.
  name: Cloudflare DEX Remote Commands API
  phrasing_intents:
  - id: get-commands
    intent: List remote commands issued to devices
    question: Which remote commands have been issued to my devices?
  - id: post-commands
    intent: Issue remote commands to devices
    question: How do I remotely wipe or reboot devices in my account?
  - id: get-commands-eligible-devices
    intent: List devices eligible for remote capture
    question: Which devices can I take a remote capture of?
  - id: get-commands-quota
    intent: Check remote command quota and usage
    question: How many remote commands have I used and how many are left?
  - id: get-commands-command-id-downloads-filename
    intent: Download a command's output file
    question: How do I download the artifacts from a remote command?
  phrasing_ops: 5
  slug: cloudflare-dex-remote-commands-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The DEX Rules API from Cloudflare — 2 operation(s) for dex rules.
  name: Cloudflare DEX Rules API
  phrasing_intents:
  - id: list-dex-rules
    intent: List DEX rules
    question: Which rules are configured for my DEX account?
  - id: create-dex-rule
    intent: Create a DEX rule
    question: How do I block traffic to a known malicious domain with DEX?
  - id: delete-dex-rule
    intent: Delete a DEX rule
    question: How do I remove a DEX rule I no longer use?
  - id: get-dex-rule
    intent: Get a DEX rule
    question: What match expression does a specific DEX rule use?
  - id: update-dex-rule
    intent: Update a DEX rule
    question: Can I change the match expression of an existing DEX rule?
  phrasing_ops: 5
  slug: cloudflare-dex-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The DEX Synthetic Application Monitoring API from Cloudflare — 17 operation(s) for dex synthetic application monitoring.
  name: Cloudflare DEX Synthetic Application Monitoring API
  phrasing_intents:
  - id: dex-endpoints-list-colos
    intent: List colos devices connected to
    question: Which Cloudflare data centers did my devices connect to over a time period?
  - id: device-dex-test-details
    intent: List Device DEX tests
    question: What Device DEX tests are running on my account?
  - id: device-dex-test-create-device-dex-test
    intent: Create a Device DEX test
    question: How do I set up a new Device DEX test for my account?
  - id: device-dex-test-delete-device-dex-test
    intent: Delete a Device DEX test
    question: How do I delete a Device DEX test?
  - id: device-dex-test-get-device-dex-test
    intent: Get a Device DEX test
    question: How do I see the configuration of one Device DEX test?
  - id: device-dex-test-update-device-dex-test
    intent: Update a Device DEX test
    question: Can I change the interval or target of an existing Device DEX test?
  - id: devices-live-status
    intent: Get a device's latest status
    question: What is the most recent status of a specific device?
  - id: dex-device-status-over-time
    intent: Get a device's status over time
    question: How has a device's status changed over a time range?
  phrasing_ops: 20
  slug: cloudflare-dex-synthetic-application-monitoring-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Diagnostics API from Cloudflare — 1 operation(s) for diagnostics.
  name: Cloudflare Diagnostics API
  phrasing_intents:
  - id: diagnostics-traceroute
    intent: Traceroute from Cloudflare colos
    question: How do I run a traceroute from Cloudflare's data centers to a target?
  phrasing_ops: 1
  slug: cloudflare-diagnostics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Custom Prompt Topics API from Cloudflare — 2 operation(s) for dlp custom prompt topics.
  name: Cloudflare DLP Custom Prompt Topics API
  phrasing_intents:
  - id: dlp-custom-prompt-topics-list
    intent: List custom prompt topics
    question: Which custom prompt topics are defined in my account?
  - id: dlp-custom-prompt-topics-create
    intent: Create a custom prompt topic
    question: How do I add a custom prompt topic to DLP?
  - id: dlp-custom-prompt-topics-delete
    intent: Delete a custom prompt topic
    question: How do I remove a custom prompt topic?
  - id: dlp-custom-prompt-topics-get
    intent: Get a custom prompt topic
    question: What topic and name does a custom prompt topic have?
  - id: dlp-custom-prompt-topics-update
    intent: Update a custom prompt topic
    question: Can I rename or disable a custom prompt topic?
  phrasing_ops: 5
  slug: cloudflare-dlp-custom-prompt-topics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Data Classes API from Cloudflare — 2 operation(s) for dlp data classes.
  name: Cloudflare DLP Data Classes API
  phrasing_intents:
  - id: dlp-data-classes-list
    intent: List data classes in an account
    question: Which data classes are configured for my account?
  - id: dlp-data-classes-create
    intent: Create a data class
    question: How do I define a new data class for DLP profiles?
  - id: dlp-data-classes-delete
    intent: Delete a data class
    question: How do I remove a data class from my account?
  - id: dlp-data-classes-read
    intent: Get a data class
    question: What expression and sensitivity does one data class have?
  - id: dlp-data-classes-update
    intent: Update a data class
    question: Can I change the expression of an existing data class?
  phrasing_ops: 5
  slug: cloudflare-dlp-data-classes-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Data Tag Categories API from Cloudflare — 2 operation(s) for dlp data tag categories.
  name: Cloudflare DLP Data Tag Categories API
  phrasing_intents:
  - id: dlp-data-tag-categories-list
    intent: List data tag categories
    question: Which data tag categories are configured in my account?
  - id: dlp-data-tag-categories-create
    intent: Create a data tag category
    question: How do I add a new category of sensitive data to tag?
  - id: dlp-data-tag-categories-delete
    intent: Delete a data tag category
    question: How do I remove a sensitive data category?
  - id: dlp-data-tag-categories-read
    intent: Get a data tag category
    question: What tags are in one data tag category?
  - id: dlp-data-tag-categories-update
    intent: Update a data tag category
    question: How do I rename a data tag category?
  phrasing_ops: 5
  slug: cloudflare-dlp-data-tag-categories-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The DLP Data Tag Category Templates API from Cloudflare — 2 operation(s) for dlp data tag category templates.
  name: Cloudflare DLP Data Tag Category Templates API
  phrasing_intents:
  - id: dlp-data-tag-category-templates-list
    intent: List data tag category templates
    question: Which data tag category templates are available in my account?
  - id: dlp-data-tag-category-template-read
    intent: Get a data tag category template
    question: What does one data tag category template contain?
  phrasing_ops: 2
  slug: cloudflare-dlp-data-tag-category-templates-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Data Tags API from Cloudflare — 2 operation(s) for dlp data tags.
  name: Cloudflare DLP Data Tags API
  phrasing_intents:
  - id: dlp-data-tags-list
    intent: List data tags in a category
    question: What data tags are defined in a DLP category?
  - id: dlp-data-tags-create
    intent: Create a data tag in a category
    question: How do I add a new data tag to a DLP category?
  - id: dlp-data-tags-delete
    intent: Delete a data tag
    question: How do I remove a data tag from a category?
  - id: dlp-data-tags-read
    intent: Get a data tag
    question: What name and description does a specific data tag have?
  - id: dlp-data-tags-update
    intent: Update a data tag in a DLP category
    question: How do I rename a data tag used for DLP classification?
  phrasing_ops: 5
  slug: cloudflare-dlp-data-tags-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Datasets API from Cloudflare — 6 operation(s) for dlp datasets.
  name: Cloudflare DLP Datasets API
  phrasing_intents:
  - id: dlp-datasets-read-all
    intent: List all DLP datasets
    question: Which custom word lists and EDM datasets are configured for my account?
  - id: dlp-datasets-create
    intent: Create a DLP dataset
    question: How do I create a custom word list for data loss prevention?
  - id: dlp-datasets-delete
    intent: Delete a DLP dataset
    question: How do I delete a DLP dataset and all its versions?
  - id: dlp-datasets-read
    intent: Get a DLP dataset and its upload status
    question: What is the latest upload status of a DLP dataset?
  - id: dlp-datasets-update
    intent: Update a DLP dataset
    question: How do I rename an existing DLP dataset?
  - id: dlp-datasets-create-version
    intent: Prepare a new version of a dataset
    question: How do I stage changes to a DLP dataset before activating them?
  - id: dlp-datasets-upload-version
    intent: Upload a file into a dataset version
    question: How do I upload a newline-separated list of words into a dataset version?
  - id: dlp-datasets-define-columns
    intent: Define columns for a multi-column dataset
    question: How do I set the column information for a multi-column EDM dataset?
  phrasing_ops: 9
  slug: cloudflare-dlp-datasets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Document Fingerprints API from Cloudflare — 2 operation(s) for dlp document fingerprints.
  name: Cloudflare DLP Document Fingerprints API
  phrasing_intents:
  - id: dlp-document-fingerprints-read-all
    intent: List document fingerprints for DLP scanning
    question: Which document fingerprints are configured for DLP scanning in my account?
  - id: dlp-document-fingerprints-create
    intent: Create a document fingerprint for DLP scanning
    question: How do I create a document fingerprint so DLP can detect similar files?
  - id: dlp-document-fingerprints-delete
    intent: Delete a document fingerprint
    question: How do I remove a document fingerprint so its matches stop being detected?
  - id: dlp-document-fingerprints-read
    intent: Get a document fingerprint and its upload status
    question: Has my document fingerprint finished uploading?
  - id: dlp-document-fingerprints-update
    intent: Update a document fingerprint's metadata
    question: Can I rename an existing document fingerprint?
  - id: dlp-document-fingerprints-upload
    intent: Upload a new version for a document fingerprint
    question: How do I upload a new sample file to create or update a document fingerprint?
  phrasing_ops: 6
  slug: cloudflare-dlp-document-fingerprints-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Email API from Cloudflare — 3 operation(s) for dlp email.
  name: Cloudflare DLP Email API
  phrasing_intents:
  - id: dlp-email-scanner-get-account-mapping
    intent: Get the email provider mapping
    question: Which email provider is my account mapped to for DLP scanning?
  - id: dlp-email-scanner-create-account-mapping
    intent: Map an email provider to an account
    question: How do I connect my email provider to DLP scanning?
  - id: dlp-email-scanner-list-all-rules
    intent: List email scanning rules
    question: What DLP email scanning rules are configured?
  - id: dlp-email-scanner-update-rule-priorities
    intent: Reorder email scanning rules
    question: How do I make a DLP email rule run before others?
  - id: dlp-email-scanner-create-rule
    intent: Create an email scanning rule
    question: How do I detect credit card numbers in email messages?
  - id: dlp-email-scanner-delete-rule
    intent: Delete an email scanning rule
    question: How do I remove an email scanning rule?
  - id: dlp-email-scanner-get-rule
    intent: Get an email scanning rule
    question: What conditions and action does a specific email rule use?
  - id: dlp-email-scanner-update-rule
    intent: Update an email scanning rule
    question: How do I change the conditions of an existing email rule?
  phrasing_ops: 8
  slug: cloudflare-dlp-email-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Entries API from Cloudflare — 4 operation(s) for dlp entries.
  name: Cloudflare DLP Entries API
  phrasing_intents:
  - id: dlp-entries-list-all-entries
    intent: List all DLP entries
    question: What data loss prevention entries exist in my account?
  - id: dlp-entries-create-entry
    intent: Create a custom DLP entry
    question: How do I add a custom pattern to data loss prevention?
  - id: dlp-entries-update-custom-entry
    intent: Update a custom DLP entry
    question: Can I change the pattern of a custom DLP entry?
  - id: dlp-entries-update-predefined-entry
    intent: Update a predefined DLP entry
    question: Can I change a predefined DLP entry?
  - id: dlp-entries-delete-entry
    intent: Delete a custom DLP entry
    question: How do I remove a custom DLP entry?
  - id: dlp-entries-get-dlp-entry
    intent: Get a DLP entry
    question: What pattern does a specific DLP entry use?
  - id: dlp-entries-update-entry
    intent: Enable or disable a DLP entry
    question: How do I turn an existing data loss prevention entry on or off?
  phrasing_ops: 7
  slug: cloudflare-dlp-entries-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The DLP Integration Entries API from Cloudflare — 2 operation(s) for dlp integration entries.
  name: Cloudflare DLP Integration Entries API
  phrasing_intents:
  - id: dlp-entries-create-integration-entry
    intent: Create a DLP integration entry
    question: How do I add a new DLP integration entry for a data loss prevention profile?
  - id: dlp-entries-delete-integration-entry
    intent: Delete a DLP integration entry
    question: Can I delete a DLP integration entry?
  - id: dlp-entries-update-integration-entry
    intent: Update a DLP integration entry
    question: How do I change whether a DLP integration entry is enabled?
  phrasing_ops: 3
  slug: cloudflare-dlp-integration-entries-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The DLP Predefined Entries API from Cloudflare — 2 operation(s) for dlp predefined entries.
  name: Cloudflare DLP Predefined Entries API
  phrasing_intents:
  - id: dlp-entries-create-predefined-entry
    intent: Create or update a predefined DLP entry
    question: How do I add a predefined data loss prevention entry?
  - id: dlp-entries-delete-predefined-entry
    intent: Delete a predefined DLP entry
    question: Can I delete a predefined DLP entry?
  phrasing_ops: 2
  slug: cloudflare-dlp-predefined-entries-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The DLP Profiles API from Cloudflare — 7 operation(s) for dlp profiles.
  name: Cloudflare DLP Profiles API
  phrasing_intents:
  - id: dlp-profiles-list-all-profiles
    intent: List all DLP profiles
    question: Which data loss prevention profiles exist in my account?
  - id: dlp-profiles-list-all-custom-profiles
    intent: List custom DLP profiles
    question: Which custom Data Loss Prevention profiles have we built ourselves?
  - id: dlp-profiles-create-custom-profiles
    intent: Create a custom DLP profile
    question: How do I create a custom data loss prevention profile with my own entries?
  - id: dlp-profiles-delete-custom-profile
    intent: Delete a custom DLP profile
    question: How do I delete a custom DLP profile I no longer need?
  - id: dlp-profiles-get-custom-profile
    intent: Get a custom DLP profile
    question: What entries and sensitivity levels are in one of my custom DLP profiles?
  - id: dlp-profiles-update-custom-profile
    intent: Update a custom DLP profile
    question: How do I change the entries in a custom DLP profile I already made?
  - id: dlp-profiles-create-predefined-profile
    intent: Enable a predefined DLP profile
    question: How do I turn on a predefined data loss prevention profile?
  - id: dlp-profiles-delete-predefined-profile
    intent: Delete a predefined DLP profile
    question: Can I delete a predefined DLP profile?
  phrasing_ops: 14
  slug: cloudflare-dlp-profiles-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Sensitivity Group Templates API from Cloudflare — 2 operation(s) for dlp sensitivity group templates.
  name: Cloudflare DLP Sensitivity Group Templates API
  phrasing_intents:
  - id: dlp-sensitivity-group-templates-list
    intent: List sensitivity group templates
    question: Which sensitivity group templates are available for data loss prevention?
  - id: dlp-sensitivity-group-template-read
    intent: Get a sensitivity group template
    question: What patterns does one sensitivity group template contain?
  phrasing_ops: 2
  slug: cloudflare-dlp-sensitivity-group-templates-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Sensitivity Groups API from Cloudflare — 3 operation(s) for dlp sensitivity groups.
  name: Cloudflare DLP Sensitivity Groups API
  phrasing_intents:
  - id: dlp-sensitivity-groups-list
    intent: List data sensitivity groups
    question: Which data sensitivity groups are configured in my account?
  - id: dlp-sensitivity-groups-create
    intent: Create a data sensitivity group
    question: How do I create a new sensitivity group for data classification?
  - id: dlp-sensitivity-groups-delete
    intent: Delete a data sensitivity group
    question: How do I delete a sensitivity group I no longer use?
  - id: dlp-sensitivity-groups-read
    intent: Get a data sensitivity group
    question: What levels does a particular sensitivity group contain?
  - id: dlp-sensitivity-groups-update
    intent: Update a data sensitivity group
    question: How do I rename an existing sensitivity group?
  - id: dlp-sensitivity-groups-get-level-order
    intent: Get the level order of a sensitivity group
    question: In what order are the sensitivity levels arranged in a group?
  - id: dlp-sensitivity-groups-put-level-order
    intent: Reorder the levels in a sensitivity group
    question: How do I change the priority order of sensitivity levels?
  phrasing_ops: 7
  slug: cloudflare-dlp-sensitivity-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Sensitivity Levels API from Cloudflare — 2 operation(s) for dlp sensitivity levels.
  name: Cloudflare DLP Sensitivity Levels API
  phrasing_intents:
  - id: dlp-sensitivity-levels-list
    intent: List sensitivity levels in a group
    question: What sensitivity levels are defined in a data loss prevention group?
  - id: dlp-sensitivity-levels-create
    intent: Create a sensitivity level in a group
    question: How do I add a new sensitivity level to a data loss prevention group?
  - id: dlp-sensitivity-levels-delete
    intent: Delete a sensitivity level
    question: How do I remove a sensitivity level from a group?
  - id: dlp-sensitivity-levels-read
    intent: Get a sensitivity level
    question: What name and description does one sensitivity level have?
  - id: dlp-sensitivity-levels-update
    intent: Edit one sensitivity level in a group
    question: How do I rename a sensitivity level in a DLP sensitivity group?
  phrasing_ops: 5
  slug: cloudflare-dlp-sensitivity-levels-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLP Settings API from Cloudflare — 4 operation(s) for dlp settings.
  name: Cloudflare DLP Settings API
  phrasing_intents:
  - id: dlp-limits-get
    intent: Get DLP usage limits and quotas
    question: How many custom entries, dataset cells and document fingerprints can I store under DLP?
  - id: dlp-pattern-validate
    intent: Validate a DLP regex pattern
    question: Is this regular expression valid for a DLP pattern?
  - id: dlp-payload-log-get
    intent: Get DLP payload logging settings
    question: Is matched content being logged for DLP?
  - id: dlp-payload-log-put
    intent: Enable or disable DLP payload logging
    question: How do I start logging matched content for DLP?
  - id: dlp-settings-delete
    intent: Reset account-level DLP settings to defaults
    question: How do I clear all account-level DLP settings and start over?
  - id: dlp-settings-get
    intent: Get account-level DLP settings
    question: What account-level DLP settings are configured?
  - id: dlp-settings-edit
    intent: Partially update account-level DLP settings
    question: Can I turn OCR on for DLP without touching the other settings?
  - id: dlp-settings-update
    intent: Replace account-level DLP settings
    question: How do I reset all account-level DLP settings to their defaults?
  phrasing_ops: 8
  slug: cloudflare-dlp-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DLS Regional Services API from Cloudflare — 3 operation(s) for dls regional services.
  name: Cloudflare DLS Regional Services API
  phrasing_intents:
  - id: dls-account-regional-hostnames-list-regions
    intent: List regions available for regional hostnames
    question: Which regions can I regionalize hostnames into for my account?
  - id: dls-zone-regional-hostnames-list
    intent: List regional hostnames in a zone
    question: Which hostnames in my zone are regionalized?
  - id: dls-zone-regional-hostnames-create
    intent: Regionalize a hostname into a region
    question: How do I regionalize a hostname so traffic only hits data centers in one region?
  - id: dls-zone-regional-hostnames-delete
    intent: Remove a regional hostname
    question: How do I stop regionalizing a hostname?
  - id: dls-zone-regional-hostnames-fetch
    intent: Get a regional hostname's configuration
    question: What region and routing does a regional hostname use?
  - id: dls-zone-regional-hostnames-patch
    intent: Move a regional hostname to another region
    question: Can I change which region a regional hostname uses?
  phrasing_ops: 6
  slug: cloudflare-dls-regional-services-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The DNS Firewall Analytics API from Cloudflare — 2 operation(s) for dns firewall analytics.
  name: Cloudflare DNS Firewall Analytics API
  phrasing_intents:
  - id: dns-firewall-analytics-table
    intent: Summarize DNS firewall analytics over a period
    question: How many DNS requests did my firewall block over a time period?
  - id: dns-firewall-analytics-by-time
    intent: Chart DNS firewall metrics over time
    question: How did DNS firewall block rates trend hour by hour?
  phrasing_ops: 2
  slug: cloudflare-dns-firewall-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DNS Firewall API from Cloudflare — 3 operation(s) for dns firewall.
  name: Cloudflare DNS Firewall API
  phrasing_intents:
  - id: dns-firewall-list-dns-firewall-clusters
    intent: List DNS Firewall clusters
    question: Which DNS Firewall clusters are configured for my account?
  - id: dns-firewall-create-dns-firewall-cluster
    intent: Create a DNS Firewall cluster
    question: How do I set up a DNS Firewall cluster to protect my DNS queries?
  - id: dns-firewall-delete-dns-firewall-cluster
    intent: Delete a DNS Firewall cluster
    question: How do I remove a DNS Firewall cluster I no longer use?
  - id: dns-firewall-dns-firewall-cluster-details
    intent: Get a DNS Firewall cluster
    question: What upstream servers and ratelimit does a DNS Firewall cluster use?
  - id: dns-firewall-update-dns-firewall-cluster
    intent: Update a DNS Firewall cluster
    question: Can I change the upstream servers a DNS Firewall cluster forwards to?
  - id: dns-firewall-show-dns-firewall-cluster-reverse-dns
    intent: Get a DNS Firewall cluster's reverse DNS
    question: What PTR records are set on my DNS Firewall cluster?
  - id: dns-firewall-update-dns-firewall-cluster-reverse-dns
    intent: Set a DNS Firewall cluster's reverse DNS
    question: How do I add a PTR record to my DNS Firewall cluster?
  phrasing_ops: 7
  slug: cloudflare-dns-firewall-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DNS Internal Views for an Account API from Cloudflare — 2 operation(s) for dns internal views for an account.
  name: Cloudflare DNS Internal Views for an Account API
  phrasing_intents:
  - id: dns-views-for-an-account-list-internal-dns-views
    intent: List internal DNS views
    question: Which internal DNS views exist on my account?
  - id: dns-views-for-an-account-create-internal-dns-views
    intent: Create an internal DNS view
    question: How do I create a new internal DNS view?
  - id: dns-views-for-an-account-delete-internal-dns-view
    intent: Delete an internal DNS view
    question: How do I delete an internal DNS view?
  - id: dns-views-for-an-account-get-internal-dns-view
    intent: Get an internal DNS view
    question: What zones are in a particular internal DNS view?
  - id: dns-views-for-an-account-update-internal-dns-view
    intent: Update an internal DNS view
    question: How do I rename an existing internal DNS view?
  phrasing_ops: 5
  slug: cloudflare-dns-internal-views-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The DNS Records for a Zone API from Cloudflare — 9 operation(s) for dns records for a zone.
  name: Cloudflare DNS Records for a Zone API
  phrasing_intents:
  - id: dns-records-for-a-zone-list-dns-records
    intent: List DNS records in a zone
    question: What A, AAAA and CNAME records exist for my domain?
  - id: dns-records-for-a-zone-create-dns-record
    intent: Create a DNS record
    question: How do I add an A record for my domain to Cloudflare?
  - id: dns-records-for-a-zone-batch-dns-records
    intent: Batch DNS record changes
    question: Can I add, update and delete several DNS records in one request?
  - id: dns-records-for-a-zone-export-dns-records
    intent: Export a zone's DNS records as BIND
    question: Can I download my zone's DNS records as a BIND config?
  - id: dns-records-for-a-zone-import-dns-records
    intent: Import a BIND DNS config
    question: How do I import a BIND config of my DNS zone?
  - id: dns-records-for-a-zone-scan-dns-records
    intent: Scan a domain for common DNS records
    question: Can Cloudflare scan my domain and suggest common DNS records?
  - id: dns-records-for-a-zone-review-dns-scan
    intent: Review DNS records a scan found
    question: Which DNS records did the scan discover for my domain?
  - id: dns-records-for-a-zone-apply-dns-scan-results
    intent: Accept or reject DNS scan results
    question: How do I accept the DNS records a scan found?
  phrasing_ops: 14
  slug: cloudflare-dns-records-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DNS Records for an Account API from Cloudflare — 1 operation(s) for dns records for an account.
  name: Cloudflare DNS Records for an Account API
  phrasing_intents:
  - id: dns-records-for-an-account-get-usage
    intent: Get DNS record usage and quota for an account
    question: How many DNS records does my account use, and what is its quota?
  phrasing_ops: 1
  slug: cloudflare-dns-records-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The DNS Settings for a Zone API from Cloudflare — 1 operation(s) for dns settings for a zone.
  name: Cloudflare DNS Settings for a Zone API
  phrasing_intents:
  - id: dns-settings-for-a-zone-list-dns-settings
    intent: Show a zone's DNS settings
    question: What DNS settings are configured for my zone?
  - id: dns-settings-for-a-zone-update-dns-settings
    intent: Update a zone's DNS settings
    question: How do I change the nameservers a zone uses?
  phrasing_ops: 2
  slug: cloudflare-dns-settings-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The DNS Settings for an Account API from Cloudflare — 1 operation(s) for dns settings for an account.
  name: Cloudflare DNS Settings for an Account API
  phrasing_intents:
  - id: dns-settings-for-an-account-list-dns-settings
    intent: Show an account's DNS settings
    question: What DNS settings are configured for my account?
  - id: dns-settings-for-an-account-update-dns-settings
    intent: Update an account's DNS settings
    question: How do I force all records in an account to be DNS-only?
  phrasing_ops: 2
  slug: cloudflare-dns-settings-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Domain Discovery API from Cloudflare — 5 operation(s) for domain discovery.
  name: Cloudflare Domain Discovery API
  phrasing_intents:
  - id: sandbox-registrar-domain-discovery-check
    intent: Check domain availability in the sandbox
    question: Can I check if a domain is available before registering it in the sandbox registrar?
  - id: sandbox-registrar-domain-discovery-search
    intent: Search sandbox domain suggestions by keyword
    question: Can I search for available domains by keyword in the sandbox registrar?
  - id: registrar-domain-discovery-check
    intent: Check live domain availability before registering
    question: How do I verify a domain is actually free before I register it with the live registrar?
  - id: registrar-domain-discovery-search
    intent: Search live registrar domain suggestions
    question: Can I find brandable domain suggestions through the live registrar search?
  - id: registrar-domain-discovery-transfer-check
    intent: Check domain transfer eligibility
    question: How do I check whether a domain can be transferred into my account before trying?
  phrasing_ops: 5
  slug: cloudflare-domain-discovery-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Domain History API from Cloudflare — 1 operation(s) for domain history.
  name: Cloudflare Domain History API
  phrasing_intents:
  - id: domain-history-get-domain-history
    intent: Get a domain's past and current threat categories
    question: What security threat and content categories has a domain been assigned over time?
  phrasing_ops: 1
  slug: cloudflare-domain-history-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Domain Intelligence API from Cloudflare — 2 operation(s) for domain intelligence.
  name: Cloudflare Domain Intelligence API
  phrasing_intents:
  - id: domain-intelligence-get-domain-details
    intent: Get security details for one domain
    question: How do I get security details and statistics for a single domain?
  - id: domain-intelligence-get-multiple-domain-details
    intent: Get security details for multiple domains at once
    question: Can I pull security statistics for a whole batch of domains in one request?
  phrasing_ops: 2
  slug: cloudflare-domain-intelligence-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The domain_search API from Cloudflare — 8 operation(s) for domain_search.
  name: Cloudflare Domain Search API
  phrasing_intents:
  - id: getAccountsAccountIdBrandProtectionMatches
    intent: List matches for a brand protection query
    question: Which domains match the string queries in my brand protection account?
  - id: getAccountsAccountIdBrandProtectionMatchesDownload
    intent: Download brand protection matches as CSV
    question: Can I export brand protection matches as a CSV file?
  - id: deleteAccountsAccountIdBrandProtectionQueries
    intent: Delete saved brand protection queries
    question: How do I delete a saved brand protection query?
  - id: getAccountsAccountIdBrandProtectionQueries
    intent: List saved brand protection queries
    question: What string queries have I saved for brand protection?
  - id: patchAccountsAccountIdBrandProtectionQueries
    intent: Update a saved brand protection query
    question: How do I change the pattern of a saved brand protection query?
  - id: postAccountsAccountIdBrandProtectionQueries
    intent: Create a saved brand protection query
    question: How do I save a string query for brand protection?
  - id: postAccountsAccountIdBrandProtectionQueriesBulk
    intent: Create many saved brand protection queries at once
    question: Can I save several brand protection queries in one request?
  - id: postAccountsAccountIdBrandProtectionQueriesQueryIdMatchesDomainIdDismiss
    intent: Dismiss a match for a brand protection query
    question: How do I hide a domain from a brand protection query's results?
  phrasing_ops: 11
  slug: cloudflare-domain-search-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Durable Objects Namespace API from Cloudflare — 3 operation(s) for durable objects namespace.
  name: Cloudflare Durable Objects Namespace API
  phrasing_intents:
  - id: durable-objects-namespace-list-namespaces
    intent: List Durable Object namespaces
    question: Which Durable Object namespaces exist in my Workers account?
  - id: durable-objects-namespace-list-objects
    intent: List Durable Objects in a namespace
    question: What Durable Objects live in a given namespace?
  - id: durable-objects-namespace-query
    intent: Run SQL queries against a Durable Object
    question: How do I run SQL queries against a Durable Object?
  phrasing_ops: 3
  slug: cloudflare-durable-objects-namespace-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Email Auth API from Cloudflare — 2 operation(s) for email auth.
  name: Cloudflare Email Auth API
  phrasing_intents:
  - id: get_dmarc_reports_status
    intent: Get DMARC report status for a zone
    question: Is DMARC reporting enabled for my zone?
  - id: configure_dmarc_reports
    intent: Enable or disable DMARC reports for a zone
    question: How do I turn on DMARC reporting for my zone?
  - id: inspect_spf
    intent: Inspect a zone's SPF TXT record
    question: What does a specific SPF TXT record in my zone contain?
  phrasing_ops: 3
  slug: cloudflare-email-auth-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Email Routing destination addresses API from Cloudflare — 2 operation(s) for email routing destination addresses.
  name: Cloudflare Email Routing destination addresses API
  phrasing_intents:
  - id: email-routing-destination-addresses-list-destination-addresses
    intent: List email routing destination addresses
    question: Which email addresses are set up as destinations for my email routing?
  - id: email-routing-destination-addresses-create-a-destination-address
    intent: Create an email routing destination address
    question: How do I forward emails to a new address with email routing?
  - id: email-routing-destination-addresses-delete-destination-address
    intent: Delete an email routing destination address
    question: How do I stop forwarding emails to an address?
  - id: email-routing-destination-addresses-get-a-destination-address
    intent: Get an email routing destination address
    question: What are the details of one destination address?
  - id: email-routing-destination-addresses-update-destination-address
    intent: Update an email routing destination address
    question: Can I mark a destination address as unverified?
  phrasing_ops: 5
  slug: cloudflare-email-routing-destination-addresses-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Email Routing routing rules API from Cloudflare — 5 operation(s) for email routing routing rules.
  name: Cloudflare Email Routing routing rules API
  phrasing_intents:
  - id: email-routing-routing-rules-list-account-routing-rules
    intent: List email routing rules across an account
    question: Which email routing rules exist across every zone in my account?
  - id: email-routing-routing-rules-plan-account-routing-rules
    intent: Preview changes to account email routing rules
    question: How would my account's email routing rules change if I deployed a new Wrangler-managed ruleset?
  - id: email-routing-routing-rules-list-routing-rules
    intent: List email routing rules for a zone
    question: What email routing rules match incoming messages for one zone?
  - id: email-routing-routing-rules-create-routing-rule
    intent: Create an email routing rule
    question: How do I forward emails sent to a custom address to a destination?
  - id: email-routing-routing-rules-get-catch-all-rule
    intent: Get the zone's catch-all routing rule
    question: What does the catch-all email routing rule in my zone forward to?
  - id: email-routing-routing-rules-update-catch-all-rule
    intent: Update the zone's catch-all routing rule
    question: How do I change the catch-all rule to forward to a different address?
  - id: email-routing-routing-rules-delete-routing-rule
    intent: Delete an email routing rule
    question: How do I stop a routing rule forwarding emails by deleting it?
  - id: email-routing-routing-rules-get-routing-rule
    intent: Get one email routing rule
    question: What actions and matchers does a specific routing rule use?
  phrasing_ops: 9
  slug: cloudflare-email-routing-routing-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Email Routing settings API from Cloudflare — 5 operation(s) for email routing settings.
  name: Cloudflare Email Routing settings API
  phrasing_intents:
  - id: email-routing-settings-get-email-routing-settings
    intent: Get Email Routing settings
    question: What Email Routing settings are configured on my zone?
  - id: email-routing-settings-update-email-routing-settings
    intent: Update Email Routing settings
    question: Can I just turn on subaddressing for Email Routing without replacing everything?
  - id: email-routing-settings-replace-email-routing-settings
    intent: Replace Email Routing settings
    question: How do I fully replace the Email Routing settings on a zone?
  - id: email-routing-settings-disable-email-routing
    intent: Disable Email Routing (legacy endpoint)
    question: Is there a legacy endpoint to disable Email Routing without touching DNS?
  - id: email-routing-settings-disable-email-routing-dns
    intent: Disable Email Routing
    question: How do I turn off Email Routing on my domain?
  - id: email-routing-settings-email-routing-dns-settings
    intent: Show DNS records for Email Routing
    question: What MX and SPF records does Email Routing need for my domain?
  - id: email-routing-settings-unlock-email-routing-dns
    intent: Unlock Email Routing MX records
    question: Can I unlock Email Routing MX records so I can edit them?
  - id: email-routing-settings-enable-email-routing-dns
    intent: Enable Email Routing
    question: How do I turn on Email Routing for my domain?
  phrasing_ops: 10
  slug: cloudflare-email-routing-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Email Routing suppressions API from Cloudflare — 4 operation(s) for email routing suppressions.
  name: Cloudflare Email Routing suppressions API
  phrasing_intents:
  - id: get_publicListSuppressionRouting
    intent: List account email suppressions
    question: Which email addresses are suppressed for my account's email routing?
  - id: post_publicNewSuppressionRouting
    intent: Suppress an email address at the account level
    question: How do I stop account-wide email routing from delivering to a specific address?
  - id: delete_publicDeleteSuppressionRouting
    intent: Remove an account email suppression
    question: How do I stop suppressing an email address at the account level?
  - id: get_publicGetSuppressionRouting
    intent: Get an account email suppression
    question: What are the details of one account-level email suppression?
  - id: get_publicListSuppressionZoneRouting
    intent: List zone email suppressions
    question: Which emails are suppressed for a specific zone's email routing?
  - id: post_publicNewSuppressionZoneRouting
    intent: Suppress an email address at the zone level
    question: How do I stop a zone from delivering to a particular address?
  - id: delete_publicDeleteSuppressionZoneRouting
    intent: Remove a zone email suppression
    question: How do I stop suppressing an email address at the zone level?
  - id: get_publicGetSuppressionZoneRouting
    intent: Get a zone email suppression
    question: What are the details of one zone-level email suppression?
  phrasing_ops: 8
  slug: cloudflare-email-routing-suppressions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Email Security Analytics API from Cloudflare — 1 operation(s) for email security analytics.
  name: Cloudflare Email Security Analytics API
  phrasing_intents:
  - id: email_security_get_monthly_report
    intent: Get a monthly email security report
    question: How many email detections and dispositions did my account have over the last 12 months?
  phrasing_ops: 1
  slug: cloudflare-email-security-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Email Security API from Cloudflare — 18 operation(s) for email security.
  name: Cloudflare Email Security API
  phrasing_intents:
  - id: email_security_investigate
    intent: Search quarantined emails
    question: How do I find emails flagged as phishing or malware?
  - id: email_security_get_bulk_jobs
    intent: List bulk action jobs
    question: What bulk actions have been run on quarantined emails?
  - id: email_security_create_bulk_job
    intent: Run a bulk move or release on emails
    question: How do I release many quarantined emails at once?
  - id: email_security_delete_bulk_job
    intent: Delete a completed bulk job
    question: Can I remove a bulk job record after it completed?
  - id: email_security_get_bulk_job
    intent: Get a bulk action job
    question: Has my bulk move or release job finished?
  - id: email_security_cancel_bulk_job
    intent: Cancel a bulk action job
    question: How do I stop a bulk move or release job that is still running?
  - id: email_security_get_bulk_job_messages
    intent: List messages in a bulk job
    question: Which messages did a bulk job process?
  - id: email_security_post_bulk_move
    intent: Move several quarantined emails at once
    question: How do I move a batch of quarantined emails to the Inbox?
  phrasing_ops: 21
  slug: cloudflare-email-security-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Email Security Settings API from Cloudflare — 24 operation(s) for email security settings.
  name: Cloudflare Email Security Settings API
  phrasing_intents:
  - id: email_security_list_allow_policies
    intent: List email allow policies
    question: Which senders or recipients are exempted from email security scanning?
  - id: email_security_create_allow_policy
    intent: Create an email allow policy
    question: How do I let a trusted sender bypass spam and spoof checks?
  - id: email_security_batch_allow_policies
    intent: Batch allow policy operations
    question: Can I create, update and delete several allow policies in one request?
  - id: email_security_delete_allow_policy
    intent: Delete an email allow policy
    question: How do I stop a sender from being exempted from scanning?
  - id: email_security_get_allow_policy
    intent: Get an email allow policy
    question: What pattern and exemptions does a specific allow policy have?
  - id: email_security_update_allow_policy
    intent: Update an email allow policy
    question: Can I change just the pattern on an existing allow policy?
  - id: email_security_replace_allow_policy
    intent: Replace an email allow policy
    question: How do I fully overwrite an existing allow policy?
  - id: email_security_list_blocked_senders
    intent: List blocked email senders
    question: Which senders are blocked from delivering to my account?
  phrasing_ops: 53
  slug: cloudflare-email-security-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Email Sending API from Cloudflare — 5 operation(s) for email sending.
  name: Cloudflare Email Sending API
  phrasing_intents:
  - id: email-sending-get-sending-limits
    intent: Check daily email sending limits
    question: How many emails can I send per day in Email Sending?
  - id: email-sending-get-email-message
    intent: Fetch a sent email message
    question: Can I download the raw MIME of an email I sent?
  - id: email-sending-get-reputation
    intent: Check email sending reputation
    question: Is my account's email sending reputation healthy?
  - id: email-sending-account-send-builder
    intent: Send an email with the structured builder
    question: How do I send an email through Email Sending using the structured builder?
  - id: email-sending-account-send-raw-message
    intent: Send a raw MIME email
    question: Can I send an email by passing the full MIME message myself?
  phrasing_ops: 5
  slug: cloudflare-email-sending-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Email Sending subdomains API from Cloudflare — 6 operation(s) for email sending subdomains.
  name: Cloudflare Email Sending subdomains API
  phrasing_intents:
  - id: email-sending-subdomains-list-sending-subdomains
    intent: List sending subdomains
    question: Which subdomains are sending emails for my zone?
  - id: email-sending-subdomains-create-sending-subdomain
    intent: Create or re-enable a sending subdomain
    question: How do I start sending emails from a subdomain?
  - id: email-sending-subdomains-preview-sending-subdomain
    intent: Preview DNS for a sending subdomain
    question: What DNS records would a new sending subdomain need?
  - id: email-sending-subdomains-delete-sending-subdomain
    intent: Disable and remove a sending subdomain
    question: How do I stop sending from a subdomain?
  - id: email-sending-subdomains-get-sending-subdomain
    intent: Get a sending subdomain
    question: Is sending enabled on a particular subdomain?
  - id: email-sending-subdomains-update-sending-subdomain
    intent: Update a sending subdomain's settings
    question: Can I stop previewing sent messages in the activity log?
  - id: email-sending-subdomains-get-sending-subdomain-dns
    intent: Get a sending subdomain's DNS records
    question: What DNS records does a sending subdomain need?
  - id: email-sending-subdomains-fix-sending-subdomain-dns
    intent: Fix a sending subdomain's DNS records
    question: How do I restore missing sending DNS records?
  phrasing_ops: 10
  slug: cloudflare-email-sending-subdomains-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Email Sending suppressions API from Cloudflare — 7 operation(s) for email sending suppressions.
  name: Cloudflare Email Sending suppressions API
  phrasing_intents:
  - id: get_publicListSendingSuppressions
    intent: List all account email suppressions
    question: Which addresses are suppressed across every sending domain of my account?
  - id: post_publicCreateSendingSuppression
    intent: Suppress emails from sending
    question: How do I stop my account from emailing a particular address?
  - id: post_publicBulkCreateSendingSuppressions
    intent: Bulk import account email suppressions
    question: Can I suppress many email addresses in one request?
  - id: delete_publicDeleteSendingSuppression
    intent: Delete an email suppression
    question: Can I lift a suppression so emails start being sent again?
  - id: get_publicGetSendingSuppression
    intent: Get an email suppression
    question: What are the details of a single email suppression?
  - id: patch_publicUpdateSendingSuppression
    intent: Extend or note an account email suppression
    question: Can I extend the expiry of an existing account email suppression?
  - id: get_publicListSuppressionSending
    intent: List email suppressions
    question: Which email addresses are suppressed from sending in my account?
  - id: post_publicNewSuppressionSending
    intent: Suppress an email address for an account
    question: How do I stop emails going to a specific address for my whole account?
  phrasing_ops: 14
  slug: cloudflare-email-sending-suppressions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Endpoint Health Checks API from Cloudflare — 2 operation(s) for endpoint health checks.
  name: Cloudflare Endpoint Health Checks API
  phrasing_intents:
  - id: diagnostics-endpoint-healthcheck-list
    intent: List endpoint health checks
    question: Which endpoints am I monitoring for health checks?
  - id: diagnostics-endpoint-healthcheck-create
    intent: Create an endpoint health check
    question: How do I monitor an IP address for availability with a health check?
  - id: diagnostics-endpoint-healthcheck-delete
    intent: Delete an endpoint health check
    question: How do I stop monitoring an endpoint with a health check?
  - id: diagnostics-endpoint-healthcheck-get
    intent: Get an endpoint health check
    question: What endpoint and type does a specific health check use?
  - id: diagnostics-endpoint-healthcheck-update
    intent: Update an endpoint health check
    question: Can I change the endpoint or type of an existing health check?
  phrasing_ops: 5
  slug: cloudflare-endpoint-health-checks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Environment Variables API from Cloudflare — 2 operation(s) for environment variables.
  name: Cloudflare Environment Variables API
  phrasing_intents:
  - id: listEnvironmentVariables
    intent: List a trigger's build variables
    question: Which build-time variables are configured for a Pages trigger?
  - id: upsertEnvironmentVariables
    intent: Set a trigger's build variables
    question: How do I add or replace build-time variables on a Pages trigger?
  - id: deleteEnvironmentVariable
    intent: Delete a trigger's build variable
    question: How do I remove one build-time variable from a Pages trigger?
  phrasing_ops: 3
  slug: cloudflare-environment-variables-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Evaluation API from Cloudflare — 1 operation(s) for evaluation.
  name: Cloudflare Evaluation API
  phrasing_intents:
  - id: flagship_evaluate_flag
    intent: Evaluate a Flagship flag from query
    question: How do I check whether a Flagship flag is on for a user?
  - id: flagship_evaluate_flag_post
    intent: Evaluate a Flagship flag with JSON context
    question: Can I send flag evaluation context as JSON instead of query parameters?
  phrasing_ops: 2
  slug: cloudflare-evaluation-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Event API from Cloudflare — 27 operation(s) for event.
  name: Cloudflare Event API
  phrasing_intents:
  - id: get_EventListGet
    intent: List threat events in a dataset
    question: How do I list threat events in a Cloudforce One dataset?
  - id: post_EventList
    intent: Filter and list events with a POST body
    question: Can I send structured filters in a JSON body to list events?
  - id: get_EventAggregate
    intent: Aggregate threat events
    question: How do I count threat events by attacker or target industry?
  - id: get_EventRelationships
    intent: List events related to one event
    question: How do I find events that reference a given threat event?
  - id: post_EventCreate
    intent: Create a threat event
    question: How do I add a new threat event to Cloudforce One?
  - id: post_EventCreateBulk
    intent: Create many threat events at once
    question: Can I import a batch of threat events in one call?
  - id: post_EventCopyToNewDS
    intent: Copy events to another dataset
    question: How do I copy threat events into a different dataset?
  - id: get_EventRead
    intent: Read a threat event
    question: How do I read one threat event by its UUID?
  phrasing_ops: 35
  slug: cloudflare-event-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Events API from Cloudflare — 1 operation(s) for events.
  name: Cloudflare Events API
  phrasing_intents:
  - id: get_EventGraph
    intent: Expand an event graph neighborhood
    question: How do I find indicators and tags related to an event?
  phrasing_ops: 1
  slug: cloudflare-events-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The exports API from Cloudflare — 6 operation(s) for exports.
  name: Cloudflare Exports API
  phrasing_intents:
  - id: CreateContentExport
    intent: Export content flagged by data loss prevention
    question: How do I export content flagged by my data loss prevention profiles?
  - id: ListExportJobs
    intent: List content and findings export jobs
    question: Which content and findings exports have run in my account?
  - id: GetExportJob
    intent: Get one content or findings export job
    question: Has a specific content export finished?
  - id: CreateFindingExportCSV
    intent: Export findings from data security posture
    question: How do I export the findings from my data security posture?
  - id: CreateFindingInstancesExportCSV
    intent: Export instances of a single finding
    question: How do I export every instance of one finding?
  - id: CreateRemediationJobsExportCSV
    intent: Export remediation jobs
    question: How do I export the remediation jobs for a data security integration?
  phrasing_ops: 6
  slug: cloudflare-exports-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Extension API from Cloudflare — 4 operation(s) for extension.
  name: Cloudflare Extension API
  phrasing_intents:
  - id: sandbox-registrar-extension-list
    intent: List sandbox registrar extensions
    question: Which domain extensions can I register in the sandbox?
  - id: sandbox-registrar-extension-get
    intent: Get a sandbox registrar extension
    question: What are the registration rules for a sandbox extension?
  - id: registrar-extension-list
    intent: List live registrar extensions
    question: Which domain extensions are available for real domain registration?
  - id: registrar-extension-get
    intent: Get a live registrar extension
    question: What registration rules apply to a live domain extension?
  phrasing_ops: 4
  slug: cloudflare-extension-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Feedback API from Cloudflare — 1 operation(s) for feedback.
  name: Cloudflare Feedback API
  phrasing_intents:
  - id: bot-management-zone-feedback-list
    intent: List bot management feedback reports
    question: What feedback reports have I submitted about bot traffic on my zone?
  - id: bot-management-zone-feedback-create
    intent: Submit a bot management feedback report
    question: How do I report a false positive or false negative in bot management?
  phrasing_ops: 2
  slug: cloudflare-feedback-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Field Extractors API from Cloudflare — 1 operation(s) for field extractors.
  name: Cloudflare Field Extractors API
  phrasing_intents:
  - id: deleteFieldExtractor
    intent: Delete a field extractor's rules
    question: Can I clear all custom extraction rules from a field extractor?
  - id: getFieldExtractor
    intent: Get a field extractor's rules
    question: What custom extraction rules are configured for a field extractor?
  - id: updateFieldExtractor
    intent: Replace a field extractor's rules
    question: How do I overwrite all the extraction rules for a field extractor?
  phrasing_ops: 3
  slug: cloudflare-field-extractors-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Filters API from Cloudflare — 2 operation(s) for filters.
  name: Cloudflare Filters API
  phrasing_intents:
  - id: filters-delete-filters
    intent: Delete several zone filters at once
    question: Can I delete multiple filters in one request?
  - id: filters-list-filters
    intent: List zone filters
    question: Which filters are configured in my zone?
  - id: filters-create-filters
    intent: Create filters
    question: How do I create a new filter to block requests matching an IP?
  - id: filters-update-filters
    intent: Update several zone filters at once
    question: Can I update many filters in one request?
  - id: filters-delete-a-filter
    intent: Delete a zone filter
    question: How do I remove one filter from a zone?
  - id: filters-get-a-filter
    intent: Get a zone filter
    question: What expression does a specific filter use?
  - id: filters-update-a-filter
    intent: Update a zone filter
    question: How do I change the expression of an existing filter?
  phrasing_ops: 7
  slug: cloudflare-filters-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The finding_types API from Cloudflare — 3 operation(s) for finding_types.
  name: Cloudflare Finding Types API
  phrasing_intents:
  - id: ListFindingTypes
    intent: List data security finding types
    question: What kinds of data security findings are available in my account?
  - id: GetFindingType
    intent: Get a data security finding type
    question: What does a specific finding type describe?
  - id: GetRemediationTypesForFindingType
    intent: List remediation types for a finding type
    question: What remediation types exist for a given finding type?
  phrasing_ops: 3
  slug: cloudflare-finding-types-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The findings API from Cloudflare — 10 operation(s) for findings.
  name: Cloudflare Findings API
  phrasing_intents:
  - id: ListFindings
    intent: List posture security findings
    question: What security findings has Data Security Posture identified in my account?
  - id: IgnoreFinding
    intent: Mark posture findings as ignored
    question: How do I mark several posture findings as ignored?
  - id: UnIgnoreFinding
    intent: Remove the ignore marker from findings
    question: Can I undo ignoring posture findings I marked ignored?
  - id: GetFinding
    intent: Get a posture finding
    question: What details are available for one posture finding?
  - id: ListFindingInstances
    intent: List instances of a finding
    question: Which assets are affected by a particular posture finding?
  - id: ArchiveFindingInstance
    intent: Archive finding instances
    question: How do I archive instances of a posture finding?
  - id: UnarchiveFindingInstance
    intent: Restore archived finding instances
    question: Can I bring back instances I archived from a finding?
  - id: GetFindingInstance
    intent: Get a finding instance
    question: What does a single instance of a posture finding show?
  phrasing_ops: 10
  slug: cloudflare-findings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Finetune Asset API from Cloudflare — 1 operation(s) for finetune asset.
  name: Cloudflare Finetune Asset API
  phrasing_intents:
  - id: workers-ai-download-finetune-asset
    intent: Get a file from a finetune
    question: Where do I download the weights file from a finetuned model?
  phrasing_ops: 1
  slug: cloudflare-finetune-asset-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Firewall rules API from Cloudflare — 2 operation(s) for firewall rules.
  name: Cloudflare Firewall rules API
  phrasing_intents:
  - id: firewall-rules-delete-firewall-rules
    intent: Delete firewall rules (deprecated)
    question: Can I still delete firewall rules with the old firewall-rules endpoint?
  - id: firewall-rules-list-firewall-rules
    intent: List firewall rules (deprecated)
    question: Can I still list firewall rules with the old firewall-rules endpoint?
  - id: firewall-rules-update-priority-of-firewall-rules
    intent: Reorder many firewall rules at once (deprecated)
    question: Can I bulk change the priority of several firewall rules?
  - id: firewall-rules-create-firewall-rules
    intent: Create firewall rules (deprecated)
    question: Can I still create firewall rules with the old firewall-rules endpoint?
  - id: firewall-rules-update-firewall-rules
    intent: Update many firewall rules at once (deprecated)
    question: Can I bulk update several firewall rules in one call?
  - id: firewall-rules-delete-a-firewall-rule
    intent: Delete a firewall rule (deprecated)
    question: Can I still delete a firewall rule with the old firewall-rules endpoint?
  - id: firewall-rules-get-a-firewall-rule
    intent: Get a firewall rule (deprecated)
    question: Can I still fetch one firewall rule with the old firewall-rules endpoint?
  - id: firewall-rules-update-priority-of-a-firewall-rule
    intent: Change a firewall rule's priority (deprecated)
    question: Can I still change one firewall rule's priority with the old firewall-rules endpoint?
  phrasing_ops: 9
  slug: cloudflare-firewall-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Flags API from Cloudflare — 2 operation(s) for flags.
  name: Cloudflare Flags API
  phrasing_intents:
  - id: flagship_list_flags
    intent: List Flagship flags
    question: Which flags are defined in my Flagship app?
  - id: flagship_create_flag
    intent: Create a Flagship flag
    question: How do I create a new feature flag in Flagship?
  - id: flagship_delete_flag
    intent: Delete a Flagship flag
    question: How do I permanently delete a Flagship flag?
  - id: flagship_get_flag
    intent: Get a Flagship flag
    question: What rules and variations does a specific Flagship flag have?
  - id: flagship_update_flag
    intent: Replace a Flagship flag
    question: How do I change the rules or variations of an existing Flagship flag?
  phrasing_ops: 5
  slug: cloudflare-flags-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Fraud Detection API from Cloudflare — 1 operation(s) for fraud detection.
  name: Cloudflare Fraud Detection API
  phrasing_intents:
  - id: fraud-detection-zone-get-settings
    intent: Get Fraud Detection settings
    question: Is Fraud Detection enabled on my zone?
  - id: fraud-detection-zone-update-settings
    intent: Update Fraud Detection settings for a zone
    question: How do I turn on Fraud User Profiles for a zone?
  phrasing_ops: 2
  slug: cloudflare-fraud-detection-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Gateway CA API from Cloudflare — 2 operation(s) for gateway ca.
  name: Cloudflare Gateway CA API
  phrasing_intents:
  - id: access-gateway-ca-list-SSH-ca
    intent: List SSH certificate authorities
    question: Which SSH certificate authorities are configured for my account?
  - id: access-gateway-ca-add-an-SSH-ca
    intent: Add an SSH certificate authority
    question: How do I add a new SSH CA for my account?
  - id: deleteAccountsByAccountIdAccessGatewayCaByCertificateId
    intent: Delete an SSH certificate authority
    question: How do I remove an SSH CA from my account?
  phrasing_ops: 3
  slug: cloudflare-gateway-ca-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The GitHub Integration API from Cloudflare — 1 operation(s) for github integration.
  name: Cloudflare GitHub Integration API
  phrasing_intents:
  - id: getWorkerConfigAutofill
    intent: Autofill a GitHub repo's Workers config
    question: Can I detect the Workers configuration of a GitHub repo automatically?
  phrasing_ops: 1
  slug: cloudflare-github-integration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Google Tag Gateway API from Cloudflare — 1 operation(s) for google tag gateway.
  name: Cloudflare Google Tag Gateway API
  phrasing_intents:
  - id: zone-settings-get-google-tag-gateway-config
    intent: Get the Google Tag Gateway config
    question: Is Google Tag Gateway enabled on my zone?
  - id: zone-settings-change-google-tag-gateway-config
    intent: Enable or disable Google Tag Gateway
    question: How do I turn on Google Tag Gateway for a zone?
  phrasing_ops: 2
  slug: cloudflare-google-tag-gateway-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Groups API from Cloudflare — 4 operation(s) for groups.
  name: Cloudflare Groups API
  phrasing_intents:
  - id: get_GroupList
    intent: List groups in CloudForce One
    question: Which groups exist in my CloudForce One dataset?
  - id: post_GroupCreate
    intent: Create a group in CloudForce One
    question: How do I create a new group in CloudForce One?
  - id: delete_GroupDelete
    intent: Delete a group in CloudForce One
    question: How do I delete a group from CloudForce One?
  - id: get_GroupRead
    intent: Read a group in CloudForce One
    question: What is the name and description of a group?
  - id: put_GroupUpdate
    intent: Update a group in CloudForce One
    question: Can I rename or redescribe an existing group?
  - id: get_GroupMemberList
    intent: List members of a group
    question: Who are the members of a group?
  - id: post_GroupMemberCreate
    intent: Add a member to a group
    question: How do I add a user to a group?
  - id: delete_GroupMemberDelete
    intent: Remove a member from a group
    question: How do I remove someone from a group?
  phrasing_ops: 8
  slug: cloudflare-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Health API from Cloudflare — 1 operation(s) for health.
  name: Cloudflare Health API
  phrasing_intents:
  - id: monolithHealthCheck
    intent: Check the API monolith's health
    question: Is the Cloudflare API monolith up?
  phrasing_ops: 1
  slug: cloudflare-health-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Health Checks API from Cloudflare — 6 operation(s) for health checks.
  name: Cloudflare Health Checks API
  phrasing_intents:
  - id: health-checks-list-health-checks
    intent: List health checks on a zone
    question: Which health checks are configured on my zone?
  - id: health-checks-create-health-check
    intent: Create a health check on a zone
    question: How do I monitor an origin server with a health check?
  - id: health-checks-create-preview-health-check
    intent: Preview a health check before saving
    question: Can I test a health check configuration without saving it?
  - id: health-checks-delete-preview-health-check
    intent: Delete a preview health check
    question: Can I discard a health check I previewed?
  - id: health-checks-health-check-preview-details
    intent: Get a preview health check
    question: What does a preview health check look like?
  - id: health-checks-delete-health-check
    intent: Delete a health check
    question: How do I stop monitoring an origin with a health check?
  - id: health-checks-health-check-details
    intent: Get a health check
    question: Is a particular health check configured on my zone?
  - id: health-checks-patch-health-check
    intent: Patch a health check
    question: Can I change just the timeout on a health check?
  phrasing_ops: 15
  slug: cloudflare-health-checks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Hyperdrive API from Cloudflare — 4 operation(s) for hyperdrive.
  name: Cloudflare Hyperdrive API
  phrasing_intents:
  - id: list-hyperdrive
    intent: List Hyperdrive configurations
    question: Which Hyperdrive configurations are set up in my account?
  - id: create-hyperdrive
    intent: Create a Hyperdrive configuration
    question: How do I set up a Hyperdrive connection to my database?
  - id: delete-hyperdrive
    intent: Delete a Hyperdrive configuration
    question: Can I delete a Hyperdrive config I no longer use?
  - id: get-hyperdrive
    intent: Get a Hyperdrive configuration
    question: What origin and caching settings does one Hyperdrive config have?
  - id: patch-hyperdrive
    intent: Update fields of a Hyperdrive config
    question: Can I raise the connection limit on a Hyperdrive without resending the origin?
  - id: update-hyperdrive
    intent: Replace a Hyperdrive configuration
    question: How do I replace a Hyperdrive config with a full origin and name?
  - id: restart-hyperdrive
    intent: Restart a Hyperdrive connection pool
    question: How do I restart the connection pool for a Hyperdrive without changing its config?
  - id: create-hyperdrive-database-signature
    intent: Create a signature for a Cloudflare-billed database
    question: How do I get a signed authorization to create a database billed through Cloudflare?
  phrasing_ops: 8
  slug: cloudflare-hyperdrive-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Image Registries API from Cloudflare — 3 operation(s) for image registries.
  name: Cloudflare Image Registries API
  phrasing_intents:
  - id: listImageRegistries
    intent: List configured image registries
    question: Which private image registries have I configured for Containers?
  - id: createImageRegistry
    intent: Configure a private external registry
    question: How do I let Containers pull images from a private registry?
  - id: deleteImageRegistry
    intent: Remove a configured registry
    question: How do I stop Containers from pulling images from a registry?
  - id: generateImageRegistryCredentials
    intent: Generate credentials for a registry
    question: How do I get a JWT to pull images from a configured registry?
  phrasing_ops: 4
  slug: cloudflare-image-registries-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Indicator API from Cloudflare — 9 operation(s) for indicator.
  name: Cloudflare Indicator API
  phrasing_intents:
  - id: get_IndicatorListLegacy
    intent: List indicators (legacy endpoint)
    question: Is there an older endpoint for listing indicators by dataset?
  - id: post_IndicatorCreateBulk
    intent: Create indicators in bulk
    question: Can I add many indicators to a dataset at once?
  - id: post_IndicatorCreate
    intent: Create one indicator
    question: How do I add a single indicator to a dataset?
  - id: get_IndicatorTagsList
    intent: List mirrored indicator tags
    question: Which tags are mirrored for an indicator dataset?
  - id: delete_IndicatorDelete
    intent: Delete an indicator
    question: How do I remove an indicator from a dataset?
  - id: get_IndicatorRead
    intent: Read an indicator
    question: What type and value does a specific indicator have?
  - id: patch_IndicatorUpdate
    intent: Update an indicator
    question: Can I change an indicator's value or tags?
  - id: get_IndicatorRelationshipsList
    intent: List relationships for an indicator
    question: Which events or indicators are related to a given indicator?
  phrasing_ops: 13
  slug: cloudflare-indicator-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Indicator Types API from Cloudflare — 2 operation(s) for indicator types.
  name: Cloudflare Indicator Types API
  phrasing_intents:
  - id: get_IndicatorTypesList
    intent: List indicator types across datasets
    question: Which indicator types are available across my datasets?
  - id: get_LegacyIndicatorTypesList
    intent: List all indicator types (deprecated)
    question: Is there an older endpoint that lists every indicator type?
  phrasing_ops: 2
  slug: cloudflare-indicator-types-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Indicators API from Cloudflare — 1 operation(s) for indicators.
  name: Cloudflare Indicators API
  phrasing_intents:
  - id: post_IndicatorTypeCreate
    intent: Create a CloudForce One indicator type
    question: How do I add a new indicator type to a CloudForce One dataset?
  phrasing_ops: 1
  slug: cloudflare-indicators-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Infrastructure Access Targets API from Cloudflare — 5 operation(s) for infrastructure access targets.
  name: Cloudflare Infrastructure Access Targets API
  phrasing_intents:
  - id: infra-targets-list
    intent: List infrastructure access targets
    question: Which servers are set up as infrastructure access targets in my account?
  - id: infra-targets-post
    intent: Create an infrastructure access target
    question: How do I add a new server as an infrastructure access target?
  - id: infra-targets-delete-batch
    intent: Bulk delete targets (deprecated)
    question: Is the older bulk delete for infrastructure targets still supported?
  - id: infra-targets-put-batch
    intent: Bulk add infrastructure access targets
    question: Can I add several infrastructure targets in one request?
  - id: infra-targets-delete-batch-post
    intent: Bulk delete infrastructure targets
    question: How do I remove several infrastructure access targets at once?
  - id: infra-targets-post-batch-tags
    intent: Replace tags on existing targets
    question: Can I update the tags on targets that already exist?
  - id: infra-targets-delete
    intent: Delete an infrastructure access target
    question: How do I remove a single infrastructure access target?
  - id: infra-targets-get
    intent: Get an infrastructure access target
    question: What hostname and IP does a specific infrastructure target have?
  phrasing_ops: 9
  slug: cloudflare-infrastructure-access-targets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Instant Logs jobs for a zone API from Cloudflare — 1 operation(s) for instant logs jobs for a zone.
  name: Cloudflare Instant Logs jobs for a zone API
  phrasing_intents:
  - id: get-zones-zone_id-logpush-edge-jobs
    intent: List Instant Logs jobs for a zone
    question: Which Instant Logs jobs are running on my zone?
  - id: post-zones-zone_id-logpush-edge-jobs
    intent: Create an Instant Logs job for a zone
    question: How do I start streaming logs from my zone to a destination?
  phrasing_ops: 2
  slug: cloudflare-instant-logs-jobs-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Integrations API from Cloudflare — 4 operation(s) for integrations.
  name: Cloudflare Integrations API
  phrasing_intents:
  - id: list_integrations_v2
    intent: List account integrations
    question: Which integrations are connected to my account?
  - id: create_integration_v2
    intent: Connect an application integration
    question: How do I connect a new integration to my account?
  - id: delete_integration_v2
    intent: Delete an integration
    question: How do I disconnect an integration from my account?
  - id: get_integration_v2
    intent: Get an integration's details
    question: What use cases and permissions does a specific integration have?
  - id: update_integration_v2
    intent: Update an integration's permissions or credentials
    question: Can I change the DLP profiles a One integration is granted?
  - id: pause_integration_v2
    intent: Pause an integration
    question: How do I stop crawlers on an integration?
  - id: resume_integration_v2
    intent: Resume a paused integration
    question: How do I restart crawlers on a paused integration?
  phrasing_ops: 7
  slug: cloudflare-integrations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Interconnects API from Cloudflare — 5 operation(s) for interconnects.
  name: Cloudflare Interconnects API
  phrasing_intents:
  - id: list_interconnects
    intent: List CNI interconnects
    question: Which physical and virtual interconnects are configured for my account?
  - id: create_interconnect
    intent: Create a CNI interconnect
    question: How do I connect my network to Cloudflare's network with an interconnect?
  - id: delete_interconnect
    intent: Delete an interconnect
    question: How do I remove an interconnect I no longer need?
  - id: get_interconnect
    intent: Get an interconnect's configuration
    question: What is the current configuration of a specific interconnect?
  - id: get_interconnect_loa
    intent: Download an interconnect's LOA
    question: Where do I get the Letter of Authorization for a physical cross-connect?
  - id: get_interconnect_loa_default_name
    intent: Get the default LOA customer name
    question: What name would appear on an interconnect's LOA if I don't provide one?
  - id: get_interconnect_status
    intent: Check an interconnect's status
    question: Is my interconnect up and what are its traffic metrics?
  phrasing_ops: 7
  slug: cloudflare-interconnects-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The IP Access rules for a user API from Cloudflare — 2 operation(s) for ip access rules for a user.
  name: Cloudflare IP Access rules for a user API
  phrasing_intents:
  - id: ip-access-rules-for-a-user-list-ip-access-rules
    intent: List user-level IP access rules
    question: Which IP addresses are blocked or allowed across all my zones?
  - id: ip-access-rules-for-a-user-create-an-ip-access-rule
    intent: Create a user-level IP access rule
    question: How do I block an IP address across every zone I own?
  - id: ip-access-rules-for-a-user-delete-an-ip-access-rule
    intent: Delete a user-level IP access rule
    question: How do I remove an IP access rule that applies to all my zones?
  - id: ip-access-rules-for-a-user-get-an-ip-access-rule
    intent: Get a user-level IP access rule
    question: What does a specific user-level access rule do?
  - id: ip-access-rules-for-a-user-update-an-ip-access-rule
    intent: Update a user-level IP access rule
    question: Can I change the action of an existing user-level access rule?
  phrasing_ops: 5
  slug: cloudflare-ip-access-rules-for-a-user-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The IP Access rules for a zone API from Cloudflare — 2 operation(s) for ip access rules for a zone.
  name: Cloudflare IP Access rules for a zone API
  phrasing_intents:
  - id: ip-access-rules-for-a-zone-list-ip-access-rules
    intent: List IP access rules for a zone
    question: Which IP addresses are blocked or allowed on my zone?
  - id: ip-access-rules-for-a-zone-create-an-ip-access-rule
    intent: Create an IP access rule for a zone
    question: How do I block an IP address on a single zone?
  - id: ip-access-rules-for-a-zone-delete-an-ip-access-rule
    intent: Delete an IP access rule from a zone
    question: How do I remove a zone-level IP block?
  - id: ip-access-rules-for-a-zone-update-an-ip-access-rule
    intent: Update an IP access rule on a zone
    question: Can I change the action of an existing zone access rule?
  phrasing_ops: 4
  slug: cloudflare-ip-access-rules-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The IP Access rules for an account API from Cloudflare — 2 operation(s) for ip access rules for an account.
  name: Cloudflare IP Access rules for an account API
  phrasing_intents:
  - id: ip-access-rules-for-an-account-list-ip-access-rules
    intent: List account-level IP access rules
    question: Which IP addresses are blocked or allowed across all my account's zones?
  - id: ip-access-rules-for-an-account-create-an-ip-access-rule
    intent: Create an account-level IP access rule
    question: How do I block or allow an IP address across every zone in an account?
  - id: ip-access-rules-for-an-account-delete-an-ip-access-rule
    intent: Delete an account-level IP access rule
    question: How do I remove an IP access rule that applies across all my zones?
  - id: ip-access-rules-for-an-account-get-an-ip-access-rule
    intent: Get an account-level IP access rule
    question: What addressed range and action does a specific account-level access rule use?
  - id: ip-access-rules-for-an-account-update-an-ip-access-rule
    intent: Update an account-level IP access rule
    question: How do I change the action of an IP access rule that applies to all my zones?
  phrasing_ops: 5
  slug: cloudflare-ip-access-rules-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The IP Address Management Address Maps API from Cloudflare — 5 operation(s) for ip address management address maps.
  name: Cloudflare IP Address Management Address Maps API
  phrasing_intents:
  - id: ip-address-management-address-maps-list-address-maps
    intent: List address maps
    question: Which address maps exist in my account?
  - id: ip-address-management-address-maps-create-address-map
    intent: Create an address map
    question: How do I create an address map to group my IPs?
  - id: ip-address-management-address-maps-delete-address-map
    intent: Delete an address map
    question: How do I delete an address map?
  - id: ip-address-management-address-maps-address-map-details
    intent: Get an address map
    question: What IPs and zones does a specific address map cover?
  - id: ip-address-management-address-maps-update-address-map
    intent: Update an address map
    question: How do I change the default SNI on an address map?
  - id: ip-address-management-address-maps-remove-an-account-membership-from-an-address-map
    intent: Remove an account from an address map
    question: How do I take an account off an address map?
  - id: ip-address-management-address-maps-add-an-account-membership-to-an-address-map
    intent: Add an account to an address map
    question: How do I assign an account to an address map?
  - id: ip-address-management-address-maps-remove-an-ip-from-an-address-map
    intent: Remove an IP from an address map
    question: How do I remove an IP from an address map?
  phrasing_ops: 11
  slug: cloudflare-ip-address-management-address-maps-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The IP Address Management BGP Prefixes API from Cloudflare — 2 operation(s) for ip address management bgp prefixes.
  name: Cloudflare IP Address Management BGP Prefixes API
  phrasing_intents:
  - id: ip-address-management-prefixes-list-bgp-prefixes
    intent: List BGP prefixes for an IP prefix
    question: Which subnets are advertised for a given IP prefix?
  - id: ip-address-management-prefixes-create-bgp-prefix
    intent: Create a BGP prefix
    question: How do I advertise a subnet from my IP prefix?
  - id: ip-address-management-prefixes-delete-bgp-prefix
    intent: Delete a BGP prefix
    question: Can I delete a BGP prefix that is still advertised?
  - id: ip-address-management-prefixes-fetch-bgp-prefix
    intent: Get a BGP prefix
    question: What ASN prepend and auto-advertise settings does a BGP prefix have?
  - id: ip-address-management-prefixes-update-bgp-prefix
    intent: Advertise or withdraw a BGP prefix
    question: How do I advertise a BGP prefix on demand?
  phrasing_ops: 5
  slug: cloudflare-ip-address-management-bgp-prefixes-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The IP Address Management Dynamic Advertisement API from Cloudflare — 1 operation(s) for ip address management dynamic advertisement.
  name: Cloudflare IP Address Management Dynamic Advertisement API
  phrasing_intents:
  - id: ip-address-management-dynamic-advertisement-get-advertisement-status
    intent: Check whether an IP prefix is advertised over BGP
    question: Is my IP prefix currently advertised over BGP?
  - id: ip-address-management-dynamic-advertisement-update-prefix-dynamic-advertisement-status
    intent: Advertise or withdraw an IP prefix over BGP
    question: How do I advertise my IP prefix over BGP?
  phrasing_ops: 2
  slug: cloudflare-ip-address-management-dynamic-advertisement-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The IP Address Management Leases API from Cloudflare — 1 operation(s) for ip address management leases.
  name: Cloudflare IP Address Management Leases API
  phrasing_intents:
  - id: ip-address-management-list-leases
    intent: List IP address leases
    question: Which IP address leases does my account own?
  phrasing_ops: 1
  slug: cloudflare-ip-address-management-leases-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The IP Address Management Prefix Delegation API from Cloudflare — 2 operation(s) for ip address management prefix delegation.
  name: Cloudflare IP Address Management Prefix Delegation API
  phrasing_intents:
  - id: ip-address-management-prefix-delegation-list-prefix-delegations
    intent: List delegations of an account prefix
    question: Which accounts have been delegated my account's IP prefix?
  - id: ip-address-management-prefix-delegation-create-prefix-delegation
    intent: Delegate an account prefix to another account
    question: How do I hand out a chunk of my account's IP prefix to another account?
  - id: ip-address-management-prefix-delegation-delete-prefix-delegation
    intent: Revoke an account prefix delegation
    question: Can I take back an IP prefix delegation I gave to another account?
  phrasing_ops: 3
  slug: cloudflare-ip-address-management-prefix-delegation-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The IP Address Management Prefixes API from Cloudflare — 5 operation(s) for ip address management prefixes.
  name: Cloudflare IP Address Management Prefixes API
  phrasing_intents:
  - id: ip-address-management-prefixes-upload-loa-document
    intent: Upload an LOA document
    question: How do I submit a Letter of Authorization for my IP addressing?
  - id: ip-address-management-prefixes-download-loa-document
    intent: Download an LOA document
    question: Can I download a Letter of Authorization I uploaded?
  - id: ip-address-management-prefixes-list-prefixes
    intent: List address blocks owned by the account
    question: Which address blocks does my account own?
  - id: ip-address-management-prefixes-add-prefix
    intent: Add an address block to the account
    question: How do I add an address block to my account?
  - id: ip-address-management-prefixes-delete-prefix
    intent: Delete an unapproved address block
    question: Can I delete an address block that hasn't been approved yet?
  - id: ip-address-management-prefixes-prefix-details
    intent: Get details of one address block
    question: What are the details of a specific address block?
  - id: ip-address-management-prefixes-update-prefix-description
    intent: Change the description of an address block
    question: Can I rename an address block by changing its description?
  - id: ip-address-management-prefixes-validate-prefix
    intent: Validate an address block
    question: How do I check that an address block is valid before advertising it?
  phrasing_ops: 8
  slug: cloudflare-ip-address-management-prefixes-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The IP Address Management Service Bindings API from Cloudflare — 3 operation(s) for ip address management service bindings.
  name: Cloudflare IP Address Management Service Bindings API
  phrasing_intents:
  - id: ip-address-management-service-bindings-list-service-bindings
    intent: List service bindings on an IP prefix
    question: Which Cloudflare services is my IP prefix currently bound to?
  - id: ip-address-management-service-bindings-create-service-binding
    intent: Bind an IP prefix to a Cloudflare service
    question: How do I route traffic on my BYOIP prefix to a Cloudflare service?
  - id: ip-address-management-service-bindings-delete-service-binding
    intent: Delete a service binding
    question: How do I stop routing traffic on a prefix to a service?
  - id: ip-address-management-service-bindings-get-service-binding
    intent: Get one service binding
    question: What service does a specific binding on my prefix route to?
  - id: ip-address-management-service-bindings-list-services
    intent: List services available for IP prefixes
    question: Which Cloudflare services can I bind my BYOIP prefix to?
  phrasing_ops: 5
  slug: cloudflare-ip-address-management-service-bindings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The IP Intelligence API from Cloudflare — 1 operation(s) for ip intelligence.
  name: Cloudflare IP Intelligence API
  phrasing_intents:
  - id: ip-intelligence-get-ip-overview
    intent: Look up an IP address's geolocation and threat categories
    question: What country, city and ASN is a given IP address from?
  phrasing_ops: 1
  slug: cloudflare-ip-intelligence-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The IP List API from Cloudflare — 1 operation(s) for ip list.
  name: Cloudflare IP List API
  phrasing_intents:
  - id: ip-list-get-ip-lists
    intent: List available IP lists
    question: Which IP list categories like botnetcc, malware and tor are available?
  phrasing_ops: 1
  slug: cloudflare-ip-list-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The IP Profiles API from Cloudflare — 2 operation(s) for ip profiles.
  name: Cloudflare IP Profiles API
  phrasing_intents:
  - id: list-ip-profiles
    intent: List WARP Device IP profiles
    question: Which WARP Device IP profiles are configured in my account?
  - id: create-ip-profile
    intent: Create a WARP Device IP profile
    question: How do I assign a subnet to devices matching a wirefilter expression?
  - id: delete-ip-profile
    intent: Delete a WARP Device IP profile
    question: How do I remove a Device IP profile?
  - id: get-ip-profile
    intent: Get a WARP Device IP profile
    question: What subnet and precedence does one Device IP profile use?
  - id: update-ip-profile
    intent: Update a WARP Device IP profile
    question: Can I change the subnet on an existing Device IP profile?
  phrasing_ops: 5
  slug: cloudflare-ip-profiles-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Issues API from Cloudflare — 11 operation(s) for issues.
  name: Cloudflare Issues API
  phrasing_intents:
  - id: issues.list
    intent: List detected issues
    question: Which issues have been detected in my Workers account?
  - id: issues.automations.list
    intent: List issue automations
    question: What issue automations are configured for my account?
  - id: issues.automations.create
    intent: Create an issue automation
    question: How do I auto-close issues after a set number of occurrences?
  - id: issues.automations.delete
    intent: Delete an issue automation
    question: How do I delete an issue automation without losing its run history?
  - id: issues.automations.get
    intent: Get an issue automation
    question: What policy and settings does a specific issue automation use?
  - id: issues.automations.update
    intent: Update an issue automation
    question: How do I change the policy an issue automation uses?
  - id: issues.groups.create
    intent: Group issues together
    question: How do I group several issues under one title?
  - id: issues.groups.delete
    intent: Dissolve an issue group
    question: How do I turn a grouped issue back into standalone issues?
  phrasing_ops: 15
  slug: cloudflare-issues-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Keyless SSL for a Zone API from Cloudflare — 2 operation(s) for keyless ssl for a zone.
  name: Cloudflare Keyless SSL for a Zone API
  phrasing_intents:
  - id: keyless-ssl-for-a-zone-list-keyless-ssl-configurations
    intent: List keyless SSL configurations for a zone
    question: Which keyless SSL configurations are set up on my zone?
  - id: keyless-ssl-for-a-zone-create-keyless-ssl-configuration
    intent: Create a keyless SSL configuration
    question: How do I set up keyless SSL so private keys never leave my infrastructure?
  - id: keyless-ssl-for-a-zone-delete-keyless-ssl-configuration
    intent: Delete a keyless SSL configuration
    question: How do I stop keyless SSL from being used on a zone?
  - id: keyless-ssl-for-a-zone-get-keyless-ssl-configuration
    intent: Get a keyless SSL configuration
    question: What host and port does one keyless SSL configuration use?
  - id: keyless-ssl-for-a-zone-edit-keyless-ssl-configuration
    intent: Edit a keyless SSL configuration
    question: Can I change the host or port of an existing keyless SSL configuration?
  phrasing_ops: 5
  slug: cloudflare-keyless-ssl-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Leaked Credential Checks API from Cloudflare — 3 operation(s) for leaked credential checks.
  name: Cloudflare Leaked Credential Checks API
  phrasing_intents:
  - id: waf-product-api-leaked-credentials-get-status
    intent: Check whether leaked credential checks are on
    question: Is Cloudflare scanning my requests for leaked passwords?
  - id: waf-product-api-leaked-credentials-set-status
    intent: Turn leaked credential checks on or off
    question: How do I stop Cloudflare from scanning login requests for leaked passwords?
  - id: waf-product-api-leaked-credentials-list-detections
    intent: List custom credential detection locations
    question: Where have I told the WAF to look for usernames and passwords?
  - id: waf-product-api-leaked-credentials-create-detection
    intent: Add a custom credential detection location
    question: How do I teach the WAF to find passwords in my JSON login body?
  - id: waf-product-api-leaked-credentials-delete-detection
    intent: Delete a custom credential detection location
    question: How do I remove a custom detection location from leaked credential checks?
  - id: waf-product-api-leaked-credentials-get-detection
    intent: Get a custom credential detection location
    question: What username and password expressions does a custom detection location use?
  - id: waf-product-api-leaked-credentials-update-detection
    intent: Update a custom credential detection location
    question: How do I change the password expression of an existing credential check detection?
  phrasing_ops: 7
  slug: cloudflare-leaked-credential-checks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Lists API from Cloudflare — 5 operation(s) for lists.
  name: Cloudflare Lists API
  phrasing_intents:
  - id: lists-get-lists
    intent: List rule lists in an account
    question: What rule lists exist in my account?
  - id: lists-create-a-list
    intent: Create a rule list
    question: How do I create a list of IP addresses or hostnames for filtering?
  - id: lists-get-bulk-operation-status
    intent: Check a bulk list operation
    question: Has my bulk operation on a list finished?
  - id: lists-delete-a-list
    intent: Delete a rule list
    question: How do I delete a list and all its items?
  - id: lists-get-a-list
    intent: Get a rule list
    question: What kind and description does a specific list have?
  - id: lists-update-a-list
    intent: Update a list's description
    question: Can I change the description of an existing list?
  - id: lists-delete-list-items
    intent: Remove items from a list
    question: How do I remove specific items from a list?
  - id: lists-get-list-items
    intent: List items in a rule list
    question: What items are in a particular list?
  phrasing_ops: 11
  slug: cloudflare-lists-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Live streams API from Cloudflare — 11 operation(s) for live streams.
  name: Cloudflare Live streams API
  phrasing_intents:
  - id: get-livestream-analytics-daywise
    intent: Get day-wise livestream analytics
    question: How many viewers did each of my livestreams have each day?
  - id: get-livestream-analytics-complete
    intent: Get overall livestream analytics
    question: What are the overall livestream analytics for my app?
  - id: fetch_all_livestreams
    intent: List livestreams for an app
    question: Which livestreams are running for my RealtimeKit app?
  - id: get-v2-livestreams-livestream-session-id
    intent: Get a livestream session by session ID
    question: How do I look up a livestream session by its session ID?
  - id: get-v2-livestream-session-livestream-id
    intent: Get a livestream and its sessions by livestream ID
    question: Can I see all the sessions that belong to a livestream I started?
  - id: get-v2-active-livestream-session-details
    intent: Get active livestream sessions for a livestream
    question: What livestream sessions are active right now for a livestream?
  - id: get-v2-meetings-meetingId-active-livestream
    intent: Get active livestreams for a meeting
    question: Which livestreams are currently active for a meeting?
  - id: stop_livestreaming
    intent: Stop livestreaming a meeting
    question: How do I stop livestreaming a meeting?
  phrasing_ops: 11
  slug: cloudflare-live-streams-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Live Tail API from Cloudflare — 2 operation(s) for live tail.
  name: Cloudflare Live Tail API
  phrasing_intents:
  - id: telemetry.live-tail.post
    intent: Start a Workers Live Tail session
    question: How do I stream real-time Workers logs to my terminal?
  - id: telemetry.live-tail.heartbeat.get
    intent: Keep a Workers Live Tail session alive
    question: How do I keep my Workers Live Tail session from timing out?
  phrasing_ops: 2
  slug: cloudflare-live-tail-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The LivestreamAnalytics API from Cloudflare — 2 operation(s) for livestreamanalytics.
  name: Cloudflare Livestream Analytics API
  phrasing_intents:
  - id: get-livestream-analytics-daywise
    intent: Get day-by-day livestream analytics
    question: How many viewers did each of my livestreams have each day?
  - id: get-livestream-analytics-complete
    intent: Get overall livestream analytics
    question: What are the overall viewership numbers for all my livestreams?
  phrasing_ops: 2
  slug: cloudflare-livestreamanalytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Load Balancer Healthcheck Events API from Cloudflare — 1 operation(s) for load balancer healthcheck events.
  name: Cloudflare Load Balancer Healthcheck Events API
  phrasing_intents:
  - id: load-balancer-healthcheck-events-list-healthcheck-events
    intent: List load balancer healthcheck events
    question: When did my load balancer pool go unhealthy?
  phrasing_ops: 1
  slug: cloudflare-load-balancer-healthcheck-events-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Load Balancer Monitors API from Cloudflare — 5 operation(s) for load balancer monitors.
  name: Cloudflare Load Balancer Monitors API
  phrasing_intents:
  - id: load-balancer-monitors-list-monitors
    intent: List load balancer monitors
    question: Which health monitors are configured for my load balancers?
  - id: load-balancer-monitors-create-monitor
    intent: Create a load balancer monitor
    question: How do I add a health check monitor for a load balancer pool?
  - id: load-balancer-monitors-delete-monitor
    intent: Delete a load balancer monitor
    question: How do I remove a load balancer monitor I no longer need?
  - id: load-balancer-monitors-monitor-details
    intent: Get a load balancer monitor
    question: What interval and timeout does one load balancer monitor use?
  - id: load-balancer-monitors-patch-monitor
    intent: Patch a load balancer monitor
    question: How do I change just the timeout of a load balancer monitor?
  - id: load-balancer-monitors-update-monitor
    intent: Replace a load balancer monitor
    question: How do I overwrite a load balancer monitor's full configuration?
  - id: load-balancer-monitors-preview-monitor
    intent: Preview a load balancer monitor
    question: How do I test a load balancer monitor against my pools before saving it?
  - id: load-balancer-monitors-list-monitor-references
    intent: List resources that reference a monitor
    question: Which load balancers and pools reference a given monitor?
  phrasing_ops: 9
  slug: cloudflare-load-balancer-monitors-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Load Balancer Pools API from Cloudflare — 5 operation(s) for load balancer pools.
  name: Cloudflare Load Balancer Pools API
  phrasing_intents:
  - id: load-balancer-pools-list-pools
    intent: List load balancer pools
    question: Which load balancer pools have I configured?
  - id: load-balancer-pools-patch-pools
    intent: Update several load balancer pools at once
    question: Can I change the notification email on many pools in one request?
  - id: load-balancer-pools-create-pool
    intent: Create a load balancer pool
    question: How do I create a pool of origins for load balancing?
  - id: load-balancer-pools-delete-pool
    intent: Delete a load balancer pool
    question: How do I remove a load balancer pool I no longer use?
  - id: load-balancer-pools-pool-details
    intent: Get a load balancer pool's details
    question: What origins and settings does a specific load balancer pool have?
  - id: load-balancer-pools-patch-pool
    intent: Change a load balancer pool's settings
    question: Can I disable a load balancer pool without deleting it?
  - id: load-balancer-pools-update-pool
    intent: Replace a load balancer pool's settings
    question: How do I fully replace a load balancer pool's configuration?
  - id: load-balancer-pools-pool-health-details
    intent: Check a load balancer pool's health
    question: Is my load balancer pool currently healthy?
  phrasing_ops: 10
  slug: cloudflare-load-balancer-pools-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Load Balancer Regions API from Cloudflare — 3 operation(s) for load balancer regions.
  name: Cloudflare Load Balancer Regions API
  phrasing_intents:
  - id: load-balancer-regions-list-regions
    intent: List load balancer regions
    question: Which regions are mapped for my load balancers?
  - id: load-balancer-regions-get-region
    intent: Get a load balancer region mapping
    question: What does one load balancer region mapping contain?
  - id: user-load-balancer-regions-list-regions
    intent: List my load balancer regions
    question: Which regions are mapped for my user account?
  phrasing_ops: 3
  slug: cloudflare-load-balancer-regions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Load Balancers API from Cloudflare — 2 operation(s) for load balancers.
  name: Cloudflare Load Balancers API
  phrasing_intents:
  - id: load-balancers-list-load-balancers
    intent: List load balancers for a zone
    question: Which load balancers are configured for my zone?
  - id: load-balancers-create-load-balancer
    intent: Create a load balancer
    question: How do I set up a new load balancer for my zone?
  - id: load-balancers-delete-load-balancer
    intent: Delete a load balancer
    question: How do I remove a load balancer from my zone?
  - id: load-balancers-load-balancer-details
    intent: Get a load balancer's details
    question: What pools and fallback does a specific load balancer use?
  - id: load-balancers-patch-load-balancer
    intent: Patch a load balancer's settings
    question: Can I change just the TTL of an existing load balancer?
  - id: load-balancers-update-load-balancer
    intent: Replace a load balancer's pools and fallback
    question: How do I replace the pools and fallback of an existing load balancer?
  phrasing_ops: 6
  slug: cloudflare-load-balancers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Log Explorer Datasets API from Cloudflare — 6 operation(s) for log explorer datasets.
  name: Cloudflare Log Explorer Datasets API
  phrasing_intents:
  - id: accounts-logs-explorer-datasets-list
    intent: List account Log Explorer datasets
    question: Which Log Explorer datasets are configured for my account?
  - id: accounts-logs-explorer-datasets-create
    intent: Create an account Log Explorer dataset
    question: How do I start logging HTTP requests into Log Explorer for my account?
  - id: accounts-logs-explorer-datasets-available-list
    intent: List account dataset types
    question: What dataset types can I create for my account?
  - id: accounts-logs-explorer-datasets-delete
    intent: Delete an account Log Explorer dataset
    question: How do I delete a Log Explorer dataset from my account?
  - id: accounts-logs-explorer-datasets-get
    intent: Get an account Log Explorer dataset
    question: How do I see the fields enabled on an account dataset?
  - id: accounts-logs-explorer-datasets-update
    intent: Update an account Log Explorer dataset
    question: How do I turn off log ingest for an account dataset?
  - id: zones-logs-explorer-datasets-list
    intent: List zone Log Explorer datasets
    question: Which Log Explorer datasets are configured for my zone?
  - id: zones-logs-explorer-datasets-create
    intent: Create a Log Explorer dataset
    question: How do I start logging HTTP requests in the Log Explorer for a zone?
  phrasing_ops: 12
  slug: cloudflare-log-explorer-datasets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Log Explorer Queries API from Cloudflare — 2 operation(s) for log explorer queries.
  name: Cloudflare Log Explorer Queries API
  phrasing_intents:
  - id: accounts-logs-explorer-query-get
    intent: Run an account log SQL query (deprecated)
    question: Can I still run account-level log queries with a SQL string in the URL?
  - id: accounts-logs-explorer-query-post
    intent: Run a SQL query on account logs
    question: How do I query account-level log datasets with SQL?
  - id: zones-logs-explorer-query-get
    intent: Run a zone log query via deprecated GET
    question: Is the GET zone log explorer endpoint deprecated?
  - id: zones-logs-explorer-query-post
    intent: Run a SQL query on zone logs
    question: How do I run a SQL query against a zone's log datasets using the request body?
  phrasing_ops: 4
  slug: cloudflare-log-explorer-queries-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Logcontrol CMB config for an account API from Cloudflare — 1 operation(s) for logcontrol cmb config for an account.
  name: Cloudflare Logcontrol CMB config for an account API
  phrasing_intents:
  - id: delete-accounts-account_id-logs-control-cmb-config
    intent: Delete the CMB log control config
    question: How do I remove the CMB log control config?
  - id: get-accounts-account_id-logs-control-cmb-config
    intent: Get the CMB log control config
    question: What regions are allowed for CMB log access in my account?
  - id: post-accounts-account_id-logs-control-cmb-config
    intent: Update the CMB log control config
    question: How do I allow CMB log access from a specific region?
  phrasing_ops: 3
  slug: cloudflare-logcontrol-cmb-config-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The logo_match API from Cloudflare — 7 operation(s) for logo_match.
  name: Cloudflare Logo Match API
  phrasing_intents:
  - id: getAccountsAccountIdBrandProtectionLogoMatches
    intent: List logo matches
    question: Which websites are infringing my brand logo?
  - id: getAccountsAccountIdBrandProtectionLogoMatchesDownload
    intent: Download logo matches as CSV
    question: Can I export logo matches to a CSV file?
  - id: getAccountsAccountIdBrandProtectionLogos
    intent: List saved logo queries
    question: What logo queries have I saved?
  - id: postAccountsAccountIdBrandProtectionLogos
    intent: Save a logo for protection
    question: How do I upload a brand logo so it gets matched?
  - id: deleteAccountsAccountIdBrandProtectionLogosLogoId
    intent: Delete a saved logo query
    question: How do I remove a brand logo from protection?
  - id: getAccountsAccountIdBrandProtectionLogosLogoId
    intent: Get a saved logo query
    question: What are the details of one saved logo query?
  - id: postAccountsAccountIdBrandProtectionScanLogo
    intent: Scan a page for a logo
    question: Can I upload an image and have it matched against my brand logos?
  - id: postAccountsAccountIdBrandProtectionScanPage
    intent: Scan a URL for a logo
    question: How do I check a website for my brand logo?
  phrasing_ops: 9
  slug: cloudflare-logo-match-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Logpull API from Cloudflare — 2 operation(s) for logpull.
  name: Cloudflare Logpull API
  phrasing_intents:
  - id: logpull-list-log-files
    intent: List log files in R2
    question: Which R2 objects hold my account's logs for a time range?
  - id: logpull-retrieve-logs
    intent: Retrieve logs from R2
    question: How do I download the actual log data stored in R2?
  phrasing_ops: 2
  slug: cloudflare-logpull-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Logpush jobs for a zone API from Cloudflare — 9 operation(s) for logpush jobs for a zone.
  name: Cloudflare Logpush jobs for a zone API
  phrasing_intents:
  - id: get-zones-zone_id-logpush-datasets-dataset_id-fields
    intent: List fields available for a Logpush dataset
    question: Which fields can I include in a Logpush job for a dataset?
  - id: get-zones-zone_id-logpush-datasets-dataset_id-jobs
    intent: List Logpush jobs for a dataset
    question: Which Logpush jobs are pushing a particular dataset to my destination?
  - id: get-zones-zone_id-logpush-jobs
    intent: List Logpush jobs for a zone
    question: What Logpush jobs are set up for my zone?
  - id: post-zones-zone_id-logpush-jobs
    intent: Create a Logpush job
    question: How do I export my HTTP request logs to an S3 bucket?
  - id: delete-zones-zone_id-logpush-jobs-job_id
    intent: Delete a Logpush job
    question: How do I stop a Logpush job from exporting logs?
  - id: get-zones-zone_id-logpush-jobs-job_id
    intent: Get a Logpush job
    question: What destination and filter does a specific Logpush job use?
  - id: put-zones-zone_id-logpush-jobs-job_id
    intent: Update a Logpush job
    question: How do I change the destination of an existing Logpush job?
  - id: post-zones-zone_id-logpush-ownership
    intent: Get a Logpush ownership challenge
    question: How do I prove I own the S3 bucket I'm pushing logs to?
  phrasing_ops: 12
  slug: cloudflare-logpush-jobs-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Logpush jobs for an account API from Cloudflare — 9 operation(s) for logpush jobs for an account.
  name: Cloudflare Logpush jobs for an account API
  phrasing_intents:
  - id: get-accounts-account_id-logpush-datasets-dataset_id-fields
    intent: List fields available for a Logpush dataset
    question: Which fields can I push for a given dataset?
  - id: get-accounts-account_id-logpush-datasets-dataset_id-jobs
    intent: List Logpush jobs for a dataset
    question: Which Logpush jobs are pushing a particular dataset?
  - id: get-accounts-account_id-logpush-jobs
    intent: List Logpush jobs for an account
    question: What Logpush jobs exist for my account?
  - id: post-accounts-account_id-logpush-jobs
    intent: Create a Logpush job
    question: How do I push my HTTP logs to an S3 bucket?
  - id: delete-accounts-account_id-logpush-jobs-job_id
    intent: Delete a Logpush job
    question: How do I stop a Logpush job from pushing logs?
  - id: get-accounts-account_id-logpush-jobs-job_id
    intent: Get a Logpush job
    question: What are the settings of one Logpush job?
  - id: put-accounts-account_id-logpush-jobs-job_id
    intent: Update a Logpush job
    question: How do I change the destination of an existing Logpush job?
  - id: post-accounts-account_id-logpush-ownership
    intent: Get a Logpush ownership challenge
    question: How do I prove I own the S3 bucket I'm pushing logs to?
  phrasing_ops: 12
  slug: cloudflare-logpush-jobs-for-an-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Logpush transformers API from Cloudflare — 5 operation(s) for logpush transformers.
  name: Cloudflare Logpush transformers API
  phrasing_intents:
  - id: get-accounts-account_id-logpush-transformers
    intent: List log transformers
    question: Which custom SQL log transformers exist on my account?
  - id: post-accounts-account_id-logpush-transformers
    intent: Create a log transformer
    question: How do I create a custom SQL transformer for my logpush data?
  - id: post-accounts-account_id-logpush-transformers-preview
    intent: Preview a log transformer
    question: Can I test a SQL log transformer against one log record before saving it?
  - id: delete-accounts-account_id-logpush-transformers-transformer_id
    intent: Delete a log transformer
    question: How do I delete a log transformation I no longer use?
  - id: get-accounts-account_id-logpush-transformers-transformer_id
    intent: Get a log transformer
    question: What SQL does a specific log transformer contain?
  - id: put-accounts-account_id-logpush-transformers-transformer_id
    intent: Update a log transformer
    question: How do I change the SQL of an existing log transformer?
  - id: get-accounts-account_id-logpush-transformers-transformer_id-content
    intent: Get a log transformer's SQL
    question: Can I read the SQL of a log transformer at a specific version?
  - id: get-accounts-account_id-logpush-transformers-transformer_id-versions
    intent: List a log transformer's versions
    question: Which SQL versions has a log transformer had?
  phrasing_ops: 8
  slug: cloudflare-logpush-transformers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Logs Received API from Cloudflare — 4 operation(s) for logs received.
  name: Cloudflare Logs Received API
  phrasing_intents:
  - id: get-zones-zone_id-logs-control-retention-flag
    intent: Check the log retention flag
    question: Is log retention turned on for my zone's Logpull data?
  - id: post-zones-zone_id-logs-control-retention-flag
    intent: Set the log retention flag
    question: How do I turn log retention on for a zone?
  - id: get-zones-zone_id-logs-rayids-ray_id
    intent: Look up logs by ray ID
    question: Can I find the logs for a specific ray ID?
  - id: get-zones-zone_id-logs-received
    intent: Get logs received at the edge
    question: How do I pull the HTTP logs my zone received at the edge?
  - id: get-zones-zone_id-logs-received-fields
    intent: List available log fields
    question: Which fields can I include in edge log queries?
  phrasing_ops: 5
  slug: cloudflare-logs-received-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Account Apps API from Cloudflare — 2 operation(s) for magic account apps.
  name: Cloudflare Magic Account Apps API
  phrasing_intents:
  - id: magic-account-apps-list-apps
    intent: List Magic Apps on an account
    question: Which Magic Apps are configured on my account?
  - id: magic-account-apps-add-app
    intent: Create a Magic App
    question: How do I create a Magic App for an account?
  - id: magic-account-apps-delete-app
    intent: Delete a Magic App
    question: How do I delete a Magic App from an account?
  - id: magic-account-apps-patch-app
    intent: Change a Magic App's settings
    question: Can I change just the hostnames of a Magic App?
  - id: magic-account-apps-update-app
    intent: Replace a Magic App's settings
    question: How do I overwrite all settings of an existing Magic App?
  phrasing_ops: 5
  slug: cloudflare-magic-account-apps-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Magic BGP Filter Profiles API from Cloudflare — 2 operation(s) for magic bgp filter profiles.
  name: Cloudflare Magic BGP Filter Profiles API
  phrasing_intents:
  - id: magic-bgp-list-filter-profiles
    intent: List Magic BGP filter profiles
    question: Which BGP filter profiles exist for my Magic BGP account?
  - id: magic-bgp-create-filter-profile
    intent: Create a Magic BGP filter profile
    question: How do I block or allow BGP routes from certain prefixes with Magic BGP?
  - id: magic-bgp-delete-filter-profile
    intent: Delete a Magic BGP filter profile
    question: How do I remove a Magic BGP filter profile?
  - id: magic-bgp-get-filter-profile
    intent: Get a Magic BGP filter profile
    question: What targets and action does a specific Magic BGP filter profile use?
  - id: magic-bgp-update-filter-profile
    intent: Update a Magic BGP filter profile
    question: Can I change the targets in an existing Magic BGP filter profile?
  phrasing_ops: 5
  slug: cloudflare-magic-bgp-filter-profiles-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Magic BGP Settings API from Cloudflare — 1 operation(s) for magic bgp settings.
  name: Cloudflare Magic BGP Settings API
  phrasing_intents:
  - id: magic-bgp-get-settings
    intent: Get Magic BGP settings
    question: What default ASN and redistribution settings does Magic BGP use for my account?
  - id: magic-bgp-update-settings
    intent: Update Magic BGP settings
    question: How do I change the default ASN Magic BGP advertises from?
  phrasing_ops: 2
  slug: cloudflare-magic-bgp-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic CF1 Site Ramps API from Cloudflare — 2 operation(s) for magic cf1 site ramps.
  name: Cloudflare Magic CF1 Site Ramps API
  phrasing_intents:
  - id: magic-cf1-sites-list-cf1-site-ramps
    intent: List a CF1 Site's network ramps
    question: Which GRE tunnels, IPsec tunnels or interconnects are attached to my CF1 Site?
  - id: magic-cf1-sites-create-cf1-site-ramps
    intent: Create a network ramp on a CF1 Site
    question: How do I add a GRE tunnel to a CF1 Site?
  - id: magic-cf1-sites-delete-cf1-site-ramp
    intent: Delete a CF1 Site ramp
    question: How do I remove a GRE tunnel from a CF1 Site?
  - id: magic-cf1-sites-get-cf1-site-ramp
    intent: Get a CF1 Site ramp
    question: What are the details of one ramp on my CF1 Site?
  phrasing_ops: 4
  slug: cloudflare-magic-cf1-site-ramps-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Magic CF1 Sites API from Cloudflare — 2 operation(s) for magic cf1 sites.
  name: Cloudflare Magic CF1 Sites API
  phrasing_intents:
  - id: magic-cf1-sites-list-cf1-sites
    intent: List CF1 Sites
    question: What CF1 Sites exist for my Magic account?
  - id: magic-cf1-sites-create-cf1-sites
    intent: Create a CF1 site
    question: How do I spin up a new Magic CF1 site for my account?
  - id: magic-cf1-sites-delete-cf1-site
    intent: Delete a CF1 Site
    question: How do I remove a CF1 Site from my Magic account?
  - id: magic-cf1-sites-get-cf1-site
    intent: Get a CF1 Site
    question: How do I look up one CF1 Site by ID?
  - id: magic-cf1-sites-update-cf1-site
    intent: Update a CF1 Site
    question: How do I rename an existing CF1 Site?
  phrasing_ops: 5
  slug: cloudflare-magic-cf1-sites-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Connectors API from Cloudflare — 9 operation(s) for magic connectors.
  name: Cloudflare Magic Connectors API
  phrasing_intents:
  - id: mconn-connectors-list
    intent: List Magic WAN Connectors
    question: Which Magic WAN Connectors are registered to my account?
  - id: mconn-connectors-create
    intent: Create a Magic WAN Connector
    question: How do I register a new Magic WAN Connector?
  - id: mconn-connectors-delete
    intent: Delete a Magic WAN Connector
    question: How do I remove a Magic WAN Connector?
  - id: mconn-connectors-get
    intent: Get a Magic WAN Connector
    question: What are the details of one Magic WAN Connector?
  - id: mconn-connectors-edit
    intent: Edit a Magic WAN Connector's settings
    question: Can I change the interrupt window on a Magic WAN Connector without replacing it?
  - id: mconn-connectors-update
    intent: Update a Magic WAN connector's settings
    question: How do I block Magic WAN Connector upgrades on certain dates?
  - id: mconn-connector-interrupts-list
    intent: List Magic WAN Connector interrupts
    question: When are Magic WAN Connector upgrades interrupted?
  - id: mconn-connector-interrupts-create
    intent: Interrupt a Magic WAN Connector
    question: How do I reboot a Magic WAN Connector?
  phrasing_ops: 14
  slug: cloudflare-magic-connectors-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Magic GRE tunnels API from Cloudflare — 2 operation(s) for magic gre tunnels.
  name: Cloudflare Magic GRE tunnels API
  phrasing_intents:
  - id: magic-gre-tunnels-list-gre-tunnels
    intent: List Magic GRE tunnels
    question: Which GRE tunnels are configured on my account?
  - id: magic-gre-tunnels-create-gre-tunnels
    intent: Create a Magic GRE tunnel
    question: How do I set up a new Magic GRE tunnel?
  - id: magic-gre-tunnels-update-multiple-gre-tunnels
    intent: Update several Magic GRE tunnels at once
    question: Can I bulk update multiple GRE tunnels in one request?
  - id: magic-gre-tunnels-delete-gre-tunnel
    intent: Delete a Magic GRE tunnel
    question: How do I remove a Magic GRE tunnel?
  - id: magic-gre-tunnels-list-gre-tunnel-details
    intent: Get a Magic GRE tunnel's details
    question: What are the endpoints and health check settings of one GRE tunnel?
  - id: magic-gre-tunnels-update-gre-tunnel
    intent: Update a Magic GRE tunnel
    question: Can I change the endpoints or MTU of an existing GRE tunnel?
  phrasing_ops: 6
  slug: cloudflare-magic-gre-tunnels-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Magic Interconnects API from Cloudflare — 2 operation(s) for magic interconnects.
  name: Cloudflare Magic Interconnects API
  phrasing_intents:
  - id: magic-interconnects-list-interconnects
    intent: List Magic Interconnects
    question: Which Magic Interconnects are configured on my account?
  - id: magic-interconnects-update-multiple-interconnects
    intent: Update several Magic Interconnects at once
    question: How do I change MTU or BGP settings on many interconnects in one call?
  - id: magic-interconnects-list-interconnect-details
    intent: Get a Magic Interconnect's details
    question: What are the interface address and MTU of one Magic Interconnect?
  - id: magic-interconnects-update-interconnect
    intent: Update one Magic Interconnect
    question: How do I change the MTU or BGP settings of a single Magic Interconnect?
  phrasing_ops: 4
  slug: cloudflare-magic-interconnects-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Magic IPsec tunnels API from Cloudflare — 4 operation(s) for magic ipsec tunnels.
  name: Cloudflare Magic IPsec tunnels API
  phrasing_intents:
  - id: magic-ipsec-tunnels-list-ipsec-tunnels
    intent: List Magic IPsec tunnels
    question: Which Magic IPsec tunnels are configured on my account?
  - id: magic-ipsec-tunnels-create-ipsec-tunnels
    intent: Create a Magic IPsec tunnel
    question: How do I set up a Magic IPsec tunnel to my network?
  - id: magic-ipsec-tunnels-update-multiple-ipsec-tunnels
    intent: Update several Magic IPsec tunnels at once
    question: Can I update many Magic IPsec tunnels in a single request?
  - id: magic-ipsec-tunnels-set-pre-shared-keys-for-ipsec-tunnels
    intent: Set pre-shared keys for Magic IPsec tunnels
    question: How do I apply pre-shared keys to several Magic IPsec tunnels?
  - id: magic-ipsec-tunnels-delete-ipsec-tunnel
    intent: Delete a Magic IPsec tunnel
    question: How do I disable and remove a Magic IPsec tunnel?
  - id: magic-ipsec-tunnels-list-ipsec-tunnel-details
    intent: Get details of one Magic IPsec tunnel
    question: What are the settings of a specific Magic IPsec tunnel?
  - id: magic-ipsec-tunnels-update-ipsec-tunnel
    intent: Update one Magic IPsec tunnel
    question: How do I change the settings of a single Magic IPsec tunnel?
  - id: magic-ipsec-tunnels-generate-pre-shared-key-(-psk)-for-ipsec-tunnels
    intent: Generate a PSK for a Magic IPsec tunnel
    question: How do I generate a new pre-shared key for an IPsec tunnel?
  phrasing_ops: 8
  slug: cloudflare-magic-ipsec-tunnels-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Magic Network Monitoring Configuration API from Cloudflare — 2 operation(s) for magic network monitoring configuration.
  name: Cloudflare Magic Network Monitoring Configuration API
  phrasing_intents:
  - id: magic-network-monitoring-configuration-delete-account-configuration
    intent: Delete an account Magic Network Monitoring config
    question: How do I remove Magic Network Monitoring from an account?
  - id: magic-network-monitoring-configuration-list-account-configuration
    intent: Get an account's Magic Network Monitoring defaults
    question: What sampling rate and router IPs does Magic Network Monitoring use for my account?
  - id: magic-network-monitoring-configuration-update-account-configuration-fields
    intent: Update fields of an account Magic Network Monitoring config
    question: Can I change just the sampling rate of Magic Network Monitoring?
  - id: magic-network-monitoring-configuration-create-account-configuration
    intent: Create an account Magic Network Monitoring config
    question: How do I set up Magic Network Monitoring for an account for the first time?
  - id: magic-network-monitoring-configuration-update-an-entire-account-configuration
    intent: Replace an account's Magic Network Monitoring config
    question: How do I set Magic Network Monitoring for an account with a full config?
  - id: magic-network-monitoring-configuration-list-rules-and-account-configuration
    intent: Get an account's Magic Network Monitoring rules
    question: What rules does Magic Network Monitoring apply to my account?
  phrasing_ops: 6
  slug: cloudflare-magic-network-monitoring-configuration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Magic Network Monitoring Rules API from Cloudflare — 4 operation(s) for magic network monitoring rules.
  name: Cloudflare Magic Network Monitoring Rules API
  phrasing_intents:
  - id: magic-network-monitoring-rules-list-rules
    intent: List Magic Network Monitoring rules
    question: Which Magic Network Monitoring rules are set up for my account?
  - id: magic-network-monitoring-rules-create-rules
    intent: Create one Magic Network Monitoring rule
    question: How do I create a single Magic Network Monitoring rule for an account?
  - id: magic-network-monitoring-rules-update-rules
    intent: Replace all network monitoring rules on an account
    question: How do I overwrite the whole set of Magic Network Monitoring rules on my account with a new set?
  - id: magic-network-monitoring-rules-create-rules-bulk
    intent: Create Magic Network Monitoring rules in bulk
    question: Can I create many Magic Network Monitoring rules in one request?
  - id: magic-network-monitoring-rules-update-rules-bulk
    intent: Update many Magic Network Monitoring rules at once
    question: Can I update up to 100 Magic Network Monitoring rules in one request?
  - id: magic-network-monitoring-rules-delete-rule
    intent: Delete a Magic Network Monitoring rule
    question: How do I delete a Magic Network Monitoring rule?
  - id: magic-network-monitoring-rules-get-rule
    intent: Get one Magic Network Monitoring rule
    question: What thresholds and prefixes does a specific Magic Network Monitoring rule use?
  - id: magic-network-monitoring-rules-update-rule
    intent: Update a Magic Network Monitoring rule
    question: How do I change the bandwidth threshold of an existing Magic Network Monitoring rule?
  phrasing_ops: 9
  slug: cloudflare-magic-network-monitoring-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Network Monitoring VPC Flow logs API from Cloudflare — 1 operation(s) for magic network monitoring vpc flow logs.
  name: Cloudflare Magic Network Monitoring VPC Flow logs API
  phrasing_intents:
  - id: magic-network-monitoring-vpc-flows-generate-authentication-token
    intent: Generate a token for VPC flow log export
    question: How do I get a token to export VPC flow logs?
  phrasing_ops: 1
  slug: cloudflare-magic-network-monitoring-vpc-flow-logs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic PCAP collection API from Cloudflare — 7 operation(s) for magic pcap collection.
  name: Cloudflare Magic PCAP collection API
  phrasing_intents:
  - id: magic-pcap-collection-list-packet-capture-requests
    intent: List packet capture requests
    question: Which packet capture requests have I started on my account?
  - id: magic-pcap-collection-create-pcap-request
    intent: Start a packet capture request
    question: How do I start a packet capture on my account?
  - id: magic-pcap-collection-list-pca-ps-bucket-ownership
    intent: List buckets configured for PCAPs
    question: Which storage buckets are configured for packet captures on my account?
  - id: magic-pcap-collection-add-buckets-for-full-packet-captures
    intent: Add a bucket for full packet captures
    question: How do I add an AWS or GCP bucket to store full packet captures?
  - id: magic-pcap-collection-validate-buckets-for-full-packet-captures
    intent: Validate a bucket for full packet captures
    question: How do I prove ownership of a bucket I added for full PCAPs?
  - id: magic-pcap-collection-delete-buckets-for-full-packet-captures
    intent: Remove a bucket from full packet captures
    question: How do I stop using a bucket for full packet captures?
  - id: magic-pcap-collection-get-pcap-request
    intent: Get a packet capture request
    question: What are the details of one packet capture request?
  - id: magic-pcap-collection-download-simple-pcap
    intent: Download a packet capture file
    question: How do I download the captured packets as a file?
  phrasing_ops: 9
  slug: cloudflare-magic-pcap-collection-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Redundancy Groups API from Cloudflare — 2 operation(s) for magic redundancy groups.
  name: Cloudflare Magic Redundancy Groups API
  phrasing_intents:
  - id: magic-redundancy-groups-list-redundancy-groups
    intent: List Magic Redundancy Groups
    question: Which Magic Redundancy Groups exist on my account?
  - id: magic-redundancy-groups-create-redundancy-group
    intent: Create a Magic Redundancy Group
    question: How do I group Magic Tunnels for redundancy?
  - id: magic-redundancy-groups-delete-redundancy-group
    intent: Delete a Magic Redundancy Group
    question: How do I delete a Magic Redundancy Group?
  - id: magic-redundancy-groups-get-redundancy-group
    intent: Get a Magic Redundancy Group
    question: What tunnels are in a specific redundancy group?
  - id: magic-redundancy-groups-update-redundancy-group
    intent: Replace a Magic Redundancy Group
    question: How do I rename or replace a redundancy group?
  phrasing_ops: 5
  slug: cloudflare-magic-redundancy-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Site ACLs API from Cloudflare — 2 operation(s) for magic site acls.
  name: Cloudflare Magic Site ACLs API
  phrasing_intents:
  - id: magic-site-acls-list-acls
    intent: List Magic Site ACLs
    question: Which Magic Site ACLs are configured for my Magic Site?
  - id: magic-site-acls-create-acl
    intent: Create a Magic Site ACL
    question: How do I allow traffic between two Magic LANs on a Magic Site?
  - id: magic-site-acls-delete-acl
    intent: Delete a Magic Site ACL
    question: How do I remove a Magic Site ACL?
  - id: magic-site-acls-acl-details
    intent: Get a Magic Site ACL
    question: What are the settings of one Magic Site ACL?
  - id: magic-site-acls-patch-acl
    intent: Patch a Magic Site ACL
    question: How do I change just the description of a Magic Site ACL?
  - id: magic-site-acls-update-acl
    intent: Replace a Magic Site ACL
    question: How do I overwrite all settings of a Magic Site ACL?
  phrasing_ops: 6
  slug: cloudflare-magic-site-acls-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Site App Configs API from Cloudflare — 2 operation(s) for magic site app configs.
  name: Cloudflare Magic Site App Configs API
  phrasing_intents:
  - id: magic-site-app-configs-list-app-configs
    intent: List Magic Site app configs
    question: Which Magic Site app configs are configured for my site?
  - id: magic-site-app-configs-add-app-config
    intent: Create a Magic Site app config
    question: How do I add a new app config rule to a Magic Site?
  - id: magic-site-app-configs-delete-app-config
    intent: Delete a Magic Site app config
    question: How do I remove an app config rule from a Magic Site?
  - id: magic-site-app-configs-patch-app-config
    intent: Change a Magic Site app config
    question: How do I change just the breakout setting on a Magic Site app config?
  - id: magic-site-app-configs-update-app-config
    intent: Replace a Magic Site app config
    question: How do I overwrite a Magic Site app config with new settings?
  phrasing_ops: 5
  slug: cloudflare-magic-site-app-configs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Site LANs API from Cloudflare — 2 operation(s) for magic site lans.
  name: Cloudflare Magic Site LANs API
  phrasing_intents:
  - id: magic-site-lans-list-lans
    intent: List Magic Site LANs
    question: Which LANs are configured on my Magic Site?
  - id: magic-site-lans-create-lan
    intent: Create a Magic Site LAN
    question: How do I add a LAN to a Magic Site?
  - id: magic-site-lans-delete-lan
    intent: Delete a Magic Site LAN
    question: How do I remove a LAN from a Magic Site?
  - id: magic-site-lans-lan-details
    intent: Get a Magic Site LAN
    question: What are the settings of one Magic Site LAN?
  - id: magic-site-lans-patch-lan
    intent: Patch a Magic Site LAN
    question: Can I change just the VLAN tag on a Magic Site LAN?
  - id: magic-site-lans-update-lan
    intent: Replace a Magic Site LAN
    question: How do I fully replace a Magic Site LAN's settings?
  phrasing_ops: 6
  slug: cloudflare-magic-site-lans-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Site NetFlow Config API from Cloudflare — 1 operation(s) for magic site netflow config.
  name: Cloudflare Magic Site NetFlow Config API
  phrasing_intents:
  - id: magic-site-netflow-config-delete-netflow-config
    intent: Remove a Magic Site's NetFlow config
    question: How do I disable NetFlow on a Magic Site?
  - id: magic-site-netflow-config-details
    intent: Get a Magic Site's NetFlow config
    question: Is NetFlow enabled on my Magic Site and where is the collector?
  - id: magic-site-netflow-config-patch-netflow-config
    intent: Update a Magic Site's NetFlow settings
    question: How do I send Magic Traffic NetFlow records to a different collector for one site?
  - id: magic-site-netflow-config-create-netflow-config
    intent: Create a Magic Site's NetFlow config
    question: How do I turn on NetFlow for a Magic Site?
  - id: magic-site-netflow-config-update-netflow-config
    intent: Replace a Magic Site's NetFlow config
    question: How do I set a Magic Site's NetFlow collector IP and port in one update?
  phrasing_ops: 5
  slug: cloudflare-magic-site-netflow-config-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Site WANs API from Cloudflare — 2 operation(s) for magic site wans.
  name: Cloudflare Magic Site WANs API
  phrasing_intents:
  - id: magic-site-wans-list-wans
    intent: List Magic WANs on a Magic Site
    question: Which WAN links are configured on my Magic Site?
  - id: magic-site-wans-create-wan
    intent: Create a WAN link on a Magic Site
    question: How do I add a new WAN link to a Magic Site?
  - id: magic-site-wans-delete-wan
    intent: Remove a Magic Site WAN
    question: How do I remove a WAN from a Magic Site?
  - id: magic-site-wans-wan-details
    intent: Get a Magic Site WAN
    question: What are the settings of one WAN on my Magic Site?
  - id: magic-site-wans-patch-wan
    intent: Patch a Magic Site WAN
    question: How do I change just the priority of a Magic Site WAN?
  - id: magic-site-wans-update-wan
    intent: Replace a Magic Site WAN
    question: How do I overwrite a Magic Site WAN's settings entirely?
  phrasing_ops: 6
  slug: cloudflare-magic-site-wans-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Magic Sites API from Cloudflare — 2 operation(s) for magic sites.
  name: Cloudflare Magic Sites API
  phrasing_intents:
  - id: magic-sites-list-sites
    intent: List Magic Sites
    question: Which Magic Sites are configured in my account?
  - id: magic-sites-create-site
    intent: Create a Magic Site
    question: How do I create a Magic Site for a connector?
  - id: magic-sites-delete-site
    intent: Delete a Magic Site
    question: How do I remove a Magic Site?
  - id: magic-sites-site-details
    intent: Get a Magic Site
    question: What connector and location does a Magic Site use?
  - id: magic-sites-patch-site
    intent: Patch a Magic Site
    question: Can I change just a Magic Site's description?
  - id: magic-sites-update-site
    intent: Replace a Magic Site
    question: How do I fully replace a Magic Site's settings?
  phrasing_ops: 6
  slug: cloudflare-magic-sites-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Magic Static Routes API from Cloudflare — 2 operation(s) for magic static routes.
  name: Cloudflare Magic Static Routes API
  phrasing_intents:
  - id: magic-static-routes-delete-many-routes
    intent: Delete many Magic static routes
    question: How do I remove several Magic static routes at once?
  - id: magic-static-routes-list-routes
    intent: List Magic static routes
    question: Which Magic static routes are configured for my Magic Transit account?
  - id: magic-static-routes-create-routes
    intent: Create a Magic static route
    question: How do I add a new static route to Magic Transit?
  - id: magic-static-routes-update-many-routes
    intent: Update many Magic static routes
    question: How do I change several Magic static routes at once?
  - id: magic-static-routes-delete-route
    intent: Delete a Magic static route
    question: How do I remove one Magic static route?
  - id: magic-static-routes-route-details
    intent: Get a Magic static route
    question: What next hop and priority does one Magic static route have?
  - id: magic-static-routes-update-route
    intent: Update a Magic static route
    question: How do I change the next hop of one Magic static route?
  phrasing_ops: 7
  slug: cloudflare-magic-static-routes-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Maintenance Configuration API from Cloudflare — 2 operation(s) for maintenance configuration.
  name: Cloudflare Maintenance Configuration API
  phrasing_intents:
  - id: basin-get-maintenance-config
    intent: Get a Basin catalog's maintenance config
    question: Is compaction enabled on my Basin catalog?
  - id: basin-update-maintenance-config
    intent: Update a Basin catalog's maintenance config
    question: How do I turn compaction on for a Basin catalog?
  - id: get-maintenance-config
    intent: Get an R2 catalog's maintenance config
    question: Is compaction on for my R2 catalog?
  - id: update-maintenance-config
    intent: Update an R2 catalog's maintenance config
    question: How do I change compaction settings on an R2 catalog?
  phrasing_ops: 4
  slug: cloudflare-maintenance-configuration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Managed Transforms API from Cloudflare — 1 operation(s) for managed transforms.
  name: Cloudflare Managed Transforms API
  phrasing_intents:
  - id: deleteManagedTransforms
    intent: Disable all managed transforms
    question: How do I turn off all managed request and response transforms at once?
  - id: listManagedTransforms
    intent: List managed request and response transforms
    question: Which request and response transforms are configured for my zone?
  - id: updateManagedTransforms
    intent: Update managed request or response transforms
    question: Can I enable or disable specific request transforms?
  phrasing_ops: 3
  slug: cloudflare-managed-transforms-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 3
  description: The MCP Portal Analytics API from Cloudflare — 3 operation(s) for mcp portal analytics.
  name: Cloudflare MCP Portal Analytics API
  phrasing_intents:
  - id: mcp-portals-api-portal-tool-call-timeseries
    intent: Get MCP tool-call counts for a portal
    question: How many MCP tool calls has one of my portals made each day?
  - id: mcp-portals-api-server-tool-call-timeseries
    intent: Get daily or monthly tool-call counts for an MCP server
    question: How many tool calls has my MCP server made per day over the last week?
  - id: mcp-portals-api-account-tool-call-timeseries
    intent: Get account-wide MCP tool-call counts
    question: How many MCP tool calls has my whole account made each day?
  phrasing_ops: 3
  slug: cloudflare-mcp-portal-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The MCP Portal API from Cloudflare — 3 operation(s) for mcp portal.
  name: Cloudflare MCP Portal API
  phrasing_intents:
  - id: mcp-portals-api-list-portals
    intent: List MCP portals
    question: Which MCP portals are configured for my account?
  - id: mcp-portals-api-create-portals
    intent: Create an MCP portal
    question: How do I create an MCP portal for my AI tools?
  - id: mcp-portals-api-delete-portals
    intent: Delete an MCP portal
    question: How do I delete an MCP portal?
  - id: mcp-portals-api-fetch-gateways
    intent: Get an MCP portal's details
    question: What servers are attached to an MCP portal?
  - id: mcp-portals-api-update-portals
    intent: Update an MCP portal
    question: Can I turn Code Mode on for an MCP portal?
  - id: mcp-portals-api-effective-redirect-uri
    intent: Resolve an MCP server redirect URI
    question: What OAuth redirect URI should I register for an MCP server?
  phrasing_ops: 6
  slug: cloudflare-mcp-portal-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The MCP Portal Servers API from Cloudflare — 3 operation(s) for mcp portal servers.
  name: Cloudflare MCP Portal Servers API
  phrasing_intents:
  - id: mcp-portals-api-list-servers
    intent: List MCP servers
    question: Which MCP servers are configured for my account?
  - id: mcp-portals-api-create-servers
    intent: Create an MCP server
    question: How do I connect my own MCP endpoint to Cloudflare?
  - id: mcp-portals-api-delete-servers
    intent: Delete an MCP server
    question: How do I remove an MCP server I no longer use?
  - id: mcp-portals-api-fetch-servers
    intent: Get an MCP server's config
    question: What hostname and auth type does an MCP server use?
  - id: mcp-portals-api-update-servers
    intent: Update an MCP server's config and credentials
    question: How do I point an MCP server at a new upstream model server?
  - id: mcp-portals-api-sync-server
    intent: Sync an MCP server's capabilities
    question: How do I refresh an MCP server's capabilities after changing its config?
  phrasing_ops: 6
  slug: cloudflare-mcp-portal-servers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Meetings API from Cloudflare — 5 operation(s) for meetings.
  name: Cloudflare Meetings API
  phrasing_intents:
  - id: get_all_meetings
    intent: List meetings for a RealtimeKit app
    question: Which meetings have been created in my RealtimeKit app?
  - id: create_meeting
    intent: Create a meeting in a RealtimeKit app
    question: How do I start a new meeting in my RealtimeKit app?
  - id: get_meeting
    intent: Get a RealtimeKit meeting
    question: What are the details of a specific meeting in my app?
  - id: update_meeting
    intent: Update a meeting's settings
    question: How do I start recording a meeting as soon as someone joins?
  - id: replace_meeting
    intent: Replace a RealtimeKit meeting's details
    question: How do I overwrite all the settings of an existing meeting?
  - id: get_meeting_participants
    intent: List participants of a RealtimeKit meeting
    question: Who is in a particular meeting?
  - id: add_participant
    intent: Add a participant to a RealtimeKit meeting
    question: How do I invite a new participant to a meeting?
  - id: delete_meeting_participant
    intent: Remove a participant from a RealtimeKit meeting
    question: How do I kick a participant out of a meeting?
  phrasing_ops: 12
  slug: cloudflare-meetings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Memory API from Cloudflare — 9 operation(s) for memory.
  name: Cloudflare Memory API
  phrasing_intents:
  - id: agent-memory-profile-list
    intent: List profiles in an agent memory namespace
    question: Which profiles exist in my agent memory namespace?
  - id: agent-memory-profile-delete
    intent: Delete an agent memory profile
    question: How do I delete an agent memory profile?
  - id: agent-memory-ingest
    intent: Extract memories from a conversation
    question: How do I turn a chat conversation into structured memories?
  - id: agent-memory-memory-list
    intent: List memories in a profile
    question: What memories are stored in my agent memory profile?
  - id: agent-memory-memory-delete
    intent: Delete a memory by ID
    question: How do I delete one memory from a profile?
  - id: agent-memory-memory-get
    intent: Get one memory by ID
    question: How do I read a single memory by its ID?
  - id: agent-memory-recall
    intent: Recall memories relevant to a question
    question: How do I ask an agent memory profile to answer a question?
  - id: agent-memory-remember
    intent: Store a memory explicitly
    question: How do I add a fact or instruction to a profile manually?
  phrasing_ops: 10
  slug: cloudflare-memory-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Metrics Export API from Cloudflare — 1 operation(s) for metrics export.
  name: Cloudflare Metrics Export API
  phrasing_intents:
  - id: metricsExport.list
    intent: List Workers Observability metrics exports
    question: Which resources are configured to export Workers Observability metrics?
  - id: metricsExport.upsert
    intent: Create or replace Workers Observability metrics exports
    question: How do I set up a resource to export Workers Observability metrics?
  phrasing_ops: 2
  slug: cloudflare-metrics-export-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Miscategorization API from Cloudflare — 1 operation(s) for miscategorization.
  name: Cloudflare Miscategorization API
  phrasing_intents:
  - id: miscategorization-create-miscategorization
    intent: Request a domain category change
    question: How do I ask Cloudflare to reclassify a domain?
  phrasing_ops: 1
  slug: cloudflare-miscategorization-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Monetization API from Cloudflare — 4 operation(s) for monetization.
  name: Cloudflare Monetization API
  phrasing_intents:
  - id: monetization-get-account-eligibility
    intent: Check an account's monetization eligibility
    question: Has my account been approved for monetization?
  - id: monetization-check-account-eligibility
    intent: Check an account's monetization eligibility
    question: Is my account eligible for monetization?
  - id: monetization-get-zone-eligibility
    intent: Check a zone's monetization eligibility
    question: Has my zone been approved for monetization?
  - id: monetization-check-zone-eligibility
    intent: Check a zone's monetization eligibility and enable it
    question: Is my zone eligible for monetization, and can I enable it?
  - id: monetization-delete-ruleset
    intent: Remove all payment rules from a zone
    question: How do I stop requiring payment on my whole site?
  - id: monetization-list-rules
    intent: List a zone's Payment Required rules
    question: Which pages on my zone require payment before loading?
  - id: monetization-deploy-ruleset
    intent: Deploy a Payment Required ruleset
    question: How do I require payment on certain pages of my site?
  - id: monetization-delete-rule
    intent: Remove one Payment Required rule
    question: How do I stop charging a particular wallet on one page?
  phrasing_ops: 10
  slug: cloudflare-monetization-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The MoQ Relays API from Cloudflare — 4 operation(s) for moq relays.
  name: Cloudflare MoQ Relays API
  phrasing_intents:
  - id: moq-relays-list
    intent: List MoQ relays
    question: Which MoQ relays exist in my account?
  - id: moq-relays-create
    intent: Create a MoQ relay
    question: How do I set up a new MoQ relay to publish and subscribe to messages?
  - id: moq-relays-delete
    intent: Delete a MoQ relay
    question: How do I remove a MoQ relay I no longer need?
  - id: moq-relays-get
    intent: Get a MoQ relay
    question: What is the current config and status of one MoQ relay?
  - id: moq-relays-update
    intent: Update a MoQ relay
    question: How do I change the name or config of an existing MoQ relay?
  - id: moq-relays-tokens-list
    intent: List a MoQ relay's tokens
    question: Which tokens does a MoQ relay accept?
  - id: moq-relays-tokens-create
    intent: Create a token for a MoQ relay
    question: How do I mint a new token scoped to a MoQ relay?
  - id: moq-relays-tokens-delete
    intent: Revoke a MoQ relay token
    question: How do I revoke a token from a MoQ relay?
  phrasing_ops: 8
  slug: cloudflare-moq-relays-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The mTLS Certificate Management API from Cloudflare — 3 operation(s) for mtls certificate management.
  name: Cloudflare mTLS Certificate Management API
  phrasing_intents:
  - id: m-tls-certificate-management-list-m-tls-certificates
    intent: List mTLS certificates
    question: Which mTLS certificates have I uploaded to my account?
  - id: m-tls-certificate-management-upload-m-tls-certificate
    intent: Upload a mTLS certificate
    question: How do I upload my own root CA certificate for mTLS client certificate authentication?
  - id: m-tls-certificate-management-delete-m-tls-certificate
    intent: Delete an mTLS certificate
    question: How do I remove an mTLS certificate I no longer use?
  - id: m-tls-certificate-management-get-m-tls-certificate
    intent: Get a mTLS certificate
    question: What are the details of one mTLS certificate I uploaded?
  - id: m-tls-certificate-management-list-m-tls-certificate-associations
    intent: List mTLS certificate service associations
    question: Which Cloudflare services is a given mTLS certificate currently associated with?
  phrasing_ops: 5
  slug: cloudflare-mtls-certificate-management-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Namespace Management API from Cloudflare — 2 operation(s) for namespace management.
  name: Cloudflare Namespace Management API
  phrasing_intents:
  - id: basin-list-namespaces
    intent: List namespaces in a Basin catalog
    question: Which namespaces exist in my Basin catalog?
  - id: list-namespaces
    intent: List namespaces in an R2 catalog
    question: What namespaces are in my R2 bucket?
  phrasing_ops: 2
  slug: cloudflare-namespace-management-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The NEL Settings API from Cloudflare — 1 operation(s) for nel settings.
  name: Cloudflare NEL Settings API
  phrasing_intents:
  - id: nel-settings-get
    intent: Get the Network Error Logging setting
    question: Is Network Error Logging enabled on my zone?
  - id: nel-settings-edit
    intent: Enable or disable Network Error Logging
    question: How do I turn on Network Error Logging for a zone?
  phrasing_ops: 2
  slug: cloudflare-nel-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Notification Alert Types API from Cloudflare — 1 operation(s) for notification alert types.
  name: Cloudflare Notification Alert Types API
  phrasing_intents:
  - id: notification-alert-types-get-alert-types
    intent: List alert types an account is eligible for
    question: Which alert types can I set up for my account?
  phrasing_ops: 1
  slug: cloudflare-notification-alert-types-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Notification destinations with PagerDuty API from Cloudflare — 3 operation(s) for notification destinations with pagerduty.
  name: Cloudflare Notification destinations with PagerDuty API
  phrasing_intents:
  - id: notification-destinations-with-pager-duty-delete-pager-duty-services
    intent: Disconnect all PagerDuty services from an account
    question: How do I unlink every PagerDuty service from my account?
  - id: notification-destinations-with-pager-duty-list-pager-duty-services
    intent: List PagerDuty services connected to an account
    question: Which PagerDuty services are connected to my account?
  - id: notification-destinations-with-pager-duty-connect-pager-duty
    intent: Create a PagerDuty integration token
    question: How do I generate a token to integrate PagerDuty with my account?
  - id: notification-destinations-with-pager-duty-connect-pager-duty-token
    intent: Link PagerDuty with an account using a token
    question: How do I finish connecting PagerDuty to my account with an integration token?
  phrasing_ops: 4
  slug: cloudflare-notification-destinations-with-pagerduty-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Notification History API from Cloudflare — 1 operation(s) for notification history.
  name: Cloudflare Notification History API
  phrasing_intents:
  - id: notification-history-list-history
    intent: List notification history
    question: Which security notifications has my account received recently?
  phrasing_ops: 1
  slug: cloudflare-notification-history-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Notification Mechanism Eligibility API from Cloudflare — 1 operation(s) for notification mechanism eligibility.
  name: Cloudflare Notification Mechanism Eligibility API
  phrasing_intents:
  - id: notification-mechanism-eligibility-get-delivery-mechanism-eligibility
    intent: Get alert delivery mechanism eligibility
    question: Which alert destinations can my Cloudflare account use?
  phrasing_ops: 1
  slug: cloudflare-notification-mechanism-eligibility-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Notification policies API from Cloudflare — 4 operation(s) for notification policies.
  name: Cloudflare Notification policies API
  phrasing_intents:
  - id: notification-policies-list-notification-policies
    intent: List notification policies
    question: Which notification policies are set up for my account?
  - id: notification-policies-create-a-notification-policy
    intent: Create a notification policy
    question: How do I get an email when a specific alert type fires?
  - id: notification-policies-delete-a-notification-policy
    intent: Delete a notification policy
    question: How do I remove a notification policy I no longer use?
  - id: notification-policies-get-a-notification-policy
    intent: Get a notification policy
    question: What filters and mechanisms does one notification policy use?
  - id: notification-policies-update-a-notification-policy
    intent: Update a notification policy
    question: Can I change the email address a notification policy sends to?
  - id: notification-policies-show-email-unsubscribe-details
    intent: Get an email unsubscribe link for a policy
    question: How do I unsubscribe an email from a notification policy?
  - id: notification-policies-unsubscribe-email-from-notification-policy
    intent: Unsubscribe an email from a notification policy
    question: How do I stop a specific email address from getting notifications?
  - id: notification-policies-test-a-notification-policy
    intent: Test a notification policy
    question: How do I check that my notification policy actually delivers?
  phrasing_ops: 8
  slug: cloudflare-notification-policies-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Notification Silences API from Cloudflare — 2 operation(s) for notification silences.
  name: Cloudflare Notification Silences API
  phrasing_intents:
  - id: notification-silences-list-silences
    intent: List alert silences
    question: Which alert silences are currently in effect for my account?
  - id: notification-silences-create-silences
    intent: Create alert silences
    question: How do I silence alerts for a period of time?
  - id: notification-silences-update-silences
    intent: Update existing silences
    question: Can I change an existing silence on an account?
  - id: notification-silences-delete-silences
    intent: Delete a silence
    question: Can I remove a silence so alerts start again?
  - id: notification-silences-get-silence
    intent: Get a silence
    question: What are the details of one silence?
  phrasing_ops: 5
  slug: cloudflare-notification-silences-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Notification webhooks API from Cloudflare — 2 operation(s) for notification webhooks.
  name: Cloudflare Notification webhooks API
  phrasing_intents:
  - id: notification-webhooks-list-webhooks
    intent: List alert webhooks
    question: Which webhooks are configured to receive my account's alert notifications?
  - id: notification-webhooks-create-a-webhook
    intent: Create an alert webhook
    question: How do I send alert notifications to my own endpoint?
  - id: notification-webhooks-delete-a-webhook
    intent: Delete an alert webhook
    question: How do I stop alert notifications going to a webhook?
  - id: notification-webhooks-get-a-webhook
    intent: Get an alert webhook
    question: What URL and name does a specific webhook have?
  - id: notification-webhooks-update-a-webhook
    intent: Update an alert webhook
    question: How do I change the URL of an existing webhook?
  phrasing_ops: 5
  slug: cloudflare-notification-webhooks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The OAuth Clients API from Cloudflare — 4 operation(s) for oauth clients.
  name: Cloudflare OAuth Clients API
  phrasing_intents:
  - id: oauth-clients-list
    intent: List OAuth clients in an account
    question: Which OAuth clients have I registered in my account?
  - id: oauth-clients-create
    intent: Create an OAuth client
    question: How do I register a new OAuth client for my account?
  - id: oauth-clients-delete
    intent: Delete an OAuth client
    question: How do I remove an OAuth client I no longer use?
  - id: oauth-clients-get
    intent: Get an OAuth client's details
    question: What redirect URIs and scopes does a specific OAuth client have?
  - id: oauth-clients-update
    intent: Update an OAuth client
    question: Can I change the redirect URIs on an existing OAuth client?
  - id: oauth-clients-delete-rotated-secret
    intent: Delete the old OAuth client secret
    question: How do I clean up the old secret after rotating an OAuth client?
  - id: oauth-clients-rotate-secret
    intent: Rotate an OAuth client's secret
    question: How do I rotate an OAuth client's secret without downtime?
  - id: oauth-scopes-list
    intent: List available OAuth scopes
    question: Which OAuth scopes can I request for an OAuth client?
  phrasing_ops: 8
  slug: cloudflare-oauth-clients-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Observability API from Cloudflare — 2 operation(s) for observability.
  name: Cloudflare Observability API
  phrasing_intents:
  - id: zone.observability.tracing.rules.delete
    intent: Clear a zone's trace sampling overrides
    question: How do I remove every sampling override from my zone's traces ruleset?
  - id: zone.observability.tracing.rules.get
    intent: View a zone's trace sampling rules
    question: Which sampling overrides are set on my zone's managed traces ruleset?
  - id: zone.observability.tracing.rules.update
    intent: Replace a zone's trace sampling rules
    question: How do I replace all sampling overrides on my zone's traces ruleset?
  - id: zone.observability.tracing.settings.delete
    intent: Reset a zone's tracing settings to defaults
    question: How do I reset my zone's tracing settings to their defaults?
  - id: zone.observability.tracing.settings.get
    intent: View a zone's tracing settings
    question: Is Cloudflare Traces enabled for my zone, and at what sampling ratio?
  - id: zone.observability.tracing.settings.update
    intent: Update a zone's tracing settings
    question: How do I change the sampling ratio for my zone's traces?
  phrasing_ops: 6
  slug: cloudflare-observability-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Observatory API from Cloudflare — 6 operation(s) for observatory.
  name: Cloudflare Observatory API
  phrasing_intents:
  - id: speed-get-availabilities
    intent: Check Speed Test quota and availability
    question: How much Speed Test quota do I have left on my plan?
  - id: speed-list-pages
    intent: List webpages tested with Speed
    question: Which webpages have I already tested with Speed?
  - id: speed-delete-tests
    intent: Delete all Speed Tests for a URL
    question: How do I clear every Speed Test result for a URL?
  - id: speed-list-test-history
    intent: List a webpage's Speed test history
    question: What Speed tests has my webpage been through?
  - id: speed-create-test
    intent: Start a Speed Test for a URL
    question: How do I kick off a Speed Test for one of my URLs?
  - id: speed-get-test
    intent: Get a Speed Test result
    question: What did a specific Speed Test return for my URL?
  - id: speed-list-page-trend
    intent: Show core web vital trends for a URL
    question: How have my page's core web vital metrics trended over time?
  - id: speed-delete-test-schedule
    intent: Delete a scheduled Speed Test
    question: How do I stop a scheduled Speed Test for a URL?
  phrasing_ops: 10
  slug: cloudflare-observatory-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The On-ramps API from Cloudflare — 6 operation(s) for on-ramps.
  name: Cloudflare On Ramps API
  phrasing_intents:
  - id: onramps-list
    intent: List Magic WAN on-ramps
    question: Which Magic WAN on-ramps are attached to my account?
  - id: onramps-create
    intent: Create a Magic WAN on-ramp
    question: How do I connect a cloud VPC to Magic WAN with an on-ramp?
  - id: onramps-mwan-addr-space-read
    intent: Read Magic WAN address space
    question: What IP address prefixes does Magic WAN use?
  - id: onramps-mwan-addr-space-patch
    intent: Add prefixes to Magic WAN address space
    question: Can I add a new prefix to Magic WAN without replacing the rest?
  - id: onramps-mwan-addr-space-update
    intent: Replace Magic WAN address space
    question: How do I replace the Magic WAN address prefixes?
  - id: onramps-delete
    intent: Delete a Magic WAN on-ramp
    question: How do I remove a Magic WAN on-ramp?
  - id: onramps-read
    intent: Read a Magic WAN on-ramp
    question: What are the settings of one Magic WAN on-ramp?
  - id: onramps-patch
    intent: Patch a Magic WAN on-ramp
    question: Can I change just the name of an existing Magic WAN on-ramp?
  phrasing_ops: 12
  slug: cloudflare-on-ramps-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Origin CA API from Cloudflare — 2 operation(s) for origin ca.
  name: Cloudflare Origin CA API
  phrasing_intents:
  - id: origin-ca-list-certificates
    intent: List Origin CA certificates
    question: Which Origin CA certificates have I issued for a zone?
  - id: origin-ca-create-certificate
    intent: Request an Origin CA certificate
    question: How do I get a certificate for my origin server?
  - id: origin-ca-revoke-certificate
    intent: Revoke an Origin CA certificate
    question: How do I revoke a certificate issued by Origin CA?
  - id: origin-ca-get-certificate
    intent: Get an Origin CA certificate
    question: What are the details of one Origin CA certificate?
  phrasing_ops: 4
  slug: cloudflare-origin-ca-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Origin Cloud Regions API from Cloudflare — 8 operation(s) for origin cloud regions.
  name: Cloudflare Origin Cloud Regions API
  phrasing_intents:
  - id: origin-cloud-regions-list
    intent: List origin cloud region mappings (legacy)
    question: Which cloud regions host my origin IPs in the legacy cache endpoint?
  - id: origin-cloud-regions-upsert
    intent: Create or update an origin cloud region mapping
    question: Can I overwrite an existing origin cloud region mapping in one call?
  - id: origin-cloud-regions-create
    intent: Add a single origin cloud region mapping
    question: How do I tell Cloudflare which cloud region hosts a new origin IP?
  - id: origin-cloud-regions-batch-delete
    intent: Delete several origin cloud region mappings
    question: Can I remove up to 100 origin cloud region mappings in one request?
  - id: origin-cloud-regions-batch-upsert
    intent: Create or update several origin cloud region mappings
    question: Can I add or update up to 100 origin cloud region mappings at once?
  - id: origin-cloud-regions-supported-regions
    intent: List supported cloud vendors and regions (legacy)
    question: Which cloud vendors and regions can I use for origin cloud region mappings?
  - id: origin-cloud-regions-delete
    intent: Delete one origin cloud region mapping
    question: How do I remove the origin cloud region mapping for one IP?
  - id: origin-cloud-regions-get
    intent: Get one origin cloud region mapping (legacy)
    question: Which cloud region hosts a specific origin IP in the legacy cache endpoint?
  phrasing_ops: 15
  slug: cloudflare-origin-cloud-regions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Origin Post-Quantum API from Cloudflare — 1 operation(s) for origin post-quantum.
  name: Cloudflare Origin Post-Quantum API
  phrasing_intents:
  - id: zone-cache-settings-get-origin-post-quantum-encryption-setting
    intent: Get the origin PQ encryption setting
    question: Is Post-Quantum key agreement enabled for my origin?
  - id: zone-cache-settings-change-origin-post-quantum-encryption-setting
    intent: Set the origin PQ encryption setting
    question: How do I turn on Post-Quantum key agreement for my origin?
  phrasing_ops: 2
  slug: cloudflare-origin-post-quantum-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Origin TLS API from Cloudflare — 2 operation(s) for origin tls.
  name: Cloudflare Origin TLS API
  phrasing_intents:
  - id: ssl-detector-auto-origin-tls-kex-get-enrollment
    intent: Check Auto-Origin TLS key-exchange enrollment
    question: Is Auto-Origin TLS key-exchange enabled for my zone?
  - id: ssl-detector-auto-origin-tls-kex-patch-enrollment
    intent: Enable or disable Auto-Origin TLS key-exchange
    question: Can Cloudflare pick the best TLS key-exchange algorithm for my origin automatically?
  - id: zone-cache-settings-delete-origin-tls-compliance-modes-setting
    intent: Remove Origin TLS compliance modes
    question: How do I remove the TLS compliance constraint on my origin?
  - id: zone-cache-settings-get-origin-tls-compliance-modes-setting
    intent: Get Origin TLS compliance modes
    question: Which TLS key-exchange algorithms are allowed for my origin?
  - id: zone-cache-settings-change-origin-tls-compliance-modes-setting
    intent: Change Origin TLS compliance modes
    question: Can I change the TLS compliance modes on a zone without a full replace?
  - id: zone-cache-settings-replace-origin-tls-compliance-modes-setting
    intent: Replace Origin TLS compliance modes
    question: How do I fully replace the TLS compliance modes on a zone?
  phrasing_ops: 6
  slug: cloudflare-origin-tls-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Override Codes API from Cloudflare — 1 operation(s) for override codes.
  name: Cloudflare Override Codes API
  phrasing_intents:
  - id: create-override-code
    intent: Generate an uninstall protection override code
    question: How do I generate an override code so a device can be uninstalled without reinstalling the agent?
  phrasing_ops: 1
  slug: cloudflare-override-codes-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Page Rules API from Cloudflare — 2 operation(s) for page rules.
  name: Cloudflare Page Rules API
  phrasing_intents:
  - id: page-rules-list-page-rules
    intent: List Page Rules in a zone
    question: What Page Rules are configured on my zone?
  - id: page-rules-create-a-page-rule
    intent: Create a Page Rule
    question: How do I redirect all requests to a URL with a Page Rule?
  - id: page-rules-delete-a-page-rule
    intent: Delete a Page Rule
    question: How do I remove a Page Rule from my zone?
  - id: page-rules-get-a-page-rule
    intent: Get a Page Rule
    question: What actions and targets does a specific Page Rule have?
  - id: page-rules-edit-a-page-rule
    intent: Edit fields of a Page Rule
    question: Can I change just the priority of a Page Rule without resending its targets?
  - id: page-rules-update-a-page-rule
    intent: Replace a Page Rule's configuration
    question: How do I overwrite a Page Rule's actions and targets completely?
  phrasing_ops: 6
  slug: cloudflare-page-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Pages Assets API from Cloudflare — 3 operation(s) for pages assets.
  name: Cloudflare Pages Assets API
  phrasing_intents:
  - id: pages-assets-check-missing
    intent: Check which asset hashes are missing
    question: Which of my file hashes are already in the Pages asset store?
  - id: pages-assets-upload
    intent: Upload files to the Pages asset store
    question: How do I upload files to the Pages asset store?
  - id: pages-assets-upsert-hashes
    intent: Register recently uploaded asset hashes
    question: How do I tell Pages which hashes I just uploaded?
  phrasing_ops: 3
  slug: cloudflare-pages-assets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Pages Build Cache API from Cloudflare — 1 operation(s) for pages build cache.
  name: Cloudflare Pages Build Cache API
  phrasing_intents:
  - id: pages-purge-build-cache
    intent: Purge a Pages build cache
    question: How do I clear the cached build artifacts for a Pages project?
  phrasing_ops: 1
  slug: cloudflare-pages-build-cache-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Pages Deployment API from Cloudflare — 7 operation(s) for pages deployment.
  name: Cloudflare Pages Deployment API
  phrasing_intents:
  - id: pages-deployment-get-deployments
    intent: List a Pages project's deployments
    question: What production and preview deployments exist for my Pages project?
  - id: pages-deployment-create-deployment
    intent: Deploy a Pages project from Git or a manifest
    question: How do I deploy a Pages project from a Git branch?
  - id: pages-deployment-delete-deployment
    intent: Delete a Pages deployment
    question: How do I remove an old Pages deployment?
  - id: pages-deployment-get-deployment-info
    intent: Get a Pages deployment's status
    question: Has my Pages deployment finished building and gone live?
  - id: pages-deployment-get-deployment-logs
    intent: Get build logs for a Pages deployment
    question: Where can I see the build logs for a Pages deployment?
  - id: pages-deployment-retry-deployment
    intent: Retry a failed Pages deployment
    question: How do I retry a Pages deployment that failed?
  - id: pages-deployment-rollback-deployment
    intent: Roll back a Pages project to a previous deployment
    question: How do I roll back a Pages project's production branch to an earlier deployment?
  - id: pages-deployment-create-tail
    intent: Tail logs for a Pages deployment
    question: How do I stream live logs from a Pages deployment?
  phrasing_ops: 9
  slug: cloudflare-pages-deployment-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Pages Domains API from Cloudflare — 2 operation(s) for pages domains.
  name: Cloudflare Pages Domains API
  phrasing_intents:
  - id: pages-domains-get-domains
    intent: List custom domains on a Pages project
    question: Which custom domains are attached to my Pages project?
  - id: pages-domains-add-domain
    intent: Add a custom domain to a Pages project
    question: How do I point a custom domain at my Pages site?
  - id: pages-domains-delete-domain
    intent: Remove a custom domain from a Pages project
    question: How do I stop using a custom domain on my Pages site?
  - id: pages-domains-get-domain
    intent: Get a Pages custom domain's status
    question: Is my custom domain validated yet?
  - id: pages-domains-patch-domain
    intent: Retry custom domain validation
    question: My custom domain failed validation — can I try again?
  phrasing_ops: 5
  slug: cloudflare-pages-domains-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Pages Project API from Cloudflare — 4 operation(s) for pages project.
  name: Cloudflare Pages Project API
  phrasing_intents:
  - id: pages-project-get-projects
    intent: List Pages projects
    question: Which Cloudflare Pages projects exist in my account?
  - id: pages-project-create-project
    intent: Create a Pages project
    question: How do I create a Pages project to deploy my site?
  - id: pages-project-delete-project
    intent: Delete a Pages project
    question: How do I permanently delete a Pages project and its deployments?
  - id: pages-project-get-project
    intent: Get a Pages project's settings
    question: What build, deployment and source settings does a Pages project have?
  - id: pages-project-update-project
    intent: Update a Pages project
    question: Can I change a Pages project's build config or production branch?
  - id: pages-project-disconnect-project-source
    intent: Disconnect a Git repo from a Pages project
    question: How do I stop Git-based deployments by disconnecting the repo?
  - id: pages-project-connect-project-source
    intent: Connect a Git repo to a Pages project
    question: How do I connect a GitHub or GitLab repo to a Pages project?
  - id: pages-project-get-upload-token
    intent: Get a token for direct uploads
    question: How do I upload files directly to a Pages project without Git?
  phrasing_ops: 8
  slug: cloudflare-pages-project-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Passive DNS by IP API from Cloudflare — 1 operation(s) for passive dns by ip.
  name: Cloudflare Passive DNS by IP API
  phrasing_intents:
  - id: passive-dns-by-ip-get-passive-dns-by-ip
    intent: Find domains that resolved to an IP
    question: Which domains have ever resolved to a given IP address?
  phrasing_ops: 1
  slug: cloudflare-passive-dns-by-ip-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Per-hostname Authenticated Origin Pull API from Cloudflare — 4 operation(s) for per-hostname authenticated origin pull.
  name: Cloudflare Per-hostname Authenticated Origin Pull API
  phrasing_intents:
  - id: per-hostname-authenticated-origin-pull-list-hostname-associations
    intent: List hostname associations for client auth
    question: Which hostnames are associated with which client certificates for authenticated origin pulls?
  - id: per-hostname-authenticated-origin-pull-enable-or-disable-a-hostname-for-client-authentication
    intent: Enable or disable client auth on a hostname
    question: How do I require a client certificate for one hostname?
  - id: per-hostname-authenticated-origin-pull-list-certificates
    intent: List client certificates for hostname auth
    question: What client certificates are configured for per-hostname authenticated origin pulls?
  - id: per-hostname-authenticated-origin-pull-upload-a-hostname-client-certificate
    intent: Upload a hostname client certificate
    question: How do I upload a client certificate for a hostname?
  - id: per-hostname-authenticated-origin-pull-delete-hostname-client-certificate
    intent: Delete a hostname client certificate
    question: How do I remove a client certificate used for a hostname?
  - id: per-hostname-authenticated-origin-pull-get-the-hostname-client-certificate
    intent: Get a hostname client certificate
    question: What does a specific hostname client certificate contain?
  - id: per-hostname-authenticated-origin-pull-get-the-hostname-status-for-client-authentication
    intent: Check client auth status for a hostname
    question: Is client certificate authentication enabled for a hostname?
  phrasing_ops: 7
  slug: cloudflare-per-hostname-authenticated-origin-pull-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Per-Hostname TLS Settings API from Cloudflare — 2 operation(s) for per-hostname tls settings.
  name: Cloudflare Per-Hostname TLS Settings API
  phrasing_intents:
  - id: per-hostname-tls-settings-list
    intent: List TLS settings for hostnames
    question: What TLS settings are configured for hostnames in my zone?
  - id: per-hostname-tls-settings-delete
    intent: Remove a hostname's TLS setting
    question: Can I clear the TLS setting from one hostname?
  - id: per-hostname-tls-settings-get
    intent: Get a hostname's TLS setting
    question: What TLS setting is applied to one specific hostname?
  - id: per-hostname-tls-settings-put
    intent: Set a hostname's TLS setting
    question: How do I change the TLS setting for one hostname?
  phrasing_ops: 4
  slug: cloudflare-per-hostname-tls-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Permissions API from Cloudflare — 2 operation(s) for permissions.
  name: Cloudflare Permissions API
  phrasing_intents:
  - id: get_PermissionList
    intent: List permissions on a dataset
    question: Who has access to a CloudForce One dataset?
  - id: post_PermissionCreate
    intent: Grant a role on a dataset
    question: How do I give a user access to an event dataset?
  - id: delete_PermissionDelete
    intent: Revoke a dataset permission
    question: How do I revoke someone's access to an event dataset?
  - id: put_PermissionUpdate
    intent: Change a dataset permission
    question: Can I change the role on an existing dataset permission?
  phrasing_ops: 4
  slug: cloudflare-permissions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Physical Devices API from Cloudflare — 4 operation(s) for physical devices.
  name: Cloudflare Physical Devices API
  phrasing_intents:
  - id: list-devices
    intent: List WARP devices
    question: Which WARP devices are registered to my account?
  - id: delete-device
    intent: Delete a WARP device
    question: How do I remove a WARP device from my account?
  - id: get-device
    intent: Get a WARP device
    question: What is the status of one WARP device?
  - id: patch-device
    intent: Update a WARP device's tags
    question: Can I change the tags on a WARP device?
  - id: revoke-device
    intent: Revoke a WARP device's registrations
    question: How do I revoke all registrations on a WARP device?
  - id: delete-registrations
    intent: Delete WARP registrations
    question: How do I delete several WARP registrations at once?
  phrasing_ops: 6
  slug: cloudflare-physical-devices-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The policies API from Cloudflare — 3 operation(s) for policies.
  name: Cloudflare Policies API
  phrasing_intents:
  - id: ListPolicies
    intent: List data security posture policies
    question: Which automated security policies are configured for my account?
  - id: CreatePolicy
    intent: Create a data security posture policy
    question: How do I auto-remediate findings of a particular type across all integrations?
  - id: DeletePolicy
    intent: Delete a data security posture policy
    question: How do I remove a data security policy I no longer use?
  - id: GetPolicyByID
    intent: Get a data security posture policy
    question: What actions does a specific data security policy run when triggered?
  - id: UpdatePolicy
    intent: Update a data security posture policy
    question: How do I change the actions a data security policy runs?
  - id: ListPolicyLogs
    intent: List data security posture policy invocation logs
    question: Which security policies ran against findings in the last day?
  phrasing_ops: 6
  slug: cloudflare-policies-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppc_config API from Cloudflare — 4 operation(s) for ppc_config.
  name: Cloudflare Ppc Config API
  phrasing_intents:
  - id: pay-per-crawl.setZonesCanBeEnabled
    intent: Enable or disable pay-per-crawl per zone
    question: How do I turn pay-per-crawl on or off for several zones at once?
  - id: pay-per-crawl.queryZonesCanBeEnabled
    intent: Check pay-per-crawl eligibility for zones
    question: Which of my zones can I enable pay-per-crawl on?
  - id: pay-per-crawl.getZoneCanBeEnabled
    intent: Check pay-per-crawl eligibility for one zone
    question: Can pay-per-crawl be enabled on this zone?
  - id: pay-per-crawl.getConfig
    intent: Get a zone's pay-per-crawl config
    question: What price and bot settings does pay-per-crawl use for this zone?
  - id: pay-per-crawl.patchConfig
    intent: Change a zone's pay-per-crawl config
    question: Can I raise the price of pay-per-crawl on a zone?
  - id: pay-per-crawl.createConfig
    intent: Create a zone's pay-per-crawl config
    question: How do I set up pay-per-crawl for a zone with a price?
  phrasing_ops: 6
  slug: cloudflare-ppc-config-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppc_crawlers API from Cloudflare — 1 operation(s) for ppc_crawlers.
  name: Cloudflare Ppc Crawlers API
  phrasing_intents:
  - id: pay-per-crawl.listCrawlers
    intent: List pay-per-crawl crawlers
    question: Which crawlers are known to pay-per-crawl?
  phrasing_ops: 1
  slug: cloudflare-ppc-crawlers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppc_stripe API from Cloudflare — 2 operation(s) for ppc_stripe.
  name: Cloudflare Ppc Stripe API
  phrasing_intents:
  - id: pay-per-crawl.crawlerDeleteStripeConfig
    intent: Remove a crawler's Stripe config
    question: Can I stop billing a crawler through Stripe?
  - id: pay-per-crawl.crawlerGetStripeConfig
    intent: Get a crawler's Stripe config
    question: What Stripe account is a crawler set up to bill?
  - id: pay-per-crawl.crawlerCreateStripeConfig
    intent: Set up Stripe for a crawler
    question: How do I start billing a crawler through Stripe?
  - id: pay-per-crawl.publisherDeleteStripeConfig
    intent: Remove a publisher's Stripe config
    question: Can I stop paying a publisher through Stripe?
  - id: pay-per-crawl.publisherGetStripeConfig
    intent: Get a publisher's Stripe config
    question: Which Stripe account is a publisher set up to pay into?
  - id: pay-per-crawl.publisherCreateStripeConfig
    intent: Set up Stripe for a publisher
    question: How do I start paying a publisher through Stripe?
  phrasing_ops: 6
  slug: cloudflare-ppc-stripe-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppc_terms API from Cloudflare — 3 operation(s) for ppc_terms.
  name: Cloudflare Ppc Terms API
  phrasing_intents:
  - id: pay-per-crawl.getTermsSignatureLink
    intent: Get a signed pay-per-crawl terms link
    question: Where do I download the signed pay-per-crawl terms for my account?
  - id: pay-per-crawl.getTerms
    intent: Get the pay-per-crawl terms and conditions
    question: What do the pay-per-crawl terms say?
  - id: pay-per-crawl.getTermsSignature
    intent: Check pay-per-crawl terms signature status
    question: Has my account signed the pay-per-crawl terms?
  - id: pay-per-crawl.sendTermsSignatureEvent
    intent: Record pay-per-crawl terms activity
    question: How do I record that my account agreed to the pay-per-crawl terms?
  phrasing_ops: 4
  slug: cloudflare-ppc-terms-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppu_configuration API from Cloudflare — 4 operation(s) for ppu_configuration.
  name: Cloudflare Ppu Configuration API
  phrasing_intents:
  - id: pay-per-crawl.getPPUOperatorConfiguration
    intent: Get the pay-per-use operator configuration
    question: What is the default price and enabled state of my pay-per-use operator?
  - id: pay-per-crawl.patchPPUOperatorConfiguration
    intent: Update the pay-per-use operator
    question: Can I change just the enabled state of my pay-per-use operator?
  - id: pay-per-crawl.putPPUOperatorConfiguration
    intent: Create or replace the pay-per-use operator
    question: How do I turn on pay-per-use for my account with a default price?
  - id: pay-per-crawl.setPPUZonesCanBeEnabled
    intent: Set pay-per-use eligibility for zones
    question: How do I allow pay-per-use on specific zones?
  - id: pay-per-crawl.getPPUZoneCanBeEnabled
    intent: Check pay-per-use eligibility for a zone
    question: Can pay-per-use be enabled for this zone?
  - id: pay-per-crawl.getPPUZoneConfiguration
    intent: Get a zone's pay-per-use configuration
    question: What is the pay-per-use configuration for a zone?
  - id: pay-per-crawl.patchPPUZoneConfiguration
    intent: Enable or disable pay-per-use on a zone
    question: How do I turn pay-per-use on for a zone?
  phrasing_ops: 7
  slug: cloudflare-ppu-configuration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppu_enabled_domains API from Cloudflare — 1 operation(s) for ppu_enabled_domains.
  name: Cloudflare Ppu Enabled Domains API
  phrasing_intents:
  - id: pay-per-use.listEnabledDomains
    intent: List Pay Per Use domains
    question: Which domains am I licensed to publish on as a Pay Per Use operator?
  phrasing_ops: 1
  slug: cloudflare-ppu-enabled-domains-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppu_pricing API from Cloudflare — 3 operation(s) for ppu_pricing.
  name: Cloudflare Ppu Pricing API
  phrasing_intents:
  - id: pay-per-crawl.listPPUProposals
    intent: List pending pay-per-use price proposals
    question: Which pay-per-use price proposals are waiting for me to decide on an account?
  - id: pay-per-crawl.postPPUProposalDecision
    intent: Accept or reject a pay-per-use price proposal
    question: How do I accept a pending pay-per-use price proposal?
  - id: pay-per-crawl.listPPUOperators
    intent: List pay-per-use operators for a zone
    question: Which pay-per-use operators are enabled on my zone?
  - id: pay-per-crawl.deletePPUPublisherPrice
    intent: Opt out of a pay-per-use operator price
    question: How do I stop paying a pay-per-use operator's price?
  - id: pay-per-crawl.postPPUPublisherPriceAction
    intent: Propose, accept or resume a pay-per-use price
    question: How do I propose a price for a pay-per-use operator?
  phrasing_ops: 5
  slug: cloudflare-ppu-pricing-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppu_usage_reports API from Cloudflare — 1 operation(s) for ppu_usage_reports.
  name: Cloudflare Ppu Usage Reports API
  phrasing_intents:
  - id: pay-per-use.submitUsageReport
    intent: Submit a Pay Per Use usage report
    question: How do I submit usage data for a Pay Per Use participant?
  phrasing_ops: 1
  slug: cloudflare-ppu-usage-reports-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The ppu_usage_stats API from Cloudflare — 2 operation(s) for ppu_usage_stats.
  name: Cloudflare Ppu Usage Stats API
  phrasing_intents:
  - id: pay-per-crawl.getPPUUsageStats
    intent: Get pay-per-use usage stats for a publisher account
    question: How much has my publisher account spent on pay-per-use zones this month?
  - id: pay-per-crawl.getPPUZoneUsageStats
    intent: Get pay-per-use usage stats for one zone
    question: How much did one pay-per-use zone cost me?
  phrasing_ops: 2
  slug: cloudflare-ppu-usage-stats-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Precursor API from Cloudflare — 1 operation(s) for precursor.
  name: Cloudflare Precursor API
  phrasing_intents:
  - id: precursor-for-a-zone-get-config
    intent: Get a zone's Precursor config
    question: What default mode and enforcement rules does Precursor use for my zone?
  - id: precursor-for-a-zone-update-config
    intent: Update a zone's Precursor config
    question: How do I change the default Precursor mode for a zone?
  phrasing_ops: 2
  slug: cloudflare-precursor-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Prefix Bindings API from Cloudflare — 2 operation(s) for prefix bindings.
  name: Cloudflare Prefix Bindings API
  phrasing_intents:
  - id: publicListPrefixBindings
    intent: List DLS prefix bindings
    question: Which IP prefixes are bound to regional services in my account?
  - id: publicCreatePrefixBinding
    intent: Bind an IP prefix to a region
    question: How do I bind an IP prefix to a regional service?
  - id: publicDeletePrefixBinding
    intent: Delete a DLS prefix binding
    question: Can I unbind a regional prefix binding?
  - id: publicGetPrefixBinding
    intent: Get a DLS prefix binding
    question: What region and prefix does a specific binding use?
  - id: publicPatchPrefixBinding
    intent: Move a prefix binding to another region
    question: Can I move an existing prefix binding to a different region?
  phrasing_ops: 5
  slug: cloudflare-prefix-bindings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Presets API from Cloudflare — 2 operation(s) for presets.
  name: Cloudflare Presets API
  phrasing_intents:
  - id: get-presets
    intent: List presets for a Realtime Kit app
    question: What presets are saved for my Realtime Kit app?
  - id: post-presets
    intent: Create a preset for a Realtime Kit app
    question: How do I save a new preset for my Realtime Kit app?
  - id: delete-presets-preset_id
    intent: Delete a Realtime Kit preset
    question: How do I delete a preset from my Realtime Kit app?
  - id: get-presets-preset_id
    intent: Get a Realtime Kit preset
    question: What config and permissions does one preset have?
  - id: patch-presets-preset_id
    intent: Update a Realtime Kit preset
    question: Can I change just the permissions of a preset?
  - id: put-presets-preset_id
    intent: Replace a Realtime Kit preset
    question: How do I overwrite a preset's config and permissions?
  phrasing_ops: 6
  slug: cloudflare-presets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Preview Deployments API from Cloudflare — 3 operation(s) for preview deployments.
  name: Cloudflare Preview Deployments API
  phrasing_intents:
  - id: workers.previews.deployments.list
    intent: List deployments of a preview
    question: Which deployments exist for a preview?
  - id: workers.previews.deployments.create
    intent: Deploy a preview of a Worker
    question: How do I deploy a preview of my Worker?
  - id: workers.previews.deployments.patchLatest
    intent: Patch the latest preview deployment
    question: Can I update only the latest deployment of a preview?
  - id: workers.previews.deployments.delete
    intent: Delete a preview deployment
    question: How do I delete a preview deployment?
  - id: workers.previews.deployments.get
    intent: Get a preview deployment
    question: What are the details of one preview deployment?
  phrasing_ops: 5
  slug: cloudflare-preview-deployments-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Previews API from Cloudflare — 2 operation(s) for previews.
  name: Cloudflare Previews API
  phrasing_intents:
  - id: workers.previews.list
    intent: List a Worker's previews
    question: Which previews have been created for my Worker?
  - id: workers.previews.create
    intent: Create a Worker preview
    question: How do I create a preview for a Worker?
  - id: workers.previews.delete
    intent: Delete a Worker preview
    question: How do I delete a preview of my Worker?
  - id: workers.previews.get
    intent: Get a Worker preview
    question: What are the details of one preview of my Worker?
  - id: workers.previews.edit
    intent: Edit a Worker preview
    question: Can I change just one setting on a preview without resending the rest?
  - id: workers.previews.update
    intent: Replace a Worker preview
    question: How do I fully replace a preview's settings?
  phrasing_ops: 6
  slug: cloudflare-previews-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Priority Intelligence Requirements API from Cloudflare — 10 operation(s) for priority intelligence requirements.
  name: Cloudflare Priority Intelligence Requirements API
  phrasing_intents:
  - id: get_PirList
    intent: List free-form PIRs
    question: Which free-form priority intelligence requirements exist for my account?
  - id: post_PirCreate
    intent: Create a free-form PIR
    question: How do I add a free-form priority intelligence requirement?
  - id: get_PirConstants
    intent: Get PIR constants
    question: What priority levels and TLP values can I use for PIRs?
  - id: get_PirInterestList
    intent: List structured PIR interests
    question: What structured interests are set up for PIR Option 2?
  - id: post_PirInterestCreate
    intent: Create a structured PIR interest
    question: How do I add a structured interest for PIR Option 2?
  - id: post_PirInterestBacktestCreate
    intent: Backtest PIR interest change detection
    question: Can I test how well a PIR interest would have caught a threat in the past?
  - id: get_PirInterestBacktestGet
    intent: Get a PIR interest backtest
    question: What did a past PIR interest backtest find?
  - id: post_PirInterestEvaluationCreate
    intent: Evaluate recent PIR interest changes
    question: How do I see what PIR interests changed recently?
  phrasing_ops: 15
  slug: cloudflare-priority-intelligence-requirements-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Priority Intelligence Requirements (PIR) API from Cloudflare — 4 operation(s) for priority intelligence requirements (pir).
  name: Cloudflare Priority Intelligence Requirements (PIR) API
  phrasing_intents:
  - id: cloudforce-one-priority-list
    intent: List priority intelligence requests
    question: Which intelligence requirements are on my Cloudforce One priority list?
  - id: cloudforce-one-priority-new
    intent: Create a priority intelligence request
    question: How do I file a new intelligence requirement in Cloudforce One?
  - id: cloudforce-one-priority-quota
    intent: Check priority intelligence quota
    question: How many priority intelligence requests can I still create?
  - id: cloudforce-one-priority-delete
    intent: Delete a priority intelligence request
    question: Can I remove a priority intelligence request?
  - id: cloudforce-one-priority-get
    intent: Get a priority intelligence request
    question: What priority and TLP does a specific intelligence request have?
  - id: cloudforce-one-priority-update
    intent: Update a priority intelligence request
    question: Can I change the priority or labels of an existing intelligence request?
  phrasing_ops: 6
  slug: cloudflare-priority-intelligence-requirements-pir-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Public - Credential Monitor API from Cloudflare — 3 operation(s) for public - credential monitor.
  name: Cloudflare Public - Credential Monitor API
  phrasing_intents:
  - id: get_DomainList
    intent: List domains monitored for credential leaks
    question: Which domains am I monitoring for credential leaks?
  - id: post_DomainCreate
    intent: Register a domain for credential monitoring
    question: How do I start monitoring a new domain for leaked credentials?
  - id: delete_DomainDelete
    intent: Remove a domain from credential monitoring
    question: How do I stop monitoring a domain I no longer care about?
  - id: get_MatchList
    intent: List credential matches across monitored domains
    question: What leaked credentials have been found for my monitored domains?
  phrasing_ops: 4
  slug: cloudflare-public-credential-monitor-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Query API from Cloudflare — 2 operation(s) for query.
  name: Cloudflare Query API
  phrasing_intents:
  - id: shared.query.post
    intent: Share a Workers Observability query result
    question: How do I share the results of a Workers Observability query with a teammate?
  - id: shared.query.get
    intent: View a shared Workers Observability query
    question: How do I open a query result someone shared with me?
  phrasing_ops: 2
  slug: cloudflare-query-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Query run API from Cloudflare — 1 operation(s) for query run.
  name: Cloudflare Query run API
  phrasing_intents:
  - id: telemetry.query
    intent: Run a Workers telemetry query
    question: How do I run a saved Workers telemetry query over a time range?
  phrasing_ops: 1
  slug: cloudflare-query-run-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Queue API from Cloudflare — 17 operation(s) for queue.
  name: Cloudflare Queue API
  phrasing_intents:
  - id: subscriptions-list
    intent: List Queue event subscriptions
    question: Which event subscriptions exist for my Queue?
  - id: subscriptions-create
    intent: Create a Queue event subscription
    question: How do I get Queue events pushed to a destination?
  - id: subscriptions-delete
    intent: Delete a Queue event subscription
    question: How do I stop Queue events being delivered to a destination?
  - id: subscriptions-get
    intent: Get a Queue event subscription
    question: What destination and events does one Queue subscription use?
  - id: subscriptions-patch
    intent: Update a Queue event subscription
    question: Can I change the destination of an existing Queue event subscription?
  - id: queues-list
    intent: List Queues in an account
    question: What Queues exist in my account?
  - id: queues-create
    intent: Create a Queue
    question: How do I create a new Queue to hold messages?
  - id: queues-delete
    intent: Delete a Queue
    question: How do I delete a Queue and its messages?
  phrasing_ops: 28
  slug: cloudflare-queue-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The R2 Account API from Cloudflare — 1 operation(s) for r2 account.
  name: Cloudflare R2 Account API
  phrasing_intents:
  - id: r2-get-account-level-metrics
    intent: Get account-wide R2 storage metrics
    question: How much total storage and how many objects do I have across all R2 buckets?
  phrasing_ops: 1
  slug: cloudflare-r2-account-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The R2 Bucket API from Cloudflare — 15 operation(s) for r2 bucket.
  name: Cloudflare R2 Bucket API
  phrasing_intents:
  - id: r2-get-event-notification-configs
    intent: List object event notification rules for a bucket
    question: Which queues receive object events from my R2 bucket and what rules do they have?
  - id: r2-event-notification-delete-config
    intent: Delete R2 notification rules
    question: Can I remove specific rules from an R2 queue?
  - id: r2-get-event-notification-config
    intent: Get the event rules for one R2 queue
    question: What notification rules apply to a single R2 queue?
  - id: r2-put-event-notification-config
    intent: Send R2 object events to a queue
    question: How do I send R2 object events to a Cloudflare Queue?
  - id: r2-list-buckets
    intent: List R2 buckets
    question: Which R2 buckets exist in my account?
  - id: r2-create-bucket
    intent: Create an R2 bucket
    question: How do I create a new R2 bucket?
  - id: r2-delete-bucket
    intent: Delete an empty R2 bucket
    question: How do I delete an R2 bucket?
  - id: r2-get-bucket
    intent: Get an R2 bucket's properties
    question: What are the properties of an existing R2 bucket?
  phrasing_ops: 34
  slug: cloudflare-r2-bucket-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The R2 Catalog API from Cloudflare — 1 operation(s) for r2 catalog.
  name: Cloudflare R2 Catalog API
  phrasing_intents:
  - id: get_EventGraph
    intent: Expand the graph neighborhood of event nodes
    question: How do I see which indicators or tags are related to a given event?
  phrasing_ops: 1
  slug: cloudflare-r2-catalog-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The R2 Catalog Management API from Cloudflare — 5 operation(s) for r2 catalog management.
  name: Cloudflare R2 Catalog Management API
  phrasing_intents:
  - id: list-catalogs
    intent: List R2 buckets enabled as Iceberg catalogs
    question: Which R2 buckets in my account are enabled as Apache Iceberg catalogs?
  - id: get-catalog-details
    intent: Get details of an R2 Iceberg catalog
    question: Is a particular R2 bucket currently an Iceberg catalog, and what is its status?
  - id: delete-catalog
    intent: Delete an R2 Iceberg catalog's metadata
    question: How do I remove an R2 bucket's Iceberg catalog metadata without deleting the bucket?
  - id: disable-catalog
    intent: Disable an R2 bucket as an Iceberg catalog
    question: How do I temporarily stop an R2 bucket from being an Iceberg catalog?
  - id: enable-catalog
    intent: Enable an R2 bucket as an Iceberg catalog
    question: How do I turn an R2 bucket into an Apache Iceberg catalog?
  phrasing_ops: 5
  slug: cloudflare-r2-catalog-management-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The R2 Object API from Cloudflare — 2 operation(s) for r2 object.
  name: Cloudflare R2 Object API
  phrasing_intents:
  - id: r2-delete-objects
    intent: Delete objects from a bucket
    question: How do I remove several objects from an R2 bucket at once?
  - id: r2-list-objects
    intent: List objects in an R2 bucket
    question: What files are stored in my R2 bucket?
  - id: r2-delete-object
    intent: Delete one object from an R2 bucket
    question: How do I delete a single file from an R2 bucket?
  - id: r2-get-object
    intent: Download an object from an R2 bucket
    question: How do I download a file from my R2 bucket?
  - id: r2-put-object
    intent: Upload an object to an R2 bucket
    question: How do I upload a file to an R2 bucket?
  phrasing_ops: 5
  slug: cloudflare-r2-object-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The R2 Super Slurper API from Cloudflare — 10 operation(s) for r2 super slurper.
  name: Cloudflare R2 Super Slurper API
  phrasing_intents:
  - id: slurper-list-jobs
    intent: List R2 Super Slurper migration jobs
    question: Which R2 Super Slurper migration jobs are running in my account?
  - id: slurper-create-job
    intent: Start an R2 Super Slurper migration job
    question: How do I migrate objects from S3 or GCS into R2 using Super Slurper?
  - id: slurper-abort-all-jobs
    intent: Cancel all Super Slurper jobs
    question: How do I stop every R2 Super Slurper migration job at once?
  - id: slurper-delete-job
    intent: Delete a completed Super Slurper job
    question: Can I delete a Super Slurper job that has already finished?
  - id: slurper-get-job
    intent: Get an R2 Super Slurper job's status
    question: What is the current status of a specific Super Slurper job?
  - id: slurper-abort-job
    intent: Cancel one Super Slurper job
    question: How do I stop a single R2 Super Slurper migration job?
  - id: slurper-get-job-logs
    intent: Get logs for a Super Slurper job
    question: Where can I see the error messages from a Super Slurper migration job?
  - id: slurper-pause-job
    intent: Pause a Super Slurper job
    question: How do I temporarily stop an R2 Super Slurper migration job?
  phrasing_ops: 12
  slug: cloudflare-r2-super-slurper-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Agent Readiness API from Cloudflare — 1 operation(s) for radar agent readiness.
  name: Cloudflare Radar Agent Readiness API
  phrasing_intents:
  - id: radar-get-agent-readiness-summary
    intent: Summarize AI agent readiness by dimension
    question: How ready are scanned domains for AI agents, grouped by category?
  phrasing_ops: 1
  slug: cloudflare-radar-agent-readiness-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar AI Bots API from Cloudflare — 5 operation(s) for radar ai bots.
  name: Cloudflare Radar AI Bots API
  phrasing_intents:
  - id: radar-get-ai-bots-summary-by-user-agent
    intent: Summarize AI bot traffic by user agent
    question: Which AI user agents are responsible for the most traffic?
  - id: radar-get-ai-bots-summary
    intent: Summarize AI bot requests by dimension
    question: How are AI bots distributed by user agent, country or ASN?
  - id: radar-get-ai-bots-timeseries
    intent: Show AI bot request volume over time
    question: How has AI bot request volume changed over time?
  - id: radar-get-ai-bots-timeseries-group-by-user-agent
    intent: Show AI user agent traffic over time
    question: Which AI user agents send the most traffic over time?
  - id: radar-get-ai-bots-timeseries-group
    intent: Chart AI bot request volume over time
    question: Has AI bot traffic declined by country over the last month?
  phrasing_ops: 5
  slug: cloudflare-radar-ai-bots-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar AI Inference API from Cloudflare — 6 operation(s) for radar ai inference.
  name: Cloudflare Radar AI Inference API
  phrasing_intents:
  - id: radar-get-ai-inference-summary-by-model
    intent: Summarize Workers AI inferences by model
    question: How many Workers AI inferences were run per model?
  - id: radar-get-ai-inference-summary-by-task
    intent: Summarize Workers AI inferences by task
    question: Which Workers AI tasks ran most often?
  - id: radar-get-ai-inference-summary
    intent: Summarize Workers AI inferences by a dimension
    question: How are Workers AI inferences distributed across models, tasks or locations?
  - id: radar-get-ai-inference-timeseries-group-by-model
    intent: Chart Workers AI inferences by model over time
    question: How has Workers AI inference volume per model changed over time?
  - id: radar-get-ai-inference-timeseries-group-by-task
    intent: Chart Workers AI inferences by task over time
    question: How has Workers AI inference volume per task changed over time?
  - id: radar-get-ai-inference-timeseries-group
    intent: Show Workers AI inference counts over time
    question: How many Workers AI inferences has my account run each day?
  phrasing_ops: 6
  slug: cloudflare-radar-ai-inference-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Radar Annotations API from Cloudflare — 4 operation(s) for radar annotations.
  name: Cloudflare Radar Annotations API
  phrasing_intents:
  - id: radar-get-annotations
    intent: List Radar annotations
    question: What events has Radar annotated recently?
  - id: radar-get-annotations-outages
    intent: List Internet outages and anomalies
    question: Which Internet outages and anomalies has Radar detected?
  - id: radar-get-annotations-outages-top
    intent: Count outages by location
    question: How many outages has Radar recorded in each country?
  - id: radar-get-annotation-by-id
    intent: Get a Radar annotation
    question: What does a specific Radar annotation say?
  phrasing_ops: 4
  slug: cloudflare-radar-annotations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar AS112 API from Cloudflare — 19 operation(s) for radar as112.
  name: Cloudflare Radar AS112 API
  phrasing_intents:
  - id: radar-get-dns-as112-timeseries-by-dnssec
    intent: Get AS112 DNS queries by DNSSEC support
    question: How many AS112 queries come from DNSSEC-enabled resolvers?
  - id: radar-get-dns-as112-timeseries-by-edns
    intent: Get AS112 DNS queries by EDNS support
    question: How many AS112 queries use EDNS?
  - id: radar-get-dns-as112-timeseries-by-ip-version
    intent: Get AS112 DNS queries by IP version
    question: What share of AS112 queries use IPv6?
  - id: radar-get-dns-as112-timeseries-by-protocol
    intent: Get AS112 DNS queries by DNS protocol
    question: Which DNS protocol carries the most AS112 traffic?
  - id: radar-get-dns-as112-timeseries-by-query-type
    intent: Get AS112 DNS queries by query type
    question: How many AS112 queries are for A records versus AAAA?
  - id: radar-get-dns-as112-timeseries-by-response-codes
    intent: Get AS112 DNS queries by response code
    question: What proportion of AS112 queries get a NXDOMAIN response?
  - id: radar-get-dns-as112-summary
    intent: Get AS112 DNS query distribution by dimension
    question: How are AS112 DNS queries distributed by a given dimension?
  - id: radar-get-dns-as112-timeseries
    intent: Get AS112 DNS queries over time
    question: How has AS112 DNS query volume changed over time?
  phrasing_ops: 19
  slug: cloudflare-radar-as112-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Radar Autonomous Systems API from Cloudflare — 6 operation(s) for radar autonomous systems.
  name: Cloudflare Radar Autonomous Systems API
  phrasing_intents:
  - id: radar-get-entities-asn-list
    intent: List autonomous systems
    question: Which autonomous systems are most active on Cloudflare's network?
  - id: radar-get-as-botnet-threat-feed
    intent: Rank autonomous systems by botnet threat feed activity
    question: Which autonomous systems show up most often in the botnet threat feed?
  - id: radar-get-entities-asn-by-ip
    intent: Find the autonomous system for an IP address
    question: Which autonomous system owns a given IP address?
  - id: radar-get-entities-asn-by-id
    intent: Get autonomous system details by ASN
    question: What does Cloudflare know about a particular autonomous system?
  - id: radar-get-asns-as-set
    intent: List IRR AS-SETs an autonomous system belongs to
    question: Which Internet Routing Registry AS-SETs is an autonomous system a member of?
  - id: radar-get-asns-rel
    intent: Get AS-level relationships for an autonomous system
    question: Which autonomous systems peer with or are customers of a given AS?
  phrasing_ops: 6
  slug: cloudflare-radar-autonomous-systems-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 7
  description: The Radar BGP API from Cloudflare — 19 operation(s) for radar bgp.
  name: Cloudflare Radar BGP API
  phrasing_intents:
  - id: radar-get-bgp-hijacks-events
    intent: List BGP hijack events
    question: Which ASes have been hijacking prefixes in the BGP table recently?
  - id: radar-get-bgp-ips-timeseries
    intent: Get announced IP space over time for an AS
    question: How has the announced IPv4 and IPv6 space of an AS changed over time?
  - id: radar-get-bgp-ips-top-ases
    intent: Rank ASes by announced IP space
    question: Which autonomous systems have the most announced IPv4 and IPv6 prefixes?
  - id: radar-get-bgp-route-leak-events
    intent: List BGP route leak events
    question: Which ASes have leaked routes into the BGP table?
  - id: radar-get-bgp-routes-asns
    intent: List ASes in the global routing table
    question: Which autonomous systems appear in the global BGP routing table?
  - id: radar-get-bgp-pfx2as-moas
    intent: List prefixes that advertise the same prefix from many ASNs
    question: How do I find prefixes that are advertised by more than one ASN?
  - id: radar-get-bgp-routes-paths
    intent: Get tier-1 path segments for an AS
    question: Which tier-1 ASes does a given AS peer with?
  - id: radar-get-bgp-pfx2as
    intent: Map prefixes to their origin AS
    question: Which AS originates a given prefix?
  phrasing_ops: 19
  slug: cloudflare-radar-bgp-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Bots API from Cloudflare — 5 operation(s) for radar bots.
  name: Cloudflare Radar Bots API
  phrasing_intents:
  - id: radar-get-bots
    intent: List bots
    question: Which bots are sending traffic to my site?
  - id: radar-get-bots-summary
    intent: Summarize bots by dimension
    question: How are bots distributed by country or ASN?
  - id: radar-get-bots-timeseries
    intent: Get bots request volume over time
    question: How has bot request volume changed over time?
  - id: radar-get-bots-timeseries-group
    intent: Get bots time series grouped by dimension
    question: Which countries send the most bot requests over time?
  - id: radar-get-bot-details
    intent: Get details for one bot
    question: What do you know about a specific bot?
  phrasing_ops: 5
  slug: cloudflare-radar-bots-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Certificate Transparency API from Cloudflare — 7 operation(s) for radar certificate transparency.
  name: Cloudflare Radar Certificate Transparency API
  phrasing_intents:
  - id: radar-get-certificate-authorities
    intent: List certificate authorities
    question: Which certificate authorities issue certificates that appear in Certificate Transparency logs?
  - id: radar-get-certificate-authority-details
    intent: Get a certificate authority's details
    question: What details are available for a specific certificate authority?
  - id: radar-get-certificate-logs
    intent: List certificate logs
    question: Which certificate logs are available to query?
  - id: radar-get-certificate-log-details
    intent: Get a certificate log's details
    question: What information is stored about a single certificate log?
  - id: radar-get-ct-summary
    intent: Summarize certificate distribution by dimension
    question: How are certificates distributed by domain, by CA or by validation level?
  - id: radar-get-ct-timeseries
    intent: Get certificate volume over time
    question: How many certificates were issued each day over the last month?
  - id: radar-get-ct-timeseries-group
    intent: Chart certificate distribution over time by dimension
    question: How has certificate issuance changed over time, by certificate authority or key algorithm?
  phrasing_ops: 7
  slug: cloudflare-radar-certificate-transparency-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Datasets API from Cloudflare — 3 operation(s) for radar datasets.
  name: Cloudflare Radar Datasets API
  phrasing_intents:
  - id: radar-get-reports-datasets
    intent: List Radar datasets
    question: What datasets are available in Radar?
  - id: radar-post-reports-dataset-download-url
    intent: Get a download URL for a dataset
    question: How do I get a download link for a Radar dataset?
  - id: radar-get-reports-dataset-download
    intent: Download a Radar dataset as CSV
    question: How do I download the latest CSV of a Radar dataset by alias?
  phrasing_ops: 3
  slug: cloudflare-radar-datasets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar DNS API from Cloudflare — 25 operation(s) for radar dns.
  name: Cloudflare Radar DNS API
  phrasing_intents:
  - id: radar-get-dns-summary-by-cache-hit-status
    intent: Summarize DNS cache hit status
    question: How many DNS queries hit the cache versus were missed?
  - id: radar-get-dns-summary-by-dnssec
    intent: Summarize DNSSEC support
    question: What percentage of DNS responses are signed with DNSSEC?
  - id: radar-get-dns-summary-by-dnssec-awareness
    intent: Summarize DNSSEC client awareness
    question: Are DNS clients aware of DNSSEC in my region?
  - id: radar-get-dns-summary-by-dnssec-e2e-version
    intent: Summarize DNSSEC end-to-end security
    question: What share of DNSSEC answers are validated end to end?
  - id: radar-get-dns-summary-by-ip-version
    intent: Summarize DNS queries by IP version
    question: How many DNS queries use IPv6 versus IPv4?
  - id: radar-get-dns-summary-by-matching-answer-status
    intent: Summarize DNS queries with matching answers
    question: Which DNS queries had a matching answer?
  - id: radar-get-dns-summary-by-protocol
    intent: Summarize DNS queries by transport protocol
    question: How many DNS queries use UDP versus TCP?
  - id: radar-get-dns-summary-by-query-type
    intent: Summarize DNS queries by type
    question: What share of DNS queries are A, AAAA, MX or TXT records?
  phrasing_ops: 25
  slug: cloudflare-radar-dns-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Radar Domains Ranking API from Cloudflare — 3 operation(s) for radar domains ranking.
  name: Cloudflare Radar Domains Ranking API
  phrasing_intents:
  - id: radar-get-ranking-domain-details
    intent: Get a domain's rank details
    question: What rank does a given domain hold in Radar?
  - id: radar-get-ranking-domain-timeseries
    intent: Get a domain's rank over time
    question: How has a domain's rank changed over time?
  - id: radar-get-ranking-top-domains
    intent: Get the top or trending domains
    question: Which domains are trending right now?
  phrasing_ops: 3
  slug: cloudflare-radar-domains-ranking-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Email Routing API from Cloudflare — 14 operation(s) for radar email routing.
  name: Cloudflare Radar Email Routing API
  phrasing_intents:
  - id: radar-get-email-routing-summary-by-arc
    intent: Summarize email ARC validation
    question: What percentage of my emails pass ARC validation?
  - id: radar-get-email-routing-summary-by-dkim
    intent: Summarize email DKIM validation
    question: How many of my emails pass DKIM authentication?
  - id: radar-get-email-routing-summary-by-dmarc
    intent: Summarize email DMARC validation
    question: What share of my emails pass DMARC?
  - id: radar-get-email-routing-summary-by-encrypted
    intent: Summarize email encryption status
    question: What proportion of my emails are encrypted in transit?
  - id: radar-get-email-routing-summary-by-ip-version
    intent: Summarize email routing by IP version
    question: How many of my emails are routed over IPv6?
  - id: radar-get-email-routing-summary-by-spf
    intent: Summarize email SPF validation
    question: How many of my emails pass SPF?
  - id: radar-get-email-routing-summary
    intent: Summarize email routing by dimension
    question: How are my emails distributed by a given dimension?
  - id: radar-get-email-routing-timeseries-group-by-arc
    intent: Chart email ARC validation over time
    question: How has ARC validation trended day by day?
  phrasing_ops: 14
  slug: cloudflare-radar-email-routing-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Email Security API from Cloudflare — 24 operation(s) for radar email security.
  name: Cloudflare Radar Email Security API
  phrasing_intents:
  - id: radar-get-email-security-summary-by-arc
    intent: Summarize ARC validation for emails
    question: How many of my emails passed ARC validation?
  - id: radar-get-email-security-summary-by-dkim
    intent: Summarize DKIM validation for emails
    question: What percentage of my emails passed DKIM?
  - id: radar-get-email-security-summary-by-dmarc
    intent: Summarize DMARC validation for emails
    question: How many of my emails passed DMARC?
  - id: radar-get-email-security-summary-by-malicious
    intent: Summarize malicious email classification
    question: What proportion of my emails were classified as malicious?
  - id: radar-get-email-security-summary-by-spam
    intent: Summarize spam classification for emails
    question: What proportion of my emails are spam?
  - id: radar-get-email-security-summary-by-spf
    intent: Summarize emails by SPF validation
    question: What share of emails pass or fail SPF verification?
  - id: radar-get-email-security-summary-by-spoof
    intent: Summarize spoof classification for emails
    question: What proportion of my emails were spoofed?
  - id: radar-get-email-security-summary-by-threat-category
    intent: Summarize email threat categories
    question: Which threat categories are my emails most often classified under?
  phrasing_ops: 24
  slug: cloudflare-radar-email-security-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Radar Geolocations API from Cloudflare — 2 operation(s) for radar geolocations.
  name: Cloudflare Radar Geolocations API
  phrasing_intents:
  - id: radar-get-geolocations
    intent: List geolocations
    question: Which geolocations are available to map?
  - id: radar-get-geolocation-details
    intent: Get a geolocation's details
    question: What are the details of a geolocation?
  phrasing_ops: 2
  slug: cloudflare-radar-geolocations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar HTTP API from Cloudflare — 41 operation(s) for radar http.
  name: Cloudflare Radar HTTP API
  phrasing_intents:
  - id: radar-get-http-summary-by-bot-class
    intent: Summarize HTTP requests by bot class
    question: What share of my HTTP traffic is bots versus humans?
  - id: radar-get-http-summary-by-device-type
    intent: Summarize HTTP requests by device type
    question: Which devices generate the most HTTP traffic to my site?
  - id: radar-get-http-summary-by-http-protocol
    intent: Summarize HTTP requests by HTTP vs HTTPS
    question: How much of my HTTP traffic is still plain HTTP instead of HTTPS?
  - id: radar-get-http-summary-by-http-version
    intent: Summarize HTTP requests by HTTP version
    question: What share of my HTTP traffic uses HTTP/2 versus HTTP/1.1?
  - id: radar-get-http-summary-by-ip-version
    intent: Summarize HTTP requests by IP version
    question: What share of my HTTP traffic comes over IPv6 versus IPv4?
  - id: radar-get-http-summary-by-operating-system
    intent: Summarize HTTP requests by operating system
    question: Which operating systems make the most HTTP requests to my site?
  - id: radar-get-http-summary-by-post-quantum
    intent: Summarize HTTP requests by post-quantum support
    question: How many of my HTTP requests come from clients that support post-quantum cryptography?
  - id: radar-get-http-summary-by-tls-version
    intent: Summarize HTTP requests by TLS version
    question: How much of my HTTP traffic uses TLS 1.3 versus older versions?
  phrasing_ops: 41
  slug: cloudflare-radar-http-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Internet Services Ranking API from Cloudflare — 3 operation(s) for radar internet services ranking.
  name: Cloudflare Radar Internet Services Ranking API
  phrasing_intents:
  - id: radar-get-ranking-internet-services-categories
    intent: List Internet services categories
    question: Which categories of Internet services does Radar rank?
  - id: radar-get-ranking-internet-services-timeseries
    intent: Get Internet services rank changes over time
    question: How has the rank of an Internet service changed over time?
  - id: radar-get-ranking-top-internet-services
    intent: Get the top Internet services by rank
    question: Which Internet services rank highest in Radar?
  phrasing_ops: 3
  slug: cloudflare-radar-internet-services-ranking-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar IP API from Cloudflare — 1 operation(s) for radar ip.
  name: Cloudflare Radar IP API
  phrasing_intents:
  - id: radar-get-entities-ip
    intent: Look up details for an IP address
    question: What details can I get about a suspicious IP address?
  phrasing_ops: 1
  slug: cloudflare-radar-ip-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Layer 3 Attacks API from Cloudflare — 22 operation(s) for radar layer 3 attacks.
  name: Cloudflare Radar Layer 3 Attacks API
  phrasing_intents:
  - id: radar-get-attacks-layer3-summary-by-bitrate
    intent: Summarize layer 3 attacks by bitrate
    question: How intense are layer 3 attacks in terms of bitrate?
  - id: radar-get-attacks-layer3-summary-by-duration
    intent: Summarize layer 3 attacks by duration
    question: How long do layer 3 attacks typically last?
  - id: radar-get-attacks-layer3-summary-by-industry
    intent: Get layer 3 attacks by industry
    question: Which industries were most targeted by layer 3 attacks?
  - id: radar-get-attacks-layer3-summary-by-ip-version
    intent: Summarize layer 3 attacks by IP version
    question: Are layer 3 attacks more common over IPv4 or IPv6?
  - id: radar-get-attacks-layer3-summary-by-protocol
    intent: Summarize layer 3 attacks by protocol
    question: Which protocols are most often used in layer 3 attacks?
  - id: radar-get-attacks-layer3-summary-by-vector
    intent: Get layer 3 attacks by attack vector
    question: What attack vector did layer 3 attacks use most?
  - id: radar-get-attacks-layer3-summary-by-vertical
    intent: Get layer 3 attacks by targeted vertical
    question: Which verticals were most targeted by layer 3 attacks?
  - id: radar-get-attacks-layer3-summary
    intent: Summarize layer 3 attacks by dimension
    question: How are layer 3 attacks distributed by a given dimension?
  phrasing_ops: 22
  slug: cloudflare-radar-layer-3-attacks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Layer 7 Attacks API from Cloudflare — 23 operation(s) for radar layer 7 attacks.
  name: Cloudflare Radar Layer 7 Attacks API
  phrasing_intents:
  - id: radar-get-attacks-layer7-summary-by-http-method
    intent: Summarize layer 7 attacks by HTTP method
    question: Which HTTP methods are most often targeted by layer 7 attacks?
  - id: radar-get-attacks-layer7-summary-by-http-version
    intent: Summarize layer 7 attacks by HTTP version
    question: How are layer 7 attacks distributed across HTTP versions?
  - id: radar-get-attacks-layer7-summary-by-industry
    intent: Summarize layer 7 attacks by targeted industry
    question: Which industries are most targeted by layer 7 attacks?
  - id: radar-get-attacks-layer7-summary-by-ip-version
    intent: Summarize layer 7 attacks by IP version
    question: Are layer 7 attacks more common over IPv4 or IPv6?
  - id: radar-get-attacks-layer7-summary-by-managed-rules
    intent: Summarize layer 7 attacks by managed rules
    question: Which managed rules stop the most layer 7 attacks?
  - id: radar-get-attacks-layer7-summary-by-mitigation-product
    intent: Summarize layer 7 attacks by mitigation product
    question: Which mitigation product stops the most layer 7 attacks?
  - id: radar-get-attacks-layer7-summary-by-vertical
    intent: Summarize layer 7 attacks by targeted vertical
    question: Which verticals are most targeted by layer 7 attacks?
  - id: radar-get-attacks-layer7-summary
    intent: Summarize layer 7 attacks by dimension
    question: How were distributed in a given time window?
  phrasing_ops: 23
  slug: cloudflare-radar-layer-7-attacks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Leaked Credential Checks API from Cloudflare — 6 operation(s) for radar leaked credential checks.
  name: Cloudflare Radar Leaked Credential Checks API
  phrasing_intents:
  - id: radar-get-leaked-credential-checks-summary-by-bot-class
    intent: Summarize leaked credential checks by bot class
    question: Which bot classes are making the most HTTP authentication requests with leaked credentials?
  - id: radar-get-leaked-credential-checks-summary-by-compromised
    intent: Summarize leaked credential checks by compromised status
    question: How many HTTP requests used compromised credentials last week?
  - id: radar-get-leaked-credential-checks-summary
    intent: Summarize leaked credential checks by a dimension
    question: Which countries or ASNs have the most leaked credential checks?
  - id: radar-get-leaked-credential-checks-timeseries-group-by-bot-class
    intent: Chart leaked credential checks by bot class over time
    question: How have leaked credential checks from different bot classes trended over time?
  - id: radar-get-leaked-credential-checks-timeseries-group-by-compromised
    intent: Chart leaked credential checks over time
    question: Can I see the trend of leaked credential checks over time?
  - id: radar-get-leaked-credential-checks-timeseries-group
    intent: Chart leaked credential checks over time by dimension
    question: How have leaked credential checks from a given ASN or country trended over time?
  phrasing_ops: 6
  slug: cloudflare-radar-leaked-credential-checks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Locations API from Cloudflare — 2 operation(s) for radar locations.
  name: Cloudflare Radar Locations API
  phrasing_intents:
  - id: radar-get-entities-locations
    intent: List Radar locations
    question: Which locations does Cloudflare Radar see traffic from?
  - id: radar-get-entities-location-by-alpha2
    intent: Get Radar location details
    question: What does Radar see for traffic from a specific country?
  phrasing_ops: 2
  slug: cloudflare-radar-locations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Markdown for Agents API from Cloudflare — 2 operation(s) for radar markdown for agents.
  name: Cloudflare Radar Markdown for Agents API
  phrasing_intents:
  - id: radar-get-ai-markdown-for-agents-summary
    intent: Get the median HTML-to-markdown reduction ratio
    question: What is the median HTML-to-markdown reduction ratio for AI agent requests?
  - id: radar-get-ai-markdown-for-agents-timeseries
    intent: Get the AI markdown reduction ratio over time
    question: How has the HTML-to-markdown reduction ratio changed over time for AI agents?
  phrasing_ops: 2
  slug: cloudflare-radar-markdown-for-agents-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar NetFlows API from Cloudflare — 6 operation(s) for radar netflows.
  name: Cloudflare Radar NetFlows API
  phrasing_intents:
  - id: radar-get-netflows-summary-deprecated
    intent: Get the HTTP vs other traffic summary (deprecated)
    question: Is there an older deprecated endpoint for the HTTP vs other traffic summary?
  - id: radar-get-netflows-summary
    intent: Get NetFlows distribution by dimension
    question: How is network traffic split between HTTP and other protocols?
  - id: radar-get-netflows-timeseries
    intent: Get NetFlows traffic over time
    question: How has network traffic changed over time?
  - id: radar-get-netflows-timeseries-group
    intent: Get traffic flow totals over time
    question: How many packets came from each ASN worldwide?
  - id: radar-get-netflows-top-ases
    intent: Get the top autonomous systems by traffic
    question: Which autonomous systems carry the most network traffic?
  - id: radar-get-netflows-top-locations
    intent: Get the top locations by traffic
    question: Which countries have the most network traffic?
  phrasing_ops: 6
  slug: cloudflare-radar-netflows-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Origins API from Cloudflare — 5 operation(s) for radar origins.
  name: Cloudflare Radar Origins API
  phrasing_intents:
  - id: radar-get-origins
    intent: List origins and their regions
    question: Which origins are behind my Cloudflare zones and in which regions?
  - id: radar-get-origins-summary
    intent: Summarize origin metrics by dimension
    question: How are my origin requests distributed by region?
  - id: radar-get-origins-timeseries
    intent: Get a time series of origin metrics
    question: How have requests to my origin changed over time?
  - id: radar-get-origins-timeseries-group
    intent: Get origin metrics over time grouped by dimension
    question: Can I see how origin metrics are distributed over time across regions?
  - id: radar-get-origin-details
    intent: Get details for one origin
    question: What regions does a specific origin have?
  phrasing_ops: 5
  slug: cloudflare-radar-origins-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Radar Post-Quantum API from Cloudflare — 3 operation(s) for radar post-quantum.
  name: Cloudflare Radar Post-Quantum API
  phrasing_intents:
  - id: radar-get-origin-post-quantum-summary
    intent: Summarize origin post-quantum data
    question: How has post-quantum cryptography adoption changed across my origins over time?
  - id: radar-get-origin-post-quantum-timeseries-groups
    intent: Chart origin post-quantum data over time
    question: Which of my origins are adopting post-quantum cryptography over time?
  - id: radar-get-post-quantum-tls-support
    intent: Test a host for post-quantum TLS support
    question: Does my hostname support post-quantum TLS key exchange?
  phrasing_ops: 3
  slug: cloudflare-radar-post-quantum-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Radar Quality API from Cloudflare — 6 operation(s) for radar quality.
  name: Cloudflare Radar Quality API
  phrasing_intents:
  - id: radar-get-quality-index-summary
    intent: Get a percentile summary of internet quality
    question: What were the 50th, 90th and 95th percentile bandwidth, latency and DNS response times for my network?
  - id: radar-get-quality-index-timeseries-group
    intent: Get a time series of internet quality
    question: How has my network's latency changed over time?
  - id: radar-get-quality-speed-histogram
    intent: Get a histogram of speed test results
    question: What bandwidth and latency distribution did my network see in the last 90 days?
  - id: radar-get-quality-speed-summary
    intent: Get a summary of speed test results
    question: What is the average bandwidth, latency, jitter and packet loss for my network?
  - id: radar-get-quality-speed-top-ases
    intent: List the top ASes by speed test results
    question: Which autonomous systems rank highest for bandwidth and lowest for latency?
  - id: radar-get-quality-speed-top-locations
    intent: List the top locations by speed test results
    question: Which cities or countries rank highest for bandwidth and lowest for latency?
  phrasing_ops: 6
  slug: cloudflare-radar-quality-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Robots.txt API from Cloudflare — 2 operation(s) for radar robots.txt.
  name: Cloudflare Radar Robots.txt API
  phrasing_intents:
  - id: radar-get-robots-txt-top-domain-categories-by-files-parsed
    intent: Rank domain categories by robots.txt files parsed
    question: Which domain categories have the most robots.txt files parsed?
  - id: radar-get-robots-txt-top-user-agents-by-directive
    intent: Rank user agents by robots.txt directive
    question: Which user agents are most common on robots.txt files?
  phrasing_ops: 2
  slug: cloudflare-radar-robots-txt-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Search API from Cloudflare — 1 operation(s) for radar search.
  name: Cloudflare Radar Search API
  phrasing_intents:
  - id: radar-get-search-global
    intent: Search locations, ASes and reports
    question: Can I search Radar for autonomous systems and industries by name?
  phrasing_ops: 1
  slug: cloudflare-radar-search-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar TCP Resets and Timeouts API from Cloudflare — 2 operation(s) for radar tcp resets and timeouts.
  name: Cloudflare Radar TCP Resets and Timeouts API
  phrasing_intents:
  - id: radar-get-tcp-resets-timeouts-summary
    intent: Summarize TCP resets and timeouts
    question: What proportion of my connections are reset or timed out in the first 10 packets?
  - id: radar-get-tcp-resets-timeouts-timeseries-group
    intent: Chart TCP resets and timeouts over time
    question: How have TCP resets and timeouts changed over time?
  phrasing_ops: 2
  slug: cloudflare-radar-tcp-resets-and-timeouts-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Radar Top-Level Domains API from Cloudflare — 4 operation(s) for radar top-level domains.
  name: Cloudflare Radar Top-Level Domains API
  phrasing_intents:
  - id: radar-get-tlds
    intent: List top-level domains
    question: Which top-level domains exist?
  - id: radar-get-tlds-performance-summary
    intent: Summarize TLD nameserver performance
    question: How do authoritative nameservers for top-level domains perform?
  - id: radar-get-tlds-performance-timeseries-groups
    intent: Chart TLD nameserver performance over time
    question: How has TLD nameserver performance changed over time?
  - id: radar-get-tld-details
    intent: Get details about a top-level domain
    question: What registry manages a given top-level domain?
  phrasing_ops: 4
  slug: cloudflare-radar-top-level-domains-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Traffic Anomalies API from Cloudflare — 3 operation(s) for radar traffic anomalies.
  name: Cloudflare Radar Traffic Anomalies API
  phrasing_intents:
  - id: radar-get-traffic-anomalies
    intent: List Internet traffic anomalies
    question: Which autonomous systems are showing traffic anomalies right now?
  - id: radar-get-traffic-anomalies-top
    intent: Rank locations by traffic anomalies
    question: Which countries have the most traffic anomalies?
  - id: radar-get-traffic-anomaly-by-uuid
    intent: Get one traffic anomaly
    question: What happened in a specific traffic anomaly?
  phrasing_ops: 3
  slug: cloudflare-radar-traffic-anomalies-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Verified Bots API from Cloudflare — 2 operation(s) for radar verified bots.
  name: Cloudflare Radar Verified Bots API
  phrasing_intents:
  - id: radar-get-verified-bots-top-by-http-requests
    intent: List top verified bots by HTTP requests
    question: Which verified bots send the most HTTP requests?
  - id: radar-get-verified-bots-top-categories-by-http-requests
    intent: List verified bot categories by HTTP requests
    question: What share of verified bot traffic comes from each category?
  phrasing_ops: 2
  slug: cloudflare-radar-verified-bots-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Radar Web Crawlers API from Cloudflare — 2 operation(s) for radar web crawlers.
  name: Cloudflare Radar Web Crawlers API
  phrasing_intents:
  - id: radar-get-crawlers-summary
    intent: Summarize crawler requests by dimension
    question: How many requests do crawlers make, grouped by user agent?
  - id: radar-get-crawlers-timeseries-group
    intent: Chart crawler requests over time by dimension
    question: How have crawler requests changed over time for each user agent?
  phrasing_ops: 2
  slug: cloudflare-radar-web-crawlers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Rate Limiting Analytics API from Cloudflare — 1 operation(s) for rate limiting analytics.
  name: Cloudflare Rate Limiting Analytics API
  phrasing_intents:
  - id: rate-limit-analytics-get-zone-analytics
    intent: Get rate limiting analytics for a zone
    question: How many rate limiting actions did my zone trigger over a time period?
  phrasing_ops: 1
  slug: cloudflare-rate-limiting-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Rate limits for a zone API from Cloudflare — 2 operation(s) for rate limits for a zone.
  name: Cloudflare Rate limits for a zone API
  phrasing_intents:
  - id: rate-limits-for-a-zone-list-rate-limits
    intent: List rate limiting rules
    question: Which rate limiting rules are configured on my zone?
  - id: rate-limits-for-a-zone-create-a-rate-limit
    intent: Create a rate limiting rule
    question: How do I block requests that exceed a threshold over a period?
  - id: rate-limits-for-a-zone-delete-a-rate-limit
    intent: Delete a rate limiting rule
    question: How do I remove a rate limit from a zone?
  - id: rate-limits-for-a-zone-get-a-rate-limit
    intent: Get a rate limiting rule
    question: What threshold and action does one rate limit use?
  - id: rate-limits-for-a-zone-update-a-rate-limit
    intent: Update a rate limiting rule
    question: Can I change the threshold of an existing rate limit?
  phrasing_ops: 5
  slug: cloudflare-rate-limits-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Rate Plans API from Cloudflare — 1 operation(s) for rate plans.
  name: Cloudflare Rate Plans API
  phrasing_intents:
  - id: billing-get-rate-plan
    intent: Look up a rate plan by public key
    question: What does a given rate plan offer, like teams_free or cf_pro_20_20?
  phrasing_ops: 1
  slug: cloudflare-rate-plans-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Realtime SFU Apps API from Cloudflare — 2 operation(s) for realtime sfu apps.
  name: Cloudflare Realtime SFU Apps API
  phrasing_intents:
  - id: calls-apps-list
    intent: List Realtime SFU apps
    question: Which Realtime SFU apps exist in my account?
  - id: calls-apps-create-a-new-app
    intent: Create a Realtime SFU app
    question: How do I create a Realtime SFU app to isolate my session tracks?
  - id: calls-apps-delete-app
    intent: Delete a Realtime SFU app
    question: How do I delete a Realtime SFU app?
  - id: calls-apps-retrieve-app-details
    intent: Get a Realtime SFU app's details
    question: What are the details of one Realtime SFU app?
  - id: calls-apps-update-app-details
    intent: Update a Realtime SFU app's details
    question: Can I rename an existing Realtime SFU app?
  phrasing_ops: 5
  slug: cloudflare-realtime-sfu-apps-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Realtime TURN Keys API from Cloudflare — 2 operation(s) for realtime turn keys.
  name: Cloudflare Realtime TURN Keys API
  phrasing_intents:
  - id: calls-turn-key-list
    intent: List Realtime TURN keys
    question: Which TURN keys exist for my Realtime account?
  - id: calls-turn-key-create
    intent: Create a Realtime TURN key
    question: How do I generate a TURN key for Realtime calls?
  - id: calls-delete-turn-key
    intent: Delete a Realtime TURN key
    question: How do I remove a TURN key from Realtime?
  - id: calls-retrieve-turn-key-details
    intent: Get a Realtime TURN key
    question: What are the details of one TURN key?
  - id: calls-update-turn-key
    intent: Rename a Realtime TURN key
    question: Can I rename an existing TURN key?
  phrasing_ops: 5
  slug: cloudflare-realtime-turn-keys-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Recordings API from Cloudflare — 4 operation(s) for recordings.
  name: Cloudflare Recordings API
  phrasing_intents:
  - id: get_all_recordings
    intent: List recordings for a RealtimeKit app
    question: Which recordings exist for my RealtimeKit app?
  - id: start_recording
    intent: Start recording a meeting
    question: How do I start recording a RealtimeKit meeting?
  - id: get_active_recording
    intent: Get the active recording of a meeting
    question: Is a meeting currently being recorded?
  - id: startTrackRecordingForAMeeting
    intent: Record separate participant audio tracks
    question: Can I record each participant's audio separately?
  - id: get_one_recording
    intent: Get a recording's details
    question: What are the details of a specific recording?
  - id: pause_resume_stop_recording
    intent: Pause, resume or stop a recording
    question: How do I pause or stop a recording?
  phrasing_ops: 6
  slug: cloudflare-recordings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Regions API from Cloudflare — 2 operation(s) for regions.
  name: Cloudflare Regions API
  phrasing_intents:
  - id: publicListRegions
    intent: List DLS regions for an account
    question: Which data loss prevention regions are available for my account?
  - id: publicGetRegion
    intent: Get a DLS region
    question: What are the details of one DLS region?
  phrasing_ops: 2
  slug: cloudflare-regions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Registrar Registration API from Cloudflare — 8 operation(s) for registrar registration.
  name: Cloudflare Registrar Registration API
  phrasing_intents:
  - id: sandbox-registrar-domain-registration-list
    intent: List domain registrations in the sandbox
    question: Which domains have I registered in the sandbox environment?
  - id: sandbox-registrar-domain-registration-create
    intent: Start a domain registration in the sandbox
    question: How do I start a domain registration via the sandbox registrar API?
  - id: sandbox-registrar-domain-registration-get
    intent: Get a sandbox domain registration
    question: What are the current settings of a domain I registered in the sandbox?
  - id: sandbox-registrar-domain-registration-update
    intent: Update a sandbox domain registration
    question: Can I turn on auto-renewal for a domain registered in the sandbox?
  - id: sandbox-registrar-domain-registration-get-status
    intent: Check a sandbox registration workflow
    question: Has my sandbox domain registration finished processing?
  - id: sandbox-registrar-domain-registration-get-update-status
    intent: Check a sandbox registration's update status
    question: Has my sandbox domain registration finished updating?
  - id: registrar-domain-registration-list
    intent: List production domain registrations
    question: Which domains do I own in production?
  - id: registrar-domain-registration-create
    intent: Register a domain in production
    question: How do I actually register a domain with my own credit card?
  phrasing_ops: 12
  slug: cloudflare-registrar-registration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Registrar Transfer API from Cloudflare — 2 operation(s) for registrar transfer.
  name: Cloudflare Registrar Transfer API
  phrasing_intents:
  - id: registrar-domain-transfer-in-create
    intent: Start a domain transfer-in
    question: How do I move a domain from another registrar into Cloudflare?
  - id: registrar-domain-transfer-get-status
    intent: Check a domain transfer-in status
    question: Has my domain transfer-in completed yet?
  phrasing_ops: 2
  slug: cloudflare-registrar-transfer-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Registrations API from Cloudflare — 4 operation(s) for registrations.
  name: Cloudflare Registrations API
  phrasing_intents:
  - id: list-registrations
    intent: List WARP registrations
    question: Which WARP devices are currently registered to my account?
  - id: revoke-registrations
    intent: Revoke WARP registrations
    question: How do I revoke WARP registrations so they stop using my account?
  - id: unrevoke-registrations
    intent: Unrevoke WARP registrations
    question: Can I undo revoking WARP registrations?
  - id: delete-registration
    intent: Delete a WARP registration
    question: How do I permanently delete a WARP registration?
  - id: get-registration
    intent: Get a WARP registration
    question: What are the details of one WARP registration?
  phrasing_ops: 5
  slug: cloudflare-registrations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The remediations API from Cloudflare — 1 operation(s) for remediations.
  name: Cloudflare Remediations API
  phrasing_intents:
  - id: ListRemediationJobs
    intent: List remediation jobs
    question: Which remediation jobs have been run in my account?
  - id: CreateRemediationJobs
    intent: Remediate findings
    question: How do I remediate a finding instance automatically?
  phrasing_ops: 2
  slug: cloudflare-remediations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The reports_other API from Cloudflare — 5 operation(s) for reports_other.
  name: Cloudflare Reports Other API
  phrasing_intents:
  - id: reporting-industry-get
    intent: Get an account's industry classification
    question: What industry is my account classified as?
  - id: reporting-industry-update
    intent: Update an account's industry classification
    question: How do I change the industry classification on an account?
  - id: reporting-policies-list
    intent: List reporting policies for an account
    question: Which reporting policies are configured for my account?
  - id: reporting-policies-get
    intent: Get one reporting policy
    question: How do I view a single reporting policy by its ID?
  - id: reporting-reports-list
    intent: List generated reports
    question: What reports have been generated for my account?
  - id: reporting-reports-get
    intent: Get a generated report
    question: How do I fetch one generated report by its ID?
  phrasing_ops: 6
  slug: cloudflare-reports-other-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Repository Connections API from Cloudflare — 2 operation(s) for repository connections.
  name: Cloudflare Repository Connections API
  phrasing_intents:
  - id: upsertRepoConnection
    intent: Save a repository connection for builds
    question: How do I connect my GitHub or GitLab repository so it can trigger Cloudflare builds?
  - id: deleteRepoConnection
    intent: Delete a saved repository connection
    question: How do I unlink a repository connection I saved?
  phrasing_ops: 2
  slug: cloudflare-repository-connections-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Request for Information (RFI) API from Cloudflare — 12 operation(s) for request for information (rfi).
  name: Cloudflare Request for Information (RFI) API
  phrasing_intents:
  - id: cloudforce-one-request-list
    intent: List Cloudforce One intelligence requests
    question: Which intelligence requests have I submitted to Cloudforce One?
  - id: cloudforce-one-request-constants
    intent: Get Cloudforce One constants
    question: What priority levels and TLP values can I use for a Cloudforce One request?
  - id: cloudforce-one-request-new
    intent: Submit a Cloudforce One intelligence request
    question: How do I submit a new intelligence request to Cloudforce One?
  - id: cloudforce-one-request-quota
    intent: Check Cloudforce One request quota
    question: How many Cloudforce One requests am I allowed per month?
  - id: cloudforce-one-request-types
    intent: List Cloudforce One request types
    question: What kinds of intelligence requests can I submit to Cloudforce One?
  - id: cloudforce-one-request-delete
    intent: Delete a Cloudforce One request
    question: Can I delete an intelligence request I submitted to Cloudforce One?
  - id: cloudforce-one-request-get
    intent: Get a Cloudforce One request
    question: What are the details of one Cloudforce One request?
  - id: cloudforce-one-request-update
    intent: Update a Cloudforce One request
    question: Can I change the priority or summary of an existing Cloudforce One request?
  phrasing_ops: 17
  slug: cloudflare-request-for-information-rfi-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Requests - Dashboard API from Cloudflare — 5 operation(s) for requests - dashboard.
  name: Cloudflare Requests - Dashboard API
  phrasing_intents:
  - id: get_LegalResponseAccessCheck
    intent: Check if I can use Legal Response
    question: Is my email on the legal-response allowlist?
  - id: get_RequestConstants
    intent: Get priorities, statuses and TLP levels
    question: What priorities and statuses can I set on requests?
  - id: get_DashboardMetadataFieldList
    intent: List metadata fields for an RFI type
    question: Which custom metadata fields are available for an RFI type?
  - id: get_RequestQuota
    intent: Get the request token quota
    question: How many request tokens are left this quarter?
  - id: get_DashboardRequestTypesList
    intent: List request types available to dashboard callers
    question: Which request types can external dashboard users see?
  phrasing_ops: 5
  slug: cloudflare-requests-dashboard-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Resource Sharing API from Cloudflare — 9 operation(s) for resource sharing.
  name: Cloudflare Resource Sharing API
  phrasing_intents:
  - id: shares-list
    intent: List account resource shares
    question: Which Cloudflare accounts have I shared resources with?
  - id: share-create
    intent: Share resources with another account
    question: How do I share my DNS zone with another Cloudflare account?
  - id: share-delete
    intent: Delete a share
    question: How do I stop sharing resources with another account?
  - id: shares-get-by-id
    intent: Get an account share
    question: What resources and recipients does a particular share include?
  - id: share-update
    intent: Rename a share
    question: Can I rename an existing resource share?
  - id: share-excluded-recipients-list
    intent: List accounts excluded from an org share
    question: Which accounts are excluded from an organization-targeted share?
  - id: share-excluded-recipient-create
    intent: Exclude an account from an org share
    question: How do I stop one account from receiving an organization-targeted share?
  - id: share-excluded-recipients-update
    intent: Set excluded accounts on an org share
    question: How do I reconcile an organization-targeted share's excluded accounts?
  phrasing_ops: 21
  slug: cloudflare-resource-sharing-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Resource Tagging API from Cloudflare — 6 operation(s) for resource tagging.
  name: Cloudflare Resource Tagging API
  phrasing_intents:
  - id: tags-delete
    intent: Remove all tags from an account-level resource
    question: Can I clear every tag from an account resource at once?
  - id: tags-get
    intent: Get account-level tags for a resource
    question: How do I read the tags on a resource at the account level?
  - id: tags-set
    intent: Replace an account's tags
    question: How do I reset all tags on an account-level resource?
  - id: tags-list-keys
    intent: List account tag keys
    question: Which tag keys are used across my account?
  - id: tags-list
    intent: List tagged resources in an account
    question: Which resources in my account have tags?
  - id: tags-list-key-summary
    intent: Summarize tag keys and values in an account
    question: What tag keys and values exist across my account?
  - id: tags-list-values
    intent: List values for a tag key
    question: What values are used for a particular tag key?
  - id: tags-zone-delete
    intent: Remove all tags from a zone-level resource
    question: Can I strip every tag off a zone resource?
  phrasing_ops: 10
  slug: cloudflare-resource-tagging-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Resources API from Cloudflare — 4 operation(s) for resources.
  name: Cloudflare Resources API
  phrasing_intents:
  - id: resources-catalog-list
    intent: List resources in the Magic Cloud catalog
    question: Which resources are in my Magic Cloud catalog?
  - id: resources-catalog-export
    intent: Export the Magic Cloud resource catalog
    question: Can I export the Magic Cloud resource catalog as JSON?
  - id: resources-catalog-policy-preview
    intent: Preview a Rego query against the resource catalog
    question: Can I test a Rego policy against the Magic Cloud resource catalog before applying it?
  - id: resources-catalog-read
    intent: Read one resource from the Magic Cloud catalog
    question: How do I look up a single resource in the Magic Cloud catalog?
  phrasing_ops: 4
  slug: cloudflare-resources-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The RFI API from Cloudflare — 2 operation(s) for rfi.
  name: Cloudflare RFI API
  phrasing_intents:
  - id: get_RequestList
    intent: List Requests for Information
    question: Which Requests for Information are open in my account?
  - id: post_RequestCreate
    intent: Create a Request for Information
    question: How do I open a new Request for Information?
  - id: get_RequestRead
    intent: Get a Request for Information
    question: What details are stored on a specific Request for Information?
  - id: put_RequestUpdate
    intent: Update a Request for Information
    question: How do I change the priority of an existing Request for Information?
  phrasing_ops: 4
  slug: cloudflare-rfi-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The RFI Messages API from Cloudflare — 3 operation(s) for rfi messages.
  name: Cloudflare RFI Messages API
  phrasing_intents:
  - id: get_MessageList
    intent: List messages on an RFI request
    question: What messages have been published on a CloudForce One request?
  - id: post_MessageCreate
    intent: Send a follow-on message on an RFI request
    question: How do I reply to a customer on a CloudForce One request?
  - id: get_MessageRead
    intent: Read a message on an RFI request
    question: What does a specific message on an RFI request say?
  - id: put_MessageUpdate
    intent: Publish or edit a draft message on an RFI request
    question: How do I publish a draft message on a CloudForce One request?
  phrasing_ops: 4
  slug: cloudflare-rfi-messages-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Rollouts API from Cloudflare — 1 operation(s) for rollouts.
  name: Cloudflare Rollouts API
  phrasing_intents:
  - id: createApplicationRollout
    intent: Roll out a new application configuration
    question: How do I update a scheduler-backed application's configuration with minimal downtime?
  phrasing_ops: 1
  slug: cloudflare-rollouts-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Rules API from Cloudflare — 15 operation(s) for rules.
  name: Cloudflare Rules API
  phrasing_intents:
  - id: cloudforce-one-delete-all-rules
    intent: Delete all detection rules
    question: How do I wipe every detection rule from my account?
  - id: cloudforce-one-list-rules
    intent: List detection rules
    question: Which detection rules are in my Cloudforce One account?
  - id: cloudforce-one-create-rule
    intent: Create a detection rule
    question: How do I add a new detection rule to Cloudforce One?
  - id: cloudforce-one-remove-account-exemptions
    intent: Remove exemption patterns
    question: How do I take a pattern out of the exemption rules?
  - id: cloudforce-one-get-exemptions
    intent: Get exemption rules
    question: What patterns are currently exempted from detection rules?
  - id: cloudforce-one-add-account-exemptions
    intent: Add exemption patterns
    question: How do I add more patterns to the existing exemption rules?
  - id: cloudforce-one-update-account-exemptions
    intent: Replace exemption patterns
    question: How do I swap one set of exemption patterns for another?
  - id: cloudforce-one-get-managed-rules
    intent: List managed rule metadata
    question: Which managed detection rules does DFP publish?
  phrasing_ops: 25
  slug: cloudflare-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Saved Queries API from Cloudflare — 2 operation(s) for saved queries.
  name: Cloudflare Saved Queries API
  phrasing_intents:
  - id: queries.list
    intent: List saved Workers Observability queries
    question: Which saved queries do I have for Workers Observability?
  - id: queries.post
    intent: Save a Workers Observability query
    question: How do I save a query for Workers Observability so I can run it later?
  - id: queries.delete
    intent: Delete a saved Workers Observability query
    question: How do I delete a saved Workers Observability query?
  - id: queries.get
    intent: Get a saved Workers Observability query
    question: How do I view the parameters of one saved Workers Observability query?
  - id: queries.patch
    intent: Update a saved Workers Observability query
    question: How do I rename or change the description of a saved Workers Observability query?
  phrasing_ops: 5
  slug: cloudflare-saved-queries-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Scans API from Cloudflare — 6 operation(s) for scans.
  name: Cloudflare Scans API
  phrasing_intents:
  - id: get_GetBanners
    intent: Get the latest banner grab result
    question: What service banners were found on open ports in my latest Cloudforce One scan?
  - id: get_ConfigFetch
    intent: List Cloudforce One scan configs
    question: Which network scan configurations exist for Cloudforce One?
  - id: post_ConfigCreate
    intent: Create a Cloudforce One scan config
    question: How do I set up a network scan for Cloudforce One?
  - id: delete_DeleteScans
    intent: Delete a Cloudforce One scan config
    question: How do I remove a Cloudforce One network scan config?
  - id: post_ConfigUpdate
    intent: Update a Cloudforce One scan config
    question: Can I change the ports a Cloudforce One scan runs against?
  - id: get_GetOpenPorts
    intent: Get the latest scan result
    question: Which ports were discovered open in my latest Cloudforce One scan?
  - id: list-scans
    intent: List vulnerability scans
    question: What vulnerability scans have been run on my account?
  - id: create-scan
    intent: Start a vulnerability scan
    question: How do I start a new vulnerability scan?
  phrasing_ops: 10
  slug: cloudflare-scans-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Schema Validation API from Cloudflare — 4 operation(s) for schema validation.
  name: Cloudflare Schema Validation API
  phrasing_intents:
  - id: schema-validation-list-schemas-paginated
    intent: List OpenAPI schemas uploaded to API Security
    question: Which OpenAPI schemas have I uploaded to API Security for my zone?
  - id: schema-validation-create-schema
    intent: Upload an OpenAPI schema for request validation
    question: How do I upload an OpenAPI schema so API Shield validates my requests against it?
  - id: schema-validation-list-schema-hosts
    intent: List hosts covered by uploaded schemas
    question: Which hosts are covered by the OpenAPI schemas I uploaded?
  - id: schema-validation-delete-schema
    intent: Delete an uploaded OpenAPI schema
    question: How do I permanently remove an OpenAPI schema from API Security?
  - id: schema-validation-get-schema
    intent: Get an uploaded OpenAPI schema
    question: What does a specific OpenAPI schema I uploaded contain?
  - id: schema-validation-edit-schema
    intent: Enable or disable validation for a schema
    question: Can I turn off validation for an uploaded schema without deleting it?
  - id: schema-validation-extract-operations-from-schema
    intent: List operations in an OpenAPI schema
    question: Which operations does a given OpenAPI schema define?
  phrasing_ops: 7
  slug: cloudflare-schema-validation-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Schema Validation Settings API from Cloudflare — 3 operation(s) for schema validation settings.
  name: Cloudflare Schema Validation Settings API
  phrasing_intents:
  - id: schema-validation-get-settings
    intent: Get global schema validation settings
    question: What is the default schema validation mitigation action for my zone?
  - id: schema-validation-edit-settings
    intent: Partially update global schema validation settings
    question: Can I change just the default schema validation action without resending the rest of the settings?
  - id: schema-validation-update-settings
    intent: Replace global schema validation settings
    question: How do I fully replace the global schema validation settings for a zone?
  - id: schema-validation-list-per-operation-settings
    intent: List per-operation schema validation settings
    question: Which API operations in my zone have custom schema validation settings?
  - id: schema-validation-bulk-edit-per-operation-settings
    intent: Apply schema validation to many operations at once
    question: Can I set the same schema validation mitigation action on many API operations in one request?
  - id: schema-validation-delete-per-operation-setting
    intent: Remove per-operation schema validation
    question: How do I stop custom schema validation on one operation and fall back to zone defaults?
  - id: schema-validation-get-per-operation-setting
    intent: Get per-operation schema validation setting
    question: What schema validation action is set for one specific API operation?
  - id: schema-validation-update-per-operation-setting
    intent: Replace per-operation schema validation setting
    question: How do I fully replace the schema validation action for one API operation?
  phrasing_ops: 8
  slug: cloudflare-schema-validation-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The SCIM Discovery API from Cloudflare — 5 operation(s) for scim discovery.
  name: Cloudflare SCIM Discovery API
  phrasing_intents:
  - id: scim-resource-types-list
    intent: List SCIM resource types
    question: Which SCIM resource types does Cloudflare support, like Users and Groups?
  - id: scim-resource-types-get
    intent: Get a SCIM resource type
    question: What schema does the Users resource type have?
  - id: scim-schemas-list
    intent: List SCIM schemas
    question: What attribute schemas are available for SCIM users and groups?
  - id: scim-schemas-get
    intent: Get a SCIM schema
    question: What attributes does the core User schema define?
  - id: scim-service-provider-config-get
    intent: Get SCIM service provider config
    question: Which SCIM features does Cloudflare support, like bulk or filter?
  phrasing_ops: 5
  slug: cloudflare-scim-discovery-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The SCIM Groups API from Cloudflare — 2 operation(s) for scim groups.
  name: Cloudflare SCIM Groups API
  phrasing_intents:
  - id: scim-groups-list
    intent: List SCIM groups in an account
    question: Which SCIM groups exist in my account?
  - id: scim-groups-create
    intent: Create a SCIM group
    question: How do I create a new SCIM group for provisioning?
  - id: scim-groups-delete
    intent: Delete a custom SCIM group
    question: Can I delete a SCIM group created through provisioning?
  - id: scim-groups-get
    intent: Get a SCIM group
    question: What are the details of one SCIM group?
  - id: scim-groups-patch
    intent: Patch a SCIM group's members
    question: How do I add a user to a SCIM group?
  - id: scim-groups-put
    intent: Replace a SCIM group's members and attributes
    question: How do I replace a SCIM group's member list?
  phrasing_ops: 6
  slug: cloudflare-scim-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The SCIM Users API from Cloudflare — 2 operation(s) for scim users.
  name: Cloudflare SCIM Users API
  phrasing_intents:
  - id: scim-users-list
    intent: List SCIM users provisioned to an account
    question: Which users have been provisioned to my account through SCIM?
  - id: scim-users-create
    intent: Provision a user to an account via SCIM
    question: How do I add a new user to my account through SCIM?
  - id: scim-users-delete
    intent: Deprovision a SCIM user
    question: How do I remove a user from my account through SCIM?
  - id: scim-users-get
    intent: Get a SCIM user by user tag
    question: What details are stored for one SCIM user?
  - id: scim-users-patch
    intent: Patch a SCIM provisioned user
    question: How do I deactivate a provisioned SCIM user?
  - id: scim-users-put
    intent: Replace a SCIM user's attributes
    question: How do I fully replace a provisioned user's name or emails?
  phrasing_ops: 6
  slug: cloudflare-scim-users-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Secondary DNS (ACL) API from Cloudflare — 2 operation(s) for secondary dns (acl).
  name: Cloudflare Secondary DNS (ACL) API
  phrasing_intents:
  - id: secondary-dns-(-acl)-list-ac-ls
    intent: List secondary DNS ACLs
    question: Which IP ranges are allowed for secondary DNS on my account?
  - id: secondary-dns-(-acl)-create-acl
    intent: Create a secondary DNS ACL
    question: How do I allow specific IP ranges to use secondary DNS?
  - id: secondary-dns-(-acl)-delete-acl
    intent: Delete a secondary DNS ACL
    question: How do I remove a secondary DNS access control list?
  - id: secondary-dns-(-acl)-acl-details
    intent: Get a secondary DNS ACL
    question: What IP range does a particular secondary DNS ACL cover?
  - id: secondary-dns-(-acl)-update-acl
    intent: Update a secondary DNS ACL
    question: Can I change the IP range of an existing secondary DNS ACL?
  phrasing_ops: 5
  slug: cloudflare-secondary-dns-acl-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Secondary DNS (Peer) API from Cloudflare — 2 operation(s) for secondary dns (peer).
  name: Cloudflare Secondary DNS (Peer) API
  phrasing_intents:
  - id: secondary-dns-(-peer)-list-peers
    intent: List secondary DNS peers
    question: Which secondary DNS peers are configured for my account?
  - id: secondary-dns-(-peer)-create-peer
    intent: Add a secondary DNS peer
    question: How do I add a secondary nameserver to my account?
  - id: secondary-dns-(-peer)-delete-peer
    intent: Delete a secondary DNS peer
    question: How do I remove a secondary DNS peer?
  - id: secondary-dns-(-peer)-peer-details
    intent: Get a secondary DNS peer
    question: What IP and port does one secondary DNS peer use?
  - id: secondary-dns-(-peer)-update-peer
    intent: Update a secondary DNS peer
    question: How do I change the IP or port of an existing secondary peer?
  phrasing_ops: 5
  slug: cloudflare-secondary-dns-peer-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Secondary DNS (Primary Zone) API from Cloudflare — 5 operation(s) for secondary dns (primary zone).
  name: Cloudflare Secondary DNS (Primary Zone) API
  phrasing_intents:
  - id: secondary-dns-(-primary-zone)-delete-primary-zone-configuration
    intent: Delete outgoing zone transfer settings
    question: How do I remove the outgoing zone transfer configuration from my zone?
  - id: secondary-dns-(-primary-zone)-primary-zone-configuration-details
    intent: Get outgoing zone transfer settings
    question: Which secondary peers are set up for outgoing zone transfers on my zone?
  - id: secondary-dns-(-primary-zone)-create-primary-zone-configuration
    intent: Create outgoing zone transfer settings
    question: How do I set up outgoing zone transfers to a secondary for the first time?
  - id: secondary-dns-(-primary-zone)-update-primary-zone-configuration
    intent: Update outgoing zone transfer settings
    question: How do I change the peers on an existing outgoing zone transfer configuration?
  - id: secondary-dns-(-primary-zone)-disable-outgoing-zone-transfers
    intent: Disable outgoing zone transfers
    question: How do I stop outgoing zone transfers from my primary zone?
  - id: secondary-dns-(-primary-zone)-enable-outgoing-zone-transfers
    intent: Enable outgoing zone transfers
    question: How do I turn outgoing zone transfers back on for my zone?
  - id: secondary-dns-(-primary-zone)-force-dns-notify
    intent: Notify secondary nameservers of a zone change
    question: How do I force a DNS NOTIFY to my secondary nameservers right now?
  - id: secondary-dns-(-primary-zone)-get-outgoing-zone-transfer-status
    intent: Check outgoing zone transfer status
    question: Is my zone currently transferring to its secondaries?
  phrasing_ops: 8
  slug: cloudflare-secondary-dns-primary-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Secondary DNS (Secondary Zone) API from Cloudflare — 2 operation(s) for secondary dns (secondary zone).
  name: Cloudflare Secondary DNS (Secondary Zone) API
  phrasing_intents:
  - id: secondary-dns-(-secondary-zone)-force-axfr
    intent: Force a zone transfer to peers
    question: How do I trigger a zone transfer to my secondary peers right away?
  - id: secondary-dns-(-secondary-zone)-delete-secondary-zone-configuration
    intent: Delete an incoming secondary zone
    question: How do I stop pulling a zone in as a secondary?
  - id: secondary-dns-(-secondary-zone)-secondary-zone-configuration-details
    intent: Get incoming secondary zone settings
    question: Which peers accept incoming zone transfers for this zone?
  - id: secondary-dns-(-secondary-zone)-create-secondary-zone-configuration
    intent: Create an incoming secondary zone
    question: How do I set up a secondary zone that pulls from my primary?
  - id: secondary-dns-(-secondary-zone)-update-secondary-zone-configuration
    intent: Update incoming secondary zone settings
    question: How do I change the peers my secondary zone pulls from?
  phrasing_ops: 5
  slug: cloudflare-secondary-dns-secondary-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Secondary DNS (TSIG) API from Cloudflare — 2 operation(s) for secondary dns (tsig).
  name: Cloudflare Secondary DNS (TSIG) API
  phrasing_intents:
  - id: secondary-dns-(-tsig)-list-tsi-gs
    intent: List secondary DNS TSIG keys
    question: Which TSIG keys are configured for secondary DNS in my account?
  - id: secondary-dns-(-tsig)-create-tsig
    intent: Create a secondary DNS TSIG key
    question: How do I add a new TSIG key for secondary DNS?
  - id: secondary-dns-(-tsig)-delete-tsig
    intent: Delete a secondary DNS TSIG key
    question: How do I remove a secondary DNS TSIG key?
  - id: secondary-dns-(-tsig)-tsig-details
    intent: Get a secondary DNS TSIG key
    question: What algorithm and secret does a specific secondary DNS TSIG key use?
  - id: secondary-dns-(-tsig)-update-tsig
    intent: Update a secondary DNS TSIG key
    question: Can I rotate the secret on an existing secondary DNS TSIG key?
  phrasing_ops: 5
  slug: cloudflare-secondary-dns-tsig-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Security Center Audit Log API from Cloudflare — 4 operation(s) for security center audit log.
  name: Cloudflare Security Center Audit Log API
  phrasing_intents:
  - id: get-security-center-account-audit-log
    intent: List Security Center audit log entries for an account
    question: Who changed the status of Security Center insights across my account?
  - id: get-security-center-issue-audit-log
    intent: List Security Center audit log entries for an insight
    question: What changed on a specific Security Center insight over time?
  - id: get-zone-security-center-audit-log
    intent: List Security Center audit log entries for a zone
    question: Who changed Security Center insights in a zone?
  - id: get-zone-security-center-issue-audit-log
    intent: Inspect changes to a Security Center issue
    question: Who closed a Security Center issue in my zone and when?
  phrasing_ops: 4
  slug: cloudflare-security-center-audit-log-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Security Center Insights API from Cloudflare — 22 operation(s) for security center insights.
  name: Cloudflare Security Center Insights API
  phrasing_intents:
  - id: get-security-center-issue-types
    intent: List Security Center issue types
    question: What categories of security issues does Security Center report?
  - id: get-security-center-issues
    intent: List Security Center issues
    question: Which security issues does Security Center report for my account?
  - id: get-security-center-issue-counts-by-class
    intent: Count Security Center issues by class
    question: How many Security Center issues fall into each classification class?
  - id: get-security-center-issue-counts-by-severity
    intent: Count Security Center issues by severity
    question: How many Security Center issues are critical, high, medium or low?
  - id: get-security-center-issue-counts-by-type
    intent: Count Security Center issues by type
    question: How many Security Center issues are of each issue type?
  - id: archive-security-center-insight-deprecated
    intent: Archive a Security Center insight (deprecated)
    question: Is there an older endpoint for archiving Security Center insights?
  - id: get-security-center-insights
    intent: List Security Center insights
    question: What security findings and recommendations does Security Center have?
  - id: get-security-center-insight-counts-by-class
    intent: Count Security Center insights by class
    question: How many Security Center insights are in each classification class?
  phrasing_ops: 23
  slug: cloudflare-security-center-insights-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Security Center Partners API from Cloudflare — 4 operation(s) for security center partners.
  name: Cloudflare Security Center Partners API
  phrasing_intents:
  - id: get-security-center-partner-settings
    intent: Check whether a partner integration is enabled
    question: Is a particular partner integration turned on for my account?
  - id: update-security-center-partner-settings
    intent: Enable or disable a partner integration
    question: How do I turn a partner integration on or off for my account?
  - id: get-security-center-partner-shadow-zones
    intent: List domains a partner found outside my account
    question: Which domains has my partner discovered that aren't in my account yet?
  - id: get-security-center-partner-shadow-zone-hosts
    intent: List hosts under a shadow zone domain
    question: What hosts are sitting under a domain my partner discovered outside my account?
  - id: get-zone-security-center-partner-shadow-hosts
    intent: List hosts under a zone not in my account
    question: Which hosts under my zone has my partner found that aren't in my account?
  phrasing_ops: 5
  slug: cloudflare-security-center-partners-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Security Center Scans API from Cloudflare — 2 operation(s) for security center scans.
  name: Cloudflare Security Center Scans API
  phrasing_intents:
  - id: get-security-center-account-scans
    intent: List recent account-wide security scans
    question: What on-demand security scans have run across my whole account recently?
  - id: start-security-center-account-scan
    intent: Run an on-demand scan across all zones
    question: How do I kick off a full account-wide security scan right now?
  - id: get-security-center-zone-scans
    intent: List recent scans for one zone
    question: What on-demand scans have run on a specific zone recently?
  - id: start-security-center-zone-scan
    intent: Run an on-demand scan for one zone
    question: How do I run a security scan on just one zone?
  phrasing_ops: 4
  slug: cloudflare-security-center-scans-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The security.txt API from Cloudflare — 1 operation(s) for security.txt.
  name: Cloudflare Security.txt API
  phrasing_intents:
  - id: delete-security-txt
    intent: Remove a zone's security.txt
    question: How do I stop security.txt being served for a zone?
  - id: get-security-txt
    intent: Get a zone's security.txt
    question: Where do I find the security.txt file for a zone?
  - id: update-security-txt
    intent: Update a zone's security.txt
    question: How do I add a preferred language to a zone's security.txt?
  phrasing_ops: 3
  slug: cloudflare-security-txt-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Sessions API from Cloudflare — 8 operation(s) for sessions.
  name: Cloudflare Sessions API
  phrasing_intents:
  - id: GetSessions
    intent: List all Realtime Kit sessions
    question: How do I list every session of my Realtime Kit app?
  - id: GetParticipantDataFromPeerId
    intent: Get call statistics for one peer
    question: How do I see call statistics for a single participant by peer ID?
  - id: GetSessionDetails
    intent: Get details of one Realtime Kit session
    question: What are the details of a specific Realtime Kit session?
  - id: GetSessionChat
    intent: Get the chat transcript of a session
    question: Where do I download the chat messages from a Realtime Kit session?
  - id: GetSessionParticipants
    intent: List participants of a session
    question: Who joined a particular Realtime Kit session?
  - id: GetParticipantDetails
    intent: Get details of one participant in a session
    question: What are the details of a single participant in a Realtime Kit session?
  - id: GetSessionSummary
    intent: Get the summary URL for a session
    question: Where is the summary of transcripts for a Realtime Kit session?
  - id: post-sessions-session_id-summary
    intent: Generate a summary of a session's transcripts
    question: How do I generate a summary of the transcripts for a Realtime Kit session?
  phrasing_ops: 9
  slug: cloudflare-sessions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Settings API from Cloudflare — 1 operation(s) for settings.
  name: Cloudflare Settings API
  phrasing_intents:
  - id: get_settings
    intent: Get the current settings for an account
    question: What are the current configuration settings for my account?
  - id: update_settings
    intent: Update the settings for an account
    question: How do I change the default ASN for an account?
  phrasing_ops: 2
  slug: cloudflare-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Shared API from Cloudflare — 2 operation(s) for shared.
  name: Cloudflare Shared API
  phrasing_intents:
  - id: shared.query.post
    intent: Create a sharable link to a Workers query result
    question: How do I share the results of a Workers query with a teammate?
  - id: shared.query.get
    intent: View a shared Workers query result
    question: How do I open a shared Workers query link?
  phrasing_ops: 2
  slug: cloudflare-shared-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Sinkhole Config API from Cloudflare — 5 operation(s) for sinkhole config.
  name: Cloudflare Sinkhole Config API
  phrasing_intents:
  - id: sinkhole-config-list-sinkholes
    intent: List sinkholes for redirecting malicious traffic
    question: Which sinkholes exist in my account for redirecting bad traffic?
  - id: sinkhole-config-create-sinkhole
    intent: Create a sinkhole for malicious traffic
    question: How do I create a sinkhole to capture malicious traffic?
  - id: sinkhole-config-delete-sinkhole
    intent: Delete a sinkhole
    question: How do I delete a sinkhole?
  - id: sinkhole-config-get-sinkhole
    intent: Get a sinkhole
    question: What are the details of one sinkhole?
  - id: sinkhole-config-update-sinkhole
    intent: Replace a sinkhole's name or R2 settings
    question: How do I rename a sinkhole?
  - id: sinkhole-config-list-sinkhole-ingresses
    intent: List ingress rules for a sinkhole
    question: Which CIDR blocks feed into a sinkhole?
  - id: sinkhole-config-create-ingress
    intent: Create an ingress rule for a sinkhole
    question: How do I send traffic from a zone into a sinkhole?
  - id: sinkhole-config-delete-ingress
    intent: Delete a sinkhole ingress rule
    question: How do I stop traffic from a CIDR from entering a sinkhole?
  phrasing_ops: 10
  slug: cloudflare-sinkhole-config-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Slots API from Cloudflare — 2 operation(s) for slots.
  name: Cloudflare Slots API
  phrasing_intents:
  - id: list_slots
    intent: List CNI infrastructure slots
    question: Which infrastructure slots are available on my account?
  - id: get_slot
    intent: Get a CNI slot's allocation info
    question: What is the allocation status of a specific infrastructure slot?
  phrasing_ops: 2
  slug: cloudflare-slots-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Smart Shield Settings API from Cloudflare — 1 operation(s) for smart shield settings.
  name: Cloudflare Smart Shield Settings API
  phrasing_intents:
  - id: smart-shield-get-settings
    intent: Get Smart Shield settings
    question: What Smart Shield settings are configured for my zone?
  - id: smart-shield-patch-settings
    intent: Set Smart Shield settings
    question: How do I turn on smart routing for a zone?
  phrasing_ops: 2
  slug: cloudflare-smart-shield-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Smart Tiered Cache API from Cloudflare — 1 operation(s) for smart tiered cache.
  name: Cloudflare Smart Tiered Cache API
  phrasing_intents:
  - id: smart-tiered-cache-delete-smart-tiered-cache-setting
    intent: Reset the Smart Tiered Cache setting
    question: How do I reset the Smart Tiered Cache setting to its default?
  - id: smart-tiered-cache-get-smart-tiered-cache-setting
    intent: Get the Smart Tiered Cache setting
    question: Is Smart Tiered Cache enabled on my zone?
  - id: smart-tiered-cache-patch-smart-tiered-cache-setting
    intent: Patch the Smart Tiered Cache setting
    question: Can I partially update the Smart Tiered Cache setting?
  - id: smart-tiered-cache-create-smart-tiered-cache-setting
    intent: Enable or disable Smart Tiered Cache
    question: How do I turn on Smart Tiered Cache for a zone?
  phrasing_ops: 4
  slug: cloudflare-smart-tiered-cache-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Spectrum Analytics API from Cloudflare — 4 operation(s) for spectrum analytics.
  name: Cloudflare Spectrum Analytics API
  phrasing_intents:
  - id: spectrum-analytics-get-zones-report
    intent: Get Spectrum bandwidth by zone
    question: How much Spectrum bandwidth did each zone use over a period?
  - id: spectrum-aggregate-analytics-get-current-aggregated-analytics
    intent: Get current Spectrum usage per app
    question: What is the current Spectrum usage for each application in a zone?
  - id: spectrum-analytics-(-by-time)-get-analytics-by-time
    intent: Get Spectrum metrics per time interval
    question: How are Spectrum metrics trending over time intervals?
  - id: spectrum-analytics-(-summary)-get-analytics-summary
    intent: Summarize Spectrum events over a period
    question: What is the summary of Spectrum events for a time range?
  phrasing_ops: 4
  slug: cloudflare-spectrum-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Spectrum Applications API from Cloudflare — 3 operation(s) for spectrum applications.
  name: Cloudflare Spectrum Applications API
  phrasing_intents:
  - id: spectrum-applications-list-spectrum-applications
    intent: List Spectrum applications in a zone
    question: Which Spectrum applications are running in my zone?
  - id: spectrum-applications-create-spectrum-application-using-a-name-for-the-origin
    intent: Create a Spectrum application
    question: How do I add a new Spectrum application to a zone?
  - id: spectrum-applications-delete-spectrum-application
    intent: Delete a Spectrum application
    question: How do I remove a Spectrum application from my zone?
  - id: spectrum-applications-get-spectrum-application-configuration
    intent: Get a Spectrum application's configuration
    question: What protocol and settings does a specific Spectrum application use?
  - id: spectrum-applications-update-spectrum-application-configuration-using-a-name-for-the-origin
    intent: Update a Spectrum application's configuration
    question: Can I change the protocol or settings of an existing Spectrum application?
  - id: spectrum-applications-list-spectrum-application-protocols
    intent: List Spectrum application protocols
    question: Which protocols can I use for Spectrum applications in my zone?
  phrasing_ops: 6
  slug: cloudflare-spectrum-applications-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The SSL/TLS Mode Recommendation API from Cloudflare — 1 operation(s) for ssl/tls mode recommendation.
  name: Cloudflare SSL/TLS Mode Recommendation API
  phrasing_intents:
  - id: ssl/-tls-mode-recommendation-ssl/-tls-recommendation
    intent: Get the SSL/TLS mode recommendation for a zone
    question: What SSL/TLS mode does the SSL Recommender suggest for my zone?
  phrasing_ops: 1
  slug: cloudflare-ssl-tls-mode-recommendation-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The SSL Verification API from Cloudflare — 2 operation(s) for ssl verification.
  name: Cloudflare SSL Verification API
  phrasing_intents:
  - id: ssl-verification-ssl-verification-details
    intent: Check the SSL verification status of a zone
    question: Is Cloudflare's SSL verification working for my zone?
  - id: ssl-verification-edit-ssl-certificate-pack-validation-method
    intent: Change a certificate pack's validation method
    question: How do I switch a certificate pack to a different validation method?
  phrasing_ops: 2
  slug: cloudflare-ssl-verification-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The SSO API from Cloudflare — 3 operation(s) for sso.
  name: Cloudflare SSO API
  phrasing_intents:
  - id: get-all-sso-connectors
    intent: List SSO connectors for an account
    question: Which SSO connectors are configured for my account?
  - id: init-new-sso-connector
    intent: Create an SSO connector for an email domain
    question: How do I let users log in to Cloudflare with their work email?
  - id: delete-sso-connector
    intent: Delete an SSO connector
    question: How do I remove an SSO connector?
  - id: get-sso-connector
    intent: Get an SSO connector
    question: What are the details of one SSO connector?
  - id: update-sso-connector-state
    intent: Enable or disable an SSO connector
    question: How do I turn an SSO connector on or off?
  - id: begin-sso-connector-verification
    intent: Begin verifying an SSO connector's domain
    question: How do I verify the DNS TXT record for an SSO connector?
  phrasing_ops: 6
  slug: cloudflare-sso-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream Audio Tracks API from Cloudflare — 3 operation(s) for stream audio tracks.
  name: Cloudflare Stream Audio Tracks API
  phrasing_intents:
  - id: list-audio-tracks
    intent: List extra audio tracks on a video
    question: What extra audio tracks are attached to my video?
  - id: add-audio-track
    intent: Add an audio track to a video
    question: How do I add a separate audio track to a video?
  - id: delete-audio-tracks
    intent: Delete an extra audio track
    question: How do I remove an extra audio track from a video?
  - id: edit-audio-tracks
    intent: Rename or set the default audio track
    question: How do I make a different audio track the default?
  phrasing_ops: 4
  slug: cloudflare-stream-audio-tracks-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream Live Inputs API from Cloudflare — 7 operation(s) for stream live inputs.
  name: Cloudflare Stream Live Inputs API
  phrasing_intents:
  - id: stream-live-inputs-list-live-inputs
    intent: List live inputs
    question: Which live inputs have I created for streaming?
  - id: stream-live-inputs-create-a-live-input
    intent: Create a live input
    question: How do I create a live input so I can stream to it?
  - id: stream-live-inputs-delete-a-live-input
    intent: Delete a live input
    question: How do I permanently delete a live input?
  - id: stream-live-inputs-retrieve-a-live-input
    intent: Get a live input
    question: What are the details of one live input?
  - id: stream-live-inputs-update-a-live-input
    intent: Update a live input
    question: How do I change the recording settings of an existing live input?
  - id: stream-live-inputs-disable-a-live-input
    intent: Disable a live input
    question: How do I stop a live input from accepting broadcasts?
  - id: stream-live-inputs-enable-a-live-input
    intent: Enable a live input
    question: How do I turn a disabled live input back on?
  - id: stream-live-inputs-list-all-outputs-associated-with-a-specified-live-input
    intent: List outputs of a live input
    question: Which outputs are connected to a live input?
  phrasing_ops: 12
  slug: cloudflare-stream-live-inputs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream MP4 Downloads API from Cloudflare — 2 operation(s) for stream mp4 downloads.
  name: Cloudflare Stream MP4 Downloads API
  phrasing_intents:
  - id: stream-mp4-downloads-delete-downloads
    intent: Delete a video's MP4 downloads
    question: Can I remove all MP4 downloads for a video?
  - id: stream-mp4-downloads-list-downloads
    intent: List a video's MP4 downloads
    question: Which MP4 downloads have been created for a video?
  - id: stream-mp4-downloads-create-downloads
    intent: Create MP4 downloads for a video
    question: How do I generate MP4 download links once a video is ready?
  - id: stream-downloads-delete-type-specific-downloads
    intent: Delete a type-specific MP4 download
    question: Can I delete just the audio MP4 download?
  - id: stream-downloads-create-type-specific-downloads
    intent: Create a type-specific MP4 download
    question: Can I create only the audio MP4 download for a video?
  phrasing_ops: 5
  slug: cloudflare-stream-mp4-downloads-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream Signing Keys API from Cloudflare — 2 operation(s) for stream signing keys.
  name: Cloudflare Stream Signing Keys API
  phrasing_intents:
  - id: stream-signing-keys-list-signing-keys
    intent: List Stream signing keys
    question: Which signing keys exist for my account?
  - id: stream-signing-keys-create-signing-keys
    intent: Create a Stream signing key
    question: How do I generate a new signing key for Stream videos?
  - id: stream-signing-keys-delete-signing-keys
    intent: Delete a Stream signing key
    question: How do I revoke a signing key and all URLs signed with it?
  phrasing_ops: 3
  slug: cloudflare-stream-signing-keys-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream Subtitles/Captions API from Cloudflare — 4 operation(s) for stream subtitles/captions.
  name: Cloudflare Stream Subtitles/Captions API
  phrasing_intents:
  - id: stream-subtitles/-captions-list-captions-or-subtitles
    intent: List a video's captions or subtitles
    question: Which languages have captions on my video?
  - id: stream-subtitles/-captions-delete-captions-or-subtitles
    intent: Delete captions or subtitles for a language
    question: How do I remove subtitles from a video?
  - id: stream-subtitles/-captions-get-caption-or-subtitle-for-language
    intent: Get one language's captions for a video
    question: What does the caption file look like for a single language?
  - id: stream-subtitles/-captions-upload-captions-or-subtitles
    intent: Upload captions or subtitles for a language
    question: How do I add subtitles to a video in a specific language?
  - id: stream-subtitles/-captions-generate-caption-or-subtitle-for-language
    intent: Generate captions for a language via AI
    question: Can AI generate captions for a video in a language?
  - id: stream-subtitles/-captions-get-vtt-caption-or-subtitle
    intent: Download a language's captions as WebVTT
    question: Can I download the captions for a language as a WebVTT file?
  phrasing_ops: 6
  slug: cloudflare-stream-subtitles-captions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream Video Clipping API from Cloudflare — 1 operation(s) for stream video clipping.
  name: Cloudflare Stream Video Clipping API
  phrasing_intents:
  - id: stream-video-clipping-clip-videos-given-a-start-and-end-time
    intent: Clip a video by start and end time
    question: How do I turn a segment of a video into a short clip?
  phrasing_ops: 1
  slug: cloudflare-stream-video-clipping-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream Videos API from Cloudflare — 7 operation(s) for stream videos.
  name: Cloudflare Stream Videos API
  phrasing_intents:
  - id: stream-videos-list-videos
    intent: List videos in an account
    question: Which videos are stored in my Cloudflare Stream account?
  - id: stream-videos-initiate-video-uploads-using-tus
    intent: Start a TUS video upload
    question: How do I upload a large video to Stream with resumable uploads?
  - id: stream-videos-upload-videos-from-a-url
    intent: Copy a video from a URL
    question: Can I import a video into Stream from a publicly accessible URL?
  - id: stream-videos-upload-videos-via-direct-upload-ur-ls
    intent: Create a direct upload URL for users
    question: How can I let end users upload videos without an API key?
  - id: stream-videos-storage-usage
    intent: Check Stream storage usage
    question: How much storage is my Stream account using?
  - id: stream-videos-delete-video
    intent: Delete a video
    question: How do I permanently remove a video from Stream?
  - id: stream-videos-retrieve-video-details
    intent: Get details of one video
    question: What are the details of a specific video in my account?
  - id: stream-videos-update-video-details
    intent: Edit a video's details
    question: Can I change the allowed origins or scheduled deletion of a video?
  phrasing_ops: 10
  slug: cloudflare-stream-videos-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream Watermark Profile API from Cloudflare — 2 operation(s) for stream watermark profile.
  name: Cloudflare Stream Watermark Profile API
  phrasing_intents:
  - id: stream-watermark-profile-list-watermark-profiles
    intent: List watermark profiles
    question: Which watermark profiles exist on my account?
  - id: stream-watermark-profile-create-watermark-profiles-via-basic-upload
    intent: Upload a watermark image
    question: How do I upload a logo to use as a watermark on my videos?
  - id: stream-watermark-profile-delete-watermark-profiles
    intent: Delete a watermark profile
    question: How do I remove a watermark I no longer use?
  - id: stream-watermark-profile-watermark-profile-details
    intent: Get a watermark profile
    question: What opacity and position does one watermark profile use?
  phrasing_ops: 4
  slug: cloudflare-stream-watermark-profile-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Stream Webhook API from Cloudflare — 1 operation(s) for stream webhook.
  name: Cloudflare Stream Webhook API
  phrasing_intents:
  - id: stream-webhook-delete-webhooks
    intent: Remove the on-demand video webhook
    question: How do I stop on-demand videos from sending webhook notifications?
  - id: stream-webhook-view-webhooks
    intent: View the on-demand video webhook
    question: What URL is my on-demand video webhook sending notifications to?
  - id: stream-webhook-create-webhooks
    intent: Set the on-demand video webhook URL
    question: How do I get Stream on-demand videos to notify a URL when they finish processing?
  phrasing_ops: 3
  slug: cloudflare-stream-webhook-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Table Maintenance Configuration API from Cloudflare — 6 operation(s) for table maintenance configuration.
  name: Cloudflare Table Maintenance Configuration API
  phrasing_intents:
  - id: basin-get-table-maintenance-config
    intent: Get a Basin table's maintenance config
    question: What compaction settings are applied to my Basin table?
  - id: basin-update-table-maintenance-config
    intent: Update a Basin table's maintenance config
    question: Can I turn compaction on or off for a Basin table?
  - id: basin-queue-table-maintenance
    intent: Queue maintenance for a Basin table
    question: How do I queue maintenance for a Basin table without starting it?
  - id: basin-list-table-maintenance-runs
    intent: List maintenance runs for a Basin table
    question: What maintenance runs have happened on my Basin table recently?
  - id: get-table-maintenance-config
    intent: Get an R2 table's maintenance config
    question: What compaction settings does my R2 table use?
  - id: update-table-maintenance-config
    intent: Update an R2 table's maintenance config
    question: Can I turn compaction on or off for an R2 table?
  - id: queue-table-maintenance
    intent: Queue maintenance for an R2 table
    question: How do I queue maintenance for an R2 table without starting it?
  - id: list-table-maintenance-runs
    intent: List maintenance runs for an R2 table
    question: What maintenance runs have happened on my R2 table recently?
  phrasing_ops: 8
  slug: cloudflare-table-maintenance-configuration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Table Management API from Cloudflare — 4 operation(s) for table management.
  name: Cloudflare Table Management API
  phrasing_intents:
  - id: basin-list-tables
    intent: List tables in a Basin catalog namespace
    question: Which tables are in my Basin catalog namespace?
  - id: basin-get-table
    intent: Get Apache Iceberg metadata for a Basin table
    question: What is the schema and partitioning of a table in my Basin catalog?
  - id: list-tables
    intent: List tables in an R2 catalog namespace
    question: Which tables are in my R2 catalog namespace?
  - id: get-table
    intent: Get Iceberg table metadata for a namespace
    question: What is the Iceberg schema and sort order of a table in an R2 namespace?
  phrasing_ops: 4
  slug: cloudflare-table-management-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Tag API from Cloudflare — 8 operation(s) for tag.
  name: Cloudflare Tag API
  phrasing_intents:
  - id: get_DatasetTagIndicatorsList
    intent: List indicators related to a tag (deprecated)
    question: How do I list the indicators tied to a tag in a single dataset?
  - id: get_TagList
    intent: List all Source-of-Truth tags
    question: What tags do I own in the Source-of-Truth threat events catalog?
  - id: get_TaggedActorList
    intent: List actors from the shared catalog
    question: Who are the known actors in the shared threat actor catalog?
  - id: post_TagCreate
    intent: Create an account-owned tag
    question: How do I create a new tag for threat events?
  - id: delete_TagDelete
    intent: Delete a tag
    question: How do I delete a tag I no longer need?
  - id: get_TagDetail
    intent: Get a tag by UUID
    question: What are the details of a specific tag?
  - id: patch_TagUpdate
    intent: Update a tag
    question: Can I change the confidence or description of an existing tag?
  - id: get_TagIndicatorsList
    intent: List indicators for a tag
    question: Which indicators are associated with a tag?
  phrasing_ops: 12
  slug: cloudflare-tag-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The TagCategory API from Cloudflare — 4 operation(s) for tagcategory.
  name: Cloudflare Tag Category API
  phrasing_intents:
  - id: delete_TagCategoryDelete
    intent: Delete a Source-of-Truth tag category
    question: How do I delete a Source-of-Truth tag category?
  - id: get_TagCategoryDetail
    intent: Get a Source-of-Truth tag category
    question: What fields does a Source-of-Truth tag category contain?
  - id: patch_TagCategoryUpdate
    intent: Update a Source-of-Truth tag category
    question: Can I rename a source-of-truth tag category?
  - id: get_TagCategoryList
    intent: List Source-of-Truth tag categories
    question: Which Source-of-Truth tag categories exist in my account?
  - id: post_TagCategoryCreate
    intent: Create a Source-of-Truth tag category
    question: How do I create a Source-of-Truth tag category with custom fields?
  - id: delete_LegacyTagCategoryDelete
    intent: Delete a tag category (legacy endpoint)
    question: Can I delete a tag category with the older endpoint?
  - id: get_LegacyTagCategoryDetail
    intent: Get a tag category (legacy endpoint)
    question: Is there an older endpoint for reading a tag category by UUID?
  - id: patch_LegacyTagCategoryUpdate
    intent: Update a tag category via the legacy endpoint
    question: Is the older legacy tag category update still supported?
  phrasing_ops: 8
  slug: cloudflare-tagcategory-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Target Environments API from Cloudflare — 2 operation(s) for target environments.
  name: Cloudflare Target Environments API
  phrasing_intents:
  - id: list-target-environments
    intent: List vulnerability scan target environments
    question: Which targets are configured for vulnerability scanning in my account?
  - id: create-target-environment
    intent: Add a target environment for scanning
    question: How do I add a new target environment for vulnerability scanning?
  - id: delete-target-environment
    intent: Remove a target environment
    question: How do I stop scanning a target by removing its environment?
  - id: get-target-environment
    intent: Get a target environment
    question: What asset does a given target environment scan?
  - id: edit-target-environment
    intent: Edit a vulnerability scanning target environment
    question: Can I give a target environment a description in Cloudflare's vulnerability scanner?
  - id: update-target-environment
    intent: Replace a target environment
    question: How do I overwrite a target environment's name and asset?
  phrasing_ops: 6
  slug: cloudflare-target-environments-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Target Industry API from Cloudflare — 3 operation(s) for target industry.
  name: Cloudflare Target Industry API
  phrasing_intents:
  - id: get_TargetIndustryListByDataset
    intent: List target industries for a dataset
    question: Which industries are targeted in a specific Cloudforce One dataset?
  - id: get_TargetIndustryList
    intent: List target industries across datasets
    question: What industries are targeted across all Cloudforce One datasets?
  - id: get_TargetIndustryListComplete
    intent: List all target industries from the catalog
    question: What is the full catalog of target industries?
  phrasing_ops: 3
  slug: cloudflare-target-industry-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Tenant-Level Custom Nameservers API from Cloudflare — 2 operation(s) for tenant-level custom nameservers.
  name: Cloudflare Tenant-Level Custom Nameservers API
  phrasing_intents:
  - id: getTenantsByTenantTagCustomNs
    intent: List a tenant's custom nameservers
    question: Which custom nameservers are configured for my tenant?
  - id: postTenantsByTenantTagCustomNs
    intent: Add a custom nameserver to a tenant
    question: How do I add a custom nameserver for a tenant?
  - id: deleteTenantsByTenantTagCustomNsByCustomNsId
    intent: Delete a tenant's custom nameserver
    question: How do I remove a custom nameserver from a tenant?
  phrasing_ops: 3
  slug: cloudflare-tenant-level-custom-nameservers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Tenants API from Cloudflare — 5 operation(s) for tenants.
  name: Cloudflare Tenants API
  phrasing_intents:
  - id: Tenants_listAccounts
    intent: List accounts linked to a tenant
    question: Which Cloudflare accounts belong to this tenant?
  - id: Tenants_retrieveTenant
    intent: Get a tenant's details
    question: What identity, status and contacts does a tenant have?
  - id: Tenants_validAccountTypes
    intent: List account types a tenant can provision
    question: Which account types can this tenant provision?
  - id: Tenants_listEntitlements
    intent: List a tenant's entitlement allocations
    question: What innate and custom entitlements does a tenant have?
  - id: Tenants_listMemberships
    intent: List users with memberships in a tenant
    question: Who are the active users with memberships in this tenant?
  phrasing_ops: 5
  slug: cloudflare-tenants-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Threat Signals API from Cloudflare — 22 operation(s) for threat signals.
  name: Cloudflare Threat Signals API
  phrasing_intents:
  - id: rssArticleList
    intent: List Threat Signals articles
    question: Which threat intelligence articles has Threat Signals fetched for my account?
  - id: rssArticleBulkMarkRead
    intent: Mark many Threat Signals articles read or unread
    question: Can I mark up to 50 Threat Signals articles as read in one call?
  - id: rssArticleGet
    intent: Get one Threat Signals article
    question: What summary and tags does a single Threat Signals article have?
  - id: rssArticleMarkRead
    intent: Mark one Threat Signals article read or unread
    question: How do I mark a single Threat Signals article as read?
  - id: rssArticleContentGet
    intent: Get the body of a Threat Signals article
    question: Can I get the plain text or HTML body of a Threat Signals article?
  - id: rssArticleSkillOutputGet
    intent: Get a skill's output on a Threat Signals article
    question: What did a skill output on a Threat Signals article?
  - id: rssArticleSkillRun
    intent: Run and persist a skill on a Threat Signals article
    question: Can I run a managed skill on a Threat Signals article and keep its result?
  - id: rssArticleTagGenerate
    intent: Regenerate AI tags on a Threat Signals article
    question: Can I re-run the default AI tagging skill on an article?
  phrasing_ops: 31
  slug: cloudflare-threat-signals-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Tiered Caching API from Cloudflare — 1 operation(s) for tiered caching.
  name: Cloudflare Tiered Caching API
  phrasing_intents:
  - id: tiered-caching-get-tiered-caching-setting
    intent: Get the Tiered Caching setting
    question: Is Tiered Caching enabled on my zone?
  - id: tiered-caching-patch-tiered-caching-setting
    intent: Enable or disable Tiered Caching
    question: How do I turn Tiered Caching on or off?
  phrasing_ops: 2
  slug: cloudflare-tiered-caching-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Token Validation Token Configuration API from Cloudflare — 3 operation(s) for token validation token configuration.
  name: Cloudflare Token Validation Token Configuration API
  phrasing_intents:
  - id: token-validation-config-list
    intent: List JWT token validation configs
    question: Which JWT validation configurations are set up on my zone?
  - id: token-validation-config-create
    intent: Create a JWT token validation config
    question: How do I add JWT validation to a zone?
  - id: token-validation-config-delete
    intent: Delete a JWT token validation config
    question: How do I remove a JWT validation config from a zone?
  - id: token-validation-config-get
    intent: Get a JWT token validation config
    question: What token sources and type does a specific JWT config use?
  - id: token-validation-config-edit
    intent: Edit a JWT token validation config
    question: Can I change the title or description of an existing JWT config?
  - id: token-validation-config-credentials-edit
    intent: Add or remove keys on a JWT config
    question: Can I add a single key to a JWT config without replacing the others?
  - id: token-validation-config-credentials-update
    intent: Replace all keys of a JWT config
    question: How do I rotate the signing keys on a JWT config?
  phrasing_ops: 7
  slug: cloudflare-token-validation-token-configuration-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Token Validation Token Rules API from Cloudflare — 4 operation(s) for token validation token rules.
  name: Cloudflare Token Validation Token Rules API
  phrasing_intents:
  - id: token-validation-rules-list
    intent: List token validation rules
    question: Which token validation rules are configured on my zone?
  - id: token-validation-rules-create
    intent: Create a token validation rule
    question: How do I require a JWT for a path using token validation?
  - id: token-validation-rules-bulk-edit
    intent: Reorder and update many token validation rules
    question: How do I change the order of several token validation rules?
  - id: token-validation-rules-bulk-create
    intent: Create many token validation rules at once
    question: Can I create several token validation rules in one request?
  - id: token-validation-rules-preview
    intent: Preview a token validation rule's coverage
    question: Which operations would a token validation rule cover before I create it?
  - id: token-validation-rules-delete
    intent: Delete a token validation rule
    question: How do I remove a token validation rule from my zone?
  - id: token-validation-rules-get
    intent: Get a token validation rule
    question: What expression and action does one token validation rule use?
  - id: token-validation-rules-edit
    intent: Edit a token validation rule
    question: Can I change the expression of an existing token validation rule?
  phrasing_ops: 8
  slug: cloudflare-token-validation-token-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Total TLS API from Cloudflare — 1 operation(s) for total tls.
  name: Cloudflare Total TLS API
  phrasing_intents:
  - id: total-tls-total-tls-settings-details
    intent: Get Total TLS settings for a zone
    question: Is Total TLS enabled on my zone?
  - id: total-tls-enable-or-disable-total-tls
    intent: Enable or disable Total TLS
    question: How do I turn on Total TLS for a zone?
  phrasing_ops: 2
  slug: cloudflare-total-tls-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Triggers API from Cloudflare — 4 operation(s) for triggers.
  name: Cloudflare Triggers API
  phrasing_intents:
  - id: createTrigger
    intent: Create a build trigger
    question: How do I set up a new build trigger for my Workers?
  - id: deleteTrigger
    intent: Delete a build trigger
    question: How do I delete a build trigger and cancel its unfinished builds?
  - id: updateTrigger
    intent: Update a build trigger
    question: How do I change the branch or path filters on an existing build trigger?
  - id: createManualBuild
    intent: Start a build with a trigger
    question: How do I kick off a build for a specific branch using a trigger?
  - id: purgeBuildCache
    intent: Purge a trigger's build cache
    question: How do I clear cached dependencies and build artifacts for a trigger?
  phrasing_ops: 5
  slug: cloudflare-triggers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Tunnel Routing API from Cloudflare — 4 operation(s) for tunnel routing.
  name: Cloudflare Tunnel Routing API
  phrasing_intents:
  - id: tunnel-route-list-tunnel-routes
    intent: List private network routes
    question: Which private network routes are configured in my account?
  - id: tunnel-route-create-a-tunnel-route
    intent: Route a private network through a tunnel
    question: How do I route a private network range through a Cloudflare Tunnel?
  - id: tunnel-route-get-tunnel-route-by-ip
    intent: Find which route covers an IP
    question: Which private network route includes a given IP address?
  - id: tunnel-route-delete-a-tunnel-route-with-cidr
    intent: Delete a tunnel route by CIDR
    question: How do I remove a private network route by its CIDR?
  - id: tunnel-route-update-a-tunnel-route-with-cidr
    intent: Update a tunnel route by CIDR
    question: Can I change the comment on a tunnel route I created by CIDR?
  - id: tunnel-route-create-a-tunnel-route-with-cidr
    intent: Route a private network CIDR through a tunnel
    question: How do I send a private network CIDR through my Cloudflare Tunnel?
  - id: tunnel-route-delete-a-tunnel-route
    intent: Delete a private network route
    question: Can I remove a private network route from an account?
  - id: tunnel-route-get-tunnel-route
    intent: Get a private network route
    question: What tunnel and network does a private network route connect?
  phrasing_ops: 9
  slug: cloudflare-tunnel-routing-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Tunnel Virtual Network API from Cloudflare — 2 operation(s) for tunnel virtual network.
  name: Cloudflare Tunnel Virtual Network API
  phrasing_intents:
  - id: tunnel-virtual-network-list-virtual-networks
    intent: List virtual networks
    question: Which virtual networks exist in my account?
  - id: tunnel-virtual-network-create-a-virtual-network
    intent: Create a virtual network
    question: How do I create a new virtual network for my account?
  - id: tunnel-virtual-network-delete
    intent: Delete a virtual network
    question: How do I delete a virtual network?
  - id: tunnel-virtual-network-get
    intent: Get a virtual network
    question: What are the details of one virtual network?
  - id: tunnel-virtual-network-update
    intent: Update a virtual network
    question: How do I rename an existing virtual network?
  phrasing_ops: 5
  slug: cloudflare-tunnel-virtual-network-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Turnstile API from Cloudflare — 3 operation(s) for turnstile.
  name: Cloudflare Turnstile API
  phrasing_intents:
  - id: accounts-turnstile-widgets-list
    intent: List Turnstile widgets
    question: Which Turnstile widgets are configured on my account?
  - id: accounts-turnstile-widget-create
    intent: Create a Turnstile widget
    question: How do I add a Turnstile widget to my account?
  - id: accounts-turnstile-widget-delete
    intent: Delete a Turnstile widget
    question: How do I remove a Turnstile widget I no longer use?
  - id: accounts-turnstile-widget-get
    intent: Get a Turnstile widget's configuration
    question: What domains and mode does a particular Turnstile widget use?
  - id: accounts-turnstile-widget-update
    intent: Update a Turnstile widget
    question: How do I change the domains a Turnstile widget accepts?
  - id: accounts-turnstile-widget-rotate-secret
    intent: Rotate a Turnstile widget's secret key
    question: How do I rotate the secret key of a Turnstile widget?
  phrasing_ops: 6
  slug: cloudflare-turnstile-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Universal SSL Settings for a Zone API from Cloudflare — 1 operation(s) for universal ssl settings for a zone.
  name: Cloudflare Universal SSL Settings for a Zone API
  phrasing_intents:
  - id: universal-ssl-settings-for-a-zone-universal-ssl-settings-details
    intent: Get a zone's Universal SSL settings
    question: Is Universal SSL enabled on my zone?
  - id: universal-ssl-settings-for-a-zone-edit-universal-ssl-settings
    intent: Enable or disable Universal SSL
    question: Can I turn Universal SSL on or off for a zone?
  phrasing_ops: 2
  slug: cloudflare-universal-ssl-settings-for-a-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The URL Intelligence API from Cloudflare — 1 operation(s) for url intelligence.
  name: Cloudflare URL Intelligence API
  phrasing_intents:
  - id: url-intelligence-get-url-intelligence
    intent: Get security intelligence about a URL
    question: What content categories and risk types are flagged for a URL?
  phrasing_ops: 1
  slug: cloudflare-url-intelligence-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The URL Normalization API from Cloudflare — 1 operation(s) for url normalization.
  name: Cloudflare URL Normalization API
  phrasing_intents:
  - id: deleteUrlNormalization
    intent: Reset URL normalization settings
    question: Can I clear the URL normalization settings for a zone?
  - id: getUrlNormalization
    intent: Get URL normalization settings
    question: What URL normalization settings are configured for my zone?
  - id: updateUrlNormalization
    intent: Set URL normalization settings
    question: How do I turn on URL normalization for a zone?
  phrasing_ops: 3
  slug: cloudflare-url-normalization-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The URL Scanner API from Cloudflare — 8 operation(s) for url scanner.
  name: Cloudflare URL Scanner API
  phrasing_intents:
  - id: urlscanner-create-scan-bulk-v2
    intent: Submit many URLs for scanner scans
    question: How do I submit a batch of URLs to the URL Scanner?
  - id: urlscanner-get-scan-dom-v2
    intent: Get a URL scan's rendered DOM
    question: What does the rendered page look like after the URL Scanner visited it?
  - id: urlscanner-get-scan-har-v2
    intent: Get a URL scan's HAR file
    question: Where can I see the full HAR of a URL scan?
  - id: urlscanner-get-response-v2
    intent: Get a raw network response
    question: How do I fetch the raw response body a scanner got for a request?
  - id: urlscanner-get-scan-v2
    intent: Get a URL scan result
    question: Has my URL scan finished, and what did it find?
  - id: urlscanner-create-scan-v2
    intent: Scan a single URL
    question: How do I submit one URL for a scanner scan?
  - id: urlscanner-get-scan-screenshot-v2
    intent: Get a URL scan's screenshot
    question: Can I get a screenshot of the page the scanner saw?
  - id: urlscanner-search-scans-v2
    intent: Search URL scans
    question: Which URL scans found malicious content?
  phrasing_ops: 8
  slug: cloudflare-url-scanner-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The URL Scanner (Deprecated) API from Cloudflare — 5 operation(s) for url scanner (deprecated).
  name: Cloudflare URL Scanner (Deprecated) API
  phrasing_intents:
  - id: urlscanner-get-response-text
    intent: Get the raw response of a URL scan
    question: How do I read the plain network response from a URL scan?
  - id: urlscanner-search-scans
    intent: Search URL scans
    question: Which URLs did my site's pages request in recent scans?
  - id: urlscanner-create-scan
    intent: Submit a URL for a browser scan
    question: How do I submit a URL for a full browser scan?
  - id: urlscanner-get-scan
    intent: Get a URL scan
    question: How do I check the summary of a URL scan?
  - id: urlscanner-get-scan-har
    intent: Download a URL scan's HAR file
    question: Where can I download the full HAR of a URL scan?
  - id: urlscanner-get-scan-screenshot
    intent: Get a URL scan's screenshot
    question: How do I get a screenshot of a scanned page?
  phrasing_ops: 6
  slug: cloudflare-url-scanner-deprecated-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Usage Analytics API from Cloudflare — 5 operation(s) for usage analytics.
  name: Cloudflare Usage Analytics API
  phrasing_intents:
  - id: usage-analytics-get-account-billing-usage
    intent: Get account-wide billing usage
    question: How much has my account spent on all billable products this month?
  - id: usage-analytics-get-account-media-usage
    intent: Get account Media usage
    question: How much has my account used Media storage and bandwidth?
  - id: usage-analytics-get-account-stream-usage
    intent: Get account Stream usage
    question: How many minutes have my account's videos been viewed?
  - id: usage-analytics-get-zone-media-usage
    intent: Get zone Media usage
    question: How much Media usage has a single zone racked up?
  - id: usage-analytics-get-zone-stream-usage
    intent: Get zone Stream usage
    question: How many minutes have my zone's videos been viewed?
  phrasing_ops: 5
  slug: cloudflare-usage-analytics-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Usage API from Cloudflare — 1 operation(s) for usage.
  name: Cloudflare Usage API
  phrasing_intents:
  - id: usage.get
    intent: Get Workers observability event counts
    question: How many Workers events did I send each day over the last 90 days?
  phrasing_ops: 1
  slug: cloudflare-usage-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The User Agent Blocking rules API from Cloudflare — 2 operation(s) for user agent blocking rules.
  name: Cloudflare User Agent Blocking rules API
  phrasing_intents:
  - id: user-agent-blocking-rules-list-user-agent-blocking-rules
    intent: List user agent blocking rules
    question: Which user agent blocking rules are in my zone?
  - id: user-agent-blocking-rules-create-a-user-agent-blocking-rule
    intent: Block requests from a user agent
    question: How do I block all requests from a known bot user agent?
  - id: user-agent-blocking-rules-delete-a-user-agent-blocking-rule
    intent: Delete a user agent blocking rule
    question: How do I remove a user agent blocking rule?
  - id: user-agent-blocking-rules-get-a-user-agent-blocking-rule
    intent: Get a user agent blocking rule
    question: What configuration does one user agent rule have?
  - id: user-agent-blocking-rules-update-a-user-agent-blocking-rule
    intent: Update a user agent blocking rule
    question: How do I change the user agent pattern in an existing rule?
  phrasing_ops: 5
  slug: cloudflare-user-agent-blocking-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The User Analytics (Deprecated) API from Cloudflare — 1 operation(s) for user analytics (deprecated).
  name: Cloudflare User Analytics (Deprecated) API
  phrasing_intents:
  - id: user-analytics-get-dashboard
    intent: Get user analytics dashboard
    question: How much traffic and error volume has my account had across all zones?
  phrasing_ops: 1
  slug: cloudflare-user-analytics-deprecated-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The User API Tokens API from Cloudflare — 5 operation(s) for user api tokens.
  name: Cloudflare User API Tokens API
  phrasing_intents:
  - id: user-api-tokens-list-tokens
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: user-api-tokens-create-token
    intent: Create an API token
    question: How do I create a new API token with a name and policies?
  - id: permission-groups-list-permission-groups
    intent: List permission groups for tokens
    question: What permission groups can I assign to an API token?
  - id: user-api-tokens-verify-token
    intent: Test an API token
    question: Does this token actually work?
  - id: user-api-tokens-delete-token
    intent: Delete an API token
    question: How do I permanently remove an API token?
  - id: user-api-tokens-token-details
    intent: Get an API token's details
    question: What policies and status does a specific token have?
  - id: user-api-tokens-update-token
    intent: Update an API token
    question: Can I change the policies or name of an existing token?
  - id: user-api-tokens-roll-token
    intent: Rotate an API token's secret
    question: How do I rotate an API token's secret?
  phrasing_ops: 8
  slug: cloudflare-user-api-tokens-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The User Billing History API from Cloudflare — 1 operation(s) for user billing history.
  name: Cloudflare User Billing History API
  phrasing_intents:
  - id: user-billing-history-(-deprecated)-billing-history-details
    intent: Get billing history (deprecated)
    question: How do I see my billing history through the deprecated billing history endpoint?
  phrasing_ops: 1
  slug: cloudflare-user-billing-history-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The User Billing Profile API from Cloudflare — 1 operation(s) for user billing profile.
  name: Cloudflare User Billing Profile API
  phrasing_intents:
  - id: user-billing-profile-(-deprecated)-billing-profile-details
    intent: Get my billing profile (deprecated)
    question: What billing profile is on file for my account?
  phrasing_ops: 1
  slug: cloudflare-user-billing-profile-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The User's Account Memberships API from Cloudflare — 3 operation(s) for user's account memberships.
  name: Cloudflare User's Account Memberships API
  phrasing_intents:
  - id: user'-s-account-memberships-list-memberships
    intent: List the accounts I'm a member of
    question: Which accounts am I a member of?
  - id: user'-s-account-memberships-delete-membership
    intent: Remove a member from an account
    question: How do I remove someone from an account?
  - id: user'-s-account-memberships-membership-details
    intent: Get a membership's details
    question: What are the details of one of my account memberships?
  - id: user'-s-account-memberships-update-membership
    intent: Accept or reject an account invitation
    question: How do I accept an invitation to join an account?
  - id: user-memberships-get
    intent: Get my own membership in an account
    question: What membership do I hold in a specific account?
  phrasing_ops: 5
  slug: cloudflare-user-s-account-memberships-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 1
  description: The User's Invites API from Cloudflare — 2 operation(s) for user's invites.
  name: Cloudflare User's Invites API
  phrasing_intents:
  - id: user'-s-invites-list-invitations
    intent: List my user invitations
    question: Which invitations have been sent to my user account?
  - id: user'-s-invites-invitation-details
    intent: Get an invitation's details
    question: What are the details of a specific user invitation?
  - id: user'-s-invites-respond-to-invitation
    intent: Accept or reject a user invitation
    question: How do I accept an invitation sent to my user?
  phrasing_ops: 3
  slug: cloudflare-user-s-invites-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The User's Organizations API from Cloudflare — 2 operation(s) for user's organizations.
  name: Cloudflare User's Organizations API
  phrasing_intents:
  - id: user'-s-organizations-list-organizations
    intent: List organizations I belong to
    question: Which organizations is my user account a member of?
  - id: user'-s-organizations-leave-organization
    intent: Leave an organization
    question: How do I leave an organization I'm no longer part of?
  - id: user'-s-organizations-organization-details
    intent: Get details of an organization
    question: What are the details of one organization I'm in?
  phrasing_ops: 3
  slug: cloudflare-user-s-organizations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The User Subscription API from Cloudflare — 2 operation(s) for user subscription.
  name: Cloudflare User Subscription API
  phrasing_intents:
  - id: user-subscription-get-user-subscriptions
    intent: List my user subscriptions
    question: Which subscriptions are active on my user account?
  - id: user-subscription-create-user-subscription
    intent: Subscribe to a product
    question: How do I sign up for a new subscription?
  - id: user-subscription-delete-user-subscription
    intent: Cancel a user subscription
    question: How do I cancel a subscription on my account?
  - id: user-subscription-update-user-subscription
    intent: Update a user subscription
    question: Can I change the rate plan on an existing subscription?
  phrasing_ops: 4
  slug: cloudflare-user-subscription-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Values API from Cloudflare — 1 operation(s) for values.
  name: Cloudflare Values API
  phrasing_intents:
  - id: telemetry.values.list
    intent: List unique values for a telemetry key
    question: What unique values have been seen for a Workers telemetry key?
  phrasing_ops: 1
  slug: cloudflare-values-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Vectorize API from Cloudflare — 12 operation(s) for vectorize.
  name: Cloudflare Vectorize API
  phrasing_intents:
  - id: vectorize-list-vectorize-indexes
    intent: List Vectorize indexes
    question: Which Vectorize indexes exist in my account?
  - id: vectorize-create-vectorize-index
    intent: Create a Vectorize index
    question: How do I create a vector index for Vectorize?
  - id: vectorize-delete-vectorize-index
    intent: Delete a Vectorize index
    question: How do I delete a Vectorize index?
  - id: vectorize-get-vectorize-index
    intent: Get a Vectorize index
    question: What are the details of one Vectorize index?
  - id: vectorize-delete-vectors-by-id
    intent: Delete vectors from an index by ID
    question: How do I remove specific vectors from a Vectorize index?
  - id: vectorize-get-vectors-by-id
    intent: Get vectors from an index by ID
    question: How do I fetch specific vectors from a Vectorize index?
  - id: vectorize-index-info
    intent: Get information about a Vectorize index
    question: What information is stored about a Vectorize index?
  - id: vectorize-insert-vector
    intent: Insert vectors into an index
    question: How do I add vectors to a Vectorize index?
  phrasing_ops: 14
  slug: cloudflare-vectorize-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Vectorize Beta (Deprecated) API from Cloudflare — 7 operation(s) for vectorize beta (deprecated).
  name: Cloudflare Vectorize Beta (Deprecated) API
  phrasing_intents:
  - id: vectorize-(-deprecated)-list-vectorize-indexes
    intent: List Vectorize indexes
    question: Which Vectorize indexes exist in my account?
  - id: vectorize-(-deprecated)-create-vectorize-index
    intent: Create a Vectorize index
    question: How do I create a new Vectorize index?
  - id: vectorize-(-deprecated)-delete-vectorize-index
    intent: Delete a Vectorize index
    question: How do I delete a Vectorize index?
  - id: vectorize-(-deprecated)-get-vectorize-index
    intent: Get a Vectorize index
    question: What configuration does a particular Vectorize index have?
  - id: vectorize-(-deprecated)-update-vectorize-index
    intent: Update a Vectorize index
    question: How do I change the description of an existing Vectorize index?
  - id: vectorize-(-deprecated)-delete-vectors-by-id
    intent: Delete vectors by ID from a Vectorize index
    question: How do I remove specific vectors from a Vectorize index by their IDs?
  - id: vectorize-(-deprecated)-get-vectors-by-id
    intent: Get vectors by identifier
    question: Can I fetch several vectors from a vector index by their IDs?
  - id: vectorize-(-deprecated)-insert-vector
    intent: Insert vectors into a Vectorize index
    question: How do I add new vectors to a Vectorize index?
  phrasing_ops: 10
  slug: cloudflare-vectorize-beta-deprecated-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Vulnerability Discovery API from Cloudflare — 6 operation(s) for vulnerability discovery.
  name: Cloudflare Vulnerability Discovery API
  phrasing_intents:
  - id: listAccountVulnerabilityDiscoveryRepositories
    intent: List repositories for vulnerability discovery
    question: Which repositories are available for vulnerability discovery in my account?
  - id: createAccountVulnerabilityDiscoveryRepository
    intent: Create a vulnerability discovery repository
    question: How do I create a new repository for vulnerability discovery?
  - id: getAccountVulnerabilityDiscoveryRepository
    intent: Get a vulnerability discovery repository
    question: What is the source readiness and scan history of a vulnerability discovery repo?
  - id: getAccountRepositoryVulnerabilityDiscoveryReport
    intent: Get a reviewed report for a repo scan
    question: Where do I read the operator-reviewed report for one repository scan?
  - id: listAccountVulnerabilityDiscoveryScans
    intent: List vulnerability discovery scans
    question: Which vulnerability discovery scans have I requested?
  - id: createAccountVulnerabilityDiscoveryScan
    intent: Request a vulnerability discovery scan
    question: How do I request a vulnerability discovery scan for my repos?
  - id: getAccountVulnerabilityDiscoveryScan
    intent: Get a vulnerability discovery scan
    question: What is the review and execution status of a vulnerability discovery scan?
  - id: getAccountVulnerabilityDiscoveryConsolidatedReport
    intent: Get the consolidated vulnerability report
    question: Where is the consolidated operator-reviewed report for a vulnerability scan?
  phrasing_ops: 8
  slug: cloudflare-vulnerability-discovery-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The WAF overrides API from Cloudflare — 2 operation(s) for waf overrides.
  name: Cloudflare WAF overrides API
  phrasing_intents:
  - id: waf-overrides-list-waf-overrides
    intent: List deprecated WAF overrides
    question: Can I still list the old URI-based WAF overrides for a zone?
  - id: waf-overrides-create-a-waf-override
    intent: Create a deprecated WAF override
    question: Can I still create a URI-based WAF override for a zone?
  - id: waf-overrides-delete-a-waf-override
    intent: Delete a deprecated WAF override
    question: Can I still delete a URI-based WAF override?
  - id: waf-overrides-get-a-waf-override
    intent: Get a deprecated WAF override
    question: Can I still fetch a single URI-based WAF override?
  - id: waf-overrides-update-waf-override
    intent: Update a deprecated WAF override
    question: Can I still change the URLs or rules in an existing WAF override?
  phrasing_ops: 5
  slug: cloudflare-waf-overrides-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The WAF packages API from Cloudflare — 2 operation(s) for waf packages.
  name: Cloudflare WAF packages API
  phrasing_intents:
  - id: waf-packages-list-waf-packages
    intent: List WAF packages for a zone
    question: Which WAF packages are available for my zone?
  - id: waf-packages-get-a-waf-package
    intent: Get a WAF package
    question: What sensitivity and action does a WAF package have?
  - id: waf-packages-update-a-waf-package
    intent: Change a WAF package's sensitivity or action
    question: Can I make an anomaly detection WAF package more sensitive?
  phrasing_ops: 3
  slug: cloudflare-waf-packages-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The WAF rule groups API from Cloudflare — 2 operation(s) for waf rule groups.
  name: Cloudflare WAF rule groups API
  phrasing_intents:
  - id: waf-rule-groups-list-waf-rule-groups
    intent: List WAF rule groups in a managed rules package
    question: Which rule groups are in my managed WAF package?
  - id: waf-rule-groups-get-a-waf-rule-group
    intent: Get a WAF rule group
    question: What state and rules does one managed WAF rule group have?
  - id: waf-rule-groups-update-a-waf-rule-group
    intent: Turn a managed WAF rule group on or off
    question: How do I turn a managed WAF rule group on or off?
  phrasing_ops: 3
  slug: cloudflare-waf-rule-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The WAF rules API from Cloudflare — 2 operation(s) for waf rules.
  name: Cloudflare WAF rules API
  phrasing_intents:
  - id: waf-rules-list-waf-rules
    intent: List rules in a WAF package
    question: Which rules are in a WAF package?
  - id: waf-rules-get-a-waf-rule
    intent: Get a WAF rule
    question: What action and priority does a specific WAF rule have?
  - id: waf-rules-update-a-waf-rule
    intent: Change a WAF rule's mode or action
    question: Can I change whether a WAF rule blocks or logs traffic?
  phrasing_ops: 3
  slug: cloudflare-waf-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The WARP Change Events API from Cloudflare — 1 operation(s) for warp change events.
  name: Cloudflare WARP Change Events API
  phrasing_intents:
  - id: list-warp-change-events
    intent: List WARP configuration and toggle change events
    question: Which devices changed their WARP configuration or enablement toggle recently?
  phrasing_ops: 1
  slug: cloudflare-warp-change-events-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Web3 Hostname API from Cloudflare — 5 operation(s) for web3 hostname.
  name: Cloudflare Web3 Hostname API
  phrasing_intents:
  - id: web3-hostname-list-web3-hostnames
    intent: List Web3 hostnames on a zone
    question: Which Web3 hostnames are set up on my zone?
  - id: web3-hostname-create-web3-hostname
    intent: Create a Web3 hostname
    question: How do I point an ENS name at an IPFS gateway?
  - id: web3-hostname-delete-web3-hostname
    intent: Delete a Web3 hostname
    question: How do I remove an ENS hostname from a zone?
  - id: web3-hostname-web3-hostname-details
    intent: Get a Web3 hostname's details
    question: What target and DNSLink does a Web3 hostname use?
  - id: web3-hostname-edit-web3-hostname
    intent: Edit a Web3 hostname
    question: Can I change the DNSLink on an existing Web3 hostname?
  - id: web3-hostname-ipfs-universal-path-gateway-content-list-details
    intent: Get a Web3 hostname's content list
    question: What files are blocked on a Web3 hostname's IPFS universal path gateway?
  - id: web3-hostname-update-ipfs-universal-path-gateway-content-list
    intent: Replace a Web3 hostname's content list
    question: How do I overwrite all blocked files on a Web3 hostname?
  - id: web3-hostname-list-ipfs-universal-path-gateway-content-list-entries
    intent: List an IPFS gateway content list
    question: Which files are in the IPFS universal path gateway content list for a hosted name?
  phrasing_ops: 12
  slug: cloudflare-web3-hostname-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The WHOIS Record API from Cloudflare — 1 operation(s) for whois record.
  name: Cloudflare WHOIS Record API
  phrasing_intents:
  - id: whois-record-get-whois-record
    intent: Look up a domain's WHOIS record
    question: Who registered a given domain and when does its registration expire?
  phrasing_ops: 1
  slug: cloudflare-whois-record-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Worker Cron Trigger API from Cloudflare — 1 operation(s) for worker cron trigger.
  name: Cloudflare Worker Cron Trigger API
  phrasing_intents:
  - id: worker-cron-trigger-get-cron-triggers
    intent: List a Worker script's cron triggers
    question: Which cron schedules are set up for my Worker script?
  - id: worker-cron-trigger-update-cron-triggers
    intent: Update a Worker script's cron triggers
    question: How do I change the cron schedule on my Worker script?
  phrasing_ops: 2
  slug: cloudflare-worker-cron-trigger-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Worker Deployments API from Cloudflare — 2 operation(s) for worker deployments.
  name: Cloudflare Worker Deployments API
  phrasing_intents:
  - id: worker-deployments-list-deployments
    intent: List a Worker's deployments
    question: Which versions of my Worker are deployed and when were they created?
  - id: worker-deployments-create-deployment
    intent: Deploy a Worker version
    question: How do I deploy a new version of my Worker?
  - id: worker-deployments-delete-deployment
    intent: Delete a Worker deployment
    question: Can I delete an old Worker deployment that isn't serving traffic?
  - id: worker-deployments-get-deployment
    intent: Get a Worker deployment
    question: What versions and strategy does a specific Worker deployment use?
  phrasing_ops: 4
  slug: cloudflare-worker-deployments-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Worker Environment API from Cloudflare — 2 operation(s) for worker environment.
  name: Cloudflare Worker Environment API
  phrasing_intents:
  - id: worker-environment-get-script-content
    intent: Get a Worker environment's script
    question: What JavaScript code is deployed to a Worker environment?
  - id: worker-environment-put-script-content
    intent: Replace a Worker environment's script
    question: How do I deploy new code to a Worker environment?
  - id: worker-script-environment-get-settings
    intent: Get a Worker environment's settings
    question: What bindings and settings are configured on a Worker environment?
  - id: worker-script-environment-patch-settings
    intent: Patch a Worker environment's settings
    question: How do I change the bindings on a Worker environment?
  phrasing_ops: 4
  slug: cloudflare-worker-environment-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Worker Routes API from Cloudflare — 2 operation(s) for worker routes.
  name: Cloudflare Worker Routes API
  phrasing_intents:
  - id: worker-routes-list-routes
    intent: List Worker routes for a zone
    question: Which Worker routes are mapped to my zone?
  - id: worker-routes-create-route
    intent: Route requests to a Worker by pattern
    question: How do I send all requests matching a pattern to a specific Worker?
  - id: worker-routes-delete-route
    intent: Delete a Worker route
    question: How do I stop a Worker route from matching requests?
  - id: worker-routes-get-route
    intent: Get a Worker route
    question: Which Worker does a particular route send requests to?
  - id: worker-routes-update-route
    intent: Replace a Worker route's pattern or Worker
    question: Can I change the URL pattern a Worker route matches?
  phrasing_ops: 5
  slug: cloudflare-worker-routes-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Worker Script API from Cloudflare — 14 operation(s) for worker script.
  name: Cloudflare Worker Script API
  phrasing_intents:
  - id: worker-assets-upload
    intent: Upload Worker assets before publishing
    question: Can I upload my Worker's static assets directly before publishing a version?
  - id: worker-script-list-workers
    intent: List Worker scripts in an account
    question: Which Worker scripts have I uploaded to my account?
  - id: worker-script-search-workers
    intent: Search Worker scripts by name or ID
    question: How do I find a Worker script by its name?
  - id: worker-script-delete-worker
    intent: Delete a Worker script
    question: How do I delete a Worker script I no longer use?
  - id: worker-script-download-worker
    intent: Download a Worker script's raw content
    question: How do I fetch the original JavaScript of a Worker script?
  - id: worker-script-upload-worker-module
    intent: Upload a Worker module
    question: How do I upload a new module for a Worker script?
  - id: worker-script-update-create-assets-upload-session
    intent: Start an asset upload session for a Worker version
    question: How do I start uploading assets for a Worker version?
  - id: worker-script-put-content
    intent: Replace a Worker script's content
    question: How do I replace the JavaScript of a Worker script without touching its config?
  phrasing_ops: 23
  slug: cloudflare-worker-script-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Worker Subdomain API from Cloudflare — 1 operation(s) for worker subdomain.
  name: Cloudflare Worker Subdomain API
  phrasing_intents:
  - id: worker-subdomain-delete-subdomain
    intent: Delete a Workers subdomain
    question: How do I remove the Workers subdomain?
  - id: worker-subdomain-get-subdomain
    intent: Get a Workers subdomain
    question: Which subdomain is my Workers service using?
  - id: worker-subdomain-create-subdomain
    intent: Create a Workers subdomain
    question: How do I point my Workers service at a custom subdomain?
  phrasing_ops: 3
  slug: cloudflare-worker-subdomain-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Worker Tail Logs API from Cloudflare — 2 operation(s) for worker tail logs.
  name: Cloudflare Worker Tail Logs API
  phrasing_intents:
  - id: worker-tail-logs-list-tails
    intent: List active Worker log tails
    question: Which log tails are currently deployed on my Worker?
  - id: worker-tail-logs-start-tail
    intent: Start streaming logs from a Worker
    question: How do I stream real-time logs and exceptions from my Worker?
  - id: worker-tail-logs-delete-tail
    intent: Delete a Worker log tail
    question: How do I stop and remove a Worker log tail?
  phrasing_ops: 3
  slug: cloudflare-worker-tail-logs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Worker Versions API from Cloudflare — 2 operation(s) for worker versions.
  name: Cloudflare Worker Versions API
  phrasing_intents:
  - id: worker-versions-list-versions
    intent: List a Worker script's versions
    question: What versions of my Worker script exist?
  - id: worker-versions-upload-version
    intent: Upload a Worker version
    question: How do I upload a new version of a Worker script without deploying it?
  - id: worker-versions-get-version-detail
    intent: Get a Worker version's details
    question: What is the status of a specific Worker version?
  phrasing_ops: 3
  slug: cloudflare-worker-versions-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Workers Account Settings API from Cloudflare — 1 operation(s) for workers account settings.
  name: Cloudflare Workers Account Settings API
  phrasing_intents:
  - id: worker-account-settings-fetch-worker-account-settings
    intent: Get Workers account settings
    question: What default usage model and green compute settings are configured for my Workers account?
  - id: worker-account-settings-create-worker-account-settings
    intent: Configure Workers account settings
    question: How do I set the default usage model for Workers on my account?
  phrasing_ops: 2
  slug: cloudflare-workers-account-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Workers AI API from Cloudflare — 8 operation(s) for workers ai.
  name: Cloudflare Workers AI API
  phrasing_intents:
  - id: workers-ai-search-author
    intent: Find Workers AI models by author
    question: How do I find the AI models an author or organization published?
  - id: workers-ai-get-model-schema
    intent: Get an AI model's input and output schemas
    question: What input and output fields does a Workers AI model expect?
  - id: workers-ai-search-model
    intent: Search AI models by name or description
    question: Can I search Workers AI models by name or description?
  - id: workers-ai-post-run-generic
    intent: Run an AI model with a JSON request body
    question: How do I run an AI model when I don't know its specific endpoint?
  - id: workers-ai-post-run-model
    intent: Run a Workers AI model directly
    question: Can I send an AI model's inputs directly in the request body?
  - id: workers-ai-search-task
    intent: Find Workers AI models by task type
    question: Which Workers AI models do text generation or embedding tasks?
  - id: workers-ai-post-to-markdown
    intent: Convert uploaded files to Markdown
    question: How do I convert a PDF or Word document into Markdown with Workers AI?
  - id: workers-ai-get-to-markdown-supported
    intent: List file types accepted for Markdown conversion
    question: Which file formats can Workers AI convert to Markdown?
  phrasing_ops: 8
  slug: cloudflare-workers-ai-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Workers AI Finetune API from Cloudflare — 4 operation(s) for workers ai finetune.
  name: Cloudflare Workers AI Finetune API
  phrasing_intents:
  - id: workers-ai-list-finetunes
    intent: List my fine-tuning jobs
    question: Which fine-tuning jobs have I created for Workers AI?
  - id: workers-ai-create-finetune
    intent: Fine-tune a Workers AI model
    question: How do I fine-tune a Workers AI model with my own training data?
  - id: workers-ai-list-public-finetunes
    intent: List public Workers AI models
    question: What public fine-tuned models can I use with Workers AI?
  - id: workers-ai-delete-finetune
    intent: Delete a fine-tuning job
    question: How do I delete a fine-tuning job I no longer need?
  - id: workers-ai-upload-finetune-asset
    intent: Upload training data for a fine-tuning job
    question: How do I upload training data for a Workers AI fine-tuning job?
  phrasing_ops: 5
  slug: cloudflare-workers-ai-finetune-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Workers KV Namespace API from Cloudflare — 8 operation(s) for workers kv namespace.
  name: Cloudflare Workers KV Namespace API
  phrasing_intents:
  - id: workers-kv-namespace-list-namespaces
    intent: List KV namespaces in an account
    question: Which Workers KV namespaces exist in my account?
  - id: workers-kv-namespace-create-a-namespace
    intent: Create a Workers KV namespace
    question: How do I create a Workers KV namespace and name it?
  - id: workers-kv-namespace-remove-a-namespace
    intent: Delete a KV namespace
    question: How do I delete a Workers KV namespace and all its keys?
  - id: workers-kv-namespace-get-a-namespace
    intent: Get a KV namespace
    question: What are the details of one KV namespace in my account?
  - id: workers-kv-namespace-rename-a-namespace
    intent: Rename a KV namespace
    question: Can I rename an existing Workers KV namespace?
  - id: workers-kv-namespace-delete-multiple-key-value-pairs-deprecated
    intent: Bulk delete keys from a namespace (legacy)
    question: Is there an older bulk delete endpoint that removes keys from a KV namespace by name?
  - id: workers-kv-namespace-write-multiple-key-value-pairs
    intent: Bulk write key-value pairs to a namespace
    question: Can I write up to 10,000 key-value pairs to a KV namespace in one request?
  - id: workers-kv-namespace-delete-multiple-key-value-pairs
    intent: Bulk delete keys from a namespace
    question: How do I delete many keys from a Workers KV namespace at once?
  phrasing_ops: 14
  slug: cloudflare-workers-kv-namespace-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Workers Smart Placement API from Cloudflare — 1 operation(s) for workers smart placement.
  name: Cloudflare Workers Smart Placement API
  phrasing_intents:
  - id: worker-placement-list-regions
    intent: List regions for Workers Smart Placement
    question: Which cloud regions can I use for Workers Smart Placement?
  phrasing_ops: 1
  slug: cloudflare-workers-smart-placement-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust accounts API from Cloudflare — 6 operation(s) for zero trust accounts.
  name: Cloudflare Zero Trust accounts API
  phrasing_intents:
  - id: zero-trust-accounts-delete-device-settings-for-zero-trust-account
    intent: Reset Zero Trust device settings
    question: How do I reset all device settings back to defaults?
  - id: zero-trust-accounts-get-device-settings-for-zero-trust-account
    intent: Get Zero Trust device settings
    question: What device settings are configured for my Zero Trust account?
  - id: zero-trust-accounts-patch-device-settings-for-the-zero-trust-account
    intent: Update Zero Trust device settings
    question: How do I turn on the gateway proxy for UDP traffic?
  - id: zero-trust-accounts-update-device-settings-for-the-zero-trust-account
    intent: Set deprecated device settings (legacy)
    question: Can I still set the emergency disconnect URL with the deprecated PUT device settings call?
  - id: zero-trust-accounts-get-zero-trust-account-information
    intent: Get Zero Trust account information
    question: What information is available about my Zero Trust account?
  - id: zero-trust-accounts-create-zero-trust-account
    intent: Create a Zero Trust account
    question: How do I create a Zero Trust account for an existing Cloudflare account?
  - id: zero-trust-accounts-get-zero-trust-account-configuration
    intent: Get Zero Trust account configuration
    question: What is the current Zero Trust account configuration?
  - id: zero-trust-accounts-patch-zero-trust-account-configuration
    intent: Patch Zero Trust account settings
    question: Can I turn on browser isolation without touching the rest of Zero Trust?
  phrasing_ops: 13
  slug: cloudflare-zero-trust-accounts-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust applications review status API from Cloudflare — 1 operation(s) for zero trust applications review status.
  name: Cloudflare Zero Trust applications review status API
  phrasing_intents:
  - id: zero-trust-applications-review-status-list
    intent: List Gateway app review statuses
    question: Which Zero Trust applications are still in review?
  - id: zero-trust-applications-review-status-update
    intent: Update Gateway app review statuses
    question: How do I approve several Gateway apps at once?
  phrasing_ops: 2
  slug: cloudflare-zero-trust-applications-review-status-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust certificates API from Cloudflare — 4 operation(s) for zero trust certificates.
  name: Cloudflare Zero Trust certificates API
  phrasing_intents:
  - id: zero-trust-certificates-list-zero-trust-certificates
    intent: List Zero Trust certificates
    question: Which Zero Trust certificates are managed for my account?
  - id: zero-trust-certificates-create-zero-trust-certificate
    intent: Create a Zero Trust certificate
    question: How do I issue a new Zero Trust certificate for my account?
  - id: zero-trust-certificates-delete-zero-trust-certificate
    intent: Delete a Zero Trust certificate
    question: How do I delete a Zero Trust certificate?
  - id: zero-trust-certificates-zero-trust-certificate-details
    intent: Get a Zero Trust certificate
    question: What are the details of one Zero Trust certificate?
  - id: zero-trust-certificates-activate-zero-trust-certificate
    intent: Bind a Zero Trust certificate to the edge
    question: How do I bind a Zero Trust certificate to the edge?
  - id: zero-trust-certificates-deactivate-zero-trust-certificate
    intent: Unbind a Zero Trust certificate from the edge
    question: How do I unbind a Zero Trust certificate from the edge?
  phrasing_ops: 6
  slug: cloudflare-zero-trust-certificates-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Connectivity Settings API from Cloudflare — 1 operation(s) for zero trust connectivity settings.
  name: Cloudflare Zero Trust Connectivity Settings API
  phrasing_intents:
  - id: zero-trust-accounts-get-connectivity-settings
    intent: Get Zero Trust connectivity settings
    question: What Zero Trust connectivity settings are configured for my account?
  - id: zero-trust-accounts-patch-connectivity-settings
    intent: Update Zero Trust connectivity settings
    question: How do I turn on ICMP proxy for Zero Trust connectivity?
  phrasing_ops: 2
  slug: cloudflare-zero-trust-connectivity-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Gateway application and application type mappings API from Cloudflare — 1 operation(s) for zero trust gateway application and application type mappings.
  name: Cloudflare Zero Trust Gateway application and application type mappings API
  phrasing_intents:
  - id: zero-trust-gateway-application-and-application-type-mappings-list-application-and-application-type-mappings
    intent: List application type mappings
    question: Which application type mappings are configured for my Zero Trust gateway?
  phrasing_ops: 1
  slug: cloudflare-zero-trust-gateway-application-and-application-type-mappings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Gateway categories API from Cloudflare — 1 operation(s) for zero trust gateway categories.
  name: Cloudflare Zero Trust Gateway categories API
  phrasing_intents:
  - id: zero-trust-gateway-categories-list-categories
    intent: List gateway categories
    question: What categories are available for Zero Trust Gateway?
  phrasing_ops: 1
  slug: cloudflare-zero-trust-gateway-categories-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Gateway DNS destination IPv4 address pairs API from Cloudflare — 1 operation(s) for zero trust gateway dns destination ipv4 address pairs.
  name: Cloudflare Zero Trust Gateway DNS destination IPv4 address pairs API
  phrasing_intents:
  - id: zero-trust-dns-destination-ips-list-dns-destination-ips
    intent: List DNS destination IPv4 address pairs
    question: Which IPv4 address pairs are set for Zero Trust Gateway DNS destinations?
  phrasing_ops: 1
  slug: cloudflare-zero-trust-gateway-dns-destination-ipv4-address-pairs-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Gateway locations API from Cloudflare — 2 operation(s) for zero trust gateway locations.
  name: Cloudflare Zero Trust Gateway locations API
  phrasing_intents:
  - id: zero-trust-gateway-locations-list-zero-trust-gateway-locations
    intent: List Zero Trust Gateway locations
    question: Which Zero Trust Gateway locations are configured for my account?
  - id: zero-trust-gateway-locations-create-zero-trust-gateway-location
    intent: Create a Zero Trust Gateway location
    question: How do I add a new Zero Trust Gateway location?
  - id: zero-trust-gateway-locations-delete-zero-trust-gateway-location
    intent: Delete a Zero Trust Gateway location
    question: How do I remove a Zero Trust Gateway location?
  - id: zero-trust-gateway-locations-zero-trust-gateway-location-details
    intent: Get a Zero Trust Gateway location
    question: What endpoints and networks does one Zero Trust Gateway location use?
  - id: zero-trust-gateway-locations-update-zero-trust-gateway-location
    intent: Update a Zero Trust Gateway location
    question: How do I change the endpoints of an existing gateway location?
  phrasing_ops: 5
  slug: cloudflare-zero-trust-gateway-locations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Gateway operations API from Cloudflare — 2 operation(s) for zero trust gateway operations.
  name: Cloudflare Zero Trust Gateway operations API
  phrasing_intents:
  - id: zero-trust-gateway-operations-list-zero-trust-gateway-operations
    intent: List Zero Trust Gateway operations
    question: Which Zero Trust Gateway operations have been run on my account?
  - id: zero-trust-gateway-operations-zero-trust-gateway-operation-details
    intent: Get a Zero Trust Gateway operation
    question: What details are recorded for one Zero Trust Gateway operation?
  phrasing_ops: 2
  slug: cloudflare-zero-trust-gateway-operations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Gateway PAC files API from Cloudflare — 2 operation(s) for zero trust gateway pac files.
  name: Cloudflare Zero Trust Gateway PAC files API
  phrasing_intents:
  - id: zero-trust-gateway-pacfiles-list
    intent: List Gateway PAC files
    question: Which PAC files are configured for my Zero Trust Gateway?
  - id: zero-trust-gateway-pacfiles-create-pacfile
    intent: Create a Gateway PAC file
    question: How do I upload a PAC file for my Zero Trust Gateway?
  - id: zero-trust-gateway-pacfiles-delete
    intent: Delete a Gateway PAC file
    question: How do I remove a Gateway PAC file?
  - id: zero-trust-gateway-pacfiles-details
    intent: Get a Gateway PAC file
    question: What contents does a specific Gateway PAC file have?
  - id: zero-trust-gateway-pacfiles-update
    intent: Update a Gateway PAC file
    question: How do I change the contents of an existing Gateway PAC file?
  phrasing_ops: 5
  slug: cloudflare-zero-trust-gateway-pac-files-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Gateway proxy endpoints API from Cloudflare — 2 operation(s) for zero trust gateway proxy endpoints.
  name: Cloudflare Zero Trust Gateway proxy endpoints API
  phrasing_intents:
  - id: zero-trust-gateway-proxy-endpoints-list-proxy-endpoints
    intent: List Zero Trust Gateway proxy endpoints
    question: Which Zero Trust Gateway proxy endpoints are configured for my account?
  - id: zero-trust-gateway-proxy-endpoints-create-proxy-endpoint
    intent: Create a Zero Trust Gateway proxy endpoint
    question: How do I add a new Zero Trust Gateway proxy endpoint?
  - id: zero-trust-gateway-proxy-endpoints-delete-proxy-endpoint
    intent: Delete a Zero Trust Gateway proxy endpoint
    question: How do I remove a Zero Trust Gateway proxy endpoint?
  - id: zero-trust-gateway-proxy-endpoints-proxy-endpoint-details
    intent: Get a Zero Trust Gateway proxy endpoint
    question: What are the settings of one Zero Trust Gateway proxy endpoint?
  - id: zero-trust-gateway-proxy-endpoints-update-proxy-endpoint
    intent: Update a Zero Trust Gateway proxy endpoint
    question: How do I change the IP restrictions on a Zero Trust Gateway proxy endpoint?
  phrasing_ops: 5
  slug: cloudflare-zero-trust-gateway-proxy-endpoints-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Gateway rules API from Cloudflare — 4 operation(s) for zero trust gateway rules.
  name: Cloudflare Zero Trust Gateway rules API
  phrasing_intents:
  - id: zero-trust-gateway-rules-list-zero-trust-gateway-rules
    intent: List Zero Trust Gateway rules
    question: What Zero Trust Gateway rules are configured for my account?
  - id: zero-trust-gateway-rules-patch-multiple-zero-trust-gateway-rules
    intent: Reorder several Gateway rules
    question: Can I change the precedence of many Gateway rules in one request?
  - id: zero-trust-gateway-rules-create-zero-trust-gateway-rule
    intent: Create a Zero Trust Gateway rule
    question: How do I block or allow traffic to a domain with a Gateway rule?
  - id: zero-trust-gateway-rules-list-zero-trust-gateway-rules-tenant
    intent: List parent account Gateway rules
    question: Which Gateway rules does my account inherit from its parent?
  - id: zero-trust-gateway-rules-delete-zero-trust-gateway-rule
    intent: Delete a Gateway rule
    question: How do I remove a Gateway rule?
  - id: zero-trust-gateway-rules-zero-trust-gateway-rule-details
    intent: Get one Gateway rule
    question: What action and precedence does a specific Gateway rule have?
  - id: zero-trust-gateway-rules-patch-zero-trust-gateway-rule
    intent: Change a Gateway rule's name, description or precedence
    question: Can I change just the name or precedence of a Gateway rule?
  - id: zero-trust-gateway-rules-update-zero-trust-gateway-rule
    intent: Replace a Gateway rule
    question: How do I fully replace a Gateway rule with a new action and traffic filter?
  phrasing_ops: 9
  slug: cloudflare-zero-trust-gateway-rules-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Hostname Route API from Cloudflare — 2 operation(s) for zero trust hostname route.
  name: Cloudflare Zero Trust Hostname Route API
  phrasing_intents:
  - id: zero-trust-networks-route-hostname-list
    intent: List hostname routes
    question: Which hostnames are routed to my Zero Trust tunnels?
  - id: zero-trust-networks-route-hostname-create
    intent: Route a hostname to a tunnel
    question: How do I send traffic for a hostname through a Zero Trust tunnel?
  - id: zero-trust-networks-route-hostname-delete
    intent: Delete a hostname route
    question: How do I stop routing a hostname through a tunnel?
  - id: zero-trust-networks-route-hostname-get
    intent: Get a hostname route
    question: Which tunnel does a specific hostname route point to?
  - id: zero-trust-networks-route-hostname-update
    intent: Update a hostname route
    question: Can I change which tunnel a hostname route points to?
  phrasing_ops: 5
  slug: cloudflare-zero-trust-hostname-route-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust lists API from Cloudflare — 4 operation(s) for zero trust lists.
  name: Cloudflare Zero Trust lists API
  phrasing_intents:
  - id: zero-trust-lists-list-zero-trust-lists
    intent: List Zero Trust lists
    question: Which IP and domain lists are configured for Zero Trust in my account?
  - id: zero-trust-lists-create-zero-trust-list
    intent: Create a Zero Trust list
    question: How do I create a new IP or domain list for Zero Trust?
  - id: zero-trust-lists-create-zero-trust-list-from-csv
    intent: Create a Zero Trust list from a CSV
    question: Can I bulk import items into a Zero Trust list from a CSV file?
  - id: zero-trust-lists-delete-zero-trust-list
    intent: Delete a Zero Trust list
    question: How do I delete a Zero Trust list?
  - id: zero-trust-lists-zero-trust-list-details
    intent: Get a Zero Trust list
    question: What type and items does a specific Zero Trust list contain?
  - id: zero-trust-lists-patch-zero-trust-list
    intent: Add or remove items from a Zero Trust list
    question: How do I change the items on a Zero Trust access list?
  - id: zero-trust-lists-update-zero-trust-list
    intent: Replace a Zero Trust list's items
    question: How do I overwrite all items in a Zero Trust list at once?
  - id: zero-trust-lists-zero-trust-list-items
    intent: List items in a Zero Trust list
    question: What IP addresses or domains are in a Zero Trust list?
  phrasing_ops: 8
  slug: cloudflare-zero-trust-lists-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust organization API from Cloudflare — 3 operation(s) for zero trust organization.
  name: Cloudflare Zero Trust organization API
  phrasing_intents:
  - id: zero-trust-organization-get-your-zero-trust-organization
    intent: Get the Zero Trust organization settings
    question: What is the name and session duration of my Zero Trust organization?
  - id: zero-trust-organization-create-your-zero-trust-organization
    intent: Create a Zero Trust organization
    question: How do I set up a Zero Trust organization for my account?
  - id: zero-trust-organization-update-your-zero-trust-organization
    intent: Update the Zero Trust organization settings
    question: How do I change the session duration for my Zero Trust organization?
  - id: zero-trust-organization-get-your-zero-trust-organization-doh-settings
    intent: Get the Zero Trust DoH settings
    question: What JWT duration is set for DNS over HTTPS in my organization?
  - id: zero-trust-organization-update-your-zero-trust-organization-doh-settings
    intent: Update the Zero Trust DoH settings
    question: How do I change the JWT duration used for DNS over HTTPS?
  - id: zero-trust-organization-revoke-all-access-tokens-for-a-user
    intent: Revoke all access tokens for a user
    question: How do I revoke a user's access across all applications?
  phrasing_ops: 6
  slug: cloudflare-zero-trust-organization-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Risk Scoring API from Cloudflare — 4 operation(s) for zero trust risk scoring.
  name: Cloudflare Zero Trust Risk Scoring API
  phrasing_intents:
  - id: dlp-risk-score-behaviors-get
    intent: List risk score behaviors
    question: Which actions count toward a user's Zero Trust risk score?
  - id: dlp-risk-score-behaviors-put
    intent: Update risk score behaviors
    question: How do I change the weights given to risky actions?
  - id: dlp-risk-score-summary-get
    intent: Summarize risk scores across the account
    question: What is the overall risk score distribution across my account?
  - id: dlp-risk-score-summary-get-for-user
    intent: Get a user's risk score breakdown
    question: Why was a particular user flagged as high risk?
  - id: dlp-risk-score-reset-post
    intent: Clear a user's risk score history
    question: How do I wipe a user's accumulated risk history?
  phrasing_ops: 5
  slug: cloudflare-zero-trust-risk-scoring-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Risk Scoring Integrations API from Cloudflare — 3 operation(s) for zero trust risk scoring integrations.
  name: Cloudflare Zero Trust Risk Scoring Integrations API
  phrasing_intents:
  - id: dlp-zt-risk-score-integration-list
    intent: List risk score integrations
    question: Which external risk signal integrations are connected to my Zero Trust risk scoring?
  - id: dlp-zt-risk-score-integration-create
    intent: Connect an external risk signal source
    question: How do I send risk signals from my Okta tenant into Zero Trust risk scoring?
  - id: dlp-zt-risk-score-integration-get-by-reference-id
    intent: Look up a risk score integration by reference ID
    question: Can I find a risk score integration using the reference ID I stored?
  - id: dlp-zt-risk-score-integration-delete
    intent: Disconnect a risk score integration
    question: How do I stop sending risk signals from a tenant to Zero Trust risk scoring?
  - id: dlp-zt-risk-score-integration-get
    intent: Get a risk score integration by ID
    question: What tenant URL and reference ID does a specific risk score integration have?
  - id: dlp-zt-risk-score-integration-update
    intent: Update a risk score integration
    question: How do I change the tenant URL on an existing risk score integration?
  phrasing_ops: 6
  slug: cloudflare-zero-trust-risk-scoring-integrations-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust seats API from Cloudflare — 1 operation(s) for zero trust seats.
  name: Cloudflare Zero Trust seats API
  phrasing_intents:
  - id: zero-trust-seats-update-a-user-seat
    intent: Remove a user from a Zero Trust seat
    question: How do I take a user off a Zero Trust seat in my Cloudflare account?
  phrasing_ops: 1
  slug: cloudflare-zero-trust-seats-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust SSH Settings API from Cloudflare — 2 operation(s) for zero trust ssh settings.
  name: Cloudflare Zero Trust SSH Settings API
  phrasing_intents:
  - id: zero-trust-get-audit-ssh-settings
    intent: Get Zero Trust SSH audit settings
    question: What public key is configured for SSH session log encryption?
  - id: zero-trust-update-audit-ssh-settings
    intent: Set the SSH audit public key
    question: How do I rotate the public key used to encrypt SSH session logs?
  - id: zero-trust-rotate-ssh-account-seed
    intent: Rotate the SSH account seed
    question: How do I rotate the host key identity seed for the SSH proxy?
  phrasing_ops: 3
  slug: cloudflare-zero-trust-ssh-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust Subnets API from Cloudflare — 5 operation(s) for zero trust subnets.
  name: Cloudflare Zero Trust Subnets API
  phrasing_intents:
  - id: zero-trust-networks-subnets-list
    intent: List Zero Trust private subnets
    question: Which private subnets are configured for my Zero Trust account?
  - id: zero-trust-networks-subnet-update-cloudflare-source
    intent: Update the Cloudflare Source subnet
    question: How do I change the private subnet used for Zero Trust Cloudflare Source?
  - id: zero-trust-networks-subnet-get-initial-resolved-ip
    intent: Get the initial resolved IP subnet
    question: What private IP range does Zero Trust use for initial resolved IPs?
  - id: zero-trust-networks-subnet-update-initial-resolved-ip
    intent: Update the initial resolved IP subnet
    question: How do I change the private IP range used for initial resolved IPs?
  - id: zero-trust-networks-subnet-create-warp
    intent: Create a WARP IP assignment subnet
    question: How do I assign private IP ranges to WARP users?
  - id: zero-trust-networks-subnet-delete-warp
    intent: Delete a WARP IP assignment subnet
    question: How do I remove a WARP subnet from my account?
  - id: zero-trust-networks-subnet-get-warp
    intent: Get a WARP IP assignment subnet
    question: What network and name does a specific WARP subnet have?
  - id: zero-trust-networks-subnet-update-warp
    intent: Update a WARP IP assignment subnet
    question: Can I rename a WARP subnet or change its comment?
  phrasing_ops: 8
  slug: cloudflare-zero-trust-subnets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zero Trust users API from Cloudflare — 8 operation(s) for zero trust users.
  name: Cloudflare Zero Trust users API
  phrasing_intents:
  - id: zero-trust-users-get-users
    intent: List Zero Trust users
    question: Which users have access to my Zero Trust account?
  - id: zero-trust-users-create-user
    intent: Add a user to Zero Trust
    question: How do I add a new user to Zero Trust access?
  - id: zero-trust-users-delete-user
    intent: Delete a Zero Trust user
    question: How do I remove a user from Zero Trust access?
  - id: zero-trust-users-get-user
    intent: Get a Zero Trust user
    question: What are the details of one Zero Trust user?
  - id: zero-trust-users-update-user
    intent: Rename a Zero Trust user
    question: How do I rename a Zero Trust user?
  - id: zero-trust-users-get-active-sessions
    intent: List a user's active sessions
    question: Which sessions is a Zero Trust user currently signed in to?
  - id: zero-trust-users-get-active-session
    intent: Get one active session
    question: Can I inspect a single active session for a user?
  - id: zero-trust-users-get-failed-logins
    intent: List a user's failed logins
    question: How many failed login attempts has a Zero Trust user had?
  phrasing_ops: 11
  slug: cloudflare-zero-trust-users-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Analytics (Deprecated) API from Cloudflare — 2 operation(s) for zone analytics (deprecated).
  name: Cloudflare Zone Analytics (Deprecated) API
  slug: cloudflare-zone-analytics-deprecated-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Zone API from Cloudflare — 7 operation(s) for zone.
  name: Cloudflare Zone API
  phrasing_intents:
  - id: zones-get
    intent: List zones
    question: Which zones do I have in my account?
  - id: zones-post
    intent: Create a zone
    question: How do I add a new domain to Cloudflare?
  - id: zones-0-delete
    intent: Delete a zone
    question: How do I remove a domain from Cloudflare?
  - id: zones-0-get
    intent: Get a zone's details
    question: What is the status and nameservers of a zone?
  - id: zones-0-patch
    intent: Pause or edit a zone
    question: Can I pause a zone so it stops serving traffic?
  - id: put-zones-zone_id-activation_check
    intent: Rerun a pending zone's activation check
    question: My new zone is still pending activation, can I trigger the check again?
  - id: zone-environment-invalidate
    intent: Invalidate cached content in one environment
    question: Can I clear cached content for a single environment without touching production?
  - id: zone-environment-purge
    intent: Purge cached content in one environment
    question: Can I permanently delete cached content for one environment?
  phrasing_ops: 10
  slug: cloudflare-zone-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Cache Settings API from Cloudflare — 4 operation(s) for zone cache settings.
  name: Cloudflare Zone Cache Settings API
  phrasing_intents:
  - id: zone-cache-settings-get-cache-reserve-setting
    intent: Get the Cache Reserve setting
    question: Is Cache Reserve enabled on my zone?
  - id: zone-cache-settings-change-cache-reserve-setting
    intent: Turn Cache Reserve on or off
    question: How do I turn on Cache Reserve to keep cached files longer?
  - id: zone-cache-settings-get-cache-reserve-clear
    intent: Check a Cache Reserve clear
    question: Is my Cache Reserve clear still running?
  - id: zone-cache-settings-start-cache-reserve-clear
    intent: Clear Cache Reserve
    question: How do I clear all files stored in Cache Reserve?
  - id: zone-cache-settings-get-regional-tiered-cache-setting
    intent: Get the regional tiered cache setting
    question: Is regional tiered cache enabled on my zone?
  - id: zone-cache-settings-change-regional-tiered-cache-setting
    intent: Turn regional tiered cache on or off
    question: How do I enable regional tiered cache for better performance?
  - id: zone-cache-settings-delete-variants-setting
    intent: Disable image variants caching
    question: How do I stop caching image variants?
  - id: zone-cache-settings-get-variants-setting
    intent: Get the image variants setting
    question: Are image variants cached for my zone?
  phrasing_ops: 9
  slug: cloudflare-zone-cache-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Cloud Connector Rules GET API from Cloudflare — 1 operation(s) for zone cloud connector rules get.
  name: Cloudflare Zone Cloud Connector Rules GET API
  phrasing_intents:
  - id: zone-cloud-connector-rules
    intent: List Cloud Connector rules for a zone
    question: Which Cloud Connector rules are configured for my zone?
  phrasing_ops: 1
  slug: cloudflare-zone-cloud-connector-rules-get-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Cloud Connector Rules PUT API from Cloudflare — 1 operation(s) for zone cloud connector rules put.
  name: Cloudflare Zone Cloud Connector Rules PUT API
  phrasing_intents:
  - id: zone-cloud-conenctor-rules-put
    intent: Replace a zone's Cloud Connector rules
    question: How do I replace the Cloud Connector rules on a zone?
  phrasing_ops: 1
  slug: cloudflare-zone-cloud-connector-rules-put-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Entitlements API from Cloudflare — 1 operation(s) for zone entitlements.
  name: Cloudflare Zone Entitlements API
  phrasing_intents:
  - id: entitlements-get-zone-entitlements
    intent: List a zone's feature entitlements
    question: Which features and their allocations are enabled for my zone?
  phrasing_ops: 1
  slug: cloudflare-zone-entitlements-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Environments API from Cloudflare — 3 operation(s) for zone environments.
  name: Cloudflare Zone Environments API
  phrasing_intents:
  - id: zonesEnvironmentsList
    intent: List environments in a zone
    question: What environments are configured for my zone?
  - id: zonesEnvironmentsEdit
    intent: Partially update a zone's environments
    question: Can I change just one environment's settings in a zone?
  - id: zonesEnvironmentsCreate
    intent: Create environments in a zone
    question: Can I add new environments to a zone without touching the existing ones?
  - id: zonesEnvironmentsUpdate
    intent: Replace a zone's environment configuration
    question: How do I overwrite all environments in a zone at once?
  - id: zonesEnvironmentsDelete
    intent: Delete an environment from a zone
    question: How do I remove an environment from a zone?
  - id: zonesEnvironmentsRollback
    intent: Roll back a zone environment
    question: Can I roll a zone environment back to its previous version?
  phrasing_ops: 6
  slug: cloudflare-zone-environments-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Holds API from Cloudflare — 2 operation(s) for zone holds.
  name: Cloudflare Zone Holds API
  phrasing_intents:
  - id: zones-0-hold-delete
    intent: Remove a zone hold
    question: How do I lift a zone hold so zones can be created again?
  - id: zones-0-hold-get
    intent: Check whether a zone is on hold
    question: Is my zone currently on hold?
  - id: zones-0-hold-patch
    intent: Update a zone hold
    question: Can I change when an existing zone hold reactivates?
  - id: zones-0-hold-post
    intent: Enforce a zone hold
    question: How do I block the creation of zones with a given hostname?
  - id: zones-0-hold-zone-name-get
    intent: Check a hostname for a zone hold
    question: Is a specific hostname blocked by a zone hold?
  phrasing_ops: 5
  slug: cloudflare-zone-holds-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Access applications API from Cloudflare — 5 operation(s) for zone-level access applications.
  name: Cloudflare Zone-Level Access applications API
  phrasing_intents:
  - id: zone-level-access-applications-list-access-applications
    intent: List Access applications in a zone
    question: Which applications are protected by Access in my zone?
  - id: zone-level-access-applications-add-a-bookmark-application
    intent: Add an Access application
    question: How do I add a new bookmarked application to Access?
  - id: zone-level-access-applications-delete-an-access-application
    intent: Delete an Access application
    question: How do I remove an Access application from a zone?
  - id: zone-level-access-applications-get-an-access-application
    intent: Get an Access application
    question: What are the details of one Access application?
  - id: zone-level-access-applications-update-a-bookmark-application
    intent: Update an Access application
    question: How do I rename or reconfigure an existing Access application?
  - id: zone-level-access-applications-revoke-service-tokens
    intent: Revoke all tokens for an app
    question: How do I invalidate every token issued for an Access application?
  - id: zone-level-access-applications-patch-update-access-application-settings
    intent: Patch an Access application's settings
    question: Can I change just one setting on an Access application?
  - id: zone-level-access-applications-put-update-access-application-settings
    intent: Update an Access application's settings
    question: How do I allow an Access application to be embedded in an iframe?
  phrasing_ops: 9
  slug: cloudflare-zone-level-access-applications-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Access groups API from Cloudflare — 2 operation(s) for zone-level access groups.
  name: Cloudflare Zone-Level Access groups API
  phrasing_intents:
  - id: zone-level-access-groups-list-access-groups
    intent: List Access groups
    question: Which Access groups exist for my zone?
  - id: zone-level-access-groups-create-an-access-group
    intent: Create an Access group
    question: How do I create a new Access group for my zone?
  - id: zone-level-access-groups-delete-an-access-group
    intent: Delete an Access group
    question: How do I remove an Access group?
  - id: zone-level-access-groups-get-an-access-group
    intent: Get an Access group
    question: What rules does a particular Access group use?
  - id: zone-level-access-groups-update-an-access-group
    intent: Update an Access group
    question: Can I change the rules of an existing Access group?
  phrasing_ops: 5
  slug: cloudflare-zone-level-access-groups-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Access identity providers API from Cloudflare — 2 operation(s) for zone-level access identity providers.
  name: Cloudflare Zone-Level Access identity providers API
  phrasing_intents:
  - id: zone-level-access-identity-providers-list-access-identity-providers
    intent: List identity providers for Access
    question: Which identity providers are configured for my Access application?
  - id: zone-level-access-identity-providers-add-an-access-identity-provider
    intent: Add an identity provider to Access
    question: How do I add a new identity provider to my Access application?
  - id: zone-level-access-identity-providers-delete-an-access-identity-provider
    intent: Delete an Access identity provider
    question: How do I remove an identity provider from my Access application?
  - id: zone-level-access-identity-providers-get-an-access-identity-provider
    intent: Get an Access identity provider
    question: What are the settings of one identity provider in my Access application?
  - id: zone-level-access-identity-providers-update-an-access-identity-provider
    intent: Update an Access identity provider
    question: How do I change the settings of an existing identity provider in Access?
  phrasing_ops: 5
  slug: cloudflare-zone-level-access-identity-providers-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Access mTLS authentication API from Cloudflare — 3 operation(s) for zone-level access mtls authentication.
  name: Cloudflare Zone-Level Access mTLS authentication API
  phrasing_intents:
  - id: zone-level-access-mtls-authentication-list-mtls-certificates
    intent: List mTLS root certificates
    question: Which root certificates are configured for mTLS in my Access application?
  - id: zone-level-access-mtls-authentication-add-an-mtls-certificate
    intent: Add an mTLS root certificate
    question: How do I add a root certificate so my Access applications can verify client certificates?
  - id: zone-level-access-mtls-authentication-list-mtls-certificates-hostname-settings
    intent: List mTLS hostname settings
    question: Which hostnames are configured to use each mTLS certificate?
  - id: zone-level-access-mtls-authentication-update-an-mtls-certificate-settings
    intent: Update mTLS certificate hostname settings
    question: Can I change which hostnames use an existing mTLS certificate?
  - id: zone-level-access-mtls-authentication-delete-an-mtls-certificate
    intent: Delete an mTLS certificate
    question: How do I remove a root certificate from mTLS?
  - id: zone-level-access-mtls-authentication-get-an-mtls-certificate
    intent: Get an mTLS certificate
    question: What certificate and hostnames does a specific mTLS certificate hold?
  - id: zone-level-access-mtls-authentication-update-an-mtls-certificate
    intent: Update an mTLS certificate
    question: Can I change the hostnames an existing mTLS certificate is associated with?
  phrasing_ops: 7
  slug: cloudflare-zone-level-access-mtls-authentication-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Access policies API from Cloudflare — 2 operation(s) for zone-level access policies.
  name: Cloudflare Zone-Level Access policies API
  phrasing_intents:
  - id: zone-level-access-policies-list-access-policies
    intent: List an application's Access policies
    question: Which Access policies are configured for an application?
  - id: zone-level-access-policies-create-an-access-policy
    intent: Create an Access policy for an application
    question: How do I restrict an application to certain users with Access policies?
  - id: zone-level-access-policies-delete-an-access-policy
    intent: Delete an Access policy
    question: How do I remove an Access policy from an application?
  - id: zone-level-access-policies-get-an-access-policy
    intent: Get an Access policy
    question: What rules does one Access policy contain?
  - id: zone-level-access-policies-update-an-access-policy
    intent: Update an Access policy
    question: Can I change the rules of an existing Access policy?
  phrasing_ops: 5
  slug: cloudflare-zone-level-access-policies-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Access service tokens API from Cloudflare — 2 operation(s) for zone-level access service tokens.
  name: Cloudflare Zone-Level Access service tokens API
  phrasing_intents:
  - id: zone-level-access-service-tokens-list-service-tokens
    intent: List service tokens for a zone
    question: Which service tokens are configured for my zone?
  - id: zone-level-access-service-tokens-create-a-service-token
    intent: Create a service token for a zone
    question: How do I generate a new service token for a zone-level access app?
  - id: zone-level-access-service-tokens-delete-a-service-token
    intent: Delete a service token
    question: How do I revoke a service token?
  - id: zone-level-access-service-tokens-get-a-service-token
    intent: Get a service token
    question: What are the details of one service token?
  - id: zone-level-access-service-tokens-update-a-service-token
    intent: Update a service token
    question: Can I rotate the client secret of an existing service token?
  phrasing_ops: 5
  slug: cloudflare-zone-level-access-service-tokens-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Access short-lived certificate CAs API from Cloudflare — 2 operation(s) for zone-level access short-lived certificate cas.
  name: Cloudflare Zone-Level Access short-lived certificate CAs API
  phrasing_intents:
  - id: zone-level-access-short-lived-certificate-c-as-list-short-lived-certificate-c-as
    intent: List short-lived certificate CAs and their public keys
    question: Which Certificate Authorities issue short-lived certificates for my app?
  - id: zone-level-access-short-lived-certificate-c-as-delete-a-short-lived-certificate-ca
    intent: Delete a short-lived certificate CA
    question: Can I remove a short-lived certificate CA from an app?
  - id: zone-level-access-short-lived-certificate-c-as-get-a-short-lived-certificate-ca
    intent: Get a short-lived certificate CA
    question: What public key does a short-lived certificate CA hold?
  - id: zone-level-access-short-lived-certificate-c-as-create-a-short-lived-certificate-ca
    intent: Generate a short-lived certificate CA
    question: How do I issue a new short-lived certificate CA for an app?
  phrasing_ops: 4
  slug: cloudflare-zone-level-access-short-lived-certificate-cas-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Authenticated Origin Pulls API from Cloudflare — 3 operation(s) for zone-level authenticated origin pulls.
  name: Cloudflare Zone-Level Authenticated Origin Pulls API
  phrasing_intents:
  - id: zone-level-authenticated-origin-pulls-list-certificates
    intent: List client certificates for origin pulls
    question: Which client certificates are configured for authenticated origin pulls on my zone?
  - id: zone-level-authenticated-origin-pulls-upload-certificate
    intent: Upload a client certificate for origin pulls
    question: How do I upload my own certificate for authenticated origin pulls?
  - id: zone-level-authenticated-origin-pulls-get-enablement-setting-for-zone
    intent: Check origin pull enablement
    question: Is zone-level authenticated origin pulls enabled on my zone?
  - id: zone-level-authenticated-origin-pulls-set-enablement-for-zone
    intent: Enable or disable origin pulls
    question: How do I turn zone-level authenticated origin pulls on or off?
  - id: zone-level-authenticated-origin-pulls-delete-certificate
    intent: Delete a client certificate
    question: How do I remove a client certificate from authenticated origin pulls?
  - id: zone-level-authenticated-origin-pulls-get-certificate-details
    intent: Get a client certificate
    question: What are the details of one client certificate used for origin pulls?
  phrasing_ops: 6
  slug: cloudflare-zone-level-authenticated-origin-pulls-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone-Level Zero Trust organization API from Cloudflare — 2 operation(s) for zone-level zero trust organization.
  name: Cloudflare Zone-Level Zero Trust organization API
  phrasing_intents:
  - id: zone-level-zero-trust-organization-get-your-zero-trust-organization
    intent: Get the Zero Trust organization
    question: What is the configuration of my Zero Trust organization?
  - id: zone-level-zero-trust-organization-create-your-zero-trust-organization
    intent: Set up a Zero Trust organization
    question: How do I create a Zero Trust organization for my account?
  - id: zone-level-zero-trust-organization-update-your-zero-trust-organization
    intent: Update the Zero Trust organization
    question: How do I change the auth domain of my Zero Trust organization?
  - id: zone-level-zero-trust-organization-revoke-all-access-tokens-for-a-user
    intent: Revoke a user's Zero Trust access
    question: How do I revoke a user's access to every application?
  phrasing_ops: 4
  slug: cloudflare-zone-level-zero-trust-organization-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Lockdown API from Cloudflare — 2 operation(s) for zone lockdown.
  name: Cloudflare Zone Lockdown API
  phrasing_intents:
  - id: zone-lockdown-list-zone-lockdown-rules
    intent: List zone lockdown rules
    question: Which IP ranges are blocked by my zone lockdown rules?
  - id: zone-lockdown-create-a-zone-lockdown-rule
    intent: Create a zone lockdown rule
    question: How do I block all traffic to certain URLs except from specific IPs?
  - id: zone-lockdown-delete-a-zone-lockdown-rule
    intent: Delete a zone lockdown rule
    question: How do I remove a lockdown rule I no longer need?
  - id: zone-lockdown-get-a-zone-lockdown-rule
    intent: Get a zone lockdown rule
    question: What URLs and IPs does a particular lockdown rule cover?
  - id: zone-lockdown-update-a-zone-lockdown-rule
    intent: Update a zone lockdown rule
    question: How do I change which URLs a lockdown rule protects?
  phrasing_ops: 5
  slug: cloudflare-zone-lockdown-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Rate Plan API from Cloudflare — 3 operation(s) for zone rate plan.
  name: Cloudflare Zone Rate Plan API
  phrasing_intents:
  - id: zone-rate-plan-list-available-plans
    intent: List plans a zone can upgrade to
    question: Which plans can I upgrade my zone to?
  - id: zone-rate-plan-available-plan-details
    intent: Get details of one available plan
    question: What does a specific upgrade plan include?
  - id: zone-rate-plan-list-available-rate-plans
    intent: List rate plans a zone can upgrade to
    question: Which plan tiers can I move my zone to?
  phrasing_ops: 3
  slug: cloudflare-zone-rate-plan-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Rulesets API from Cloudflare — 10 operation(s) for zone rulesets.
  name: Cloudflare Zone Rulesets API
  phrasing_intents:
  - id: listZoneRulesets
    intent: List a zone's rulesets
    question: Which rulesets are configured at my zone level?
  - id: createZoneRuleset
    intent: Create a zone ruleset
    question: How do I create a new ruleset for a zone phase?
  - id: getZoneEntrypointRuleset
    intent: Get a zone entry point ruleset
    question: What rules does the zone entry point ruleset for a phase currently contain?
  - id: updateZoneEntrypointRuleset
    intent: Update a zone entry point ruleset
    question: How do I change the rules in a zone entry point ruleset?
  - id: listZoneEntrypointRulesetVersions
    intent: List a zone entry point ruleset's versions
    question: Which versions exist for a zone entry point ruleset?
  - id: getZoneEntrypointRulesetVersion
    intent: Get a zone entry point ruleset version
    question: Can I read an older version of a zone entry point ruleset?
  - id: deleteZoneRuleset
    intent: Delete a zone ruleset
    question: How do I remove a zone ruleset and all its versions?
  - id: getZoneRuleset
    intent: Get a zone ruleset
    question: What rules does a zone ruleset contain?
  phrasing_ops: 16
  slug: cloudflare-zone-rulesets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Settings API from Cloudflare — 14 operation(s) for zone settings.
  name: Cloudflare Zone Settings API
  phrasing_intents:
  - id: zone-settings-get-all-zone-settings
    intent: List all settings for a zone
    question: What settings are available for my zone?
  - id: zone-settings-edit-zone-settings-info
    intent: Edit several zone settings at once
    question: Can I change multiple zone settings in one request?
  - id: zone-cache-settings-get-aegis-setting
    intent: Get the Aegis egress IP setting
    question: Is Aegis enabled on my zone?
  - id: zone-cache-settings-change-aegis-setting
    intent: Enable or disable Aegis
    question: Can I turn on dedicated egress IPs for my origin?
  - id: zone-settings-get-automatic-platform-optimization-setting
    intent: Get the Automatic Platform Optimization setting
    question: Is Automatic Platform Optimization enabled for my WordPress site?
  - id: zone-settings-change-automatic-platform-optimization-setting
    intent: Enable or disable Automatic Platform Optimization
    question: Can I turn on Automatic Platform Optimization for WordPress?
  - id: zone-settings-get-binary-ast-setting
    intent: Get the Binary AST setting
    question: Is Binary AST enabled on my zone?
  - id: zone-settings-change-binary-ast-setting
    intent: Enable or disable Binary AST
    question: Can I turn on Binary AST for faster JavaScript parsing?
  phrasing_ops: 28
  slug: cloudflare-zone-settings-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Snippets API from Cloudflare — 4 operation(s) for zone snippets.
  name: Cloudflare Zone Snippets API
  phrasing_intents:
  - id: listZoneSnippets
    intent: List snippets in a zone
    question: Which snippets are defined in my zone?
  - id: deleteZoneSnippetRules
    intent: Clear a zone's snippet rules
    question: Can I remove all snippet rules from a zone?
  - id: listZoneSnippetRules
    intent: List snippet rules in a zone
    question: What snippet rules apply to my zone?
  - id: updateZoneSnippetRules
    intent: Set a zone's snippet rules
    question: How do I replace all snippet rules in a zone?
  - id: deleteZoneSnippet
    intent: Delete a zone snippet
    question: Can I delete a snippet from a zone?
  - id: getZoneSnippet
    intent: Get a zone snippet
    question: What does a particular snippet in my zone contain?
  - id: updateZoneSnippet
    intent: Create or update a zone snippet
    question: How do I add a new snippet to a zone?
  - id: getZoneSnippetContent
    intent: Get a zone snippet's code
    question: What JavaScript code is inside a zone snippet?
  phrasing_ops: 8
  slug: cloudflare-zone-snippets-api
- baseURL: https://api.cloudflare.com
  baseurl_source: declared
  description: The Zone Subscription API from Cloudflare — 2 operation(s) for zone subscription.
  name: Cloudflare Zone Subscription API
  phrasing_intents:
  - id: zone-subscription-delete-zone-subscription
    intent: Delete a zone's subscription
    question: Can I cancel a zone's subscription?
  - id: zone-subscription-zone-subscription-details
    intent: Get a zone's subscription details
    question: What plan and add-ons is a zone currently subscribed to?
  - id: zone-subscription-create-zone-subscription
    intent: Create a zone subscription
    question: How do I subscribe a zone to a plan or add-ons?
  - id: zone-subscription-update-zone-subscription
    intent: Update a zone's subscription plan or add-ons
    question: Can I change the plan on a zone subscription?
  - id: zone-subscription-delete-zone-subscriptions
    intent: Delete a zone's subscriptions (legacy plural)
    question: Is there a plural endpoint for deleting several zone subscriptions at once?
  - id: zone-subscription-create-zone-subscriptions
    intent: Create a zone subscription (legacy plural)
    question: Is there a plural endpoint for creating several zone subscriptions at once?
  - id: zone-subscription-update-zone-subscriptions
    intent: Update a zone's subscriptions (legacy plural)
    question: Is there a plural endpoint for updating several zone subscriptions at once?
  phrasing_ops: 7
  slug: cloudflare-zone-subscription-api
- description: The AI Gateway proxy endpoint accepts requests in each provider's native API format and forwards them through Cloudflare's edge with analytics, caching, retries, rate limiting, fallback, and guardrail
  name: Cloudflare AI Gateway Proxy
  slug: cloudflare-ai-gateway-proxy
- description: Unified REST API launched May 21, 2026 that lets developers call any supported model through a single endpoint instead of formatting requests for each provider individually. Sits alongside the provide
  name: Cloudflare AI Gateway Unified REST API
  slug: cloudflare-ai-gateway-unified-api
- description: Cloudflare-hosted remote MCP server that exposes AI Gateway control-plane operations to MCP-compatible AI agents.
  name: AI Gateway MCP Server
  slug: ai-gateway-mcp
- baseURL: https://gateway.ai.cloudflare.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Gateways API from Cloudflare AI Gateway — 2 operation(s) for gateways.
  name: Cloudflare AI Gateway Gateways API
  phrasing_intents:
  - id: aig-config-list-gateway
    intent: List AI Gateways
    question: Which AI Gateways are configured in my account?
  - id: aig-config-create-gateway
    intent: Create an AI Gateway
    question: How do I create a new AI Gateway with caching and rate limiting?
  - id: aig-config-get-gateway-url
    intent: Get an AI Gateway's endpoint URL
    question: What endpoint URL does my AI Gateway use for a given provider?
  - id: aig-config-delete-gateway
    intent: Delete an AI Gateway
    question: How do I permanently delete an AI Gateway and its stored logs?
  - id: aig-config-fetch-gateway
    intent: Get an AI Gateway's configuration
    question: What caching, rate limiting and authentication settings does my AI Gateway have?
  - id: aig-config-update-gateway
    intent: Update an AI Gateway's settings
    question: How do I change the rate limiting on an existing AI Gateway?
  phrasing_ops: 6
  slug: cloudflare-ai-gateway-gateways-api
- baseURL: https://gateway.ai.cloudflare.com
  baseurl_source: declared
  description: The Logs API from Cloudflare AI Gateway — 1 operation(s) for logs.
  name: Cloudflare AI Gateway Logs API
  phrasing_intents:
  - id: aig-config-delete-gateway-logs
    intent: Delete AI Gateway logs
    question: How do I clear old AI Gateway logs?
  - id: aig-config-list-gateway-logs
    intent: List AI Gateway request and response logs
    question: How do I see the requests and responses my AI Gateway handled?
  - id: aig-config-get-gateway-log-detail
    intent: Get an AI Gateway log entry
    question: What was the full request and response for one AI Gateway log entry?
  - id: aig-config-patch-gateway-log
    intent: Update metadata on an AI Gateway log
    question: How do I add a score or feedback to an AI Gateway log entry?
  - id: aig-config-get-gateway-log-request
    intent: Get the request behind a gateway log entry
    question: What prompt did my AI Gateway actually receive for a log entry?
  - id: aig-config-get-gateway-log-response
    intent: Get the response from a gateway log entry
    question: What did the AI Gateway reply for a log entry?
  phrasing_ops: 6
  slug: cloudflare-ai-gateway-logs-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The abuse-reports_other API from Cloudflare, for abuse-reports_other.
  name: Cloudflare Abuse Reports Other API
  slug: cloudflare-abuse-reports-other-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Access identity provider diagnostics API from Cloudflare, for access identity provider diagnostics.
  name: Cloudflare Access identity provider diagnostics API
  slug: cloudflare-access-identity-provider-diagnostics-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Access user population users API from Cloudflare, for access user population users.
  name: Cloudflare Access user population users API
  slug: cloudflare-access-user-population-users-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The actions API from Cloudflare, for actions.
  name: Cloudflare Actions API
  slug: cloudflare-actions-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The advanced-ddos-protection_other API from Cloudflare, for advanced-ddos-protection_other.
  name: Cloudflare Advanced Ddos Protection Other API
  slug: cloudflare-advanced-ddos-protection-other-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The AI Gateway Model Aliases API from Cloudflare, for ai gateway model aliases.
  name: Cloudflare AI Gateway Model Aliases API
  slug: cloudflare-ai-gateway-model-aliases-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The AI Gateway Policies API from Cloudflare, for ai gateway policies.
  name: Cloudflare AI Gateway Policies API
  slug: cloudflare-ai-gateway-policies-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The AI Gateway Policy Drafts API from Cloudflare, for ai gateway policy drafts.
  name: Cloudflare AI Gateway Policy Drafts API
  slug: cloudflare-ai-gateway-policy-drafts-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The AI Model Catalog API from Cloudflare, for ai model catalog.
  name: Cloudflare AI Model Catalog API
  slug: cloudflare-ai-model-catalog-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The API Versioning API from Cloudflare, for api versioning.
  name: Cloudflare API Versioning API
  slug: cloudflare-api-versioning-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The asset_schemas API from Cloudflare, for asset_schemas.
  name: Cloudflare Asset Schemas API
  slug: cloudflare-asset-schemas-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Cloudflare Images Config API from Cloudflare, for cloudflare images config.
  name: Cloudflare Cloudflare Images Config API
  slug: cloudflare-cloudflare-images-config-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The cloudflare-k2_other API from Cloudflare, for cloudflare-k2_other.
  name: Cloudflare Cloudflare K2 Other API
  slug: cloudflare-cloudflare-k2-other-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The cloudflare-pipelines_other API from Cloudflare, for cloudflare-pipelines_other.
  name: Cloudflare Cloudflare Pipelines Other API
  slug: cloudflare-cloudflare-pipelines-other-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Cloudflare Tunnel Hostname API from Cloudflare, for cloudflare tunnel hostname.
  name: Cloudflare Cloudflare Tunnel Hostname API
  slug: cloudflare-cloudflare-tunnel-hostname-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Basic Auth Credentials API from Cloudflare, for cws basic auth credentials.
  name: Cloudflare CWS Basic Auth Credentials API
  slug: cloudflare-cws-basic-auth-credentials-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Categories API from Cloudflare, for cws categories.
  name: Cloudflare CWS Categories API
  slug: cloudflare-cws-categories-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Deployments API from Cloudflare, for cws deployments.
  name: Cloudflare CWS Deployments API
  slug: cloudflare-cws-deployments-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Domain ACLs API from Cloudflare, for cws domain acls.
  name: Cloudflare CWS Domain ACLs API
  slug: cloudflare-cws-domain-acls-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Filter Schema API from Cloudflare, for cws filter schema.
  name: Cloudflare CWS Filter Schema API
  slug: cloudflare-cws-filter-schema-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Policies API from Cloudflare, for cws policies.
  name: Cloudflare CWS Policies API
  slug: cloudflare-cws-policies-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Policy Sets API from Cloudflare, for cws policy sets.
  name: Cloudflare CWS Policy Sets API
  slug: cloudflare-cws-policy-sets-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Rego Metadata API from Cloudflare, for cws rego metadata.
  name: Cloudflare CWS Rego Metadata API
  slug: cloudflare-cws-rego-metadata-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Rego Modules API from Cloudflare, for cws rego modules.
  name: Cloudflare CWS Rego Modules API
  slug: cloudflare-cws-rego-modules-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Tenant Structures API from Cloudflare, for cws tenant structures.
  name: Cloudflare CWS Tenant Structures API
  slug: cloudflare-cws-tenant-structures-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The CWS Workloads API from Cloudflare, for cws workloads.
  name: Cloudflare CWS Workloads API
  slug: cloudflare-cws-workloads-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Decision Models API from Cloudflare, for decision models.
  name: Cloudflare Decision Models API
  slug: cloudflare-decision-models-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The DEX Notifications API from Cloudflare, for dex notifications.
  name: Cloudflare DEX Notifications API
  slug: cloudflare-dex-notifications-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The DLP Validators API from Cloudflare, for dlp validators.
  name: Cloudflare DLP Validators API
  slug: cloudflare-dlp-validators-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Dns API from Cloudflare, for dns.
  name: Cloudflare Dns API
  slug: cloudflare-dns-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The OHTTP Gateway API from Cloudflare, for ohttp gateway.
  name: Cloudflare OHTTP Gateway API
  slug: cloudflare-ohttp-gateway-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Organization Policies API from Cloudflare, for organization policies.
  name: Cloudflare Organization Policies API
  slug: cloudflare-organization-policies-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Pages Deploy Hooks API from Cloudflare, for pages deploy hooks.
  name: Cloudflare Pages Deploy Hooks API
  slug: cloudflare-pages-deploy-hooks-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Payload logging keys for a zone API from Cloudflare, for payload logging keys for a zone.
  name: Cloudflare Payload logging keys for a zone API
  slug: cloudflare-payload-logging-keys-for-a-zone-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Payload logging keys for an account API from Cloudflare, for payload logging keys for an account.
  name: Cloudflare Payload logging keys for an account API
  slug: cloudflare-payload-logging-keys-for-an-account-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Posture API from Cloudflare, for posture.
  name: Cloudflare Posture API
  slug: cloudflare-posture-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The ppu_billing API from Cloudflare, for ppu_billing.
  name: Cloudflare Ppu Billing API
  slug: cloudflare-ppu-billing-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The ppu_deals API from Cloudflare, for ppu_deals.
  name: Cloudflare Ppu Deals API
  slug: cloudflare-ppu-deals-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The ppu_enabled_publishers API from Cloudflare, for ppu_enabled_publishers.
  name: Cloudflare Ppu Enabled Publishers API
  slug: cloudflare-ppu-enabled-publishers-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Radar CVEs API from Cloudflare, for radar cves.
  name: Cloudflare Radar CVEs API
  slug: cloudflare-radar-cves-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Radar Zero Wire API from Cloudflare, for radar zero wire.
  name: Cloudflare Radar Zero Wire API
  slug: cloudflare-radar-zero-wire-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Snapshots API from Cloudflare, for snapshots.
  name: Cloudflare Snapshots API
  slug: cloudflare-snapshots-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Spend Policies API from Cloudflare, for spend policies.
  name: Cloudflare Spend Policies API
  slug: cloudflare-spend-policies-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The stream_other API from Cloudflare, for stream_other.
  name: Cloudflare Stream Other API
  slug: cloudflare-stream-other-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The teams-devices_other API from Cloudflare, for teams-devices_other.
  name: Cloudflare Teams Devices Other API
  slug: cloudflare-teams-devices-other-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Threat Intelligence API from Cloudflare, for threat intelligence.
  name: Cloudflare Threat Intelligence API
  slug: cloudflare-threat-intelligence-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Tokens API from Cloudflare, for tokens.
  name: Cloudflare Tokens API
  slug: cloudflare-tokens-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Wallets API from Cloudflare, for wallets.
  name: Cloudflare Wallets API
  slug: cloudflare-wallets-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Watermarks API from Cloudflare, for watermarks.
  name: Cloudflare Watermarks API
  slug: cloudflare-watermarks-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Worker Profiling API from Cloudflare, for worker profiling.
  name: Cloudflare Worker Profiling API
  slug: cloudflare-worker-profiling-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Workers AI Anthropic Compatible API from Cloudflare, for workers ai anthropic compatible.
  name: Cloudflare Workers AI Anthropic Compatible API
  slug: cloudflare-workers-ai-anthropic-compatible-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Workers AI OpenAI Compatible API from Cloudflare, for workers ai openai compatible.
  name: Cloudflare Workers AI OpenAI Compatible API
  slug: cloudflare-workers-ai-openai-compatible-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Zero Trust Account Region API from Cloudflare, for zero trust account region.
  name: Cloudflare Zero Trust Account Region API
  slug: cloudflare-zero-trust-account-region-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Zero Trust Gateway profiles API from Cloudflare, for zero trust gateway profiles.
  name: Cloudflare Zero Trust Gateway profiles API
  slug: cloudflare-zero-trust-gateway-profiles-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: List and manage individual Durable Object instances within a namespace.
  name: Cloudflare Objects API
  phrasing_intents:
  - id: listDurableObjects
    intent: List Durable Objects in a namespace
    question: Which Durable Objects exist inside one of my namespaces?
  - id: listR2Objects
    intent: List objects in an R2 bucket
    question: What files are stored in my R2 bucket?
  phrasing_ops: 2
  slug: cloudflare-objects-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Organization Members API from Cloudflare, for organization members.
  name: Cloudflare Organization Members API
  phrasing_intents:
  - id: Members_list
    intent: List members of an organization
    question: Who are the members of my Cloudflare organization?
  - id: Members_create
    intent: Add a member to an organization
    question: How do I invite a new person to my organization?
  - id: Members_delete
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: Members_retrieve
    intent: Get an organization membership
    question: What role and status does a specific member have in my organization?
  - id: Members_batchCreate
    intent: Invite many members to an organization at once
    question: Can I invite a whole team to my organization in one request?
  phrasing_ops: 5
  slug: cloudflare-organization-members-api
- description: 'Free bioinformatics API and remote MCP server: tools for cloning, primers, CRISPR, qPCR, sequencing, alignment, variants, proteomics and cheminformatics. No key, no account. OpenAPI: https://cadett.ve'
  listing_surface: platform-site
  name: Cadet by Project Melad
  provenance: marketplace-listing
  publisher: Project Melad
  slug: project-melad-cadet
- description: '12 unofficial REST APIs on US deadline and compliance rules, each with an OpenAPI 3.1 file and a remote MCP server: Texas statutory deadlines, court calendar, sales tax nexus, state privacy law, paid '
  listing_surface: platform-site
  name: SimpleLedger APIs
  provenance: marketplace-listing
  publisher: SimpleLedger
  slug: simpleledger
- description: 'API that converts perpetual futures funding rates from Gate, dYdX, OKX and Hyperliquid, which settle at different intervals, into comparable hourly rates. Free preview endpoint, with API keys paid in '
  listing_surface: platform-site
  name: CarryNorm
  provenance: marketplace-listing
  publisher: CarryNorm
  slug: carrynorm
- description: 'Pay-per-call APIs for AI agents, settled with x402: Agent Live Oracle for live domain, IP, DeFi and sanctions data, Agent Attest Notary for timestamping and verification, x402 Agent Gate for security '
  listing_surface: platform-site
  name: Shipvet Labs
  provenance: marketplace-listing
  publisher: Shipvet Labs
  slug: shipvet-labs-shipvet-hub
- description: Pay-per-call crypto and web data API for AI agents, paid per request over x402 in USDC on Base with no signup or API key. Covers token prices, wallet balances, gas fees, NFT metadata, crypto news, wea
  listing_surface: platform-site
  name: Beggar Bot Agent Utilities
  provenance: marketplace-listing
  publisher: Beggar Bot
  slug: beggar-bot-beggar-bot-demand
arazzos:
- description: Create a zone IP access rule, list the rules, then remove it.
  name: Cloudflare Block IP Access Rule
  slug: cloudflare-block-ip-access-rule-workflow
- description: Read the current SSL mode, change it, then read it back to confirm.
  name: Cloudflare Configure SSL Mode
  slug: cloudflare-configure-ssl-mode-workflow
- description: Create a zone, trigger an activation check, and poll its status.
  name: Cloudflare Create and Activate Zone
  slug: cloudflare-create-and-activate-zone-workflow
- description: Create a DNS record in a zone and read it back to confirm it was stored.
  name: Cloudflare Create DNS Record and Verify
  slug: cloudflare-create-dns-record-and-verify-workflow
- description: Create a filter expression, attach a firewall rule to it, then list the rules.
  name: Cloudflare Create Firewall Rule
  slug: cloudflare-create-firewall-rule-workflow
- description: Create a zone load balancer over existing pools and read it back.
  name: Cloudflare Create Load Balancer
  slug: cloudflare-create-load-balancer-workflow
- description: Create a page rule for a URL pattern and read it back to confirm it.
  name: Cloudflare Create Page Rule
  slug: cloudflare-create-page-rule-workflow
- description: Create a custom zone ruleset, append a rule, then read it back.
  name: Cloudflare Create Ruleset with Rule
  slug: cloudflare-create-ruleset-with-rule-workflow
- description: Create a URI-based WAF override, read it back, then list the overrides.
  name: Cloudflare Create WAF Override
  slug: cloudflare-create-waf-override-workflow
- description: Create a Worker, bind a zone route to it, then list the zone routes.
  name: Cloudflare Deploy Worker Route
  slug: cloudflare-deploy-worker-route-workflow
- description: Toggle Universal SSL for a zone, read the setting, then check verification.
  name: Cloudflare Enable Universal SSL
  slug: cloudflare-enable-universal-ssl-workflow
- description: Create a zone, add a root DNS record, then read the zone details back.
  name: Cloudflare Provision Zone with DNS
  slug: cloudflare-provision-zone-with-dns-workflow
- description: Confirm a zone is active, then purge its cache by files or entirely.
  name: Cloudflare Purge Cache
  slug: cloudflare-purge-cache-workflow
- description: Create a page rule, fully replace its configuration, then read it back.
  name: Cloudflare Replace Page Rule
  slug: cloudflare-replace-page-rule-workflow
- description: Create a DNS record, update its content, then delete it.
  name: Cloudflare Rotate DNS Record
  slug: cloudflare-rotate-dns-record-workflow
- description: Create a load balancer, update its pools, then delete it.
  name: Cloudflare Rotate Load Balancer
  slug: cloudflare-rotate-load-balancer-workflow
- description: Create a page rule, edit its action, then delete it.
  name: Cloudflare Rotate Page Rule
  slug: cloudflare-rotate-page-rule-workflow
- description: Create a Worker route, update its pattern, then delete it.
  name: Cloudflare Rotate Worker Route
  slug: cloudflare-rotate-worker-route-workflow
- description: Create a Worker, read it back, then delete it.
  name: Cloudflare Rotate Worker
  slug: cloudflare-rotate-worker-workflow
- description: Read the zone WAF setting, change it, then read it back to confirm.
  name: Cloudflare Toggle WAF Setting
  slug: cloudflare-toggle-waf-setting-workflow
- description: Read a phase entrypoint ruleset, then replace its rules in one update.
  name: Cloudflare Update Entrypoint Ruleset
  slug: cloudflare-update-entrypoint-ruleset-workflow
- description: Upload a custom SSL certificate, read it back, then remove it.
  name: Cloudflare Upload Custom SSL Certificate
  slug: cloudflare-upload-custom-ssl-certificate-workflow
- description: Find a DNS record by name and update it if present, otherwise create it.
  name: Cloudflare Upsert DNS Record
  slug: cloudflare-upsert-dns-record-workflow
artifact_total: 1327
asyncapis:
- description: Cloudflare Notifications sends webhook events to configured endpoints when various alerts fire across your account. Webhooks deliver JSON payloads for events including DDoS attacks, SSL certificate ex
  name: Cloudflare Notifications Webhooks
  slug: cloudflare-notifications-webhooks-asyncapi
- description: Cloudflare Stream sends webhook notifications when videos finish processing and are ready to stream, or when a video enters an error state. Webhooks can also be configured for live streaming events. C
  name: Cloudflare Stream Webhooks
  slug: cloudflare-stream-webhooks-asyncapi
collections:
- collection_type: postman
  name: Cloudflare accounts/
  slug: postman-cloudflare-accounts--openapi-original
- collection_type: postman
  name: Cloudflare AI Gateway API
  slug: postman-cloudflare-ai-gateway
- collection_type: postman
  name: Cloudflare certificates/
  slug: postman-cloudflare-certificates--openapi-original
- collection_type: postman
  name: Cloudflare D1 API
  slug: postman-cloudflare-d1
- collection_type: postman
  name: Cloudflare DNS API
  slug: postman-cloudflare-dns
- collection_type: postman
  name: Cloudflare Durable Objects API
  slug: postman-cloudflare-durable-objects
- collection_type: postman
  name: Cloudflare Hyperdrive API
  slug: postman-cloudflare-hyperdrive
- collection_type: postman
  name: Cloudflare Images API
  slug: postman-cloudflare-images
- collection_type: postman
  name: Cloudflare ips/
  slug: postman-cloudflare-ips--openapi-original
- collection_type: postman
  name: Cloudflare KV API
  slug: postman-cloudflare-kv
- collection_type: postman
  name: Cloudflare Logpush API
  slug: postman-cloudflare-logpush
- collection_type: postman
  name: Cloudflare memberships/
  slug: postman-cloudflare-memberships--openapi-original
- collection_type: postman
  name: Cloudflare API
  slug: postman-cloudflare-openapi-original
- collection_type: postman
  name: Cloudflare Pages API
  slug: postman-cloudflare-pages
- collection_type: postman
  name: Cloudflare Queues API
  slug: postman-cloudflare-queues
- collection_type: postman
  name: Cloudflare R2 API
  slug: postman-cloudflare-r2
- collection_type: postman
  name: Cloudflare radar/
  slug: postman-cloudflare-radar--openapi-original
- collection_type: postman
  name: Cloudflare Stream API
  slug: postman-cloudflare-stream
- collection_type: postman
  name: Cloudflare Turnstile API
  slug: postman-cloudflare-turnstile
- collection_type: postman
  name: Cloudflare user/
  slug: postman-cloudflare-user--openapi-original
- collection_type: postman
  name: Cloudflare Vectorize API
  slug: postman-cloudflare-vectorize
- collection_type: postman
  name: Cloudflare Workers AI API
  slug: postman-cloudflare-workers-ai
- collection_type: postman
  name: Cloudflare Workers API
  slug: postman-cloudflare-workers
- collection_type: postman
  name: Cloudflare zones/
  slug: postman-cloudflare-zones--openapi-original
- collection_type: open
  name: Cloudflare / Accounts API
  slug: open-cloudflare-accounts-api
- collection_type: open
  name: Cloudflare AI Gateway API
  slug: open-cloudflare-ai-gateway
- collection_type: open
  name: Cloudflare / Accounts AI Inference API
  slug: open-cloudflare-ai-inference-api
- collection_type: open
  name: Cloudflare / Accounts Buckets API
  slug: open-cloudflare-buckets-api
- collection_type: open
  name: Cloudflare / Accounts Bulk Operations API
  slug: open-cloudflare-bulk-operations-api
- collection_type: open
  name: Cloudflare / Accounts Certificates API
  slug: open-cloudflare-certificates-api
- collection_type: open
  name: Cloudflare / Accounts Configuration API
  slug: open-cloudflare-configuration-api
- collection_type: open
  name: Cloudflare / Accounts Configurations API
  slug: open-cloudflare-configurations-api
- collection_type: open
  name: Cloudflare / Accounts Consumers API
  slug: open-cloudflare-consumers-api
- collection_type: open
  name: Cloudflare D1 API
  slug: open-cloudflare-d1
- collection_type: open
  name: Cloudflare / Accounts Databases API
  slug: open-cloudflare-databases-api
- collection_type: open
  name: Cloudflare / Accounts Datasets API
  slug: open-cloudflare-datasets-api
- collection_type: open
  name: Cloudflare / Accounts Deployments API
  slug: open-cloudflare-deployments-api
- collection_type: open
  name: Cloudflare / Accounts Direct Uploads API
  slug: open-cloudflare-direct-uploads-api
- collection_type: open
  name: Cloudflare / Accounts DNS Analytics API
  slug: open-cloudflare-dns-analytics-api
- collection_type: open
  name: Cloudflare / Accounts DNS Batch Operations API
  slug: open-cloudflare-dns-batch-operations-api
- collection_type: open
  name: Cloudflare / Accounts DNS Record Import/Export API
  slug: open-cloudflare-dns-record-import-export-api
- collection_type: open
  name: Cloudflare / Accounts DNS Record Scanning API
  slug: open-cloudflare-dns-record-scanning-api
- collection_type: open
  name: Cloudflare / Accounts DNS Records API
  slug: open-cloudflare-dns-records-api
- collection_type: open
  name: Cloudflare DNS API
  slug: open-cloudflare-dns
- collection_type: open
  name: Cloudflare / Accounts DNSSEC API
  slug: open-cloudflare-dnssec-api
- collection_type: open
  name: Cloudflare / Accounts Domains API
  slug: open-cloudflare-domains-api
- collection_type: open
  name: Cloudflare Durable Objects API
  slug: open-cloudflare-durable-objects
- collection_type: open
  name: Cloudflare / Accounts Gateways API
  slug: open-cloudflare-gateways-api
- collection_type: open
  name: Cloudflare Hyperdrive API
  slug: open-cloudflare-hyperdrive
- collection_type: open
  name: Cloudflare / Accounts Images API
  slug: open-cloudflare-images-api
- collection_type: open
  name: Cloudflare Images API
  slug: open-cloudflare-images
- collection_type: open
  name: Cloudflare / Accounts Import/Export API
  slug: open-cloudflare-import-export-api
- collection_type: open
  name: Cloudflare / Accounts Indexes API
  slug: open-cloudflare-indexes-api
- collection_type: open
  name: Cloudflare / Accounts Ips API
  slug: open-cloudflare-ips-api
- collection_type: open
  name: Cloudflare / Accounts Key-Value Pairs API
  slug: open-cloudflare-key-value-pairs-api
- collection_type: open
  name: Cloudflare / Accounts Keys API
  slug: open-cloudflare-keys-api
- collection_type: open
  name: Cloudflare KV API
  slug: open-cloudflare-kv
- collection_type: open
  name: Cloudflare / Accounts Live Inputs API
  slug: open-cloudflare-live-inputs-api
- collection_type: open
  name: Cloudflare / Accounts Logpush Jobs API
  slug: open-cloudflare-logpush-jobs-api
- collection_type: open
  name: Cloudflare Logpush API
  slug: open-cloudflare-logpush
- collection_type: open
  name: Cloudflare / Accounts Logs API
  slug: open-cloudflare-logs-api
- collection_type: open
  name: Cloudflare / Accounts Memberships API
  slug: open-cloudflare-memberships-api
- collection_type: open
  name: Cloudflare / Accounts Messages API
  slug: open-cloudflare-messages-api
- collection_type: open
  name: Cloudflare / Accounts Metadata API
  slug: open-cloudflare-metadata-api
- collection_type: open
  name: Cloudflare / Accounts Namespaces API
  slug: open-cloudflare-namespaces-api
- collection_type: open
  name: Cloudflare / Accounts Objects API
  slug: open-cloudflare-objects-api
- collection_type: open
  name: Cloudflare / Accounts OpenAI Compatible API
  slug: open-cloudflare-openai-compatible-api
- collection_type: open
  name: Cloudflare / Accounts Organizations API
  slug: open-cloudflare-organizations-api
- collection_type: open
  name: Cloudflare / Accounts Ownership API
  slug: open-cloudflare-ownership-api
- collection_type: open
  name: Cloudflare Pages API
  slug: open-cloudflare-pages
- collection_type: open
  name: Cloudflare / Accounts Projects API
  slug: open-cloudflare-projects-api
- collection_type: open
  name: Cloudflare / Accounts Purge API
  slug: open-cloudflare-purge-api
- collection_type: open
  name: Cloudflare / Accounts Queries API
  slug: open-cloudflare-queries-api
- collection_type: open
  name: Cloudflare / Accounts Queues API
  slug: open-cloudflare-queues-api
- collection_type: open
  name: Cloudflare Queues API
  slug: open-cloudflare-queues
- collection_type: open
  name: Cloudflare R2 API
  slug: open-cloudflare-r2
- collection_type: open
  name: Cloudflare / Accounts Radar API
  slug: open-cloudflare-radar-api
- collection_type: open
  name: Cloudflare / Accounts Routes API
  slug: open-cloudflare-routes-api
- collection_type: open
  name: Cloudflare / Accounts Scripts API
  slug: open-cloudflare-scripts-api
- collection_type: open
  name: Cloudflare / Accounts Secrets API
  slug: open-cloudflare-secrets-api
- collection_type: open
  name: Cloudflare / Accounts Signing Keys API
  slug: open-cloudflare-signing-keys-api
- collection_type: open
  name: Cloudflare Stream API
  slug: open-cloudflare-stream
- collection_type: open
  name: Cloudflare / Accounts Time Travel API
  slug: open-cloudflare-time-travel-api
- collection_type: open
  name: Cloudflare Turnstile API
  slug: open-cloudflare-turnstile
- collection_type: open
  name: Cloudflare / Accounts User API
  slug: open-cloudflare-user-api
- collection_type: open
  name: Cloudflare / Accounts Variants API
  slug: open-cloudflare-variants-api
- collection_type: open
  name: Cloudflare Vectorize API
  slug: open-cloudflare-vectorize
- collection_type: open
  name: Cloudflare / Accounts Vectors API
  slug: open-cloudflare-vectors-api
- collection_type: open
  name: Cloudflare / Accounts Verification API
  slug: open-cloudflare-verification-api
- collection_type: open
  name: Cloudflare / Accounts Versions API
  slug: open-cloudflare-versions-api
- collection_type: open
  name: Cloudflare / Accounts Videos API
  slug: open-cloudflare-videos-api
- collection_type: open
  name: Cloudflare / Accounts Webhooks API
  slug: open-cloudflare-webhooks-api
- collection_type: open
  name: Cloudflare / Accounts Widgets API
  slug: open-cloudflare-widgets-api
- collection_type: open
  name: Cloudflare Workers AI API
  slug: open-cloudflare-workers-ai
- collection_type: open
  name: Cloudflare / Accounts Workers API
  slug: open-cloudflare-workers-api
- collection_type: open
  name: Cloudflare Workers API
  slug: open-cloudflare-workers
- collection_type: open
  name: Cloudflare / Accounts Zones API
  slug: open-cloudflare-zones-api
common:
- group: build
  href: https://artifacts.apis.io/cloudflare/cli/cloudflare-cli.yml
  title: ''
  type: CLI
  url: cli/cloudflare-cli.yml
- group: operate
  href: https://artifacts.apis.io/cloudflare/changelog/cloudflare-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudflare-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare/scopes/cloudflare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudflare-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.cloudflare.com/fundamentals/api/reference/deprecations/
- group: design
  href: https://artifacts.apis.io/cloudflare/lifecycle/cloudflare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudflare-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/cloudflare/overlays/cloudflare-access-application-scoped-policies-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudflare-access-application-scoped-policies-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cloudflare/mcp/cloudflare-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cloudflare-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/cloudflare/integrations/cloudflare-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cloudflare-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare/finops/cloudflare-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudflare-finops.yml
- group: operate
  href: https://artifacts.apis.io/cloudflare/rate-limits/cloudflare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudflare-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/rules/cloudflare-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudflare-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/rules/cloudflare-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudflare-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/rules/cloudflare-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudflare-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/rules/cloudflare-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudflare-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-workers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-workers-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-workers-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-workers-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-vectorize-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-vectorize-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-turnstile-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-turnstile-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-stream-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-stream-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-r2-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-r2-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-queues-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-queues-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-pages-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-pages-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-logpush-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-logpush-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-kv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-kv-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-images-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-images-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-hyperdrive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-hyperdrive-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-durable-objects-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-durable-objects-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-dns-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-dns-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-d1-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-d1-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-ai-gateway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-ai-gateway-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudflare/vocabulary/cloudflare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudflare-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudflare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/asyncapi/cloudflare-stream-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudflare-stream-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/asyncapi/cloudflare-notifications-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudflare-notifications-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/data-model/cloudflare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudflare-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/conventions/cloudflare-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloudflare-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/conventions/cloudflare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudflare-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/errors/cloudflare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudflare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/conformance/cloudflare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudflare-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudflare/llms/cloudflare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudflare-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudflare/well-known/cloudflare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudflare-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudflare/hosts/cloudflare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudflare-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudflare/vendors/cloudflare-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cloudflare-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudflare/packages/cloudflare-packages.yml
  title: ''
  type: Packages
  url: packages/cloudflare-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://dash.cloudflare.com/sign-up
- group: auth
  title: ''
  type: Security
  url: https://blog.cloudflare.com/tag/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cloudflare.com/press/
- group: other
  href: https://artifacts.apis.io/cloudflare/vendor-facets/cloudflare-vendor-facets.yml
  title: ''
  type: X-VendorFacets
  url: vendor-facets/cloudflare-vendor-facets.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare/plans/cloudflare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudflare-plans-pricing.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cloudflare.com/api/
- group: other
  title: ''
  type: Canonical
  url: https://github.com/api-evangelist/cloudflare
- group: company
  title: ''
  type: Website
  url: https://www.cloudflare.com/
- group: other
  href: https://artifacts.apis.io/cloudflare/capabilities/cloudflare-capability-edges.yml
  title: Cloudflare Business Capability Map
  type: X-CapabilityMap
  url: capabilities/cloudflare-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudflare/a2a/cloudflare-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/cloudflare-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cloudflare/agentic-access/cloudflare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudflare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare/security/cloudflare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudflare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare/security/cloudflare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudflare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare/authentication/cloudflare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudflare-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/skills
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cloudflare/overview
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-block-ip-access-rule-workflow.yml
  title: Cloudflare Block IP Access Rule
  type: Arazzo
  url: arazzo/cloudflare-block-ip-access-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-configure-ssl-mode-workflow.yml
  title: Cloudflare Configure SSL Mode
  type: Arazzo
  url: arazzo/cloudflare-configure-ssl-mode-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-create-and-activate-zone-workflow.yml
  title: Cloudflare Create and Activate Zone
  type: Arazzo
  url: arazzo/cloudflare-create-and-activate-zone-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-create-dns-record-and-verify-workflow.yml
  title: Cloudflare Create DNS Record and Verify
  type: Arazzo
  url: arazzo/cloudflare-create-dns-record-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-create-firewall-rule-workflow.yml
  title: Cloudflare Create Firewall Rule
  type: Arazzo
  url: arazzo/cloudflare-create-firewall-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-create-load-balancer-workflow.yml
  title: Cloudflare Create Load Balancer
  type: Arazzo
  url: arazzo/cloudflare-create-load-balancer-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-create-page-rule-workflow.yml
  title: Cloudflare Create Page Rule
  type: Arazzo
  url: arazzo/cloudflare-create-page-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-create-ruleset-with-rule-workflow.yml
  title: Cloudflare Create Ruleset with Rule
  type: Arazzo
  url: arazzo/cloudflare-create-ruleset-with-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-create-waf-override-workflow.yml
  title: Cloudflare Create WAF Override
  type: Arazzo
  url: arazzo/cloudflare-create-waf-override-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-deploy-worker-route-workflow.yml
  title: Cloudflare Deploy Worker Route
  type: Arazzo
  url: arazzo/cloudflare-deploy-worker-route-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-enable-universal-ssl-workflow.yml
  title: Cloudflare Enable Universal SSL
  type: Arazzo
  url: arazzo/cloudflare-enable-universal-ssl-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-provision-zone-with-dns-workflow.yml
  title: Cloudflare Provision Zone with DNS
  type: Arazzo
  url: arazzo/cloudflare-provision-zone-with-dns-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-purge-cache-workflow.yml
  title: Cloudflare Purge Cache
  type: Arazzo
  url: arazzo/cloudflare-purge-cache-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-replace-page-rule-workflow.yml
  title: Cloudflare Replace Page Rule
  type: Arazzo
  url: arazzo/cloudflare-replace-page-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-rotate-dns-record-workflow.yml
  title: Cloudflare Rotate DNS Record
  type: Arazzo
  url: arazzo/cloudflare-rotate-dns-record-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-rotate-load-balancer-workflow.yml
  title: Cloudflare Rotate Load Balancer
  type: Arazzo
  url: arazzo/cloudflare-rotate-load-balancer-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-rotate-page-rule-workflow.yml
  title: Cloudflare Rotate Page Rule
  type: Arazzo
  url: arazzo/cloudflare-rotate-page-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-rotate-worker-route-workflow.yml
  title: Cloudflare Rotate Worker Route
  type: Arazzo
  url: arazzo/cloudflare-rotate-worker-route-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-rotate-worker-workflow.yml
  title: Cloudflare Rotate Worker
  type: Arazzo
  url: arazzo/cloudflare-rotate-worker-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-toggle-waf-setting-workflow.yml
  title: Cloudflare Toggle WAF Setting
  type: Arazzo
  url: arazzo/cloudflare-toggle-waf-setting-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-update-entrypoint-ruleset-workflow.yml
  title: Cloudflare Update Entrypoint Ruleset
  type: Arazzo
  url: arazzo/cloudflare-update-entrypoint-ruleset-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-upload-custom-ssl-certificate-workflow.yml
  title: Cloudflare Upload Custom SSL Certificate
  type: Arazzo
  url: arazzo/cloudflare-upload-custom-ssl-certificate-workflow.yml
- group: design
  href: https://artifacts.apis.io/cloudflare/arazzo/cloudflare-upsert-dns-record-workflow.yml
  title: Cloudflare Upsert DNS Record
  type: Arazzo
  url: arazzo/cloudflare-upsert-dns-record-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudflare
- group: design
  href: https://artifacts.apis.io/cloudflare/json-ld/cloudflare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudflare-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cloudflare/json-schema/cloudflare-dns-record-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudflare-dns-record-schema.json
- group: docs
  href: https://artifacts.apis.io/cloudflare/json-schema/cloudflare-zone-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudflare-zone-schema.json
- group: docs
  href: https://artifacts.apis.io/cloudflare/json-schema/cloudflare-worker-script-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudflare-worker-script-schema.json
- group: docs
  href: https://artifacts.apis.io/cloudflare/json-schema/cloudflare-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudflare-account-schema.json
- group: docs
  href: https://artifacts.apis.io/cloudflare/json-schema/cloudflare-notification-webhook-payload-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudflare-notification-webhook-payload-schema.json
- group: docs
  href: https://artifacts.apis.io/cloudflare/json-schema/cloudflare-r2-bucket-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudflare-r2-bucket-schema.json
- group: docs
  href: https://artifacts.apis.io/cloudflare/json-schema/cloudflare-d1-database-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudflare-d1-database-schema.json
- group: start
  title: ''
  type: Portal
  url: https://developers.cloudflare.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cloudflare.com/fundamentals/get-started/
- group: company
  title: ''
  type: Blog
  url: https://blog.cloudflare.com/
- group: start
  title: ''
  type: Signup
  url: https://dash.cloudflare.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://dash.cloudflare.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudflare.com/plans/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.cloudflare.com/fundamentals/api/get-started/create-token/
- group: build
  title: ''
  type: SDKs
  url: https://developers.cloudflare.com/fundamentals/api/reference/sdks/
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.cloudflare.com/fundamentals/api/reference/limits/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.cloudflare.com/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cloudflarestatus.com/
- group: start
  title: ''
  type: Portal
  url: https://www.cloudflare.com/
- group: start
  title: ''
  type: Console
  url: https://dash.cloudflare.com/
- group: operate
  title: ''
  type: Support
  url: https://support.cloudflare.com/
- group: operate
  title: ''
  type: Support
  url: https://community.cloudflare.com/
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/cloudflaredev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudflare
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cloudflare/api-schemas
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.cloudflare.com/trust-hub/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudflare.com/privacypolicy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudflare.com/terms/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudflare.com/directory/
- group: other
  title: ''
  type: X
  url: https://x.com/CloudflareDev
- group: build
  title: Terraform Provider
  type: SDKs
  url: https://developers.cloudflare.com/terraform/
- group: build
  title: Pulumi Provider
  type: SDKs
  url: https://developers.cloudflare.com/pulumi/
- group: build
  title: ''
  type: CLI
  url: https://developers.cloudflare.com/workers/wrangler/
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/cloudflare/cloudflare-python
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/cloudflare/cloudflare-go
- group: build
  title: TypeScript SDK (Stainless-generated)
  type: SDKs
  url: https://github.com/cloudflare/cloudflare-typescript
- group: build
  title: Node.js SDK (npm)
  type: SDKs
  url: https://www.npmjs.com/package/cloudflare
- group: build
  title: Python SDK (PyPI)
  type: SDKs
  url: https://pypi.org/project/cloudflare/
- group: build
  title: Agents SDK (npm:agents)
  type: SDKs
  url: https://github.com/cloudflare/agents
- group: build
  title: Agents SDK (npm)
  type: SDKs
  url: https://www.npmjs.com/package/agents
- group: build
  title: workers-sdk (Wrangler CLI monorepo)
  type: GitHubRepository
  url: https://github.com/cloudflare/workers-sdk
- group: build
  title: workerd (Workers runtime)
  type: GitHubRepository
  url: https://github.com/cloudflare/workerd
- group: build
  title: workers-rs (Rust on Workers)
  type: GitHubRepository
  url: https://github.com/cloudflare/workers-rs
- group: build
  title: quiche (QUIC / HTTP3)
  type: GitHubRepository
  url: https://github.com/cloudflare/quiche
- group: build
  title: cloudflared (Tunnel client)
  type: GitHubRepository
  url: https://github.com/cloudflare/cloudflared
- group: other
  title: Cloudflare Blog RSS
  type: RSS
  url: https://blog.cloudflare.com/rss/
- group: other
  title: Developer Changelog RSS
  type: RSS
  url: https://developers.cloudflare.com/changelog/rss/index.xml
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://developers.cloudflare.com/learning-paths/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudflare.com/products/
- group: build
  title: ''
  type: Integrations
  url: https://developers.cloudflare.com/fundamentals/reference/partners/
- group: agent
  title: MCP Server (monorepo)
  type: MCPServer
  url: https://github.com/cloudflare/mcp-server-cloudflare
- group: agent
  title: Observability MCP
  type: MCPServer
  url: https://observability.mcp.cloudflare.com/mcp
- group: agent
  title: Workers Bindings MCP
  type: MCPServer
  url: https://bindings.mcp.cloudflare.com/mcp
- group: agent
  title: Workers Builds MCP
  type: MCPServer
  url: https://builds.mcp.cloudflare.com/mcp
- group: agent
  title: Radar MCP
  type: MCPServer
  url: https://radar.mcp.cloudflare.com/mcp
- group: agent
  title: DNS Analytics MCP
  type: MCPServer
  url: https://dns-analytics.mcp.cloudflare.com/mcp
- group: agent
  title: AI Gateway MCP
  type: MCPServer
  url: https://ai-gateway.mcp.cloudflare.com/mcp
- group: agent
  title: Browser Rendering MCP
  type: MCPServer
  url: https://browser.mcp.cloudflare.com/mcp
- group: agent
  title: Logpush MCP
  type: MCPServer
  url: https://logpush.mcp.cloudflare.com/mcp
- group: agent
  title: GraphQL MCP
  type: MCPServer
  url: https://graphql.mcp.cloudflare.com/mcp
- group: agent
  title: CASB MCP
  type: MCPServer
  url: https://casb.mcp.cloudflare.com/mcp
- group: agent
  title: Container Sandbox MCP
  type: MCPServer
  url: https://containers.mcp.cloudflare.com/mcp
- group: agent
  title: Audit Logs MCP
  type: MCPServer
  url: https://auditlogs.mcp.cloudflare.com/mcp
- group: agent
  title: DEM MCP
  type: MCPServer
  url: https://dex.mcp.cloudflare.com/mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.cloudflare.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloudflare/terms/cloudflare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudflare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudflare/privacy/cloudflare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudflare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudflare/eligibility/cloudflare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudflare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudflare/ai-preferences/cloudflare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudflare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare/data-license/cloudflare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudflare-data-license.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.cloudflare.com/ai-gateway/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudflare.com/ai-gateway/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cloudflare.com/ai-gateway/usage/providers/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/security-audit-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/moltworker
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/vibesdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/kitesurf
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/cloudflare-os
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/computer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/vinext
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/nimbus
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/artifact-fs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudflare/polystella
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cloudflare.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.cloudflare.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.cloudflare.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cloudflare.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cloudflare.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.cloudflare.com/.well-known/agent-skills/index.json
created: '2024-04-14'
description: Cloudflare is a connectivity cloud company whose global network makes everything connected to the Internet secure, private, fast, and reliable. It offers CDN, DNS, DDoS protection, WAF, and Zero Trust (Cloudflare One) security services alongside a developer platform for building on its edge, including Workers serverless compute, KV, R2 object storage, D1, Durable Objects, Workers AI, and AI Gateway, all managed through the Cloudflare REST API at api.cloudflare.com, a GraphQL Analytics API, SDKs, Terraform, the Wrangler CLI, and remote MCP servers for AI agents.
examples:
- key_count: 11
  name: Cloudflare Ai Gateway Gateway Example
  slug: cloudflare-ai-gateway-gateway-example
- key_count: 7
  name: Cloudflare Ai Gateway Gateway Input Example
  slug: cloudflare-ai-gateway-gateway-input-example
- key_count: 2
  name: Cloudflare Ai Gateway Gateway List Response Example
  slug: cloudflare-ai-gateway-gateway-list-response-example
- key_count: 3
  name: Cloudflare Ai Gateway Gateway Response Example
  slug: cloudflare-ai-gateway-gateway-response-example
- key_count: 6
  name: Cloudflare D1 D1 Database Example
  slug: cloudflare-d1-d1-database-example
- key_count: 3
  name: Cloudflare D1 D1 Database List Response Example
  slug: cloudflare-d1-d1-database-list-response-example
- key_count: 3
  name: Cloudflare D1 D1 Database Response Example
  slug: cloudflare-d1-d1-database-response-example
- key_count: 2
  name: Cloudflare D1 D1 Query Response Example
  slug: cloudflare-d1-d1-query-response-example
- key_count: 13
  name: Cloudflare Dns Dns Record Example
  slug: cloudflare-dns-dns-record-example
- key_count: 7
  name: Cloudflare Dns Dns Record Input Example
  slug: cloudflare-dns-dns-record-input-example
- key_count: 5
  name: Cloudflare Dns Dns Record List Response Example
  slug: cloudflare-dns-dns-record-list-response-example
- key_count: 3
  name: Cloudflare Dns Dns Record Response Example
  slug: cloudflare-dns-dns-record-response-example
- key_count: 0
  name: Cloudflare Dns Record Type Example
  slug: cloudflare-dns-record-type-example
- key_count: 4
  name: Cloudflare Durable Objects Durable Object Namespace Example
  slug: cloudflare-durable-objects-durable-object-namespace-example
- key_count: 4
  name: Cloudflare Durable Objects Namespace List Response Example
  slug: cloudflare-durable-objects-namespace-list-response-example
- key_count: 3
  name: Cloudflare Hyperdrive Config Input Example
  slug: cloudflare-hyperdrive-config-input-example
- key_count: 2
  name: Cloudflare Hyperdrive Config List Response Example
  slug: cloudflare-hyperdrive-config-list-response-example
- key_count: 3
  name: Cloudflare Hyperdrive Config Response Example
  slug: cloudflare-hyperdrive-config-response-example
- key_count: 4
  name: Cloudflare Hyperdrive Hyperdrive Config Example
  slug: cloudflare-hyperdrive-hyperdrive-config-example
- key_count: 6
  name: Cloudflare Images Image Example
  slug: cloudflare-images-image-example
- key_count: 2
  name: Cloudflare Images Image List Response Example
  slug: cloudflare-images-image-list-response-example
- key_count: 3
  name: Cloudflare Images Image Response Example
  slug: cloudflare-images-image-response-example
- key_count: 3
  name: Cloudflare Images Variant Input Example
  slug: cloudflare-images-variant-input-example
- key_count: 2
  name: Cloudflare Kv Bulk Operation Response Example
  slug: cloudflare-kv-bulk-operation-response-example
- key_count: 3
  name: Cloudflare Kv Key List Response Example
  slug: cloudflare-kv-key-list-response-example
- key_count: 3
  name: Cloudflare Kv Namespace Example
  slug: cloudflare-kv-namespace-example
- key_count: 3
  name: Cloudflare Kv Namespace List Response Example
  slug: cloudflare-kv-namespace-list-response-example
- key_count: 3
  name: Cloudflare Kv Namespace Response Example
  slug: cloudflare-kv-namespace-response-example
- key_count: 10
  name: Cloudflare Logpush Logpush Job Example
  slug: cloudflare-logpush-logpush-job-example
- key_count: 8
  name: Cloudflare Logpush Logpush Job Input Example
  slug: cloudflare-logpush-logpush-job-input-example
- key_count: 2
  name: Cloudflare Logpush Logpush Job List Response Example
  slug: cloudflare-logpush-logpush-job-list-response-example
- key_count: 3
  name: Cloudflare Logpush Logpush Job Response Example
  slug: cloudflare-logpush-logpush-job-response-example
- key_count: 5
  name: Cloudflare Pages Deployment Example
  slug: cloudflare-pages-deployment-example
- key_count: 2
  name: Cloudflare Pages Deployment List Response Example
  slug: cloudflare-pages-deployment-list-response-example
- key_count: 7
  name: Cloudflare Pages Project Example
  slug: cloudflare-pages-project-example
- key_count: 3
  name: Cloudflare Pages Project Input Example
  slug: cloudflare-pages-project-input-example
- key_count: 2
  name: Cloudflare Pages Project List Response Example
  slug: cloudflare-pages-project-list-response-example
- key_count: 3
  name: Cloudflare Pages Project Response Example
  slug: cloudflare-pages-project-response-example
- key_count: 2
  name: Cloudflare Queues Consumer Input Example
  slug: cloudflare-queues-consumer-input-example
- key_count: 2
  name: Cloudflare Queues Message Input Example
  slug: cloudflare-queues-message-input-example
- key_count: 6
  name: Cloudflare Queues Queue Example
  slug: cloudflare-queues-queue-example
- key_count: 2
  name: Cloudflare Queues Queue List Response Example
  slug: cloudflare-queues-queue-list-response-example
- key_count: 3
  name: Cloudflare Queues Queue Response Example
  slug: cloudflare-queues-queue-response-example
- key_count: 4
  name: Cloudflare R2 Bucket Example
  slug: cloudflare-r2-bucket-example
- key_count: 2
  name: Cloudflare R2 Bucket List Response Example
  slug: cloudflare-r2-bucket-list-response-example
- key_count: 3
  name: Cloudflare R2 Bucket Response Example
  slug: cloudflare-r2-bucket-response-example
- key_count: 11
  name: Cloudflare Stream Video Example
  slug: cloudflare-stream-video-example
- key_count: 2
  name: Cloudflare Stream Video List Response Example
  slug: cloudflare-stream-video-list-response-example
- key_count: 3
  name: Cloudflare Stream Video Response Example
  slug: cloudflare-stream-video-response-example
- key_count: 6
  name: Cloudflare Turnstile Verify Response Example
  slug: cloudflare-turnstile-verify-response-example
- key_count: 8
  name: Cloudflare Turnstile Widget Example
  slug: cloudflare-turnstile-widget-example
- key_count: 4
  name: Cloudflare Turnstile Widget Input Example
  slug: cloudflare-turnstile-widget-input-example
- key_count: 2
  name: Cloudflare Turnstile Widget List Response Example
  slug: cloudflare-turnstile-widget-list-response-example
- key_count: 3
  name: Cloudflare Turnstile Widget Response Example
  slug: cloudflare-turnstile-widget-response-example
- key_count: 3
  name: Cloudflare Vectorize Index Input Example
  slug: cloudflare-vectorize-index-input-example
- key_count: 2
  name: Cloudflare Vectorize Index List Response Example
  slug: cloudflare-vectorize-index-list-response-example
- key_count: 3
  name: Cloudflare Vectorize Index Response Example
  slug: cloudflare-vectorize-index-response-example
- key_count: 2
  name: Cloudflare Vectorize Query Response Example
  slug: cloudflare-vectorize-query-response-example
- key_count: 5
  name: Cloudflare Vectorize Vectorize Index Example
  slug: cloudflare-vectorize-vectorize-index-example
- key_count: 9
  name: Cloudflare Workers Ai Ai Run Request Example
  slug: cloudflare-workers-ai-ai-run-request-example
- key_count: 4
  name: Cloudflare Workers Ai Ai Run Response Example
  slug: cloudflare-workers-ai-ai-run-response-example
- key_count: 6
  name: Cloudflare Workers Ai Chat Completion Request Example
  slug: cloudflare-workers-ai-chat-completion-request-example
- key_count: 6
  name: Cloudflare Workers Ai Chat Completion Response Example
  slug: cloudflare-workers-ai-chat-completion-response-example
- key_count: 4
  name: Cloudflare Workers Ai Embedding Response Example
  slug: cloudflare-workers-ai-embedding-response-example
- key_count: 2
  name: Cloudflare Workers Route Input Example
  slug: cloudflare-workers-route-input-example
- key_count: 2
  name: Cloudflare Workers Route List Response Example
  slug: cloudflare-workers-route-list-response-example
- key_count: 2
  name: Cloudflare Workers Script List Response Example
  slug: cloudflare-workers-script-list-response-example
- key_count: 2
  name: Cloudflare Workers Worker Input Example
  slug: cloudflare-workers-worker-input-example
- key_count: 2
  name: Cloudflare Workers Worker List Response Example
  slug: cloudflare-workers-worker-list-response-example
- key_count: 4
  name: Cloudflare Workers Worker Response Example
  slug: cloudflare-workers-worker-response-example
features:
- REST API at api.cloudflare.com/client/v4 (1,200 req/5min global cap)
- GraphQL Analytics API for traffic, security, Workers analytics
- Workers serverless edge compute (100k req/day Free, 10M+ Paid at $5/mo, +$0.30/M requests, +$0.02/M CPU ms)
- Workers KV low-latency key-value storage
- R2 object storage with zero egress fees (S3-compatible)
- R2 SQL serverless analytic query engine with JOINs over Iceberg tables (May 2026)
- D1 serverless SQLite with global read replication and 30-day Time Travel
- Durable Objects for stateful coordination and per-instance SQL
- Cloudflare Images for storage and on-the-fly resizing
- Cloudflare Stream for VOD and live video
- Realtime SFU, TURN, and RealtimeKit for WebRTC media
- Pages for static site / JAMstack hosting
- 'Free plan: unlimited bandwidth, DDoS, Universal SSL'
- Pro at $25/zone/mo with WAF and image optimization
- Business at $200/zone/mo with custom SSL, 100% SLA
- Enterprise from ~$5k/zone/mo with Bot Management, Argo, API Shield
- Workers AI catalog of 78+ open-source models with OpenAI-compatible endpoints
- AI Gateway with 23+ providers and a unified REST endpoint (launched May 21 2026)
- Vectorize vector database; Hyperdrive for connection pooling
- Workflows for durable multi-step execution (Dynamic Workflows added May 2026)
- Agents SDK on Durable Objects with WebSockets, scheduling, MCP support
- Containers serverless container runtime co-located with Workers (SSH via Wrangler)
- Browser Run (formerly Browser Rendering) with /screenshot, /pdf, /markdown, /scrape, /crawl Quick Actions
- Workers VPC for private connectivity into AWS / Azure / GCP / on-prem and Cloudflare WAN
- Artifacts versioned Git-compatible file storage (closed beta)
- Cloudflare One SASE platform (Access, Tunnel, Gateway, Browser Isolation, CASB, DLP)
- Magic WAN, Magic Transit, Magic Firewall for network-as-a-service
- 14+ remote MCP servers at *.mcp.cloudflare.com for AI agent access to Cloudflare APIs
- Pingora reverse proxy and quiche QUIC/HTTP3 open-source reference implementations
finops:
- has_sources: true
  method: derived
  name: Cloudflare Finops
  primary_unit: m input tokens
  service_category: ''
  slug: cloudflare-finops
  template: false
graphqls:
- description: The Cloudflare GraphQL Analytics API provides flexible access to analytics data across Cloudflare products including HTTP requests, firewall events, and load balancing metrics. Developers can query sp
  name: Cloudflare GraphQL API
  slug: cloudflare-graphql
image: /assets/icons/cloudflare.png
integrations:
- Terraform provider for infrastructure as code
- Pulumi provider for cloud engineering
- GitHub Actions for CI/CD deployments
- S3-compatible API for R2 storage
- OpenAI-compatible API for Workers AI
- Iceberg table format for R2 SQL analytic queries
- Wrangler CLI for Workers, Containers, Artifacts development
- Puppeteer, Playwright, Stagehand, and Chrome DevTools Protocol for Browser Run
- SIEM and log management integrations via Logpush
- 14+ remote MCP servers for AI agent access to Cloudflare control plane
- Claude Managed Agents partnership with Anthropic (May 2026)
- Claude Compliance API support in Cloudflare CASB (May 2026)
- Deepgram speech-to-text models hosted on Workers AI
- Stainless-generated SDKs (TypeScript v6.x, Go v7.x, Python)
json_schemas:
- name: aaa_audit_logs_response_collection
  property_count: 0
  slug: cloudflare-aaa-audit-logs-response-collection
- name: aaa_filters
  property_count: 40
  slug: cloudflare-aaa-filters
- name: access_app_policy_write_request
  property_count: 0
  slug: cloudflare-access-app-policy-write-request
- name: access_app_request
  property_count: 0
  slug: cloudflare-access-app-request
- name: access_app_response
  property_count: 0
  slug: cloudflare-access-app-response
- name: access_associated_hostnames
  property_count: 0
  slug: cloudflare-access-associated-hostnames
- name: access_certificate_set_list_response
  property_count: 5
  slug: cloudflare-access-certificate-set-list-response
- name: access_certificate_set_response
  property_count: 4
  slug: cloudflare-access-certificate-set-response
- name: access_client_secret_version
  property_count: 0
  slug: cloudflare-access-client-secret-version
- name: access_create_response
  property_count: 4
  slug: cloudflare-access-create-response
- name: access_custom_page
  property_count: 8
  slug: cloudflare-access-custom-page
- name: access_custom_page_validate
  property_count: 3
  slug: cloudflare-access-custom-page-validate
- name: access_duration
  property_count: 0
  slug: cloudflare-access-duration
- name: access_enabled
  property_count: 0
  slug: cloudflare-access-enabled
- name: access_exclude
  property_count: 0
  slug: cloudflare-access-exclude
- name: access_id_response-2
  property_count: 4
  slug: cloudflare-access-id-response-2
- name: access_id_response-3
  property_count: 4
  slug: cloudflare-access-id-response-3
- name: access_id_response-4
  property_count: 4
  slug: cloudflare-access-id-response-4
- name: access_id_response
  property_count: 4
  slug: cloudflare-access-id-response
- name: access_identity-providers
  property_count: 0
  slug: cloudflare-access-identity-providers
- name: access_idp_federation_grant_create_request
  property_count: 1
  slug: cloudflare-access-idp-federation-grant-create-request
- name: access_idp_federation_grant_id_response
  property_count: 4
  slug: cloudflare-access-idp-federation-grant-id-response
- name: access_idp_federation_grant_list_response
  property_count: 5
  slug: cloudflare-access-idp-federation-grant-list-response
- name: access_idp_federation_grant_response
  property_count: 4
  slug: cloudflare-access-idp-federation-grant-response
- name: access_include
  property_count: 0
  slug: cloudflare-access-include
- name: access_key_rotation_interval_days
  property_count: 0
  slug: cloudflare-access-key-rotation-interval-days
- name: access_name-13
  property_count: 0
  slug: cloudflare-access-name-13
- name: access_name_response
  property_count: 4
  slug: cloudflare-access-name-response
- name: access_policy_check_response
  property_count: 4
  slug: cloudflare-access-policy-check-response
- name: access_policy_init_req
  property_count: 1
  slug: cloudflare-access-policy-init-req
- name: access_policy_init_resp
  property_count: 4
  slug: cloudflare-access-policy-init-resp
- name: access_policy_req
  property_count: 13
  slug: cloudflare-access-policy-req
- name: access_policy_update_resp
  property_count: 4
  slug: cloudflare-access-policy-update-resp
- name: access_policy_users_resp
  property_count: 4
  slug: cloudflare-access-policy-users-resp
- name: access_previous_client_secret_expires_at
  property_count: 0
  slug: cloudflare-access-previous-client-secret-expires-at
- name: access_require
  property_count: 0
  slug: cloudflare-access-require
- name: access_response_collection-10
  property_count: 5
  slug: cloudflare-access-response-collection-10
- name: access_response_collection-11
  property_count: 5
  slug: cloudflare-access-response-collection-11
- name: access_response_collection-12
  property_count: 4
  slug: cloudflare-access-response-collection-12
- name: access_response_collection-13
  property_count: 5
  slug: cloudflare-access-response-collection-13
- name: access_response_collection-15
  property_count: 5
  slug: cloudflare-access-response-collection-15
- name: access_response_collection-16
  property_count: 5
  slug: cloudflare-access-response-collection-16
- name: access_response_collection-17
  property_count: 5
  slug: cloudflare-access-response-collection-17
- name: access_response_collection-2
  property_count: 5
  slug: cloudflare-access-response-collection-2
- name: access_response_collection-3
  property_count: 5
  slug: cloudflare-access-response-collection-3
- name: access_response_collection-4
  property_count: 5
  slug: cloudflare-access-response-collection-4
- name: access_response_collection-5
  property_count: 5
  slug: cloudflare-access-response-collection-5
- name: access_response_collection-6
  property_count: 5
  slug: cloudflare-access-response-collection-6
- name: access_response_collection-8
  property_count: 5
  slug: cloudflare-access-response-collection-8
- name: access_response_collection-9
  property_count: 5
  slug: cloudflare-access-response-collection-9
- name: access_response_collection_hostnames
  property_count: 5
  slug: cloudflare-access-response-collection-hostnames
- name: access_response_collection
  property_count: 5
  slug: cloudflare-access-response-collection
- name: access_response_single
  property_count: 4
  slug: cloudflare-access-response-single
- name: access_scim_groups_response
  property_count: 5
  slug: cloudflare-access-scim-groups-response
- name: access_scim_update_logs_response
  property_count: 5
  slug: cloudflare-access-scim-update-logs-response
- name: access_scim_users_response
  property_count: 5
  slug: cloudflare-access-scim-users-response
- name: Hostname Settings
  property_count: 3
  slug: cloudflare-access-settings
- name: access_single_response-10
  property_count: 4
  slug: cloudflare-access-single-response-10
- name: access_single_response-11
  property_count: 4
  slug: cloudflare-access-single-response-11
- name: access_single_response-13
  property_count: 4
  slug: cloudflare-access-single-response-13
- name: access_single_response-14
  property_count: 4
  slug: cloudflare-access-single-response-14
- name: access_single_response-15
  property_count: 4
  slug: cloudflare-access-single-response-15
- name: access_single_response-3
  property_count: 4
  slug: cloudflare-access-single-response-3
- name: access_single_response-4
  property_count: 4
  slug: cloudflare-access-single-response-4
- name: access_single_response-5
  property_count: 4
  slug: cloudflare-access-single-response-5
- name: access_single_response-6
  property_count: 4
  slug: cloudflare-access-single-response-6
- name: access_single_response-7
  property_count: 4
  slug: cloudflare-access-single-response-7
- name: access_single_response_update
  property_count: 4
  slug: cloudflare-access-single-response-update
- name: access_tag_without_app_count
  property_count: 3
  slug: cloudflare-access-tag-without-app-count
- name: access_user_population_request
  property_count: 1
  slug: cloudflare-access-user-population-request
- name: Cloudflare Account
  property_count: 5
  slug: cloudflare-account
- name: addressing_api-response-single
  property_count: 4
  slug: cloudflare-addressing-api-response-single
- name: addressing_ips_jdcloud
  property_count: 4
  slug: cloudflare-addressing-ips-jdcloud
- name: addressing_ips
  property_count: 3
  slug: cloudflare-addressing-ips
- name: GatewayInput
  property_count: 7
  slug: cloudflare-ai-gateway-gateway-input
- name: GatewayListResponse
  property_count: 2
  slug: cloudflare-ai-gateway-gateway-list-response
- name: GatewayResponse
  property_count: 3
  slug: cloudflare-ai-gateway-gateway-response
- name: Gateway
  property_count: 11
  slug: cloudflare-ai-gateway-gateway
- name: AiRunRequest
  property_count: 9
  slug: cloudflare-ai-run-request
- name: AiRunResponse
  property_count: 4
  slug: cloudflare-ai-run-response
- name: argo-config_api_response_single
  property_count: 4
  slug: cloudflare-argo-config-api-response-single
- name: argo-config_count_zones_response
  property_count: 4
  slug: cloudflare-argo-config-count-zones-response
- name: argo-config_patch
  property_count: 1
  slug: cloudflare-argo-config-patch
- name: bill-subs-api_account_credits_response
  property_count: 4
  slug: cloudflare-bill-subs-api-account-credits-response
- name: bill-subs-api_address_validation_request
  property_count: 6
  slug: cloudflare-bill-subs-api-address-validation-request
- name: bill-subs-api_address_validation_response_single
  property_count: 4
  slug: cloudflare-bill-subs-api-address-validation-response-single
- name: bill-subs-api_payment_intent_response_single
  property_count: 4
  slug: cloudflare-bill-subs-api-payment-intent-response-single
- name: bill-subs-api_subscription-v2
  property_count: 11
  slug: cloudflare-bill-subs-api-subscription-v2
- name: bill-subs-api_unpaid_invoices_response_single
  property_count: 4
  slug: cloudflare-bill-subs-api-unpaid-invoices-response-single
- name: BucketListResponse
  property_count: 2
  slug: cloudflare-bucket-list-response
- name: BucketResponse
  property_count: 4
  slug: cloudflare-bucket-response
- name: builds_APIResponse
  property_count: 5
  slug: cloudflare-builds-apiresponse
- name: builds_GetAccountLimitResponse
  property_count: 2
  slug: cloudflare-builds-get-account-limit-response
- name: BulkOperationResponse
  property_count: 2
  slug: cloudflare-bulk-operation-response
- name: ChatCompletionRequest
  property_count: 6
  slug: cloudflare-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: cloudflare-chat-completion-response
- name: ConfigInput
  property_count: 3
  slug: cloudflare-config-input
- name: ConfigListResponse
  property_count: 2
  slug: cloudflare-config-list-response
- name: ConfigResponse
  property_count: 4
  slug: cloudflare-config-response
- name: ConsumerInput
  property_count: 2
  slug: cloudflare-consumer-input
- name: D1DatabaseListResponse
  property_count: 3
  slug: cloudflare-d1-d1-database-list-response
- name: D1DatabaseResponse
  property_count: 3
  slug: cloudflare-d1-d1-database-response
- name: D1Database
  property_count: 6
  slug: cloudflare-d1-d1-database
- name: D1QueryResponse
  property_count: 2
  slug: cloudflare-d1-d1-query-response
- name: D1DatabaseListResponse
  property_count: 3
  slug: cloudflare-d1-database-list-response
- name: D1DatabaseResponse
  property_count: 4
  slug: cloudflare-d1-database-response
- name: Cloudflare D1 Database
  property_count: 7
  slug: cloudflare-d1-database
- name: D1QueryResponse
  property_count: 2
  slug: cloudflare-d1-query-response
- name: digital-experience-monitoring_http_details_response
  property_count: 7
  slug: cloudflare-digital-experience-monitoring-http-details-response
- name: DnsRecordInput
  property_count: 7
  slug: cloudflare-dns-dns-record-input
- name: DnsRecordListResponse
  property_count: 5
  slug: cloudflare-dns-dns-record-list-response
- name: DnsRecordResponse
  property_count: 3
  slug: cloudflare-dns-dns-record-response
- name: DnsRecord
  property_count: 13
  slug: cloudflare-dns-dns-record
- name: DnsRecordInput
  property_count: 8
  slug: cloudflare-dns-record-input
- name: DnsRecordListResponse
  property_count: 5
  slug: cloudflare-dns-record-list-response
- name: DnsRecordResponse
  property_count: 4
  slug: cloudflare-dns-record-response
- name: Cloudflare DNS Record
  property_count: 17
  slug: cloudflare-dns-record
- name: RecordType
  property_count: 0
  slug: cloudflare-dns-record-type
- name: dnssec_dnssec_zsk_response_collection
  property_count: 4
  slug: cloudflare-dnssec-dnssec-zsk-response-collection
- name: DurableObjectNamespace
  property_count: 4
  slug: cloudflare-durable-objects-durable-object-namespace
- name: NamespaceListResponse
  property_count: 4
  slug: cloudflare-durable-objects-namespace-list-response
- name: EmbeddingResponse
  property_count: 4
  slug: cloudflare-embedding-response
- name: GatewayInput
  property_count: 7
  slug: cloudflare-gateway-input
- name: GatewayListResponse
  property_count: 2
  slug: cloudflare-gateway-list-response
- name: GatewayResponse
  property_count: 4
  slug: cloudflare-gateway-response
- name: ConfigInput
  property_count: 3
  slug: cloudflare-hyperdrive-config-input
- name: ConfigListResponse
  property_count: 2
  slug: cloudflare-hyperdrive-config-list-response
- name: ConfigResponse
  property_count: 3
  slug: cloudflare-hyperdrive-config-response
- name: HyperdriveConfig
  property_count: 4
  slug: cloudflare-hyperdrive-hyperdrive-config
- name: iam_api-response-single
  property_count: 4
  slug: cloudflare-iam-api-response-single
- name: iam_collection_membership_response
  property_count: 5
  slug: cloudflare-iam-collection-membership-response
- name: iam_membership_components-schemas-identifier
  property_count: 0
  slug: cloudflare-iam-membership-components-schemas-identifier
- name: iam_schemas-response_collection
  property_count: 5
  slug: cloudflare-iam-schemas-response-collection
- name: iam_single_membership_response
  property_count: 4
  slug: cloudflare-iam-single-membership-response
- name: ImageListResponse
  property_count: 2
  slug: cloudflare-image-list-response
- name: ImageResponse
  property_count: 4
  slug: cloudflare-image-response
- name: ImageListResponse
  property_count: 2
  slug: cloudflare-images-image-list-response
- name: ImageResponse
  property_count: 3
  slug: cloudflare-images-image-response
- name: Image
  property_count: 6
  slug: cloudflare-images-image
- name: VariantInput
  property_count: 3
  slug: cloudflare-images-variant-input
- name: IndexInput
  property_count: 3
  slug: cloudflare-index-input
- name: IndexListResponse
  property_count: 2
  slug: cloudflare-index-list-response
- name: IndexResponse
  property_count: 4
  slug: cloudflare-index-response
- name: KeyListResponse
  property_count: 3
  slug: cloudflare-key-list-response
- name: BulkOperationResponse
  property_count: 2
  slug: cloudflare-kv-bulk-operation-response
- name: KeyListResponse
  property_count: 3
  slug: cloudflare-kv-key-list-response
- name: NamespaceListResponse
  property_count: 3
  slug: cloudflare-kv-namespace-list-response
- name: NamespaceResponse
  property_count: 3
  slug: cloudflare-kv-namespace-response
- name: Namespace
  property_count: 3
  slug: cloudflare-kv-namespace
- name: load-balancing_load_shedding
  property_count: 4
  slug: cloudflare-load-balancing-load-shedding
- name: load-balancing_monitor-editable
  property_count: 16
  slug: cloudflare-load-balancing-monitor-editable
- name: load-balancing_origin_steering
  property_count: 1
  slug: cloudflare-load-balancing-origin-steering
- name: load-balancing_rules
  property_count: 0
  slug: cloudflare-load-balancing-rules
- name: load-balancing_schemas-references_response
  property_count: 5
  slug: cloudflare-load-balancing-schemas-references-response
- name: load-balancing_session_affinity_attributes
  property_count: 6
  slug: cloudflare-load-balancing-session-affinity-attributes
- name: LogpushJobInput
  property_count: 8
  slug: cloudflare-logpush-logpush-job-input
- name: LogpushJobListResponse
  property_count: 2
  slug: cloudflare-logpush-logpush-job-list-response
- name: LogpushJobResponse
  property_count: 3
  slug: cloudflare-logpush-logpush-job-response
- name: LogpushJob
  property_count: 10
  slug: cloudflare-logpush-logpush-job
- name: logpush_output_options
  property_count: 12
  slug: cloudflare-logpush-output-options
- name: MessageInput
  property_count: 2
  slug: cloudflare-message-input
- name: NamespaceListResponse_2
  property_count: 3
  slug: cloudflare-namespace-list-response-2
- name: NamespaceListResponse
  property_count: 4
  slug: cloudflare-namespace-list-response
- name: NamespaceResponse
  property_count: 4
  slug: cloudflare-namespace-response
- name: Cloudflare Notification Webhook Payload
  property_count: 10
  slug: cloudflare-notification-webhook-payload
- name: DeploymentListResponse
  property_count: 2
  slug: cloudflare-pages-deployment-list-response
- name: pages_deployment-response-logs
  property_count: 4
  slug: cloudflare-pages-deployment-response-logs
- name: Deployment
  property_count: 5
  slug: cloudflare-pages-deployment
- name: ProjectInput
  property_count: 3
  slug: cloudflare-pages-project-input
- name: ProjectListResponse
  property_count: 2
  slug: cloudflare-pages-project-list-response
- name: ProjectResponse
  property_count: 3
  slug: cloudflare-pages-project-response
- name: Project
  property_count: 7
  slug: cloudflare-pages-project
- name: posture-api_CreateWebhookJobsRequest
  property_count: 2
  slug: cloudflare-posture-api-create-webhook-jobs-request
- name: posture-api_CreateWebhookRequest
  property_count: 6
  slug: cloudflare-posture-api-create-webhook-request
- name: posture-api_EvaluateNewWebhookRequest
  property_count: 4
  slug: cloudflare-posture-api-evaluate-new-webhook-request
- name: posture-api_UpdateWebhookRequest
  property_count: 6
  slug: cloudflare-posture-api-update-webhook-request
- name: posture-api_Webhook
  property_count: 9
  slug: cloudflare-posture-api-webhook
- name: QueryResponse
  property_count: 2
  slug: cloudflare-query-response
- name: QueueListResponse
  property_count: 2
  slug: cloudflare-queue-list-response
- name: QueueResponse
  property_count: 4
  slug: cloudflare-queue-response
- name: ConsumerInput
  property_count: 2
  slug: cloudflare-queues-consumer-input
- name: MessageInput
  property_count: 2
  slug: cloudflare-queues-message-input
- name: QueueListResponse
  property_count: 2
  slug: cloudflare-queues-queue-list-response
- name: QueueResponse
  property_count: 3
  slug: cloudflare-queues-queue-response
- name: Queue
  property_count: 6
  slug: cloudflare-queues-queue
- name: BucketListResponse
  property_count: 2
  slug: cloudflare-r2-bucket-list-response
- name: BucketResponse
  property_count: 3
  slug: cloudflare-r2-bucket-response
- name: Bucket
  property_count: 4
  slug: cloudflare-r2-bucket
- name: realtimekit_WebhookRequest
  property_count: 4
  slug: cloudflare-realtimekit-webhook-request
- name: RouteInput
  property_count: 2
  slug: cloudflare-route-input
- name: RouteListResponse
  property_count: 2
  slug: cloudflare-route-list-response
- name: rum_create-rule-request
  property_count: 4
  slug: cloudflare-rum-create-rule-request
- name: rum_modify-rules-request
  property_count: 2
  slug: cloudflare-rum-modify-rules-request
- name: rum_rules-response-collection
  property_count: 4
  slug: cloudflare-rum-rules-response-collection
- name: rum_site-tag-list-response
  property_count: 4
  slug: cloudflare-rum-site-tag-list-response
- name: rum_update-site-request
  property_count: 5
  slug: cloudflare-rum-update-site-request
- name: rum_zone-tag-list-response
  property_count: 4
  slug: cloudflare-rum-zone-tag-list-response
- name: ScriptListResponse
  property_count: 2
  slug: cloudflare-script-list-response
- name: secrets-store_createSecretObject
  property_count: 4
  slug: cloudflare-secrets-store-create-secret-object
- name: secrets-store_delete_response
  property_count: 4
  slug: cloudflare-secrets-store-delete-response
- name: secrets-store_deleteSecretsRequest
  property_count: 1
  slug: cloudflare-secrets-store-delete-secrets-request
- name: secrets-store_duplicateSecretObject
  property_count: 3
  slug: cloudflare-secrets-store-duplicate-secret-object
- name: secrets-store_secrets_response_collection
  property_count: 5
  slug: cloudflare-secrets-store-secrets-response-collection
- name: secrets-store_stores_response_collection
  property_count: 5
  slug: cloudflare-secrets-store-stores-response-collection
- name: stream_signed_token_request
  property_count: 6
  slug: cloudflare-stream-signed-token-request
- name: VideoListResponse
  property_count: 2
  slug: cloudflare-stream-video-list-response
- name: VideoResponse
  property_count: 3
  slug: cloudflare-stream-video-response
- name: Video
  property_count: 11
  slug: cloudflare-stream-video
- name: tls-certificates-and-hostnames_certificate_response_single_id
  property_count: 4
  slug: cloudflare-tls-certificates-and-hostnames-certificate-response-single-id
- name: tls-certificates-and-hostnames_csr
  property_count: 0
  slug: cloudflare-tls-certificates-and-hostnames-csr
- name: tls-certificates-and-hostnames_hostnames
  property_count: 0
  slug: cloudflare-tls-certificates-and-hostnames-hostnames
- name: tls-certificates-and-hostnames_request_type
  property_count: 0
  slug: cloudflare-tls-certificates-and-hostnames-request-type
- name: tls-certificates-and-hostnames_requested_validity
  property_count: 0
  slug: cloudflare-tls-certificates-and-hostnames-requested-validity
- name: tls-certificates-and-hostnames_schemas-certificate_response_collection
  property_count: 5
  slug: cloudflare-tls-certificates-and-hostnames-schemas-certificate-response-collection
- name: tls-certificates-and-hostnames_sslpost
  property_count: 0
  slug: cloudflare-tls-certificates-and-hostnames-sslpost
- name: VerifyResponse
  property_count: 6
  slug: cloudflare-turnstile-verify-response
- name: WidgetInput
  property_count: 4
  slug: cloudflare-turnstile-widget-input
- name: WidgetListResponse
  property_count: 2
  slug: cloudflare-turnstile-widget-list-response
- name: WidgetResponse
  property_count: 3
  slug: cloudflare-turnstile-widget-response
- name: Widget
  property_count: 8
  slug: cloudflare-turnstile-widget
- name: VariantInput
  property_count: 3
  slug: cloudflare-variant-input
- name: IndexInput
  property_count: 3
  slug: cloudflare-vectorize-index-input
- name: IndexListResponse
  property_count: 2
  slug: cloudflare-vectorize-index-list-response
- name: IndexResponse
  property_count: 3
  slug: cloudflare-vectorize-index-response
- name: QueryResponse
  property_count: 2
  slug: cloudflare-vectorize-query-response
- name: VectorizeIndex
  property_count: 5
  slug: cloudflare-vectorize-vectorize-index
- name: VerifyResponse
  property_count: 6
  slug: cloudflare-verify-response
- name: VideoListResponse
  property_count: 2
  slug: cloudflare-video-list-response
- name: VideoResponse
  property_count: 4
  slug: cloudflare-video-response
- name: waitingroom_create_rule
  property_count: 4
  slug: cloudflare-waitingroom-create-rule
- name: waitingroom_patch_rule
  property_count: 5
  slug: cloudflare-waitingroom-patch-rule
- name: waitingroom_query_event
  property_count: 15
  slug: cloudflare-waitingroom-query-event
- name: waitingroom_query_waitingroom
  property_count: 21
  slug: cloudflare-waitingroom-query-waitingroom
- name: waitingroom_status_response
  property_count: 4
  slug: cloudflare-waitingroom-status-response
- name: waitingroom_zone_settings_response
  property_count: 4
  slug: cloudflare-waitingroom-zone-settings-response
- name: WidgetInput
  property_count: 4
  slug: cloudflare-widget-input
- name: WidgetListResponse
  property_count: 2
  slug: cloudflare-widget-list-response
- name: WidgetResponse
  property_count: 4
  slug: cloudflare-widget-response
- name: WorkerInput
  property_count: 2
  slug: cloudflare-worker-input
- name: WorkerListResponse
  property_count: 2
  slug: cloudflare-worker-list-response
- name: WorkerResponse
  property_count: 4
  slug: cloudflare-worker-response
- name: Cloudflare Worker Script
  property_count: 15
  slug: cloudflare-worker-script
- name: AiRunRequest
  property_count: 9
  slug: cloudflare-workers-ai-ai-run-request
- name: AiRunResponse
  property_count: 4
  slug: cloudflare-workers-ai-ai-run-response
- name: ChatCompletionRequest
  property_count: 6
  slug: cloudflare-workers-ai-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: cloudflare-workers-ai-chat-completion-response
- name: Cloudflare Workers Ai Clef Flash Schema Input
  property_count: 4
  slug: cloudflare-workers-ai-clef-flash-schema-input
- name: Cloudflare Workers Ai Clef Flash Schema Output
  property_count: 3
  slug: cloudflare-workers-ai-clef-flash-schema-output
- name: Cloudflare Workers Ai Clef Schema Input
  property_count: 4
  slug: cloudflare-workers-ai-clef-schema-input
- name: Cloudflare Workers Ai Clef Schema Output
  property_count: 3
  slug: cloudflare-workers-ai-clef-schema-output
- name: EmbeddingResponse
  property_count: 4
  slug: cloudflare-workers-ai-embedding-response
- name: workers_api-response-common
  property_count: 3
  slug: cloudflare-workers-api-response-common
- name: workers_create-assets-upload-session-response
  property_count: 4
  slug: cloudflare-workers-create-assets-upload-session-response
- name: workers_Domain
  property_count: 7
  slug: cloudflare-workers-domain
- name: workers_namespace-script-and-version-settings-item
  property_count: 14
  slug: cloudflare-workers-namespace-script-and-version-settings-item
- name: RouteInput
  property_count: 2
  slug: cloudflare-workers-route-input
- name: RouteListResponse
  property_count: 2
  slug: cloudflare-workers-route-list-response
- name: ScriptListResponse
  property_count: 2
  slug: cloudflare-workers-script-list-response
- name: workers_script-response-single
  property_count: 4
  slug: cloudflare-workers-script-response-single
- name: workers_secret-patch-request
  property_count: 2
  slug: cloudflare-workers-secret-patch-request
- name: workers_secret
  property_count: 0
  slug: cloudflare-workers-secret
- name: workers_trusted_workers
  property_count: 0
  slug: cloudflare-workers-trusted-workers
- name: workers_Version
  property_count: 25
  slug: cloudflare-workers-version
- name: WorkerInput
  property_count: 2
  slug: cloudflare-workers-worker-input
- name: WorkerListResponse
  property_count: 2
  slug: cloudflare-workers-worker-list-response
- name: WorkerResponse
  property_count: 4
  slug: cloudflare-workers-worker-response
- name: zaraz_api-response-common
  property_count: 3
  slug: cloudflare-zaraz-api-response-common
- name: zaraz_zaraz-config-body
  property_count: 10
  slug: cloudflare-zaraz-zaraz-config-body
- name: zaraz_zaraz-config-history-response
  property_count: 4
  slug: cloudflare-zaraz-zaraz-config-history-response
- name: zaraz_zaraz-config-response
  property_count: 4
  slug: cloudflare-zaraz-zaraz-config-response
- name: zaraz_zaraz-config-return
  property_count: 10
  slug: cloudflare-zaraz-zaraz-config-return
- name: zaraz_zaraz-history-response
  property_count: 4
  slug: cloudflare-zaraz-zaraz-history-response
- name: zero-trust-gateway_rule-settings
  property_count: 20
  slug: cloudflare-zero-trust-gateway-rule-settings
- name: Cloudflare Zone
  property_count: 17
  slug: cloudflare-zone
- name: zones_setting
  property_count: 0
  slug: cloudflare-zones-setting
- name: zones_zone
  property_count: 13
  slug: cloudflare-zones-zone
- name: zones_zone_settings_response_collection
  property_count: 4
  slug: cloudflare-zones-zone-settings-response-collection
json_structures:
- name: Cloudflare Ai Gateway Gateway Input Structure
  property_count: 7
  slug: cloudflare-ai-gateway-gateway-input-structure
- name: Cloudflare Ai Gateway Gateway List Response Structure
  property_count: 2
  slug: cloudflare-ai-gateway-gateway-list-response-structure
- name: Cloudflare Ai Gateway Gateway Response Structure
  property_count: 3
  slug: cloudflare-ai-gateway-gateway-response-structure
- name: Cloudflare Ai Gateway Gateway Structure
  property_count: 11
  slug: cloudflare-ai-gateway-gateway-structure
- name: Cloudflare D1 D1 Database List Response Structure
  property_count: 3
  slug: cloudflare-d1-d1-database-list-response-structure
- name: Cloudflare D1 D1 Database Response Structure
  property_count: 3
  slug: cloudflare-d1-d1-database-response-structure
- name: Cloudflare D1 D1 Database Structure
  property_count: 6
  slug: cloudflare-d1-d1-database-structure
- name: Cloudflare D1 D1 Query Response Structure
  property_count: 2
  slug: cloudflare-d1-d1-query-response-structure
- name: Cloudflare Dns Dns Record Input Structure
  property_count: 7
  slug: cloudflare-dns-dns-record-input-structure
- name: Cloudflare Dns Dns Record List Response Structure
  property_count: 5
  slug: cloudflare-dns-dns-record-list-response-structure
- name: Cloudflare Dns Dns Record Response Structure
  property_count: 3
  slug: cloudflare-dns-dns-record-response-structure
- name: Cloudflare Dns Dns Record Structure
  property_count: 13
  slug: cloudflare-dns-dns-record-structure
- name: Cloudflare Dns Record Type Structure
  property_count: 0
  slug: cloudflare-dns-record-type-structure
- name: Cloudflare Durable Objects Durable Object Namespace Structure
  property_count: 4
  slug: cloudflare-durable-objects-durable-object-namespace-structure
- name: Cloudflare Durable Objects Namespace List Response Structure
  property_count: 4
  slug: cloudflare-durable-objects-namespace-list-response-structure
- name: Cloudflare Hyperdrive Config Input Structure
  property_count: 3
  slug: cloudflare-hyperdrive-config-input-structure
- name: Cloudflare Hyperdrive Config List Response Structure
  property_count: 2
  slug: cloudflare-hyperdrive-config-list-response-structure
- name: Cloudflare Hyperdrive Config Response Structure
  property_count: 3
  slug: cloudflare-hyperdrive-config-response-structure
- name: Cloudflare Hyperdrive Hyperdrive Config Structure
  property_count: 4
  slug: cloudflare-hyperdrive-hyperdrive-config-structure
- name: Cloudflare Images Image List Response Structure
  property_count: 2
  slug: cloudflare-images-image-list-response-structure
- name: Cloudflare Images Image Response Structure
  property_count: 3
  slug: cloudflare-images-image-response-structure
- name: Cloudflare Images Image Structure
  property_count: 6
  slug: cloudflare-images-image-structure
- name: Cloudflare Images Variant Input Structure
  property_count: 3
  slug: cloudflare-images-variant-input-structure
- name: Cloudflare Kv Bulk Operation Response Structure
  property_count: 2
  slug: cloudflare-kv-bulk-operation-response-structure
- name: Cloudflare Kv Key List Response Structure
  property_count: 3
  slug: cloudflare-kv-key-list-response-structure
- name: Cloudflare Kv Namespace List Response Structure
  property_count: 3
  slug: cloudflare-kv-namespace-list-response-structure
- name: Cloudflare Kv Namespace Response Structure
  property_count: 3
  slug: cloudflare-kv-namespace-response-structure
- name: Cloudflare Kv Namespace Structure
  property_count: 3
  slug: cloudflare-kv-namespace-structure
- name: Cloudflare Logpush Logpush Job Input Structure
  property_count: 8
  slug: cloudflare-logpush-logpush-job-input-structure
- name: Cloudflare Logpush Logpush Job List Response Structure
  property_count: 2
  slug: cloudflare-logpush-logpush-job-list-response-structure
- name: Cloudflare Logpush Logpush Job Response Structure
  property_count: 3
  slug: cloudflare-logpush-logpush-job-response-structure
- name: Cloudflare Logpush Logpush Job Structure
  property_count: 10
  slug: cloudflare-logpush-logpush-job-structure
- name: Cloudflare Pages Deployment List Response Structure
  property_count: 2
  slug: cloudflare-pages-deployment-list-response-structure
- name: Cloudflare Pages Deployment Structure
  property_count: 5
  slug: cloudflare-pages-deployment-structure
- name: Cloudflare Pages Project Input Structure
  property_count: 3
  slug: cloudflare-pages-project-input-structure
- name: Cloudflare Pages Project List Response Structure
  property_count: 2
  slug: cloudflare-pages-project-list-response-structure
- name: Cloudflare Pages Project Response Structure
  property_count: 3
  slug: cloudflare-pages-project-response-structure
- name: Cloudflare Pages Project Structure
  property_count: 7
  slug: cloudflare-pages-project-structure
- name: Cloudflare Queues Consumer Input Structure
  property_count: 2
  slug: cloudflare-queues-consumer-input-structure
- name: Cloudflare Queues Message Input Structure
  property_count: 2
  slug: cloudflare-queues-message-input-structure
- name: Cloudflare Queues Queue List Response Structure
  property_count: 2
  slug: cloudflare-queues-queue-list-response-structure
- name: Cloudflare Queues Queue Response Structure
  property_count: 3
  slug: cloudflare-queues-queue-response-structure
- name: Cloudflare Queues Queue Structure
  property_count: 6
  slug: cloudflare-queues-queue-structure
- name: Cloudflare R2 Bucket List Response Structure
  property_count: 2
  slug: cloudflare-r2-bucket-list-response-structure
- name: Cloudflare R2 Bucket Response Structure
  property_count: 3
  slug: cloudflare-r2-bucket-response-structure
- name: Cloudflare R2 Bucket Structure
  property_count: 4
  slug: cloudflare-r2-bucket-structure
- name: Cloudflare Stream Video List Response Structure
  property_count: 2
  slug: cloudflare-stream-video-list-response-structure
- name: Cloudflare Stream Video Response Structure
  property_count: 3
  slug: cloudflare-stream-video-response-structure
- name: Cloudflare Stream Video Structure
  property_count: 11
  slug: cloudflare-stream-video-structure
- name: Cloudflare Turnstile Verify Response Structure
  property_count: 6
  slug: cloudflare-turnstile-verify-response-structure
- name: Cloudflare Turnstile Widget Input Structure
  property_count: 4
  slug: cloudflare-turnstile-widget-input-structure
- name: Cloudflare Turnstile Widget List Response Structure
  property_count: 2
  slug: cloudflare-turnstile-widget-list-response-structure
- name: Cloudflare Turnstile Widget Response Structure
  property_count: 3
  slug: cloudflare-turnstile-widget-response-structure
- name: Cloudflare Turnstile Widget Structure
  property_count: 8
  slug: cloudflare-turnstile-widget-structure
- name: Cloudflare Vectorize Index Input Structure
  property_count: 3
  slug: cloudflare-vectorize-index-input-structure
- name: Cloudflare Vectorize Index List Response Structure
  property_count: 2
  slug: cloudflare-vectorize-index-list-response-structure
- name: Cloudflare Vectorize Index Response Structure
  property_count: 3
  slug: cloudflare-vectorize-index-response-structure
- name: Cloudflare Vectorize Query Response Structure
  property_count: 2
  slug: cloudflare-vectorize-query-response-structure
- name: Cloudflare Vectorize Vectorize Index Structure
  property_count: 5
  slug: cloudflare-vectorize-vectorize-index-structure
- name: Cloudflare Workers Ai Ai Run Request Structure
  property_count: 9
  slug: cloudflare-workers-ai-ai-run-request-structure
- name: Cloudflare Workers Ai Ai Run Response Structure
  property_count: 4
  slug: cloudflare-workers-ai-ai-run-response-structure
- name: Cloudflare Workers Ai Chat Completion Request Structure
  property_count: 6
  slug: cloudflare-workers-ai-chat-completion-request-structure
- name: Cloudflare Workers Ai Chat Completion Response Structure
  property_count: 6
  slug: cloudflare-workers-ai-chat-completion-response-structure
- name: Cloudflare Workers Ai Embedding Response Structure
  property_count: 4
  slug: cloudflare-workers-ai-embedding-response-structure
- name: Cloudflare Workers Route Input Structure
  property_count: 2
  slug: cloudflare-workers-route-input-structure
- name: Cloudflare Workers Route List Response Structure
  property_count: 2
  slug: cloudflare-workers-route-list-response-structure
- name: Cloudflare Workers Script List Response Structure
  property_count: 2
  slug: cloudflare-workers-script-list-response-structure
- name: Cloudflare Workers Worker Input Structure
  property_count: 2
  slug: cloudflare-workers-worker-input-structure
- name: Cloudflare Workers Worker List Response Structure
  property_count: 2
  slug: cloudflare-workers-worker-list-response-structure
- name: Cloudflare Workers Worker Response Structure
  property_count: 4
  slug: cloudflare-workers-worker-response-structure
jsonld:
- class_count: 0
  name: Cloudflare Ai Gateway Context
  property_count: 0
  slug: cloudflare-ai-gateway-context
- class_count: 0
  name: Cloudflare Context
  property_count: 13
  slug: cloudflare-context
- class_count: 0
  name: Cloudflare D1 Context
  property_count: 0
  slug: cloudflare-d1-context
- class_count: 0
  name: Cloudflare Dns Context
  property_count: 0
  slug: cloudflare-dns-context
- class_count: 0
  name: Cloudflare Durable Objects Context
  property_count: 0
  slug: cloudflare-durable-objects-context
- class_count: 0
  name: Cloudflare Hyperdrive Context
  property_count: 0
  slug: cloudflare-hyperdrive-context
- class_count: 0
  name: Cloudflare Images Context
  property_count: 0
  slug: cloudflare-images-context
- class_count: 0
  name: Cloudflare Kv Context
  property_count: 0
  slug: cloudflare-kv-context
- class_count: 0
  name: Cloudflare Logpush Context
  property_count: 0
  slug: cloudflare-logpush-context
- class_count: 0
  name: Cloudflare Pages Context
  property_count: 0
  slug: cloudflare-pages-context
- class_count: 0
  name: Cloudflare Queues Context
  property_count: 0
  slug: cloudflare-queues-context
- class_count: 0
  name: Cloudflare R2 Context
  property_count: 0
  slug: cloudflare-r2-context
- class_count: 0
  name: Cloudflare Stream Context
  property_count: 0
  slug: cloudflare-stream-context
- class_count: 0
  name: Cloudflare Turnstile Context
  property_count: 0
  slug: cloudflare-turnstile-context
- class_count: 0
  name: Cloudflare Vectorize Context
  property_count: 0
  slug: cloudflare-vectorize-context
- class_count: 0
  name: Cloudflare Workers Ai Context
  property_count: 0
  slug: cloudflare-workers-ai-context
- class_count: 0
  name: Cloudflare Workers Context
  property_count: 0
  slug: cloudflare-workers-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server (monorepo)
  slug: mcp-server-monorepo
- description: ''
  name: Observability MCP
  slug: observability-mcp
- description: ''
  name: Workers Bindings MCP
  slug: workers-bindings-mcp
- description: ''
  name: Workers Builds MCP
  slug: workers-builds-mcp
- description: ''
  name: Radar MCP
  slug: radar-mcp
- description: ''
  name: DNS Analytics MCP
  slug: dns-analytics-mcp
- description: ''
  name: AI Gateway MCP
  slug: ai-gateway-mcp
- description: ''
  name: Browser Rendering MCP
  slug: browser-rendering-mcp
- description: ''
  name: Logpush MCP
  slug: logpush-mcp
- description: ''
  name: GraphQL MCP
  slug: graphql-mcp
- description: ''
  name: CASB MCP
  slug: casb-mcp
- description: ''
  name: Container Sandbox MCP
  slug: container-sandbox-mcp
- description: ''
  name: Audit Logs MCP
  slug: audit-logs-mcp
- description: ''
  name: DEM MCP
  slug: dem-mcp
- description: Remote MCP server at mcp.cloudflare.com over streamable HTTP requiring OAuth; 4 tools listed.
  name: Cloudflare MCP servers
  slug: cloudflare-api-mcp-server
modified: '2026-12-24'
name: Cloudflare
nav: Providers
network: true
overview: 'Cloudflare publishes 25 API contracts, indexed on the [APIs.io](https://apis.io/) network as 679 APIs, including Waiting Room API, Workflows API, Agents API, and 676 more. Tagged areas include AI Gateway, API Gateway, Artificial Intelligence, CDN, and Cloud.


  The Cloudflare catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 17 JSON-LD contexts, and 4 Spectral governance rulesets.


  Cloudflare''s developer surface includes CLI, changelog, signup flow, API reference, authentication, developer portal, getting-started guide, and 167 more developer resources.'
plans:
- name: Cloudflare Plans Pricing
  plan_count: 6
  slug: cloudflare-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Cloudflare Rate Limits
  slug: cloudflare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Cloudflare — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: cloudflare-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cloudflare — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cloudflare-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Cloudflare API Rules
  rule_count: 68
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 26
  slug: cloudflare-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Cloudflare API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 7
  slug: cloudflare-spectral-rules
scopes:
- name: Cloudflare Scopes
  scope_count: 517
  slug: cloudflare-scopes
  summary_line: 517 scopes
score:
  band: exemplar
  composite: 89.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 80.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 89.87
  coverage:
    artifact_dirs: 62
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 89.4
    contract_governance: 45.5
    contract_quality: 76.4
    developer_ergonomics: 91.3
    discoverability: 81.7
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 83.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 1.4
      total: 648
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/cloudflare/cloudflare-2026-06-20T174548.png
security:
- kind: authentication
  name: Cloudflare Authentication
  slug: cloudflare-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Cloudflare Domain Security
  slug: cloudflare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloudflare Vulnerability Disclosure
  slug: cloudflare-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 11
skills:
- name: agents-sdk
  slug: agents-sdk
- name: cloudflare-email-service
  slug: cloudflare-email-service
- name: cloudflare-one-migrations
  slug: cloudflare-one-migrations
- name: cloudflare-one
  slug: cloudflare-one
- name: cloudflare
  slug: cloudflare
- name: durable-objects
  slug: durable-objects
- name: sandbox-sdk
  slug: sandbox-sdk
- name: turnstile-spin
  slug: turnstile-spin
- name: web-perf
  slug: web-perf
- name: workers-best-practices
  slug: workers-best-practices
- name: wrangler
  slug: wrangler
slug: cloudflare
tags:
- AI Gateway
- API Gateway
- Artificial Intelligence
- CDN
- Cloud
- Containers
- DDoS Protection
- DNS
- Edge
- Edge Computing
- Object Storage
- Platform
- Real-Time Communication
- Security
- Serverless
- Web Performance
- Cloudflare
- A2A
- LLM
- Observability
- Caching
- Rate Limiting
- Workers AI
use_cases:
- Accelerate and protect websites and web applications
- Deploy serverless applications at the edge
- Store and serve objects with S3-compatible storage
- Run AI inference models globally with low latency
- Manage DNS zones and domain registrations
- Stream live and on-demand video content
- Implement Zero Trust security architecture
- Monitor and analyze internet traffic patterns
- Build real-time collaborative applications
- Protect APIs with schema validation and rate limiting
website: https://www.cloudflare.com/
---
