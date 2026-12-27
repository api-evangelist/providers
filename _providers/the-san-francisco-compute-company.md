---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 2
  name: The San Francisco Compute Company Agentic Access
  operation_count: 65
  slug: the-san-francisco-compute-company-agentic-access
  summary_line: 65 operations · 30 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: The authenticated account and logged-in user.
  name: The San Francisco Compute Company Account API
  phrasing_intents:
  - id: getMe
    intent: Get my account and user details
    question: Which account and user does my current token belong to?
  phrasing_ops: 1
  slug: the-san-francisco-compute-company-account-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Deployment automations that maintain a fleet of instances, including spot deployments that buy capacity up to a maximum price.
  name: The San Francisco Compute Company Deployments API
  phrasing_intents:
  - id: create_deployment
    intent: Create a capacity deployment
    question: Can I create a deployment using capacity I already own?
  - id: list_deployments
    intent: List deployments in a workspace
    question: Which deployments are running in my workspace?
  - id: delete_deployment
    intent: Delete a deployment
    question: How do I tear down a deployment I no longer need?
  - id: get_deployment
    intent: Get a deployment
    question: What instance template and target count does a deployment use?
  - id: patch_deployment
    intent: Update a deployment's configuration
    question: How do I change the instance template of an existing deployment?
  phrasing_ops: 5
  slug: the-san-francisco-compute-company-deployments-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: The Feature Flags API from The San Francisco Compute Company — 2 operation(s) for feature flags.
  name: The San Francisco Compute Company Feature Flags API
  phrasing_intents:
  - id: listUserFeatureFlags
    intent: List feature flags I can see
    question: Which feature flags am I currently enrolled in?
  - id: setFeatureFlagEnrollment
    intent: Enroll or unenroll in a feature flag
    question: How do I turn a feature flag on or off for myself?
  phrasing_ops: 2
  slug: the-san-francisco-compute-company-feature-flags-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Custom machine images for instances.
  name: The San Francisco Compute Company Images API
  phrasing_intents:
  - id: create_image
    intent: Create an image and start a multipart upload
    question: How do I start uploading a new image?
  - id: list_images
    intent: List images in a workspace
    question: Which public images are available to launch instances from?
  - id: delete_image
    intent: Delete an image
    question: How do I remove an image I no longer need?
  - id: fetch_image
    intent: Get an image by ID
    question: What details are stored on a specific image?
  - id: complete_image_upload
    intent: Finalize a multipart image upload
    question: How do I finish uploading an image once all parts are done?
  - id: download_image
    intent: Get a presigned URL to download an image
    question: How do I download an image I uploaded?
  - id: create_image_upload_part_url
    intent: Get a presigned part upload URL
    question: Can I get a presigned URL to upload a single part of a multi-part image?
  - id: reinstate_image
    intent: Reinstate a revoked image
    question: How do I make a revoked image available for new instances again?
  phrasing_ops: 9
  slug: the-san-francisco-compute-company-images-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Browse available instance SKU property definitions.
  name: The San Francisco Compute Company Instance SKU Catalog API
  phrasing_intents:
  - id: list_instance_sku_property_catalog
    intent: List instance SKU property keys and values
    question: Which property keys and allowed values does the instance SKU catalog expose?
  phrasing_ops: 1
  slug: the-san-francisco-compute-company-instance-sku-catalog-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: The Instance SKUs API from The San Francisco Compute Company — 4 operation(s) for instance skus.
  name: The San Francisco Compute Company Instance SKUs API
  phrasing_intents:
  - id: list_instance_skus
    intent: List instance SKUs available to buy
    question: Which compute instance SKUs are available in a region?
  - id: list_instance_sku_availability
    intent: Check instance SKU availability by region
    question: Is a particular instance SKU available in a region?
  - id: get_instance_sku
    intent: Get an instance SKU's properties
    question: What are the properties of a specific instance SKU?
  - id: get_instance_sku_availability
    intent: Get one SKU's capacity schedule
    question: When is a single instance SKU available?
  phrasing_ops: 4
  slug: the-san-francisco-compute-company-instance-skus-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Reusable instance configuration.
  name: The San Francisco Compute Company Instance Templates API
  phrasing_intents:
  - id: create_instance_template
    intent: Create an instance template
    question: How do I create a reusable template for my instances?
  - id: list_instance_templates
    intent: List instance templates
    question: Which instance templates are available to me?
  - id: delete_instance_template
    intent: Delete an instance template
    question: How do I delete an instance template I no longer use?
  - id: fetch_instance_template
    intent: Get an instance template
    question: What image and settings does a given instance template use?
  phrasing_ops: 4
  slug: the-san-francisco-compute-company-instance-templates-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Spin up instances in a capacity to use your available compute.
  name: The San Francisco Compute Company Instances API
  phrasing_intents:
  - id: create_instance
    intent: Create an instance
    question: How do I launch a new instance from an image?
  - id: list_instances
    intent: List instances
    question: Which instances are running in my workspace?
  - id: batch_patch_instances
    intent: Update several instances at once
    question: Can I change the tags on many instances in one request?
  - id: delete_instance
    intent: Delete an instance
    question: How do I permanently delete an instance?
  - id: fetch_instance
    intent: Get an instance
    question: What are the details of one instance?
  - id: update_instance
    intent: Rename or retag an instance
    question: Can I change an instance's name or tags?
  - id: get_instance_logs
    intent: Get an instance's logs
    question: Where can I read the boot logs of an instance?
  - id: replace_instance
    intent: Replace an instance with a new image
    question: How do I reboot an instance with a fresh image?
  phrasing_ops: 10
  slug: the-san-francisco-compute-company-instances-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: 'Read-only orderbook visibility: bid/ask spread, depth, open and filled orders, and historical fills, keyed on hardware requirements + delivery window.'
  name: The San Francisco Compute Company Orderbook API
  phrasing_intents:
  - id: get_orderbook_depth
    intent: Get aggregated market depth for a window
    question: What is the aggregated buy and sell depth for my requirements over a delivery window?
  - id: list_orderbook_fills
    intent: List contracts that filled in the market
    question: Which contracts filled on hardware matching my requirements for a window?
  - id: get_orderbook_quote
    intent: Get the best bid and ask for a window
    question: What is the best bid and ask for my requirements over a delivery window?
  - id: list_orderbook_windows
    intent: List SKUs with resting orders in a time range
    question: Which instance SKUs have resting orders in a given time range?
  phrasing_ops: 4
  slug: the-san-francisco-compute-company-orderbook-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: 'Estimate an order before placing it: filled price, fee, and operational notices.'
  name: The San Francisco Compute Company Orders API
  phrasing_intents:
  - id: get_order_preview
    intent: Estimate a buy or sell order
    question: Can I get an estimated price and slippage before placing a buy or sell order?
  - id: create_order
    intent: Place a buy or sell order
    question: How do I place a buy order for a pool's instance SKU?
  - id: list_orders
    intent: List buy and sell orders
    question: Which buy and sell orders have I placed?
  - id: cancel_order
    intent: Cancel an order
    question: How do I cancel a buy or sell order?
  - id: fetch_order
    intent: Get an order
    question: What is the status of one order I placed?
  phrasing_ops: 5
  slug: the-san-francisco-compute-company-orders-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: A bucket of owned compute balance over time.
  name: The San Francisco Compute Company Pools API
  phrasing_intents:
  - id: create_pool_transfer
    intent: Move compute from one pool to another
    question: How do I move some nodes from a pool into another pool?
  - id: list_pool_transfers
    intent: List transfers between pools
    question: Which transfers have moved compute between pools?
  - id: fetch_pool_transfer
    intent: Get a pool transfer
    question: What is the status of a specific pool transfer?
  - id: create_pool
    intent: Create a compute pool
    question: How do I create a new pool to hold compute?
  - id: list_pools
    intent: List compute pools
    question: What compute pools exist in my workspace?
  - id: delete_pool
    intent: Delete a compute pool
    question: How do I delete a pool that is no longer used?
  - id: fetch_pool
    intent: Get a compute pool
    question: What is the schedule of a particular pool?
  - id: update_pool
    intent: Rename or retag a compute pool
    question: Can I rename an existing pool?
  phrasing_ops: 8
  slug: the-san-francisco-compute-company-pools-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Market automations that maintain capacity by placing buy/sell orders.
  name: The San Francisco Compute Company Procurements API
  phrasing_intents:
  - id: create_procurement
    intent: Create a compute procurement
    question: How do I buy and sell compute automatically at a target price?
  - id: list_procurements
    intent: List compute procurements
    question: Which compute procurements exist in my workspace?
  - id: delete_procurement
    intent: Delete a compute procurement
    question: How do I stop a procurement and cancel its standing orders?
  - id: get_procurement
    intent: Get a compute procurement
    question: What are the settings of one procurement?
  - id: patch_procurement
    intent: Update a compute procurement
    question: Can I raise the maximum buy price on an existing procurement?
  phrasing_ops: 5
  slug: the-san-francisco-compute-company-procurements-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Read-only access to users within the caller's organization.
  name: The San Francisco Compute Company Users API
  phrasing_intents:
  - id: list_users_handler
    intent: List users in my organization
    question: Who are the users in my organization?
  - id: get_user_handler
    intent: Get a user's details
    question: How do I look up a user by ID?
  phrasing_ops: 2
  slug: the-san-francisco-compute-company-users-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Resource containers scoped to an account.
  name: The San Francisco Compute Company Workspaces API
  phrasing_intents:
  - id: create_workspace_handler
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: list_workspaces_handler
    intent: List workspaces
    question: Which workspaces exist in my account?
  - id: delete_workspace_handler
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: get_workspace_handler
    intent: Get a workspace
    question: What are the details of a workspace?
  - id: patch_workspace_handler
    intent: Rename a workspace
    question: Can I rename an existing workspace?
  phrasing_ops: 5
  slug: the-san-francisco-compute-company-workspaces-api
