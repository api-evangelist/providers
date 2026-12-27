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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: Build, train, and deploy YOLO models via the Ultralytics Platform REST API.
  name: Ultralytics Platform API
  slug: ultralytics-platform-api
- baseURL: https://ultralytics.com
  baseurl_source: contract
  description: The Assets API from Ultralytics — 1 operation(s) for assets.
  name: Ultralytics Assets API
  phrasing_intents:
  - id: get_assets_bus_jpg
    intent: Get the bus example image
    question: Where is the example bus image used in Ultralytics demos?
  phrasing_ops: 1
  slug: ultralytics-assets-api
- baseURL: https://ultralytics.com
  baseurl_source: contract
  description: The Ultralytics API from Ultralytics — 1 operation(s) for ultralytics.
  name: Ultralytics Ultralytics API
  phrasing_intents:
  - id: get_ultralytics_assets_releases_download_v0_0_0_bus_jpg
    intent: Download the bus.jpg sample image
    question: Where do I get the sample bus image used in Ultralytics documentation?
  phrasing_ops: 1
  slug: ultralytics-ultralytics-api
- baseURL: https://platform.ultralytics.com
  baseurl_source: declared
  description: The Agents API from Ultralytics — 6 operation(s) for agents.
  name: Ultralytics Agents API
  phrasing_intents:
  - id: AgentController_findMany
    intent: List agents in a workspace
    question: Which agents are available in my workspace?
  - id: AgentController_updateAgent
    intent: Update an agent
    question: How do I change an agent's settings or instructions?
  - id: get_api_workflows
    intent: List saved agents
    question: What agents have I saved?
  - id: put_api_workflows
    intent: Save an agent
    question: How do I create a new agent from a graph?
  - id: delete_api_workflows
    intent: Delete an agent
    question: How do I delete an agent?
  - id: listAgents
    intent: List agents (v1)
    question: Which agents exist in my workspace?
  - id: getAgent
    intent: Get an agent (v1)
    question: What are the settings of a specific agent?
  - id: registerAgentVersion
    intent: Register a release prompt for an agent
    question: How do I register a release prompt for an agent?
  phrasing_ops: 8
  slug: ultralytics-agents-api
- baseURL: https://apipj.com.br
  baseurl_source: declared
  description: Assinaturas (Stripe; Asaas como alternativa)
  name: Ultralytics Billing API
  phrasing_intents:
  - id: postV1BillingCheckout
    intent: Start a paid plan subscription
    question: How do I start a paid plan subscription for my account?
  - id: getV1BillingPending
    intent: Check a pending plan payment
    question: Is there a plan payment still pending on my account?
  - id: postV1BillingCancelPending
    intent: Cancel a pending plan payment
    question: Can I cancel a subscription before it's paid?
  - id: postV1BillingSync
    intent: Confirm a pending payment and activate the plan
    question: How do I confirm a payment that came back from the billing portal?
  - id: postV1BillingCancel
    intent: Cancel a paid plan subscription
    question: How do I cancel my paid plan subscription?
  - id: postV1BillingPortal
    intent: Open the Stripe billing portal
    question: Where can I change my card or view invoices for a paid plan?
  - id: get_api_billing_transactions
    intent: View billing transaction history
    question: What have I been charged for in the billing history?
  - id: get_api_billing_usage_summary
    intent: View plan status and usage
    question: What plan am I on and how much storage and training credit do I have?
  phrasing_ops: 8
  slug: ultralytics-billing-api
- baseURL: https://platform.ultralytics.com
  baseurl_source: declared
  description: The Datasets API from Ultralytics — 114 operation(s) for datasets.
  name: Ultralytics Datasets API
  slug: ultralytics-datasets-api
