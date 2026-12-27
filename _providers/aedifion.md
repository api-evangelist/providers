---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 44.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: mqtts://mqtt.aedifion.io:8883
  baseurl_source: declared
  description: MQTT 3.1.1 broker interface at mqtt.aedifion.io for streaming building telemetry into and out of the aedifion.io platform. TLS-only (ports 8883 for native MQTT, 9001 for MQTT over WebSockets), usernam
  name: aedifion MQTT API
  slug: aedifion-mqtt-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing AI related resources.
  name: Aedifion AI API
  phrasing_intents:
  - id: post_chat
    intent: Chat with the AI assistant
    question: How do I send a message to the AI assistant in a specific conversation thread?
  - id: delete_user_conversation_thread
    intent: Delete an AI conversation thread
    question: How do I delete a conversation thread with the AI assistant?
  - id: get_chat_history
    intent: Get the chat history of a thread
    question: What did we chat about in a particular conversation thread?
  - id: get_user_conversation_threads
    intent: List my AI conversation threads
    question: Which conversation threads have I had with the AI assistant?
  phrasing_ops: 4
  slug: aedifion-ai-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing alerts and related resources.
  name: Aedifion Alert API
  phrasing_intents:
  - id: post_alert_discrete
    intent: Create a discrete value alert
    question: How do I alert when a datapoint's value is one of a set of codes?
  - id: post_alert_threshold
    intent: Create a threshold alert
    question: How do I create an alert that triggers when a datapoint crosses a threshold?
  - id: post_alert_throughput
    intent: Create a throughput alert
    question: How do I alert when a datapoint's throughput drops below a level?
  - id: delete_alert_new
    intent: Delete an alert
    question: How do I permanently remove an alert I no longer need?
  - id: get_alert
    intent: Get an alert's details
    question: What thresholds and values does a given alert use?
  - id: patch_alert
    intent: Update an existing alert
    question: How do I change the thresholds on an alert I already created?
  - id: disable_alert
    intent: Pause an alert
    question: How do I temporarily stop an alert from firing?
  - id: enable_alert
    intent: Reactivate an alert
    question: How do I turn an alert back on after pausing it?
  phrasing_ops: 8
  slug: aedifion-alert-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing analytics and related resources.
  name: Aedifion Analytics API
  phrasing_intents:
  - id: get_component_results
    intent: Get analysis results for a component
    question: What analysis results are stored for a specific component in my project?
  - id: get_components_kpi_aggregation
    intent: Aggregate KPI results across components
    question: How do I get energy or cost KPIs averaged across several components?
  - id: get_analysis_components
    intent: List components in a project with signal colors
    question: Which components in my project have analysis results yet?
  - id: get_analysis_functions
    intent: List available analytics functions
    question: What analytics functions can I apply to energy data?
  - id: post_analysis_instance
    intent: Create an analysis instance
    question: How do I set up a new analysis for a component?
  - id: delete_analysis_instance
    intent: Delete an analysis instance
    question: How do I remove an analysis instance I no longer need?
  - id: get_analysis_instance
    intent: Get an analysis instance
    question: What function and settings does a specific analysis instance use?
  - id: put_analysis_instance
    intent: Update an analysis instance
    question: Can I change the function or name of an existing analysis instance?
  phrasing_ops: 25
  slug: aedifion-analytics-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing companies and related resources.
  name: Aedifion Company API
  phrasing_intents:
  - id: get_company
    intent: List projects and users in the company
    question: Which projects and users are defined in my company?
  - id: put_company
    intent: Update the company's details
    question: How do I change my company's address or phone number?
  - id: delete_company_avatar
    intent: Remove the company avatar
    question: How do I remove the company's logo image?
  - id: post_company_avatar
    intent: Upload a company avatar
    question: How do I upload a logo image for my company?
  - id: delete_company_file
    intent: Delete a company document
    question: How do I delete a file from the company document database?
  - id: get_company_file
    intent: Download a company document
    question: How do I download a file from the company document database?
  - id: post_company_file
    intent: Upload a file to the company document database
    question: How do I upload a new file to the company document database?
  - id: put_company_file
    intent: Replace a company document
    question: How do I overwrite an existing file in the company document database?
  phrasing_ops: 29
  slug: aedifion-company-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing components and related resources.
  name: Aedifion Component API
  phrasing_intents:
  - id: get_component_attribute_definitions
    intent: List a component's attribute definitions
    question: What attributes can I define on a component?
  - id: get_component_pins
    intent: List a component's pins
    question: Which pins are defined on a component?
  - id: get_components
    intent: List components available for projects
    question: Which components can I use in a project?
  phrasing_ops: 3
  slug: aedifion-component-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing controls apps and related resources.
  name: Aedifion Controls API
  phrasing_intents:
  - id: get_controls_algorithms_by_component
    intent: List controls algorithms for abstract components
    question: Which controls algorithms and their variations exist for abstract components in my project?
  - id: delete_controls_app
    intent: Delete a controls app
    question: Can I delete a controls app from my project?
  - id: post_controls_app
    intent: Create a controls app for a component
    question: How do I create a controls app that runs an algorithm on a component?
  - id: post_controls_app_custom
    intent: Create a custom controls app
    question: How do I create a custom controls app that writes to event streams?
  - id: get_controls_app
    intent: Get a controls app in a project
    question: How do I read the configuration of one controls app?
  - id: get_controls_app_logs
    intent: Get logs of a controls app
    question: Where can I see the logs of a controls app?
  - id: post_controls_app_run
    intent: Run or stop a controls app
    question: How do I start or stop a single controls app?
  - id: get_controls_apps
    intent: List controls apps in a project
    question: Which controls apps exist in my project?
  phrasing_ops: 11
  slug: aedifion-controls-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing datapoints and related resources.
  name: Aedifion Datapoint API
  phrasing_intents:
  - id: delete_datapoint
    intent: Delete a data point
    question: How do I delete a data point from a project?
  - id: get_datapoint
    intent: Get a data point's details
    question: What are the safety bounds and tags on a setpoint data point?
  - id: put_datapoint
    intent: Change a data point's setpoint bounds
    question: How do I raise the maximum value a setpoint can be written to?
  - id: delete_datapoint_favorite
    intent: Remove a data point from favorites
    question: How do I remove a data point from my personal favorites?
  - id: post_datapoint_favorite
    intent: Mark a data point as a favorite
    question: How do I mark a data point as a personal favorite?
  - id: post_datapoint_setpoint
    intent: Write a setpoint value
    question: How do I send a setpoint value to a BACnet data point?
  - id: get_datapoint_setpoint
    intent: Check a setpoint write's ack
    question: Did my setpoint write actually get accepted by the building network?
  - id: post_datapoint_tag
    intent: Add a tag to a data point
    question: How do I tag a data point with a new tag?
  phrasing_ops: 12
  slug: aedifion-datapoint-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Meta management resources.
  name: Aedifion Meta API
  phrasing_intents:
  - id: ping
    intent: Ping the API server
    question: Is the aedifion API server up?
  - id: get_labels_definitions
    intent: Get the definitions of labels
    question: What do the labels in the API mean?
  - id: get_labels_systems
    intent: List label systems
    question: Which label systems are available?
  - id: get_api_version
    intent: Get the API version
    question: Which version of the API am I using?
  - id: get_endpoints
    intent: List available API endpoints
    question: Which endpoints does the API expose?
  - id: get_api_readiness
    intent: Check API readiness
    question: Is the API ready to accept requests?
  phrasing_ops: 6
  slug: aedifion-meta-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing projects and related resources.
  name: Aedifion Project API
  phrasing_intents:
  - id: delete_project
    intent: Delete a project and its resources
    question: How do I delete a project and everything in it?
  - id: get_project
    intent: Get a project's details
    question: What are the details of a project, like its name and status?
  - id: put_project
    intent: Update a project's details
    question: Can I change a project's name or address?
  - id: post_ai_assistant_consent
    intent: Grant or revoke AI assistant consent
    question: Can I let the AI assistant process a project's data?
  - id: get_alerts
    intent: List a project's alerts
    question: What alerts are raised in a project?
  - id: delete_project_avatar
    intent: Remove a project's avatar image
    question: How do I remove the picture showing a project?
  - id: post_project_avatar
    intent: Upload an avatar image for a project
    question: How do I upload a picture to represent a project?
  - id: get_project_comments
    intent: List a project's comments
    question: What comments have been left on a project?
  phrasing_ops: 83
  slug: aedifion-project-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Accessing realm-level resources.
  name: Aedifion Realm API
  phrasing_intents:
  - id: post_company_project
    intent: Create a project for a company
    question: How do I create a new project for one of my companies?
  - id: post_project_setup
    intent: Provision backend resources for a project
    question: How do I provision the load balancing group and storage for a project?
  - id: get_companies
    intent: List companies in the realm
    question: Which companies exist in my realm?
  - id: post_project_journey_sync
    intent: Synchronize project journey data
    question: How do I sync journey data for several projects at once?
  - id: delete_user_realm_role
    intent: Remove a realm role from a user
    question: How do I revoke a realm role from a user?
  - id: post_user_realm_role
    intent: Assign a realm role to a user
    question: How do I give a user a realm role?
  - id: get_realm_roles
    intent: List available realm roles
    question: What realm roles are available to assign?
  phrasing_ops: 7
  slug: aedifion-realm-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing tasks and related resources.
  name: Aedifion Task API
  phrasing_intents:
  - id: post_task
    intent: Create a task in a project
    question: How do I create a new task in a project?
  - id: delete_task_comment
    intent: Delete a task comment
    question: How do I remove a comment from a task?
  - id: get_task_comment
    intent: Get a task comment
    question: What does a specific task comment say?
  - id: put_task_comment
    intent: Edit a task comment
    question: How do I change the text of a comment on a task?
  - id: delete_task
    intent: Delete a task
    question: How do I delete a task?
  - id: get_task
    intent: Get a task
    question: What is the status and priority of a task?
  - id: put_task
    intent: Edit a task
    question: How do I change a task's status or assignee?
  - id: get_task_comments
    intent: List comments on a task
    question: What comments have been left on a task?
  phrasing_ops: 9
  slug: aedifion-task-api
