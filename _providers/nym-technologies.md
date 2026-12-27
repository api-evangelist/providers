---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The API Status API from Nym Technologies — 3 operation(s) for api status.
  name: Nym Technologies API Status API
  phrasing_intents:
  - id: build_information
    intent: Get the Nym build information
    question: Which version of the Nym API server is running?
  - id: health
    intent: Check the health of the Nym API
    question: Is the Nym API up and responding?
  - id: signer_information
    intent: Get signer information for the Nym API
    question: What signer information does the Nym API publish?
  phrasing_ops: 3
  slug: nym-technologies-api-status-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The circulating-supply API from Nym Technologies — 3 operation(s) for circulating-supply.
  name: Nym Technologies Circulating Supply API
  phrasing_intents:
  - id: get_full_circulating_supply
    intent: Get the full circulating supply
    question: What is the total amount of Nym tokens in circulation right now?
  - id: get_circulating_supply
    intent: Get the circulating supply value
    question: How many Nym tokens are currently circulating?
  - id: get_total_supply
    intent: Get the total supply value
    question: What is the maximum total supply of Nym tokens?
  phrasing_ops: 3
  slug: nym-technologies-circulating-supply-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The contract-cache API from Nym Technologies — 5 operation(s) for contract-cache.
  name: Nym Technologies Contract Cache API
  phrasing_intents:
  - id: get_current_epoch
    intent: Get the current epoch
    question: What epoch is the network currently in?
  - id: get_current_key_rotation_info
    intent: Get key rotation info for the current epoch
    question: When are the keys rotated in the current epoch?
  - id: get_interval_reward_params
    intent: Get interval reward parameters
    question: What reward parameters apply to each reward interval?
  - id: get_legacy_gateways
    intent: List legacy gateways
    question: Which gateways are still running on the legacy network?
  - id: get_legacy_mixnodes
    intent: List legacy mixnodes
    question: Which mixnodes are still on the legacy network?
  phrasing_ops: 5
  slug: nym-technologies-contract-cache-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The dVPN Directory Cache API from Nym Technologies — 9 operation(s) for dvpn directory cache.
  name: Nym Technologies dVPN Directory Cache API
  phrasing_intents:
  - id: getGateways
    intent: List all entry and exit gateways
    question: Which entry and exit gateways are available on the Nym network?
  - id: getGatewayCountries
    intent: List exit gateway countries
    question: Which countries have exit gateways on the Nym network?
  - id: getGatewaysByCountry
    intent: List entry and exit gateways in a country
    question: What entry and exit gateways are available in a given country?
  - id: getEntryGateways
    intent: List entry gateways
    question: Which gateways are entry points to the Nym network?
  - id: getEntryGatewayCountries
    intent: List countries with entry gateways
    question: Which countries have entry gateways on the Nym network?
  - id: getEntryGatewaysByCountry
    intent: List entry gateways in a country
    question: What entry gateways are available in a specific country?
  - id: getExitGateways
    intent: List exit gateways
    question: Which gateways are exit points from the Nym network?
  - id: getExitGatewayCountries
    intent: List countries with exit gateways
    question: Which countries run exit gateways on the dVPN?
  phrasing_ops: 9
  slug: nym-technologies-dvpn-directory-cache-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Ecash API from Nym Technologies — 13 operation(s) for ecash.
  name: Nym Technologies Ecash API
  phrasing_intents:
  - id: batch_redeem_tickets
    intent: Redeem a batch of eCash tickets
    question: How do I redeem a batch of spent eCash tickets at a gateway?
  - id: post_blind_sign
    intent: Blind-sign an eCash deposit
    question: How do I blind-sign an eCash deposit for a ticketbook?
  - id: double_spending_filter_v1
    intent: Check for double-spending of eCash tickets
    question: Is a ticket I received already spent?
  - id: issued_ticketbooks_challenge_commitment
    intent: Challenge a ticketbook commitment
    question: How do I challenge a commitment made for a ticketbook?
  - id: issued_ticketbooks_count
    intent: Count issued ticketbooks
    question: How many ticketbooks have been issued overall?
  - id: issued_ticketbooks_data
    intent: Get issued ticketbook data
    question: Where do I get the data for a ticketbook I issued?
  - id: issued_ticketbooks_for_count
    intent: Count ticketbooks issued for an expiration date
    question: How many ticketbooks were issued for a given expiration date?
  - id: issued_ticketbooks_for
    intent: List ticketbooks issued for an expiration date
    question: Which ticketbooks were issued for a particular expiration date?
  phrasing_ops: 13
  slug: nym-technologies-ecash-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Ecash Global Data API from Nym Technologies — 3 operation(s) for ecash global data.
  name: Nym Technologies Ecash Global Data API
  phrasing_intents:
  - id: coin_indices_signatures
    intent: Get signatures for aggregated coin indices
    question: How do I get the aggregated signatures for all coin indices in an epoch?
  - id: expiration_date_signatures
    intent: Get signatures for aggregated expiration dates
    question: Where do I get the aggregated signatures for coin expiration dates?
  - id: master_verification_key
    intent: Get the master verification key
    question: What is the master verification key for an epoch?
  phrasing_ops: 3
  slug: nym-technologies-ecash-global-data-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Gateways API from Nym Technologies — 3 operation(s) for gateways.
  name: Nym Technologies Gateways API
  phrasing_intents:
  - id: gateways
    intent: List all gateways
    question: Which gateways are running in the Nym network?
  - id: gateways_skinny
    intent: List short gateway summaries
    question: Can I get a lightweight list of gateways with just their identity keys?
  - id: get_gateway
    intent: Get a gateway by identity key
    question: How do I look up one gateway's details from its identity key?
  phrasing_ops: 3
  slug: nym-technologies-gateways-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Mixnodes API from Nym Technologies — 1 operation(s) for mixnodes.
  name: Nym Technologies Mixnodes API
  phrasing_intents:
  - id: get_stats
    intent: Get mixnode statistics
    question: What are the current stats for mixnodes?
  phrasing_ops: 1
  slug: nym-technologies-mixnodes-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The network API from Nym Technologies — 7 operation(s) for network.
  name: Nym Technologies Network API
  phrasing_intents:
  - id: chain_blocks_status
    intent: Get chain block status
    question: What is the current block height and status of the Nym chain?
  - id: chain_status
    intent: Get chain status
    question: Is the Nym chain up and running?
  - id: network_details
    intent: Get network details
    question: What are the details of the Nym network?
  - id: nym_contracts
    intent: List Nym contracts
    question: Which smart contracts are deployed on the Nym network?
  - id: nym_contracts_detailed
    intent: Get detailed Nym contract info
    question: What are the full details of each Nym contract?
  - id: signers_status
    intent: Get signer status summary
    question: Which validators are currently signing on the Nym chain?
  - id: signers_status_detailed
    intent: Get detailed signer status
    question: Which signers are active and what are their statuses?
  phrasing_ops: 7
  slug: nym-technologies-network-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The network-monitor-status API from Nym Technologies — 4 operation(s) for network-monitor-status.
  name: Nym Technologies Network Monitor Status API
  phrasing_intents:
  - id: gateway_core_status_count
    intent: Count a gateway's core status entries
    question: How many core status entries has a Nym gateway published recently?
  - id: gateway_uptime_history
    intent: Get a gateway's uptime history
    question: What has been a gateway's uptime history over time?
  - id: mixnode_core_status_count
    intent: Count a mixnode's core status entries
    question: How many core status entries exist for a mixnode?
  - id: mixnode_uptime_history
    intent: Get a mixnode's uptime history
    question: Can I fetch uptime history for a mixnode?
  phrasing_ops: 4
  slug: nym-technologies-network-monitor-status-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Node Families API from Nym Technologies — 3 operation(s) for node families.
  name: Nym Technologies Node Families API
  phrasing_intents:
  - id: get_families
    intent: List node families
    question: Which node families exist in the network?
  - id: get_family_for_node
    intent: Find the family a node belongs to
    question: Which family does a given node belong to?
  - id: get_family_by_id
    intent: Get a node family by ID
    question: What details are stored for a specific node family?
  phrasing_ops: 3
  slug: nym-technologies-node-families-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Nym Explorer API from Nym Technologies — 2 operation(s) for nym explorer.
  name: Nym Technologies Nym Explorer API
  phrasing_intents:
  - id: nym_nodes
    intent: List Nym nodes
    question: Which mixnodes and validators are in the Nym network?
  - id: node_delegations
    intent: Get delegations to a node
    question: How many Nym tokens are delegated to a particular mixnode?
  phrasing_ops: 2
  slug: nym-technologies-nym-explorer-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Nym Nodes API from Nym Technologies — 15 operation(s) for nym nodes.
  name: Nym Technologies Nym Nodes API
  phrasing_intents:
  - id: get_node_annotation
    intent: Get a node's annotation
    question: What annotation is set on a mixnode?
  - id: get_bonded_nodes
    intent: List nodes that have bonded
    question: Which mixnodes have bonded with the network?
  - id: get_described_nodes
    intent: List nodes with a description
    question: Which nodes have a description set?
  - id: get_historical_performance
    intent: Get a node's historical performance
    question: How has a node performed over time?
  - id: nodes_noise
    intent: List nodes that have noise
    question: Which nodes are currently running noise?
  - id: get_node_performance_history
    intent: Get a Nym node's performance history
    question: Can I export a Nym node's performance history in a particular output format?
  - id: get_current_node_performance
    intent: Get a node's current performance
    question: What is a node's performance right now?
  - id: refresh_described
    intent: Refresh a node's description
    question: Can I update a node's description with a signature?
  phrasing_ops: 15
  slug: nym-technologies-nym-nodes-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Services API from Nym Technologies — 1 operation(s) for services.
  name: Nym Technologies Services API
  phrasing_intents:
  - id: mixnodes
    intent: List mixnodes
    question: Which mixnodes are running in the Nym network?
  phrasing_ops: 1
  slug: nym-technologies-services-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Sessions API from Nym Technologies — 1 operation(s) for sessions.
  name: Nym Technologies Sessions API
  phrasing_intents:
  - id: get_all_sessions
    intent: List node sessions
    question: How many sessions has a Nym node had?
  phrasing_ops: 1
  slug: nym-technologies-sessions-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Status API from Nym Technologies — 5 operation(s) for status.
  name: Nym Technologies Status API
  phrasing_intents:
  - id: build_information
    intent: Get the Nym build information
    question: Which version and build of the Nym software is running?
  - id: health
    intent: Check the node health
    question: Is my Nym node healthy right now?
  - id: config_score_details
    intent: Get a node's config score details
    question: What is the config score for my node?
  - id: submit_gateway_monitoring_results
    intent: Submit gateway monitoring results
    question: How do I report monitoring results for a gateway?
  - id: submit_node_monitoring_results
    intent: Submit node monitoring results
    question: How do I report monitoring results for a node?
  phrasing_ops: 5
  slug: nym-technologies-status-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Summary API from Nym Technologies — 2 operation(s) for summary.
  name: Nym Technologies Summary API
  phrasing_intents:
  - id: summary
    intent: Get a summary of node status
    question: What is the current status of my node?
  - id: summary_history
    intent: Get node status history
    question: What has my node's status looked like over time?
  phrasing_ops: 2
  slug: nym-technologies-summary-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Unstable API from Nym Technologies — 1 operation(s) for unstable.
  name: Nym Technologies Unstable API
  phrasing_intents:
  - id: address
    intent: Look up an account by address
    question: How do I check an account's details from its address?
  phrasing_ops: 1
  slug: nym-technologies-unstable-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The UNSTABLE - DO **NOT** USE API from Nym Technologies — 4 operation(s) for unstable - do **not** use.
  name: Nym Technologies UNSTABLE - DO **NOT** USE API
  phrasing_intents:
  - id: gateway_test_results
    intent: Get test results for a testnet gateway
    question: How do I see the test results for a testnet gateway?
  - id: mixnode_test_results
    intent: Get test results for a testnet mixnode
    question: How do I see the test results for a testnet mixnode?
  - id: latest_monitor_run_report
    intent: Get the latest network monitor run report
    question: What did the most recent network monitor run report?
  - id: monitor_run_report
    intent: Get a network monitor run report
    question: How do I see the details of a specific network monitor run?
  phrasing_ops: 4
  slug: nym-technologies-unstable-do-not-use-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Unstable Nym Nodes API from Nym Technologies — 13 operation(s) for unstable nym nodes.
  name: Nym Technologies Unstable Nym Nodes API
  phrasing_intents:
  - id: nodes_by_addresses
    intent: Look up Nym nodes by address
    question: How do I resolve a list of Nym node addresses to their full records?
  - id: nodes_detailed
    intent: Get full records for Nym nodes
    question: Can I get the full record of every Nym node in an epoch?
  - id: deprecated_gateways_basic
    intent: List all gateways (deprecated)
    question: Is there an older endpoint that returns every gateway regardless of status?
  - id: deprecated_mixnodes_basic
    intent: List only active mixnodes (deprecated)
    question: Is there an older endpoint that returns only active mixnodes?
  - id: nodes_expanded
    intent: Get semi-skimmed node records
    question: Can I get a semi-skimmed list of all Nym nodes?
  - id: nodes_basic_all
    intent: List all Nym nodes
    question: Can I get a skimmed list of every Nym node?
  - id: nodes_basic_active
    intent: List skimmed active Nym nodes
    question: Can I get only the active Nym nodes in skimmed form?
  - id: entry_gateways_basic_active
    intent: List skimmed active entry gateways
    question: Can I get only the active entry gateways in skimmed form?
  phrasing_ops: 13
  slug: nym-technologies-unstable-nym-nodes-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Unstable Nym Nodes v2 API from Nym Technologies — 6 operation(s) for unstable nym nodes v2.
  name: Nym Technologies Unstable Nym Nodes v2 API
  phrasing_intents:
  - id: v2_nodes_expanded
    intent: List all Nym nodes with full details
    question: Which Nym nodes are running on a given epoch?
  - id: v2_nodes_basic_all
    intent: List all Nym nodes (skimmed)
    question: What does the skimmed list of Nym nodes contain?
  - id: v2_entry_gateways_basic_all
    intent: List entry gateway nodes
    question: Which nodes are entry gateways?
  - id: v2_exit_gateways_basic_all
    intent: List exit gateway nodes
    question: Which nodes are exit gateways?
  - id: v2_mixnodes_basic_active
    intent: List active mixnodes
    question: Which mixnodes are currently active?
  - id: v2_mixnodes_basic_all
    intent: List all mixnodes
    question: What mixnodes are in the network?
  phrasing_ops: 6
  slug: nym-technologies-unstable-nym-nodes-v2-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Unstable Nym Nodes v3 API from Nym Technologies — 1 operation(s) for unstable nym nodes v3.
  name: Nym Technologies Unstable Nym Nodes v3 API
  phrasing_intents:
  - id: v3_nodes_expanded
    intent: List bonded Nym nodes
    question: Which Nym nodes are currently bonded?
  phrasing_ops: 1
  slug: nym-technologies-unstable-nym-nodes-v3-api