- baseURL: https://platform.ultralytics.com
  baseurl_source: declared
  description: Deploy models to dedicated inference endpoints with auto-scaling, health checks, and monitoring. See Endpoints documentation.
  name: Ultralytics Deployments API
  phrasing_intents:
  - id: get_api_deployments_owner_deployment
    intent: Get a deployment's URL and status
    question: What is the service URL of my deployed model?
  - id: patch_api_deployments_owner_deployment
    intent: Update a deployment
    question: Can I rename an existing deployment and its Platform URL slug?
  - id: delete_api_deployments_owner_deployment
    intent: Delete a deployment
    question: How do I permanently remove an inference endpoint?
  - id: get_api_deployments_owner_deployment_health
    intent: Ping and warm a deployment
    question: How do I ping a deployment to warm it up?
  - id: get_api_deployments_owner_deployment_logs
    intent: Get a deployment's logs
    question: Where can I see recent logs from my deployment?
  - id: get_api_deployments_owner_deployment_metrics
    intent: Get a deployment's metrics
    question: What is the request volume, latency and error rate of my deployment?
  - id: post_api_deployments_owner_deployment_predict
    intent: Run inference through a deployment
    question: How do I send an image to my deployed model for inference?
  - id: get_api_deployments_owner
    intent: List a user's deployments
    question: Which inference endpoints do I have deployed?
  phrasing_ops: 9
  slug: ultralytics-deployments-api
- baseURL: https://platform.ultralytics.com
  baseurl_source: declared
  description: Restore or permanently delete trashed projects, datasets, and models.
  name: Ultralytics Lifecycle API
  phrasing_intents:
  - id: get_api_trash
    intent: View the trash
    question: What is in my trash?
  - id: post_api_trash
    intent: Restore a trashed item
    question: How do I undelete a model I accidentally deleted?
  - id: delete_api_trash
    intent: Permanently delete trashed items
    question: Can I recover items I sent to trash?
  phrasing_ops: 3
  slug: ultralytics-lifecycle-api
- baseURL: https://platform.ultralytics.com
  baseurl_source: declared
  description: Connect external cloud storage for dataset ingestion.
  name: Ultralytics Storage Integrations API
  phrasing_intents:
  - id: delete_api_integrations_buckets_id
    intent: Disconnect cloud storage
    question: How do I disconnect a cloud storage integration without deleting the data?
  - id: get_api_integrations_buckets_id_objects
    intent: Browse files in a connected bucket
    question: How do I list the files in a connected cloud bucket?
  - id: get_api_integrations_buckets
    intent: List connected cloud storage integrations
    question: Which cloud storage integrations are connected to my workspace?
  - id: post_api_integrations_buckets
    intent: Connect cloud storage
    question: How do I connect my Google Cloud, Amazon S3 or Azure Blob Storage bucket?
  - id: post_api_integrations_buckets_discover
    intent: Discover accessible cloud buckets
    question: Which buckets can my cloud credentials access?
  phrasing_ops: 5
  slug: ultralytics-storage-integrations-api
- baseURL: https://platform.ultralytics.com
  baseurl_source: declared
  conformant_ops: 0
  description: Launch YOLO training on cloud GPUs (RTX 4090, A100, H100) and monitor progress in real time. See Cloud Training documentation.
  name: Ultralytics Training API
  phrasing_intents:
  - id: get_api_training_gpu_availability
    intent: Check cloud GPU availability
    question: Which cloud GPUs are available for training right now?
  - id: post_api_training_start
    intent: Start cloud training
    question: How do I launch YOLO training on a cloud GPU?
  - id: post_api_webhooks_training_metrics
    intent: Send training events from a callback
    question: How do I send training events back to Ultralytics from a running process?
  phrasing_ops: 3
  slug: ultralytics-training-api
- baseURL: https://platform.ultralytics.com
  baseurl_source: declared
  description: Upload files directly to cloud storage using signed URLs for fast, reliable transfers. See Data documentation.
  name: Ultralytics Upload API
  phrasing_intents:
  - id: post_api_upload_complete
    intent: Confirm a file upload
    question: How do I tell the platform the file upload finished?
  - id: post_api_upload_signed_url
    intent: Get a URL for uploading a file
    question: How do I upload a file to the platform?
  phrasing_ops: 2
  slug: ultralytics-upload-api
artifact_total: 19
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ultralytics.com/legal/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/ultralytics/plans/ultralytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ultralytics-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ultralytics/rules/ultralytics-rules.yml
  title: ''
  type: Spectral
  url: rules/ultralytics-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ultralytics.com/security