- baseURL: https://api.aedifion.io
  baseurl_source: declared
  description: Creating, modifying, and accessing users and related resources.
  name: Aedifion User API
  phrasing_intents:
  - id: delete_user
    intent: Delete my user account
    question: How do I permanently delete my user account and all its resources?
  - id: get_user
    intent: Get my user profile details
    question: What are my name, email and phone number in aedifion?
  - id: put_user
    intent: Update my user profile
    question: How do I change my email address or phone number?
  - id: delete_user_avatar
    intent: Remove my profile picture
    question: How do I clear my profile image?
  - id: post_user_avatar
    intent: Upload a profile picture
    question: How do I upload a photo to my profile?
  - id: get_user_favorites
    intent: List my favorite data points
    question: Which data points have I marked as favorites?
  - id: put_user_password
    intent: Change my password
    question: How do I change my password?
  - id: get_user_projects
    intent: List my projects
    question: Which projects am I authorized to access?
  phrasing_ops: 11
  slug: aedifion-user-api
- baseURL: mqtts://mqtt.aedifion.io:8883
  baseurl_source: declared
  description: The Time Series API from Aedifion — 2 operation(s) for time series.
  name: Aedifion Time Series API
  phrasing_intents:
  - id: get_datapoint_timeseries
    intent: Get one data point's time series
    question: How do I get the temperature readings for a single sensor over a date range?
  - id: get_project_timeseries
    intent: Get time series for several data points
    question: Can I fetch time series for a whole list of data points at once?
  phrasing_ops: 2
  slug: aedifion-time-series-api
