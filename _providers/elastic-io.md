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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    oss_license_coverage: most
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 1
  name: Elastic.io Agentic Access
  operation_count: 89
  slug: elastic-io-agentic-access
  summary_line: 89 operations · 48 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage on-premises integration agents
  name: Elastic.io Agents API
  slug: elastic-io-agents-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage OAuth authentication clients
  name: Elastic.io Auth Clients API
  slug: elastic-io-auth-clients-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage authentication secrets
  name: Elastic.io Auth Secrets API
  slug: elastic-io-auth-secrets-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage integration components
  name: Elastic.io Components API
  slug: elastic-io-components-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage contracts (tenants)
  name: Elastic.io Contracts API
  slug: elastic-io-contracts-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage authentication credentials for components
  name: Elastic.io Credentials API
  slug: elastic-io-credentials-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage data samples for component steps
  name: Elastic.io Data Samples API
  slug: elastic-io-data-samples-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage flow executions and logs
  name: Elastic.io Executions API
  slug: elastic-io-executions-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage flow drafts before publishing
  name: Elastic.io Flow Drafts API
  slug: elastic-io-flow-drafts-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage flow version history
  name: Elastic.io Flow Versions API
  slug: elastic-io-flow-versions-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage integration flows
  name: Elastic.io Flows API
  slug: elastic-io-flows-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Access execution and platform logs
  name: Elastic.io Logs API
  slug: elastic-io-logs-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: View quota usage statistics
  name: Elastic.io Quota Usages API
  slug: elastic-io-quota-usages-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage reusable integration recipes
  name: Elastic.io Recipes API
  slug: elastic-io-recipes-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage user roles and permissions
  name: Elastic.io Roles API
  slug: elastic-io-roles-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage flow step snapshots
  name: Elastic.io Snapshots API
  slug: elastic-io-snapshots-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage SSH keys for component repositories
  name: Elastic.io SSH Keys API
  slug: elastic-io-ssh-keys-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage topic subscriptions
  name: Elastic.io Subscriptions API
  slug: elastic-io-subscriptions-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage developer teams
  name: Elastic.io Teams API
  slug: elastic-io-teams-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage pub/sub topics
  name: Elastic.io Topics API
  slug: elastic-io-topics-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage platform users
  name: Elastic.io Users API
  slug: elastic-io-users-api
- baseURL: https://api.elastic.io/v2
  baseurl_source: spec
  description: Manage workspaces within contracts
  name: Elastic.io Workspaces API
  slug: elastic-io-workspaces-api
artifact_total: 430
asyncapis:
- description: The elastic.io Platform Events API describes the asynchronous event-driven interactions of the elastic.io iPaaS platform. This includes webhook triggers that initiate integration flows when external s
  name: elastic.io Platform Events API
  slug: elastic-io-platform-events-asyncapi
collections:
- collection_type: postman
  name: elastic.io Platform REST Agents API
  slug: postman-elastic-io-agents-api
- collection_type: postman
  name: elastic.io Platform REST Agents Auth Clients API
  slug: postman-elastic-io-auth-clients-api
- collection_type: postman
  name: elastic.io Platform REST Agents Auth Secrets API
  slug: postman-elastic-io-auth-secrets-api
- collection_type: postman
  name: elastic.io Platform REST Agents Components API
  slug: postman-elastic-io-components-api
- collection_type: postman
  name: elastic.io Platform REST Agents Contracts API
  slug: postman-elastic-io-contracts-api
- collection_type: postman
  name: elastic.io Platform REST Agents Credentials API
  slug: postman-elastic-io-credentials-api
- collection_type: postman
  name: elastic.io Platform REST Agents Data Samples API
  slug: postman-elastic-io-data-samples-api
- collection_type: postman
  name: elastic.io Platform REST Agents Executions API
  slug: postman-elastic-io-executions-api
- collection_type: postman
  name: elastic.io Platform REST Agents Flow Drafts API
  slug: postman-elastic-io-flow-drafts-api
- collection_type: postman
  name: elastic.io Platform REST Agents Flow Versions API
  slug: postman-elastic-io-flow-versions-api