- group: auth
  href: https://artifacts.apis.io/ultralytics/authentication/ultralytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ultralytics-authentication.yml
- group: design
  href: https://artifacts.apis.io/ultralytics/conformance/ultralytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ultralytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ultralytics/llms/ultralytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultralytics-llms.txt
- group: agent
  href: https://artifacts.apis.io/ultralytics/well-known/ultralytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ultralytics-well-known.yml
- group: other
  href: https://artifacts.apis.io/ultralytics/hosts/ultralytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ultralytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/ultralytics/vendors/ultralytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ultralytics-vendors.yml
- group: build
  href: https://artifacts.apis.io/ultralytics/packages/ultralytics-packages.yml
  title: ''
  type: SDKs
  url: packages/ultralytics-packages.yml
- group: build
  href: https://artifacts.apis.io/ultralytics/packages/ultralytics-packages.yml
  title: ''
  type: Packages
  url: packages/ultralytics-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ultralytics.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ultralytics.com/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://www.ultralytics.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ultralytics/ultralytics/releases
- group: auth
  href: https://artifacts.apis.io/ultralytics/security/ultralytics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ultralytics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ultralytics/security/ultralytics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ultralytics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ultralytics/security/ultralytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultralytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ultralytics.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ultralytics.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ultralytics.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ultralytics.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.ultralytics.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.ultralytics.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ultralytics
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ultralytics.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.ultralytics.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ultralytics.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/ultralytics/terms/ultralytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ultralytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ultralytics/privacy/ultralytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ultralytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ultralytics/compliance/ultralytics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ultralytics-compliance.yml
- group: other
  href: https://artifacts.apis.io/ultralytics/eligibility/ultralytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ultralytics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ultralytics/ai-preferences/ultralytics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ultralytics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ultralytics/data-license/ultralytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ultralytics-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ultralytics/skills
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.ultralytics.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Ultralytics provides cutting‑edge computer‑vision solutions, including the popular YOLO family of models, a cloud platform for training, annotation, and deployment, and extensive open‑source tools. The company offers a SaaS platform, on‑premise options, and integrates with major cloud providers, serving industries such as retail, healthcare, automotive, and aerospace. Its mission is to democratize AI by delivering high‑performance, easy‑to‑use vision AI products for developers and enterprises worldwide.
finops:
- has_sources: true
  method: derived
  name: Ultralytics Finops
  primary_unit: seat
  service_category: ''
  slug: ultralytics-finops
  template: false
image: https://cdn.ul.run/i/c39ff384220f4734c78092eebe2f9c74.webp
layout: provider
modified: '2026-10-13'
name: Ultralytics
nav: Providers
network: true
overview: 'Ultralytics is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Assets API, Ultralytics API, Agents API, and 8 more. Tagged areas include Computer Vision, Artificial Intelligence, Machine Learning, Open Source, and Software-as-a-Service.


  The Ultralytics catalog on APIs.io includes 1 Spectral governance ruleset.


  Ultralytics'' developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: Ultralytics Plans Pricing
  plan_count: 3
  slug: ultralytics-plans-pricing
- name: Ultralytics Price Estimates
  plan_count: 0
  slug: ultralytics-price-estimates
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Ultralytics API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: ultralytics-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.69
  coverage:
    artifact_dirs: 29
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 49.4
    developer_ergonomics: 59.8
    discoverability: 80.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 27.3
      total: 11
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/ultralytics/ultralytics-2026-11-03T145401.png
security:
- kind: authentication
  name: Ultralytics Authentication
  slug: ultralytics-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ultralytics Domain Security
  slug: ultralytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ultralytics Vulnerability Disclosure
  slug: ultralytics-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Ultralytics Trust Center
  slug: ultralytics-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: ultralytics
tags:
- Computer Vision
- Artificial Intelligence
- Machine Learning
- Open Source
- Software-as-a-Service
website: https://www.ultralytics.com
---