artifact_total: 30
asyncapis:
- description: ''
  name: Aedifion Event Surface
  slug: aedifion-event-surface
- description: Event-driven interface to the aedifion.io building operations platform. The broker carries three topic families - building timeseries observations, semantic metadata, and control commands - namespaced
  name: aedifion MQTT API
  slug: aedifion-mqtt-asyncapi
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.aedifion.io/en/products/io/quota/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aedifion.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/aedifion/capabilities/aedifion-capability-edges.yml
  title: Aedifion Business Capability Map
  type: CapabilityMap
  url: capabilities/aedifion-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.aedifion.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aedifion.io/en/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aedifion.io/en/
- group: docs
  title: ''
  type: APIReference
  url: https://api.aedifion.io/ui/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aedifion.io/en/developers/http-api/
- group: operate
  title: ''
  type: Support
  url: https://www.aedifion.com/kontakt
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.aedifion.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.aedifion.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aedifion
- group: start
  title: ''
  type: SignUp
  url: https://www.aedifion.io/login
- group: start
  title: ''
  type: Login
  url: https://www.aedifion.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aedifion.com/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aedifion.com/datenschutz
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aedifion.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aedifion.io/en/changelog/
- group: auth
  title: ''
  type: Compliance
  url: https://www.aedifion.com/sicherheit
