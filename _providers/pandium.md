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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Pandium Agentic Access
  operation_count: 29
  slug: pandium-agentic-access
  summary_line: 29 operations · 14 acting
api_count: 2
apis:
- baseURL: https://api.pandium.io
  baseurl_source: declared
  description: Proxy calls to external APIs on behalf of a tenant.
  name: Pandium Connector Calls API
  phrasing_intents:
  - id: proxyConnectorCall
    intent: Proxy a call to an external API
    question: How do I call an external REST or SOAP API on behalf of a tenant?
  phrasing_ops: 1
  slug: pandium-connector-calls-api
- baseURL: https://api.pandium.io
  baseurl_source: declared
  description: Manage integrations on the Pandium platform.
  name: Pandium Integrations API
  phrasing_intents:
  - id: get_many_integrations_v2_integrations_get
    intent: List my integrations
    question: Which integrations have I installed?
  - id: get_one_integration_v2_integrations__integration_id__get
    intent: Get one integration
    question: What are the details of a single integration?
  - id: get_integration_releases_v2_integrations__integration_id__releases_get
    intent: List releases of an integration
    question: Which versions have been released for an integration?
  - id: get_default_integration_release_v2_integrations__integration_id__releases_default_get
    intent: Get an integration's default release
    question: Which release is set as the default for an integration?
  - id: get_latest_release_v2_integrations__integration_id__releases_latest_get
    intent: Get an integration's latest release
    question: What is the newest release of an integration?
  - id: get_one_integration_release_v2_integrations__integration_id__releases__release_id__get
    intent: Get one integration release
    question: Can I fetch a specific release of an integration?
  - id: sync_by_integration_id_v2_integrations__integration_id__sync_post
    intent: Sync an integration by integration ID
    question: How do I trigger a sync for an integration my user installed?
  phrasing_ops: 7
  slug: pandium-integrations-api
- baseURL: https://api.pandium.io
  baseurl_source: declared
  description: View run status and trigger syncs.
  name: Pandium Runs API
  phrasing_intents:
  - id: get_run_status_from_trigger_v2_runs_triggers__trigger_id__status_get
    intent: Check a sync trigger's run status
    question: Has the sync triggered by a particular trigger ID finished yet?
  - id: get_run_log_v2_runs__run_id__log_get
    intent: Download a run's log
    question: How do I download the log for a completed sync run?
  - id: triggerTenantSync
    intent: Trigger a sync for a tenant
    question: How do I kick off a sync for a tenant that already exists?
  - id: listTenantRuns
    intent: List a tenant's sync runs
    question: What sync runs have happened for a tenant?
  - id: getRunByTriggerId
    intent: Get a tenant's run by trigger ID
    question: Can I look up a tenant's sync run by the trigger ID that started it?
  phrasing_ops: 5
  slug: pandium-runs-api
- baseURL: https://api.pandium.io
  baseurl_source: declared
  description: Manage metadata associated with tenants.
  name: Pandium Tenant Metadata API
  phrasing_intents:
  - id: getTenantMetadata
    intent: Get a tenant's metadata
    question: What metadata is stored for a tenant?
  - id: updateTenantMetadata
    intent: Update a tenant's metadata
    question: How do I update metadata on a tenant?
  phrasing_ops: 2
  slug: pandium-tenant-metadata-api
- baseURL: https://api.pandium.io
  baseurl_source: declared
  description: Manage tenants (customer instances of integrations).
  name: Pandium Tenants API
  phrasing_intents:
  - id: get_many_tenants_v2_tenants_get
    intent: List tenants
    question: Which tenants do I have set up on Pandium?
  - id: create_one_v2_tenants_post
    intent: Create a new tenant
    question: How do I create a new tenant that starts paused?
  - id: delete_tenant_v2_tenants__tenant_id__delete
    intent: Archive a tenant
    question: How do I archive a tenant?
  - id: getTenant
    intent: Get a tenant
    question: What are the details of one tenant?
  - id: updateTenant
    intent: Update a tenant
    question: Can I pause or unpause a tenant?
  - id: proxy_connector_call_rest_v2_tenants__tenant_id__connectors__connector_name__call_post
    intent: Call a connector's REST endpoint
    question: Can I call a REST endpoint through a tenant's connector?
  - id: disconnect_tenant_connector_v2_tenants__tenant_id__connectors__connector_name__disconnect_patch
    intent: Disconnect a tenant's connector
    question: How do I disconnect a connector from a tenant?
  - id: proxy_connector_call_soap_v2_tenants__tenant_id__connectors__connector_name__soap_post
    intent: Call a SOAP connector on a tenant
    question: How do I call a SOAP endpoint through a connector on a tenant?
  phrasing_ops: 13
  slug: pandium-tenants-api