- baseURL: https://validator.nymtech.net/api
  baseurl_source: declared
  description: The Utility API from Nym Technologies — 4 operation(s) for utility.
  name: Nym Technologies Utility API
  phrasing_intents:
  - id: mixnet_cache_timestamp
    intent: Check last refresh time of the mixnet cache
    question: How fresh is the mixnet data Nym is serving right now?
  - id: node_annotations_cache_timestamp
    intent: Check last refresh time of node annotations cache
    question: How recent is the node annotations data Nym is serving?
  - id: refresh_mixnet_cache
    intent: Request a refresh of the mixnet node cache
    question: How do I force a refresh of the mixnet node cache?
  - id: refresh_node_annotations_cache
    intent: Request a refresh of the node annotations cache
    question: How do I force a refresh of the node annotations cache?
  phrasing_ops: 4
  slug: nym-technologies-utility-api
artifact_total: 53
collections:
- collection_type: open
  name: Node Status API Status API
  slug: open-nym-technologies-api-status-api
- collection_type: open
  name: Node Status API Status circulating-supply API
  slug: open-nym-technologies-circulating-supply-api
- collection_type: open
  name: Node Status API Status contract-cache API
  slug: open-nym-technologies-contract-cache-api
- collection_type: open
  name: Node Status API Status dVPN Directory Cache API
  slug: open-nym-technologies-dvpn-directory-cache-api