- group: docs
  href: https://artifacts.apis.io/aedifion/openapi/_original/aedifion-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/aedifion-openapi.yml
- group: docs
  href: https://artifacts.apis.io/aedifion/asyncapi/aedifion-mqtt-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/aedifion-mqtt-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/aedifion/llms/aedifion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aedifion-llms.txt
- group: agent
  href: https://artifacts.apis.io/aedifion/well-known/aedifion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aedifion-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aedifion/authentication/aedifion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aedifion-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aedifion/scopes/aedifion-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aedifion-scopes.yml
- group: design
  href: https://artifacts.apis.io/aedifion/conventions/aedifion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aedifion-conventions.yml
- group: design
  href: https://artifacts.apis.io/aedifion/conventions/aedifion-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aedifion-conventions.yml
- group: design
  href: https://artifacts.apis.io/aedifion/errors/aedifion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aedifion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aedifion/lifecycle/aedifion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aedifion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aedifion/conformance/aedifion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aedifion-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aedifion/security/aedifion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aedifion-domain-security.yml
- group: design
  href: https://artifacts.apis.io/aedifion/data-model/aedifion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aedifion-data-model.yml
- group: operate
  href: https://artifacts.apis.io/aedifion/changelog/aedifion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aedifion-changelog.yml
- group: operate
  href: https://artifacts.apis.io/aedifion/rate-limits/aedifion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aedifion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aedifion/plans/aedifion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aedifion-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/aedifion/packages/aedifion-packages.yml
  title: ''
  type: Packages
  url: packages/aedifion-packages.yml
- group: agent
  href: https://artifacts.apis.io/aedifion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/aedifion/overlays/aedifion-http-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aedifion-http-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/aedifion/security/aedifion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aedifion-trust-center.yml
- group: start
  title: ''
  type: Console
  url: https://api.aedifion.io/ui/
- group: design
  href: https://artifacts.apis.io/aedifion/asyncapi/aedifion-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/aedifion-event-surface.yml
- group: design
  href: https://artifacts.apis.io/aedifion/components/aedifion-components.yml
  title: ''
  type: Components
  url: components/aedifion-components.yml
- group: other
  href: https://artifacts.apis.io/aedifion/privacy/aedifion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aedifion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aedifion/compliance/aedifion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aedifion-compliance.yml