artifact_total: 37
collections:
- collection_type: open
  name: sfc-api Account API
  slug: open-the-san-francisco-compute-company-account-api
- collection_type: open
  name: sfc-api Account Deployments API
  slug: open-the-san-francisco-compute-company-deployments-api
- collection_type: open
  name: sfc-api Account Feature Flags API
  slug: open-the-san-francisco-compute-company-feature-flags-api
- collection_type: open
  name: sfc-api Account Images API
  slug: open-the-san-francisco-compute-company-images-api
- collection_type: open
  name: sfc-api Account Instance SKU Catalog API
  slug: open-the-san-francisco-compute-company-instance-sku-catalog-api
- collection_type: open
  name: sfc-api Account Instance SKUs API
  slug: open-the-san-francisco-compute-company-instance-skus-api
- collection_type: open
  name: sfc-api Account Instance Templates API
  slug: open-the-san-francisco-compute-company-instance-templates-api
- collection_type: open
  name: sfc-api Account Instances API
  slug: open-the-san-francisco-compute-company-instances-api
- collection_type: open
  name: sfc-api Account Orderbook API
  slug: open-the-san-francisco-compute-company-orderbook-api
- collection_type: open
  name: sfc-api Account Orders API
  slug: open-the-san-francisco-compute-company-orders-api