- collection_type: open
  name: Node Status API Status Ecash API
  slug: open-nym-technologies-ecash-api
- collection_type: open
  name: Node Status API Status Ecash Global Data API
  slug: open-nym-technologies-ecash-global-data-api
- collection_type: open
  name: Node Status API Status Gateways API
  slug: open-nym-technologies-gateways-api
- collection_type: open
  name: Node Status API Status Mixnodes API
  slug: open-nym-technologies-mixnodes-api
- collection_type: open
  name: Node Status API Status network API
  slug: open-nym-technologies-network-api
- collection_type: open
  name: Node Status API Status network-monitor-status API
  slug: open-nym-technologies-network-monitor-status-api
- collection_type: open
  name: Node Status API Status Node Families API
  slug: open-nym-technologies-node-families-api
- collection_type: open
  name: Node Status API Status Nym Explorer API
  slug: open-nym-technologies-nym-explorer-api
- collection_type: open
  name: Node Status API Status Nym Nodes API
  slug: open-nym-technologies-nym-nodes-api
- collection_type: open
  name: Node Status API Status Services API
  slug: open-nym-technologies-services-api
- collection_type: open
  name: Node Status API Status Sessions API
  slug: open-nym-technologies-sessions-api
- collection_type: open
  name: Node API Status API
  slug: open-nym-technologies-status-api