created: '2026-09-09'
description: aedifion GmbH is a Cologne-based PropTech founded in 2017 that operates a vendor-neutral, patented cloud platform for the optimized operation of non-residential buildings. The platform ingests real-time operating data from all building trades via plug-and-play edge devices, applies analytics and AI to detect faults and inefficiencies, and autonomously controls HVAC and building services based on weather forecasts, occupancy and electricity prices - cutting energy use, CO2 emissions and operating costs by up to 40% without structural retrofits. Products span aedifion.io (connectivity and monitoring), aedifion.analytics, aedifion.controls, aedifion.dynamics (demand-side management) and aedifion.smartkit. Developers get a documented HTTP API (OpenAPI 3.0, 208 operations across projects, datapoints, timeseries, analytics, controls, alerts and tasks), an MQTT broker and a Kafka interface for streaming building telemetry. The company serves owners, operators and asset managers of
  commercial real estate and supports decarbonization, ESG reporting and DGNB, ISO 50001 and GEG certification.
finops:
- has_sources: true
  method: derived
  name: Aedifion Finops
  primary_unit: ''
  service_category: ''
  slug: aedifion-finops
  template: true
image: https://cdn.prod.website-files.com/6942a43e5bcce46ebe9f73a1/6942a43e5bcce46ebe9f7529_65f998eafa61f2995943d60d_favicon-32x32.png
layout: provider
modified: '2026-10-06'
name: Aedifion
nav: Providers
network: true
overview: 'Aedifion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including MQTT API, AI API, Alert API, and 11 more. Tagged areas include Building Automation, Smart Buildings, Energy Management, IoT, and Real Estate.


  The Aedifion catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Aedifion''s developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 37 more developer resources.'
plans:
- name: Aedifion Plans Pricing
  plan_count: 0
  slug: aedifion-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Aedifion Rate Limits
  slug: aedifion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Aedifion API Rules
  rule_count: 60
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 20
  slug: aedifion-rules
scopes:
- name: Aedifion Scopes
  scope_count: 13
  slug: aedifion-scopes
  summary_line: 13 scopes · implicit/authorizationCode/password/clientCredentials
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 13.2
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.21
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 67.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 61.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/aedifion/aedifion-2026-10-11T092907.png
security:
- kind: authentication
  name: Aedifion Authentication
  slug: aedifion-authentication
  summary_line: http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Aedifion Domain Security
  slug: aedifion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aedifion Trust Center
  slug: aedifion-trust-center
  summary_line: DIN EN ISO/IEC 27001, GDPR / DSGVO
skill_count: 6
skills:
- name: Configure alerts and notification channels
  slug: aedifion-alerts-and-monitoring
  url: https://artifacts.apis.io/aedifion/skills/aedifion-alerts-and-monitoring.md
- name: Run analytics and act on optimization findings
  slug: aedifion-analytics-and-tasks
  url: https://artifacts.apis.io/aedifion/skills/aedifion-analytics-and-tasks.md
- name: Authenticate and discover a building
  slug: aedifion-authenticate-and-discover
  url: https://artifacts.apis.io/aedifion/skills/aedifion-authenticate-and-discover.md
- name: Deploy and supervise autonomous controls apps
  slug: aedifion-controls-apps
  url: https://artifacts.apis.io/aedifion/skills/aedifion-controls-apps.md
- name: Read and import building timeseries
  slug: aedifion-read-timeseries
  url: https://artifacts.apis.io/aedifion/skills/aedifion-read-timeseries.md
- name: Write a setpoint to building equipment safely
  slug: aedifion-write-setpoint-safely
  url: https://artifacts.apis.io/aedifion/skills/aedifion-write-setpoint-safely.md
slug: aedifion
tags:
- Building Automation
- Smart Buildings
- Energy Management
- IoT
- Real Estate
- HVAC
- Sustainability
- Time Series
- Analytics
- MQTT
- Building Operations
- ESG
- PropTech
- Germany
- Real-Time
website: https://www.aedifion.com/
---