- collection_type: postman
  name: elastic.io Platform REST Agents Flows API
  slug: postman-elastic-io-flows-api
- collection_type: postman
  name: elastic.io Platform REST Agents Logs API
  slug: postman-elastic-io-logs-api
- collection_type: postman
  name: elastic.io Platform REST Agents Quota Usages API
  slug: postman-elastic-io-quota-usages-api
- collection_type: postman
  name: elastic.io Platform REST Agents Recipes API
  slug: postman-elastic-io-recipes-api
- collection_type: postman
  name: elastic.io Platform REST Agents Roles API
  slug: postman-elastic-io-roles-api
- collection_type: postman
  name: elastic.io Platform REST Agents Snapshots API
  slug: postman-elastic-io-snapshots-api
- collection_type: postman
  name: elastic.io Platform REST Agents SSH Keys API
  slug: postman-elastic-io-ssh-keys-api
- collection_type: postman
  name: elastic.io Platform REST Agents Subscriptions API
  slug: postman-elastic-io-subscriptions-api
- collection_type: postman
  name: elastic.io Platform REST Agents Teams API
  slug: postman-elastic-io-teams-api
- collection_type: postman
  name: elastic.io Platform REST Agents Topics API
  slug: postman-elastic-io-topics-api
- collection_type: postman
  name: elastic.io Platform REST Agents Users API
  slug: postman-elastic-io-users-api
- collection_type: postman
  name: elastic.io Platform REST Agents Workspaces API
  slug: postman-elastic-io-workspaces-api
- collection_type: open
  name: elastic.io Platform REST Agents API
  slug: open-elastic-io-agents-api
- collection_type: open
  name: elastic.io Platform REST Agents Auth Clients API
  slug: open-elastic-io-auth-clients-api
- collection_type: open
  name: elastic.io Platform REST Agents Auth Secrets API
  slug: open-elastic-io-auth-secrets-api
- collection_type: open
  name: elastic.io Platform REST Agents Components API
  slug: open-elastic-io-components-api
- collection_type: open
  name: elastic.io Platform REST Agents Contracts API
  slug: open-elastic-io-contracts-api
- collection_type: open
  name: elastic.io Platform REST Agents Credentials API
  slug: open-elastic-io-credentials-api
- collection_type: open
  name: elastic.io Platform REST Agents Data Samples API
  slug: open-elastic-io-data-samples-api
- collection_type: open
  name: elastic.io Platform REST Agents Executions API
  slug: open-elastic-io-executions-api
- collection_type: open
  name: elastic.io Platform REST Agents Flow Drafts API
  slug: open-elastic-io-flow-drafts-api
- collection_type: open
  name: elastic.io Platform REST Agents Flow Versions API
  slug: open-elastic-io-flow-versions-api
- collection_type: open
  name: elastic.io Platform REST Agents Flows API
  slug: open-elastic-io-flows-api
- collection_type: open
  name: elastic.io Platform REST Agents Logs API
  slug: open-elastic-io-logs-api
- collection_type: open
  name: elastic.io Platform REST API
  slug: open-elastic-io-platform-api
- collection_type: open
  name: elastic.io Platform REST Agents Quota Usages API
  slug: open-elastic-io-quota-usages-api
- collection_type: open
  name: elastic.io Platform REST Agents Recipes API
  slug: open-elastic-io-recipes-api
- collection_type: open
  name: elastic.io Platform REST Agents Roles API
  slug: open-elastic-io-roles-api
- collection_type: open
  name: elastic.io Platform REST Agents Snapshots API
  slug: open-elastic-io-snapshots-api
- collection_type: open
  name: elastic.io Platform REST Agents SSH Keys API
  slug: open-elastic-io-ssh-keys-api
- collection_type: open
  name: elastic.io Platform REST Agents Subscriptions API
  slug: open-elastic-io-subscriptions-api
- collection_type: open
  name: elastic.io Platform REST Agents Teams API
  slug: open-elastic-io-teams-api
- collection_type: open
  name: elastic.io Platform REST Agents Topics API
  slug: open-elastic-io-topics-api