- collection_type: open
  name: Node Status API Status Summary API
  slug: open-nym-technologies-summary-api
- collection_type: open
  name: Node Status API Status Unstable API
  slug: open-nym-technologies-unstable-api
- collection_type: open
  name: Node Status API Status UNSTABLE - DO **NOT** USE API
  slug: open-nym-technologies-unstable-do-not-use-api
- collection_type: open
  name: Node Status API Status Unstable Nym Nodes API
  slug: open-nym-technologies-unstable-nym-nodes-api
- collection_type: open
  name: Node Status API Status Unstable Nym Nodes v2 API
  slug: open-nym-technologies-unstable-nym-nodes-v2-api
- collection_type: open
  name: Node Status API Status Unstable Nym Nodes v3 API
  slug: open-nym-technologies-unstable-nym-nodes-v3-api
- collection_type: open
  name: Node Status API Status Utility API
  slug: open-nym-technologies-utility-api
common:
- group: other
  href: https://artifacts.apis.io/nym-technologies/capabilities/nym-technologies-capability-edges.yml
  title: Nym Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/nym-technologies-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nym-technologies/overlays/nym-technologies-nym-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nym-technologies-nym-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://nym.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nym.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://nym.com/docs/developers
- group: docs
  title: ''
  type: APIReference
  url: https://nym.com/docs/apis/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://nym.com/docs/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nymtech