- collection_type: open
  name: sfc-api Account Pools API
  slug: open-the-san-francisco-compute-company-pools-api
- collection_type: open
  name: sfc-api Account Procurements API
  slug: open-the-san-francisco-compute-company-procurements-api
- collection_type: open
  name: sfc-api Account Users API
  slug: open-the-san-francisco-compute-company-users-api
- collection_type: open
  name: sfc-api Account Workspaces API
  slug: open-the-san-francisco-compute-company-workspaces-api
common:
- group: company
  title: ''
  type: Blog
  url: https://sfcompute.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://sfcompute.com/news/rss.xml
- group: commercial
  href: https://artifacts.apis.io/the-san-francisco-compute-company/plans/the-san-francisco-compute-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-san-francisco-compute-company-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.sfcompute.com/
- group: other
  href: https://artifacts.apis.io/the-san-francisco-compute-company/capabilities/the-san-francisco-compute-company-capability-edges.yml
  title: The San Francisco Compute Company Business Capability Map
  type: CapabilityMap
  url: capabilities/the-san-francisco-compute-company-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sfcompute.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sfcompute.com/preview/using-the-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sfcompute.com/preview/api-reference/account/get-the-authenticated-account-and-logged-in-user
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sfcompute.com/preview/quick-start
- group: company
  title: ''
  type: Blog
  url: https://sfcompute.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://sfcompute.com/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.sfcompute.com/preview/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sfcompute
- group: operate
  title: ''
  type: Support
  url: mailto:support@sfcompute.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sfcompute.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sfcompute.com/prices
- group: start
  title: ''
  type: SignUp
  url: https://sfcompute.com/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://sfcompute.com/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sfcompute.com/legal
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sfcompute.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sfcompute
- group: build
  href: https://artifacts.apis.io/the-san-francisco-compute-company/packages/the-san-francisco-compute-company-packages.yml
  title: ''
  type: Packages
  url: packages/the-san-francisco-compute-company-packages.yml
- group: build
  href: https://artifacts.apis.io/the-san-francisco-compute-company/packages/the-san-francisco-compute-company-packages.yml
  title: ''
  type: SDKs
  url: packages/the-san-francisco-compute-company-packages.yml
- group: build
  href: https://artifacts.apis.io/the-san-francisco-compute-company/cli/the-san-francisco-compute-company-cli.yml
  title: ''
  type: CLI
  url: cli/the-san-francisco-compute-company-cli.yml
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/mcp/the-san-francisco-compute-company-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/the-san-francisco-compute-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/llms/the-san-francisco-compute-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-san-francisco-compute-company-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/well-known/the-san-francisco-compute-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-san-francisco-compute-company-well-known.yml
- group: auth
  href: https://artifacts.apis.io/the-san-francisco-compute-company/authentication/the-san-francisco-compute-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-san-francisco-compute-company-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/conventions/the-san-francisco-compute-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-san-francisco-compute-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/conventions/the-san-francisco-compute-company-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/the-san-francisco-compute-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/errors/the-san-francisco-compute-company-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-san-francisco-compute-company-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/lifecycle/the-san-francisco-compute-company-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-san-francisco-compute-company-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.sfcompute.com/preview/roadmap