- collection_type: open
  name: elastic.io Platform REST Agents Users API
  slug: open-elastic-io-users-api
- collection_type: open
  name: elastic.io Platform REST Agents Workspaces API
  slug: open-elastic-io-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/elastic-io/plans/elastic-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elastic-io-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/elastic-io/finops/elastic-io-finops.yml
  title: ''
  type: FinOps
  url: finops/elastic-io-finops.yml
- group: other
  href: https://artifacts.apis.io/elastic-io/capabilities/elastic-io-capability-edges.yml
  title: Elastic.io Business Capability Map
  type: CapabilityMap
  url: capabilities/elastic-io-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/elasticio/overview
- group: agent
  href: https://artifacts.apis.io/elastic-io/agentic-access/elastic-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elastic-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/elastic-io/security/elastic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elastic-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elastic-io/authentication/elastic-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elastic-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elasticio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elastic-io-gmbh
- group: company
  title: iPaaS Platform by elastic.io | The only low-code iPaaS youll need
  type: Website
  url: https://www.elastic.io/
- group: commercial
  title: elastic.io | Pricing
  type: Pricing
  url: https://www.elastic.io/plans/
- group: start
  title: elastic.io Documentation | Getting Started
  type: GettingStarted
  url: https://docs.elastic.io/getting-started/
- group: operate
  title: elastic.io Documentation | Quota
  type: RateLimits
  url: https://docs.elastic.io/getting-started/quota-overview.html
- group: other
  title: elastic.io Documentation | OpenID
  type: OpenIDConnect
  url: https://docs.elastic.io/getting-started/openid.html
- group: docs
  title: elastic.io Documentation | Welcome, choose your path!
  type: Documentation
  url: https://docs.elastic.io/
- group: operate
  title: elastic.io Documentation | Support and Administration
  type: Support
  url: https://docs.elastic.io/admin/
- group: other
  title: elastic.io Integration Platform as a Service | Resources Page
  type: CaseStudies
  url: https://www.elastic.io/resources/#casestudies
- group: company
  title: Join the elastic.io integration partner program to grow your business
  type: Partners
  url: https://www.elastic.io/integration-partner-program/
- group: other
  title: Looking for a good integration software? Heres what our customers say.
  type: Customers
  url: https://www.elastic.io/customers/
- group: company
  title: elastic.io Integration Blog | Trends, new findings, use cases
  type: Blog
  url: https://www.elastic.io/blog/
- group: company
  title: About us | Short history of elastic.io and its integration platform
  type: About
  url: https://www.elastic.io/team/
- group: start
  title: Login
  type: Login
  url: https://app.elastic.io/login
- group: start
  title: Registration
  type: Signup
  url: https://app.elastic.io/register
- group: start
  title: Book a 30-min live product tour of the elastic.io iPaaS
  type: RequestDemo
  url: https://www.elastic.io/book-demo-elasticio-ipaas/
- group: build
  title: elastic.io Documentation | Software Development Kit - SDK
  type: SDKs
  url: https://docs.elastic.io/developers/sdk.html
created: '2025-06-06'
description: Elastic IO is a cloud-based integration platform that helps businesses effortlessly connect their various applications, systems, and services. By providing a user-friendly interface and a wide range of pre-built connectors, elastic.io allows organizations to automate and streamline their data integration processes.
features:
- name: 24/7 Monitoring
- name: 24/7 Logging
- name: 24/7 Tracking
- name: Access API
- name: Active Steps
- name: Application Support
- name: Centralised Credential Management
- name: Contracts
- name: Customizable Executions
- name: Development Workspaces
- name: Documentation
- name: Embedding Recipes
- name: Enhanced Support
- name: Fair Use Quota Policy
- name: Graphical Integration Designer
- name: Integration Flows
- name: ISO 27001 Compliant
- name: Multi-Tenancy
- name: OEM
- name: On-Premises Integration Agent
- name: Onboarding
- name: Pre-built Connectors
- name: Production Workspaces
- name: Real-Time Execution Monitoring
- name: Resource Quota
- name: Role-Based Access
- name: Samples
- name: Sdks
- name: Software Developer Kit
- name: SSO
- name: Step-By-Step Executions
- name: Support Channel
- name: Unlimited API Calls
- name: Unlimited Component Repositories
- name: Unlimited Data Records
- name: Users
- name: Webhook Limit
- name: Whitelabeling
finops:
- has_sources: true
  method: derived
  name: Elastic.io Finops
  primary_unit: ''
  service_category: ''
  slug: elastic-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elastic-io.png