- group: company
  title: ''
  type: Blog
  url: https://nym.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nym.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.nym.com
- group: operate
  title: ''
  type: Community
  url: https://forum.nym.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nymtech.net/status/mainnet
- group: operate
  title: ''
  type: Roadmap
  url: https://trello.com/b/qVhBo3e2/nymvpn-public-roadmap
- group: start
  title: ''
  type: SignUp
  url: https://nym.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nym.com/vpn-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nym.com/vpn-privacy-statement
- group: auth
  title: ''
  type: TrustCenter
  url: https://nym.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://nym.com/trust-center/independently-audited
- group: auth
  title: ''
  type: Security
  url: https://nym.com/vdp-bbp
- group: auth
  href: https://artifacts.apis.io/nym-technologies/security/nym-technologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nym-technologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nym-technologies/security/nym-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nym-technologies-domain-security.yml
- group: build
  href: https://artifacts.apis.io/nym-technologies/packages/nym-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/nym-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/nym-technologies/packages/nym-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/nym-technologies-packages.yml
- group: auth
  href: https://artifacts.apis.io/nym-technologies/authentication/nym-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nym-technologies-authentication.yml
- group: design
  href: https://artifacts.apis.io/nym-technologies/conventions/nym-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nym-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/nym-technologies/errors/nym-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nym-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nym-technologies/lifecycle/nym-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nym-technologies-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nym-technologies/lifecycle/nym-technologies-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nym-technologies-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nym-technologies/conformance/nym-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nym-technologies-conformance.yml