- baseURL: https://api.pandium.io
  baseurl_source: declared
  description: Create builds for integrations from source control; a build can then be used to create a release.
  name: Pandium Builds API
  phrasing_intents:
  - id: create_build_v2_v2_sourcecontrol_build_post
    intent: Build a tagged version of an integration
    question: How do I build a specific tag of an integration?
  phrasing_ops: 1
  slug: pandium-builds-api
artifact_total: 239
asyncapis:
- description: ''
  name: Pandium Webhooks
  slug: pandium-webhooks
collections:
- collection_type: postman
  name: Pandium Connector Calls API
  slug: postman-pandium-connector-calls-api
- collection_type: postman
  name: Pandium Connector Calls Integrations API
  slug: postman-pandium-integrations-api
- collection_type: postman
  name: Pandium Connector Calls Runs API
  slug: postman-pandium-runs-api
- collection_type: postman
  name: Pandium Connector Calls Tenant Metadata API
  slug: postman-pandium-tenant-metadata-api
- collection_type: postman
  name: Pandium Connector Calls Tenants API
  slug: postman-pandium-tenants-api
- collection_type: open
  name: Pandium Connector Calls API
  slug: open-pandium-connector-calls-api
- collection_type: open
  name: Pandium Connector Calls Integrations API
  slug: open-pandium-integrations-api
- collection_type: open
  name: Pandium API
  slug: open-pandium-pandium
- collection_type: open
  name: Pandium Connector Calls Runs API
  slug: open-pandium-runs-api
- collection_type: open
  name: Pandium Connector Calls Tenant Metadata API
  slug: open-pandium-tenant-metadata-api
- collection_type: open
  name: Pandium Connector Calls Tenants API
  slug: open-pandium-tenants-api
common:
- group: commercial
  href: https://artifacts.apis.io/pandium/finops/pandium-finops.yml
  title: ''
  type: FinOps
  url: finops/pandium-finops.yml
- group: other
  href: https://artifacts.apis.io/pandium/capabilities/pandium-capability-edges.yml
  title: Pandium Business Capability Map
  type: CapabilityMap
  url: capabilities/pandium-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pandium/overview
- group: agent
  href: https://artifacts.apis.io/pandium/agentic-access/pandium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pandium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pandium/security/pandium-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pandium-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pandium/security/pandium-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pandium-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pandium/security/pandium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandium-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pandium/authentication/pandium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pandium-authentication.yml
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/pandium
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/pandium/
- group: other
  title: Customer Stories | Powering Successful Integration Ecosystems
  type: Customers
  url: https://www.pandium.com/customer-stories
- group: other
  title: eBooks | Guides on B2B Technology Partnerships & Integrations
  type: eBooks
  url: https://www.pandium.com/ebooks
- group: company
  title: Blog | Insights on Integrations, Tech Partnerships & APIs
  type: Blog
  url: https://www.pandium.com/blog
- group: operate
  title: Frequently Asked Questions | Get In-Depth Answers about Pandium
  type: FAQ
  url: https://www.pandium.com/faqs
- group: other
  title: Between Product and Partnerships Podcast
  type: Podcast
  url: https://www.pandium.com/podcast
- group: docs
  title: What is Pandium? | Pandium Docs
  type: Documentation
  url: https://docs.pandium.com/
- group: other
  title: Key Terminology | Pandium Docs
  type: Glossary
  url: https://docs.pandium.com/getting-started/key-terminology
- group: build
  title: Pandium CLI | Pandium Docs
  type: CLI
  url: https://docs.pandium.com/getting-started/pandium-integration-development-kit-idk/pandium-cli
- group: other
  title: Product Updates | Stay Current with Pandium
  type: WhatsNew
  url: https://www.pandium.com/blog/product-updates
- group: commercial
  title: Pricing | Transparent & Predictable Pricing for User-Facing Integrations
  type: Pricing
  url: https://www.pandium.com/pricing
- group: operate
  title: Pandium Status
  type: StatusPage
  url: https://status.pandium.com/
- group: company
  title: Partnerships | Quickly Build Integrations With Technology Partners
  type: Partners
  url: https://www.pandium.com/teams/partnerships
- group: auth
  title: Security | Pandium
  type: Security
  url: https://www.pandium.com/security
- group: company
  title: Pandium - The Only Code-First B2B SaaS Integration Platform (iPaaS)
  type: Website
  url: https://www.pandium.com/
- group: commercial
  title: Terms and Conditions | Pandium
  type: TermsOfService
  url: https://www.pandium.com/terms-and-conditions