integrations:
- name: Akeneo
- name: Allmysms
- name: Allmysms Integration
- name: Amazon Mws
- name: Amazon Mws Integration Connector
- name: Amazon S3
- name: Amazon Selling Partner
- name: Amazon Sns Integration Connector
- name: Amazon Sqs
- name: Amazonecommercemarketplaceonline Store
- name: Amqp
- name: Amqp Integration Connector
- name: Apache Kafka
- name: AWS Lambda
- name: AWS Lambda Integration
- name: AWS Sns
- name: AWS Sqs
- name: Azureactivedirectorylogo
- name: B2bb2ccrm
- name: B2bb2cecommerce
- name: B2bbasicdeveloper Toolsprotocol
- name: B2bbasicprotocol
- name: B2bcrm
- name: B2bdeveloper Toolsoffice
- name: B2becommerce
- name: B2bfinances
- name: B2bmarketing Automation
- name: B2boffice
- name: B2bproductivity Toolsprotocol
- name: B2bprotocol
- name: B2bservices
- name: B2butility
- name: Basicdatabase
- name: Basicdatabasedeveloper Tools
- name: Basicdeveloper Tools
- name: Basicdeveloper Toolsprotocol
- name: Basicdeveloper Toolsutility
- name: Basicemail Marketingmarketing Automationproductivity Tools
- name: Basicutility
- name: Batch
- name: Batch Integration Connector
- name: Bazaarvoice
- name: Bazaarvoice Integration Connector 2
- name: Bigcommerce
- name: Bigcommerce Integration Connector Logo
- name: Business Processesconference Toolsmarketing Automation
- name: Business Processescrmenterprise Applicationerpsupply Chain
- name: Business Processesdata Intelligence
- name: Business Processesenterprise Applicationerp
- name: Business Processesproductivity Tools
- name: Bynder
- name: Channeladvisor
- name: Channeladvisor Integration Logo
- name: Channelengine
- name: ChatGPT
- name: Citrix Gotowebinar
- name: Citrix Gotowebinar Integration
- name: Code (Node JS)
- name: Commerce Cloud AKA Demandware
- name: Commercetools
- name: Commercetools Integration Connector
- name: Configuration
- name: Configuration Integration Connector
- name: CRM
- name: Crmcustomer Management
- name: Crmmobilesales Tools
- name: CSV
- name: CSV Integration Connector
- name: Custom API
- name: Custom Connectors
- name: Customer Managementmarketingoffice
- name: Customer Relationshipscxmutility
- name: Customer Relationshipshelpdesk
- name: Cxmmarketing
- name: Data Intelligencedatabase
- name: Database
- name: Database Integration Connector
- name: Deepl
- name: Delta Detection
- name: Delta Detection Component
- name: Demandware Integration Connector for elastic.io Ipaas
- name: Developer Tools
- name: Developer Toolsutility
- name: Docusign
- name: Docusign Integration Connector
- name: Docuware
- name: Docuware Connector
- name: Dropbox
- name: Dropbox Integration Icon
- name: Dun & Bradstreet
- name: Dun & Bradstreet Integration Connector
- name: Dynamics 365 Integration
- name: eBay
- name: eBay Integration Connector
- name: Ecommerceonline Store
- name: Edifact
- name: Edifact Integration Connector
- name: elastic.io Hubspot Connector
- name: elastic.io Kommo Connector
- name: Elasticio-Ukraine-Alarm-Component
- name: Email
- name: Email Integration
- name: Email Marketingmarketing Automation
- name: Email Marketingmarketing Automationproductivity Tools
- name: Email Marketingmarketingoffice
- name: Exact Online
- name: Exact Software Elasticio Connector
- name: Facebook
- name: Facebook Marketplace
- name: Filter
- name: Filter Integration Connector
- name: Finances
- name: Flow Linking
- name: Flow Linking Component
- name: Freshworks
- name: Gemini
- name: Git Connector
- name: Git Protocol Connector
- name: Gmail
- name: Google Bigquery
- name: Google Bigquery Integration_logo
- name: Google Cloud Storage
- name: Google Pub/Sub
- name: Google Pub/Sub Integration Connector
- name: Google Shopping
- name: Google Shopping Integration Connector
- name: Google Spreadsheet
- name: Google Spreadsheet Integration Connector for the elastic.io Ipaas
- name: Google Translate
- name: Google Translate Integration Connector
- name: Graphql
- name: Graphql Logo Icon
- name: Hjson
- name: Hjson Connector
- name: HTTP Reply
- name: HTTP Reply Integration Connector
- name: Hubspot CRM
- name: ID Linking
- name: ID Linking Component
- name: Ipaas Core
- name: Ipaas Core Logo
- name: Jdbc
- name: Jde Orchestrator
- name: Jira Cloud
- name: keen.io
- name: keen.io Integration Connector
- name: Kommo
- name: Ldap
- name: Ldap Integration Connector
- name: Lightspeed Ecom
- name: Lightspeed Ecom Integration Connector
- name: Lightspeed Retail
- name: Lionbridge
- name: Lionbridge Integration Connector
- name: Looker Studio
- name: Lookup Table
- name: Lookup Table Integration Connector
- name: Maester Connector
- name: Magento
- name: Magento Integration Connector
- name: Mailchimp
- name: Mailchimp Integration Connector
- name: Mandrill
- name: Mandrill Integration Connector
- name: Mapper
- name: Mapper Integration
- name: Marketing
- name: Marketing Analyticsmarketing Automation
- name: Marketing Automationmobileproductivity Tools
- name: Marketingmobile
- name: Marketingvideo
- name: Marketo
- name: Marketo Integration
- name: Mercado Pago
- name: Microsoft Azure Ad
- name: Microsoft Dynamics 365
- name: Microsoft Dynamics AX
- name: Microsoft Dynamics AX Integration Connector for elastic.io Ipaas
- name: Microsoft Dynamics Business Central
- name: Microsoft Dynamics CRM
- name: Microsoft Dynamics CRM Integration Connector
- name: Microsoft Dynamics Nav
- name: Microsoft Dynamics Nav Odata Integration Connector
- name: Microsoft Onedrive
- name: Microsoft Onedrive Integration_logo
- name: Microsoft Power Bi
- name: Microsoft SQL Server
- name: Microsoft SQL Server Integration Connector
- name: Monday
- name: Mongodb Connector
- name: Mongodb Integration Connector
- name: Ms-Dynamics-Business-Central-Connector
- name: Netsuite
- name: Netsuite Elasticio Connector
- name: Node JS Integration Connector
- name: Notion
- name: Odata
- name: Odata Integration Connector for elastic.io Ipaas
- name: Odoo
- name: Office
- name: Open API Integration Connector_logo
- name: Openapi
- name: Oracle E-business Suite (Ebs)
- name: Oracle_e-business_suite
- name: Orchestrator Jde Integration Connector - Logo
- name: Outlook
- name: Outlook Integration Connector
- name: PayPal
- name: PayPal Logo Icon
- name: Picsart
- name: Pim Core
- name: Pimcore
- name: Pinterest
- name: Pipedrive
- name: Pipedrive Integration Connector
- name: Plytix
- name: Postgresql
- name: Postgresql Integration Connector
- name: Power Bi
- name: Protocolutility
- name: Pub/Sub
- name: Pub/Sub Integration Connector
- name: Qualtrics
- name: Quickbooks
- name: Quickbooks Integration Connector
- name: Rest API Client
- name: Rest API Ntlm Auth
- name: Rest API Ntlm Auth Component
- name: Rest API OAUTH2 Client Credentials Component
- name: Rest API OAUTH2 Integration Connector
- name: Rest API With Arbitrary Token Authentication Component
- name: Router
- name: Router Integration Connector
- name: S2 (Simple Storage)
- name: S2 Integration
- name: Sales Tools
- name: Salesforce
- name: Salesforce Cpq
- name: Salesforce Cpq Integration Connector
- name: Salesforce Integration Connector
- name: Salesphere
- name: Salesphere Integration
- name: Sap Business Bydesign
- name: Sap Business Bydesign Integration Connector
- name: Sap R3 Integration AKA Sap Ecc Integration Connector
- name: Sap R3/Ecc
- name: Sdl Language Cloud
- name: Sdl Language Cloud Integration Connector
- name: Sftp
- name: Sftp Integration Connector
- name: Shopify
- name: Shopify Admin V2
- name: Shopify Integration Connector for elastic.io Ipaas
- name: Shopware
- name: Shopware 6
- name: Shopware Integration Connector
- name: Simple Trigger
- name: Simple Trigger Integration Connector
- name: Slack
- name: Smartystreets
- name: Smartystreets Integration Connector
- name: Snowflake
- name: Snowflake Data Warehouse
- name: Soap
- name: Soap Integration Connector
- name: Splitter
- name: Splitter Integration Connector
- name: Square
- name: Stripe
- name: Stripe Integration Connector
- name: Sugar CRM
- name: Sugar CRM Logo
- name: Telegram
- name: Transformation
- name: Transformation Integration Connector
- name: Twitter
- name: Twitter Integration Connector
- name: Ukraine Alerts
- name: Utility
- name: Utility Integration Connector
- name: Vtex
- name: Vtex Connector Logo
- name: Walmart
- name: Walmart Integration Connector for elastic.io Ipaas
- name: Webhook
- name: Webhook Integration Connector
- name: Whatsapp
- name: Woocommerce
- name: Woocommerce Logo
- name: Xero
- name: Xero Logo Icon
- name: Xml
- name: Xml Integration Connector
- name: YouTube
- name: Zendesk
- name: Zendesk Integrations
- name: Zip Integration Connector
- name: Zip/Unzip
- name: Zoho CRM
- name: Zoho CRM Logo
- name: Zoho Integration Connector
- name: Zoho Subscriptions
- name: Zoom Webhook Component
- name: Zoom Webhook Intergation Connector
json_schemas:
- name: elastic.io Contract
  property_count: 4
  slug: elastic-io-contract