- group: operate
  href: https://artifacts.apis.io/nym-technologies/changelog/nym-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nym-technologies-changelog.yml
- group: design
  href: https://artifacts.apis.io/nym-technologies/data-model/nym-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nym-technologies-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nym-technologies/mcp/nym-technologies-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nym-technologies-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nym-technologies/llms/nym-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nym-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/nym-technologies/well-known/nym-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nym-technologies-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nym-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nym-technologies/terms/nym-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nym-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nym-technologies/privacy/nym-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nym-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nym-technologies/compliance/nym-technologies-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nym-technologies-compliance.yml
- group: other
  href: https://artifacts.apis.io/nym-technologies/eligibility/nym-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nym-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nym-technologies/ai-preferences/nym-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nym-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nym-technologies/data-license/nym-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nym-technologies-data-license.yml
created: '2026-07-17'
description: Nym Technologies SA builds Nym, an open-source decentralized privacy infrastructure. Its flagship product NymVPN is a decentralized VPN built on the Nym mixnet, a multi-layer network of mix nodes that shuffles and delays packets to protect metadata (who talks to whom, when, and from where), not just IP addresses, using the Sphinx packet format, cover traffic, and zero-knowledge ecash (zk-nyms) for anonymous, unlinkable payments. The network is incentivized by the NYM token on the Nyx (Cosmos SDK) blockchain. Nym publishes a public Nym API (validator / nym-api) and a Node Status API for querying mixnodes, gateways, ecash signatures, epochs, rewards and network status, plus Rust and TypeScript SDKs (mix-fetch, mix-tunnel, mix-dns, mix-websocket) for routing arbitrary traffic through the mixnet.
image: https://nym.com/docs/images/Nym_meta_Image.png
layout: provider
modified: '2026-07-20'
name: Nym Technologies
nav: Providers
network: true
overview: 'Nym Technologies publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including API Status API, Circulating Supply API, Contract Cache API, and 20 more. Tagged areas include Company, Privacy, VPN, Mixnet, and Cryptography.


  The Nym Technologies catalog on APIs.io includes 1 Spectral governance ruleset.


  Nym Technologies'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, signup flow, and 35 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Nym Technologies API Rules
  rule_count: 49
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 10
  slug: nym-technologies-rules
score:
  band: strong
  composite: 56.4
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
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.42
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 46.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 56.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 95.7
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/nym-technologies/nym-technologies-2026-08-07T185831.png
security:
- kind: authentication
  name: Nym Technologies Authentication
  slug: nym-technologies-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Nym Technologies Domain Security
  slug: nym-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nym Technologies Vulnerability Disclosure
  slug: nym-technologies-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Nym Technologies Trust Center
  slug: nym-technologies-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: Explore Nym nodes and families
  slug: nym-technologies-explore-nym-nodes
  url: https://artifacts.apis.io/nym-technologies/skills/nym-technologies-explore-nym-nodes.md
- name: Query Nym network status
  slug: nym-technologies-query-network-status
  url: https://artifacts.apis.io/nym-technologies/skills/nym-technologies-query-network-status.md
slug: nym-technologies
tags:
- Company
- Privacy
- VPN
- Mixnet
- Cryptography
- Decentralized
- Networking
- Web3
- Blockchain
- Anonymity
- Zero Knowledge
- Security
website: https://nym.com
---