- group: commercial
  title: Privacy Policy | Pandium
  type: PrivacyPolicy
  url: https://www.pandium.com/privacy-policy
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.pandium.com/llms.txt
- group: build
  href: https://artifacts.apis.io/pandium/packages/pandium-packages.yml
  title: ''
  type: Packages
  url: packages/pandium-packages.yml
- group: agent
  href: https://artifacts.apis.io/pandium/mcp/pandium-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pandium-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pandium/llms/pandium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pandium-llms.txt
- group: design
  href: https://artifacts.apis.io/pandium/asyncapi/pandium-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pandium-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/pandium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pandium/conventions/pandium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pandium-conventions.yml
- group: design
  href: https://artifacts.apis.io/pandium/errors/pandium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pandium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pandium/lifecycle/pandium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pandium-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pandium/conformance/pandium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pandium-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pandium/security/pandium-trust-center.yml
  title: ''
  type: Compliance
  url: security/pandium-trust-center.yml
- group: start
  href: https://artifacts.apis.io/pandium/sandbox/pandium-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pandium-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/pandium/changelog/pandium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pandium-changelog.yml
- group: build
  href: https://artifacts.apis.io/pandium/cli/pandium-cli.yml
  title: ''
  type: CLI
  url: cli/pandium-cli.yml
- group: design
  href: https://artifacts.apis.io/pandium/components/pandium-components.yml
  title: ''
  type: Components
  url: components/pandium-components.yml
- group: design
  href: https://artifacts.apis.io/pandium/data-model/pandium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pandium-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/pandium/plans/pandium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pandium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pandium/rate-limits/pandium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pandium-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pandium.com/reference/pandium-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pandium.com/getting-started/pandium-integration-tutorial
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pandium/product-manager-skills
created: '2025-01-07'
description: Transform integration development from a fragmented, ad hoc process into a streamlined, repeatable workflow with Pandiums Integration Platform. With Pandium, B2B SaaS companies can meet customer demands, reduce technical debt, and stay ahead in an increasingly connected world.
features:
- name: Automated CI/CD
- name: CLI (Command Line Interface)
- name: Code-First Approach
- name: Comprehensive Reporting and Analytics
- name: Customizable In-App Marketplace (Optional)
- name: Extensive Connector Library
- name: Integration Development Kit (Idk)
- name: Integration Hub
- name: Managed Authentication
- name: Partner Portal
finops:
- has_sources: true
  method: derived
  name: Pandium Finops
  primary_unit: subscription
  service_category: ''
  slug: pandium-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pandium.png
integrations:
- name: Activecampaign
- name: Afterpay
- name: Aftership
- name: Airship
- name: Algolia
- name: Amazon
- name: Ankored
- name: Apollo
- name: Appsignal
- name: Asknicely
- name: Assembled
- name: Attentive
- name: AWS
- name: Azure Service Bus
- name: Bandcamp
- name: Bazaarvoice
- name: Bigcommerce
- name: Bitbucket
- name: Booker
- name: Box
- name: Braze
- name: Brightpearl
- name: Campaign Monitor
- name: Capabl
- name: Chargebee
- name: null
- name: Chargify
- name: Chubb
- name: CIN7
- name: Coach Packet
- name: Constant Contact
- name: Customer Thermometer
- name: Datadog
- name: Datev
- name: Delighted
- name: Dhl
- name: Domo
- name: Dotdigital
- name: Drip
- name: Dropbox
- name: Dynamicyield
- name: E-Tip
- name: Easyship
- name: Eloqua
- name: Emotive
- name: Endear
- name: Envision
- name: Envision Cloud
- name: Evaluagent
- name: Exact Online
- name: Ezcom
- name: Fabric
- name: Facebook
- name: falcon.io
- name: Famer
- name: FedEx
- name: Field Nation
- name: Finch
- name: Fivetran
- name: Fleetio
- name: Flowcode
- name: Follow Up Boss
- name: Foundation Software
- name: Fulfil
- name: Getresponse
- name: Github
- name: Gitlab
- name: Gladly
- name: Google
- name: Gooten
- name: Gorgias
- name: Greenhouse
- name: Handshake
- name: Happy Returns
- name: Hootsuite
- name: Hubspot
- name: Image Relay
- name: Imgur
- name: Iterable
- name: Jasper
- name: Jdp
- name: Justuno
- name: Klaus
- name: Klaviyo
- name: Kombo
- name: Kontent by Kentico
- name: Kustomer
- name: Kvcore
- name: Leagueapps
- name: Lessonly
- name: Lexoffice
- name: Linga
- name: Linnworks
- name: Listrak
- name: Loop Returns
- name: Lucid Travel
- name: Lytx
- name: Maestroqa
- name: Magento
- name: Magento 2
- name: Mailchimp
- name: Marketo
- name: Medallia
- name: Microsoft Cloud
- name: Microsoft Dynamics 365
- name: Microsoft Entra
- name: Mintsoft
- name: Ncsa
- name: Netomi
- name: Netsuite
- name: Nicereply
- name: Nylas
- name: Omnisend
- name: Onpay
- name: Onramp
- name: Ontraport
- name: Optimizely
- name: Paycom
- name: Personio
- name: Perspective
- name: Players Health
- name: Playvox
- name: Pleo
- name: Postscript
- name: promoter.io
- name: Qualtrics
- name: Quickbooks
- name: Recart
- name: Recharge
- name: Recurly
- name: Returnly
- name: Reverselogix
- name: Rydership
- name: Sage
- name: Sage Intacct
- name: Sailthru
- name: Salesforce
- name: Salesforce Marketing Cloud
- name: Salesforce Pardot
- name: Sendgrid
- name: Sendlane
- name: Sevenrooms
- name: Shipbob
- name: Shiphero
- name: Shipmonk
- name: Shippo
- name: Shipstation
- name: Shopify
- name: Skubana
- name: Slack
- name: Smartrmail
- name: Smartrr
- name: smile.io
- name: Solidus
- name: Springbig
- name: Square
- name: Stamped
- name: Stella Connect
- name: Sugarcrm
- name: Swell
- name: Talkable
- name: Teamgenius
- name: Tether
- name: Thankful
- name: TikTok
- name: Tradegecko
- name: Trinet
- name: Triple Whale
- name: Trustpilot
- name: Twilio
- name: Twitter
- name: Unbabel
- name: UPS
- name: Upscribe
- name: USPS
- name: Visma
- name: Visma E-conomic
- name: Walmart
- name: Whiplash
- name: Wix
- name: Xero
- name: Yardstik
- name: Yotpo
- name: Zendesk
- name: Zingtree
- name: Zonos
json_schemas:
- name: Pandium Integration
  property_count: 5
  slug: integration