- group: operate
  href: https://artifacts.apis.io/the-san-francisco-compute-company/changelog/the-san-francisco-compute-company-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/the-san-francisco-compute-company-changelog.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/data-model/the-san-francisco-compute-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-san-francisco-compute-company-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/conformance/the-san-francisco-compute-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-san-francisco-compute-company-conformance.yml
- group: other
  href: https://artifacts.apis.io/the-san-francisco-compute-company/overlays/the-san-francisco-compute-company-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/the-san-francisco-compute-company-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/the-san-francisco-compute-company/security/the-san-francisco-compute-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-san-francisco-compute-company-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/skills/the-san-francisco-compute-company-sf-cli.md
  title: ''
  type: AgentSkill
  url: skills/the-san-francisco-compute-company-sf-cli.md
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/agentic-access/the-san-francisco-compute-company-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-san-francisco-compute-company-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/the-san-francisco-compute-company/terms/the-san-francisco-compute-company-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-san-francisco-compute-company-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/the-san-francisco-compute-company/deprecation/the-san-francisco-compute-company-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/the-san-francisco-compute-company-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/the-san-francisco-compute-company/compliance/the-san-francisco-compute-company-compliance.yml
  title: ''
  type: Attestations
  url: compliance/the-san-francisco-compute-company-compliance.yml
- group: other
  href: https://artifacts.apis.io/the-san-francisco-compute-company/eligibility/the-san-francisco-compute-company-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-san-francisco-compute-company-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/the-san-francisco-compute-company/data-license/the-san-francisco-compute-company-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-san-francisco-compute-company-data-license.yml
created: '2026-07-17'
description: The San Francisco Compute Company (SF Compute) runs large-scale, vetted GPU clusters and operates a compute marketplace where buyers reserve H100/H200 capacity by the hour and sellers resell unused compute back into the market with no long-term lock-in. Its public preview REST API (api.sfcompute.com, base path /preview/v2) and the `sf` CLI let developers buy and sell compute via orders and an orderbook, manage pools of reserved balance, launch and operate GPU instances from images and templates, run procurements and deployments, and organize resources across workspaces with roles, grants, and tags. Authentication is a Bearer token (sk_live_ API key). The API is documented on a Mintlify docs site with a per-operation OpenAPI reference, an llms.txt index, and an official agent skill.
finops:
- has_sources: true
  method: derived
  name: The San Francisco Compute Company Finops
  primary_unit: gpu/hr
  service_category: ''
  slug: the-san-francisco-compute-company-finops
  template: false
image: https://sfcompute.com/icon.svg
layout: provider
modified: '2026-10-06'
name: The San Francisco Compute Company
nav: Providers
network: true
overview: 'The San Francisco Compute Company publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Deployments API, Feature Flags API, and 11 more. Tagged areas include Company, GPU, Compute, Cloud Infrastructure, and Artificial Intelligence.


  The The San Francisco Compute Company catalog on APIs.io includes 1 Spectral governance ruleset.


  The San Francisco Compute Company''s developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, support, pricing, and 38 more developer resources.'
plans:
- name: The San Francisco Compute Company Plans Pricing
  plan_count: 3
  slug: the-san-francisco-compute-company-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: The San Francisco Compute Company API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 11
  slug: the-san-francisco-compute-company-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.27
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 70.0
    developer_ergonomics: 76.7
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/the-san-francisco-compute-company/the-san-francisco-compute-company-2026-08-17T082343.png
security:
- kind: authentication
  name: The San Francisco Compute Company Authentication
  slug: the-san-francisco-compute-company-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: The San Francisco Compute Company Domain Security
  slug: the-san-francisco-compute-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Buy compute and launch a GPU instance
  slug: the-san-francisco-compute-company-buy-and-launch
  url: https://artifacts.apis.io/the-san-francisco-compute-company/skills/the-san-francisco-compute-company-buy-and-launch.md
- name: Resell idle compute capacity
  slug: the-san-francisco-compute-company-sell-idle-compute
  url: https://artifacts.apis.io/the-san-francisco-compute-company/skills/the-san-francisco-compute-company-sell-idle-compute.md
- name: sf-cli
  slug: the-san-francisco-compute-company-sf-cli
  url: https://artifacts.apis.io/the-san-francisco-compute-company/skills/the-san-francisco-compute-company-sf-cli.md
slug: the-san-francisco-compute-company
tags:
- Company
- GPU
- Compute
- Cloud Infrastructure
- Artificial Intelligence
- Machine Learning
- Compute Marketplace
- Reselling
- Infrastructure
website: https://www.sfcompute.com/
---