- name: elastic.io Flow
  property_count: 4
  slug: elastic-io-flow
- name: elastic.io Workspace
  property_count: 4
  slug: elastic-io-workspace
jsonld:
- class_count: 0
  name: Elastic Io Context
  property_count: 8
  slug: elastic-io-context
layout: provider
modified: '2026-05-19'
name: Elastic.io
nav: Providers
network: true
overview: 'Elastic.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Agents API, Auth Clients API, Auth Secrets API, and 19 more. Tagged areas include Integration, iPaaS, SaaS Integration, and Real-Time.


  The Elastic.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Elastic.io''s developer surface includes authentication, pricing, getting-started guide, documentation, support, engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: Elastic.io Plans Pricing
  plan_count: 5
  slug: elastic-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Elastic.io Rate Limits
  slug: elastic-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Elastic.io — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: elastic-io-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Elastic.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: elastic-io-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.02
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.5
    catalog_earned_first_party: 12.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 74.6
    developer_ergonomics: 47.7
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/elastic-io/elastic-io-2026-06-20T180540.png
security:
- kind: authentication
  name: Elastic.io Authentication
  slug: elastic-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Elastic.io Domain Security
  slug: elastic-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elastic-io
tags:
- Integration
- iPaaS
- SaaS Integration
- Real-Time
use_cases:
- name: API Integration
- name: B2B Integration
- name: Cloud Integration
- name: Data Analytics
- name: Data Migration
- name: Hybrid Integration
- name: Iot Integration
- name: Mobile Integration
website: https://www.elastic.io/
---