- name: Pandium Release
  property_count: 5
  slug: release
- name: Pandium Run
  property_count: 9
  slug: run
- name: Pandium Tenant
  property_count: 14
  slug: tenant
jsonld:
- class_count: 0
  name: Pandium Context
  property_count: 4
  slug: pandium-context
layout: provider
modified: '2026-09-03'
name: Pandium
nav: Providers
network: true
overview: 'Pandium publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Connector Calls API, Integrations API, Runs API, and 3 more. Tagged areas include B2B, Hub, Integration, Workflows, and iPaaS.


  The Pandium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pandium''s developer surface includes authentication, engineering blog, FAQ, documentation, CLI, pricing, sandbox, and 40 more developer resources.'
plans:
- name: Pandium Plans Pricing
  plan_count: 4
  slug: pandium-plans-pricing
- name: Pandium Price Estimates
  plan_count: 0
  slug: pandium-price-estimates
random_paper: 30
rate_limits:
- limit_count: 0
  name: Pandium Rate Limits
  slug: pandium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Pandium — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pandium-jsonschema-spectral-rules
score:
  band: strong
  composite: 64.5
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
    base: 62.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.5
  coverage:
    artifact_dirs: 45
    catalog_earned: 69.3
    catalog_earned_first_party: 12.0
    catalog_gap: 45.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 14.4
    contract_quality: 77.7
    developer_ergonomics: 65.6
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/pandium/pandium-2026-06-20T191334.png
security:
- kind: authentication
  name: Pandium Authentication
  slug: pandium-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pandium Domain Security
  slug: pandium-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pandium Vulnerability Disclosure
  slug: pandium-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Pandium Trust Center
  slug: pandium-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: integration-prd-spec-writer
  slug: pandium-integration-prd-spec-writer
  url: https://artifacts.apis.io/pandium/skills/pandium-integration-prd-spec-writer.md
- name: integration-priority-framework
  slug: pandium-integration-priority-framework
  url: https://artifacts.apis.io/pandium/skills/pandium-integration-priority-framework.md
- name: pandium-trigger-and-monitor-sync
  slug: pandium-trigger-and-monitor-sync
  url: https://artifacts.apis.io/pandium/skills/pandium-trigger-and-monitor-sync.md
slug: pandium
tags:
- B2B
- Hub
- Integration
- Workflows
- iPaaS
use_cases:
- name: Building and Launching User-Facing Integrations
- name: Enhanced Customer Experience
- name: In-App Marketplace Infrastructure
- name: Reduced Engineering Costs and Effort
- name: Revenue Generation
- name: Scalability and Flexibility
- name: Simplified Integration Management
website: https://www.pandium.com/
---
