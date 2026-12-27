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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 2
  name: Workato Agentic Access
  operation_count: 60
  slug: workato-agentic-access
  summary_line: 60 operations · 40 acting · 2 human-in-the-loop
api_count: 4
apis:
- description: The Workato Embedded Partner APIs enable partners to programmatically create and manage customers, recipes, connections, and other assets within the Workato Embedded platform. These APIs support provi
  name: Workato Embedded Partner API
  slug: embedded-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: Data tables are structured storage within Workato for persisting and querying records used in recipe automation.
  name: Workato Data Tables API
  phrasing_intents:
  - id: listDataTables
    intent: List data tables in the workspace
    question: What data tables exist in my workspace?
  - id: createDataTable
    intent: Create a data table
    question: How do I create a new data table with columns?
  - id: getDataTable
    intent: Get a data table
    question: What are the details of one data table?
  - id: updateDataTable
    intent: Update a data table's name, folder or schema
    question: Can I rename an existing data table or move it to another folder?
  - id: deleteDataTable
    intent: Delete a data table and its records
    question: How do I permanently delete a data table?
  - id: truncateDataTable
    intent: Empty all records from a data table
    question: Can I clear every row out of a data table without deleting it?
  phrasing_ops: 6
  slug: workato-data-tables-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: AI agents (genies) that can be configured with skills, knowledge bases, and instructions to automate complex workflows.
  name: Workato Genies API
  phrasing_intents:
  - id: listGenies
    intent: List AI agents (genies)
    question: Which AI agents exist in my workspace?
  - id: createGenie
    intent: Create an AI agent (genie)
    question: How do I create a new AI agent with its own instructions?
  - id: getGenie
    intent: Get an AI agent (genie)
    question: What are the current settings of a specific genie?
  - id: updateGenie
    intent: Update an AI agent (genie)
    question: Can I change the instructions or AI provider of an existing genie?
  - id: deleteGenie
    intent: Delete an AI agent (genie)
    question: How do I permanently delete an AI agent?
  - id: startGenie
    intent: Start an AI agent (genie)
    question: How do I activate an AI agent so it can handle requests?
  - id: stopGenie
    intent: Stop an AI agent (genie)
    question: How do I deactivate an AI agent so it stops handling requests?
  - id: assignSkillsToGenie
    intent: Assign skills to a genie
    question: How do I give an AI agent new recipe-backed skills?
  phrasing_ops: 13
  slug: workato-genies-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: Knowledge bases provide AI agents with contextual data from configured data sources such as documents, tables, and external systems.
  name: Workato Knowledge Bases API
  phrasing_intents:
  - id: listKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases exist in my workspace?
  - id: createKnowledgeBase
    intent: Create a knowledge base
    question: How do I give an AI agent a knowledge base of company documentation?
  - id: getKnowledgeBase
    intent: Get a knowledge base
    question: What sources are configured on a particular knowledge base?
  - id: updateKnowledgeBase
    intent: Update a knowledge base
    question: How do I change the data sources on an existing knowledge base?
  - id: deleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I permanently remove a knowledge base?
  - id: listKnowledgeBaseDataSources
    intent: List a knowledge base's data sources
    question: Which data sources feed a given knowledge base?
  - id: listKnowledgeBaseRecipes
    intent: List recipes in a knowledge base
    question: Which recipes are associated with a knowledge base?
  phrasing_ops: 7
  slug: workato-knowledge-bases-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: MCP servers expose Workato API endpoints as tools accessible to AI agents via the Model Context Protocol.
  name: Workato MCP Servers API
  phrasing_intents:
  - id: listMcpServers
    intent: List MCP servers
    question: Which MCP servers expose my API collections to AI agents?
  - id: createMcpServer
    intent: Create an MCP server
    question: How do I create an MCP server that AI agents can use to discover my tools?
  - id: getMcpServer
    intent: Get an MCP server
    question: What authentication method and tools does a specific MCP server use?
  - id: updateMcpServer
    intent: Update an MCP server
    question: Can I change the authentication method of an existing MCP server?
  - id: deleteMcpServer
    intent: Delete an MCP server
    question: How do I permanently delete an MCP server?
  - id: renewMcpServerToken
    intent: Renew an MCP server's token
    question: How do I rotate the authentication token of an MCP server?
  - id: assignToolsToMcpServer
    intent: Assign tools to an MCP server
    question: How do I expose my API collections as tools to AI agents?
  - id: moveMcpServerToFolder
    intent: Move an MCP server to a folder
    question: Can I move an MCP server to a different folder?
  phrasing_ops: 8
  slug: workato-mcp-servers-api
- baseURL: https://event-streams.workato.com
  baseurl_source: spec
  description: Endpoints for publishing messages to event topics and consuming messages from event topics.
  name: Workato Messages API
  phrasing_intents:
  - id: consumeMessages
    intent: Read messages from an event topic
    question: How do I read messages from an event topic?
  - id: publishMessage
    intent: Publish one message to an event topic
    question: How do I publish a single message to an event topic?
  - id: publishBatchMessages
    intent: Publish many messages to an event topic
    question: Can I publish up to 100 messages to a topic in one request?
  phrasing_ops: 3
  slug: workato-messages-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: Security policies that govern rate limits, quotas, and IP access controls for MCP servers.
  name: Workato Policies API
  phrasing_intents:
  - id: getMcpServerPolicies
    intent: Get an MCP server's security policies
    question: What rate limit and IP access controls are set on my MCP server?
  - id: updateMcpServerPolicies
    intent: Update an MCP server's security policies
    question: How do I raise the rate limit on an MCP server?
  phrasing_ops: 2
  slug: workato-policies-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: Recipes are automated workflows that connect applications and services. Manage recipe lifecycle including creation, activation, and versioning.
  name: Workato Recipes API
  phrasing_intents:
  - id: listRecipes
    intent: List recipes in the workspace
    question: Which recipes are running in my workspace right now?
  - id: createRecipe
    intent: Create a recipe
    question: How do I create a new recipe from code?
  - id: getRecipe
    intent: Get a recipe
    question: What is the code and configuration of a recipe?
  - id: updateRecipe
    intent: Update a recipe
    question: How do I change a recipe's name or code?
  - id: deleteRecipe
    intent: Delete a recipe
    question: How do I permanently delete a recipe?
  - id: startRecipe
    intent: Start a recipe
    question: How do I activate a recipe so it starts processing events?
  - id: stopRecipe
    intent: Stop a recipe
    question: How do I pause a recipe so it stops processing events?
  - id: copyRecipe
    intent: Copy a recipe
    question: How do I duplicate an existing recipe?
  phrasing_ops: 12
  slug: workato-recipes-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: Skills are recipe-backed capabilities that can be assigned to AI agents to give them actionable tools.
  name: Workato Skills API
  phrasing_intents:
  - id: listSkills
    intent: List agentic skills in the workspace
    question: Which agentic skills are available in my workspace?
  - id: createSkill
    intent: Convert a recipe into an agentic skill
    question: How do I turn an existing recipe into an agentic skill?
  - id: getSkill
    intent: Get an agentic skill
    question: What are the details of a specific agentic skill?
  phrasing_ops: 3
  slug: workato-skills-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: Tools are individual API endpoints or actions exposed through an MCP server and available to AI agents.
  name: Workato Tools API
  phrasing_intents:
  - id: listMcpServerTools
    intent: List tools on an MCP server
    question: Which tools are assigned to my MCP server?
  - id: updateMcpServerTool
    intent: Update a tool's description on an MCP server
    question: How do I help AI agents understand when to use a tool on my MCP server?
  - id: removeMcpServerTool
    intent: Remove a tool from an MCP server
    question: Can I take a tool off my MCP server so agents stop using it?
  phrasing_ops: 3
  slug: workato-tools-api
- baseURL: https://www.workato.com
  baseurl_source: spec
  description: Identity provider user groups used to control access to MCP servers.
  name: Workato User Groups API
  phrasing_intents:
  - id: assignUserGroupsToMcpServer
    intent: Grant user groups access to an MCP server
    question: How do I let certain users access an MCP server by their identity provider groups?
  - id: removeUserGroupsFromMcpServer
    intent: Revoke user group access from an MCP server
    question: How do I stop certain users from accessing an MCP server?
  - id: listMcpUserGroups
    intent: List user groups available for MCP servers
    question: Which identity provider user groups can I assign to an MCP server?
  phrasing_ops: 3
  slug: workato-user-groups-api
arazzos:
- description: Publish a batch of messages to a topic, then consume them back.
  name: Workato Batch Publish Events and Drain the Topic
  slug: workato-batch-publish-events-workflow
- description: Create a genie, confirm it, and start it so it can handle requests.
  name: Workato Build and Launch an AI Agent
  slug: workato-build-and-launch-genie-workflow
- description: Find running recipes in a folder and stop the first match.
  name: Workato Stop the First Running Recipe in a Folder
  slug: workato-bulk-stop-recipes-in-folder-workflow
- description: Duplicate an existing recipe and bring the copy online.
  name: Workato Clone and Activate a Recipe
  slug: workato-clone-and-activate-recipe-workflow
- description: Refine a tool's description on an MCP server, or remove it.
  name: Workato Curate an MCP Server's Tools
  slug: workato-curate-mcp-server-tool-workflow
- description: Stop a genie if running, then permanently delete it.
  name: Workato Decommission an AI Agent
  slug: workato-decommission-genie-workflow
- description: Create a knowledge base and attach it to an AI agent for context.
  name: Workato Equip a Genie with a Knowledge Base
  slug: workato-equip-genie-with-knowledge-base-workflow
- description: Create a data table with a schema and confirm it was provisioned.
  name: Workato Provision a Data Table
  slug: workato-provision-data-table-workflow
- description: Create an MCP server, assign tools, and confirm the tool list.
  name: Workato Provision an MCP Server with Tools
  slug: workato-provision-mcp-server-with-tools-workflow
- description: Publish a message to a topic, then long-poll to consume it back.
  name: Workato Publish and Verify an Event Message
  slug: workato-publish-and-consume-event-workflow
- description: Convert an existing recipe into a skill and assign it to an AI agent.
  name: Workato Turn a Recipe into a Genie Skill
  slug: workato-recipe-to-genie-skill-workflow
- description: Review a recipe's version history and restore an earlier version's code.
  name: Workato Inspect and Roll Back a Recipe Version
  slug: workato-recipe-version-rollback-workflow
- description: Truncate a data table's records, then update its schema in place.
  name: Workato Reset a Data Table's Data and Schema
  slug: workato-reset-data-table-schema-workflow
- description: Find an MCP server by name and renew its authentication token.
  name: Workato Rotate an MCP Server Token
  slug: workato-rotate-mcp-server-token-workflow
- description: Apply security policies and grant a user group access to an MCP server.
  name: Workato Secure MCP Server Access
  slug: workato-secure-mcp-server-access-workflow
- description: Activate a recipe and confirm it is running and healthy.
  name: Workato Start a Recipe and Verify Its Health
  slug: workato-start-recipe-with-health-check-workflow
- description: Safely decommission a recipe by stopping it before deletion.
  name: Workato Stop and Delete a Recipe
  slug: workato-stop-and-delete-recipe-workflow
artifact_total: 828
asyncapis:
- description: Workato Event Streams provides a publish-subscribe messaging system within the Workato platform. Topics act as channels through which producers publish messages and consumers retrieve them. Event Stre
  name: Workato Event Streams
  slug: workato-event-streams-asyncapi
collections:
- collection_type: postman
  name: Workato Agent Studio API
  slug: postman-workato-agent-studio
- collection_type: postman
  name: Workato Developer API
  slug: postman-workato-developer-api
- collection_type: postman
  name: Workato Event Streams Public API
  slug: postman-workato-event-streams
- collection_type: postman
  name: Workato MCP Server API
  slug: postman-workato-mcp-server
- collection_type: open
  name: Workato Agent Studio API
  slug: open-workato-agent-studio
- collection_type: open
  name: Workato Agent Studio Data Tables API
  slug: open-workato-data-tables-api
- collection_type: open
  name: Workato Developer API
  slug: open-workato-developer-api
- collection_type: open
  name: Workato Event Streams Public API
  slug: open-workato-event-streams
- collection_type: open
  name: Workato Agent Studio Data Tables Genies API
  slug: open-workato-genies-api
- collection_type: open
  name: Workato Agent Studio Data Tables Knowledge Bases API
  slug: open-workato-knowledge-bases-api
- collection_type: open
  name: Workato MCP Server API
  slug: open-workato-mcp-server
- collection_type: open
  name: Workato Agent Studio Data Tables MCP Servers API
  slug: open-workato-mcp-servers-api
- collection_type: open
  name: Workato Agent Studio Data Tables Messages API
  slug: open-workato-messages-api
- collection_type: open
  name: Workato Agent Studio Data Tables Policies API
  slug: open-workato-policies-api
- collection_type: open
  name: Workato Agent Studio Data Tables Recipes API
  slug: open-workato-recipes-api
- collection_type: open
  name: Workato Agent Studio Data Tables Skills API
  slug: open-workato-skills-api
- collection_type: open
  name: Workato Agent Studio Data Tables Tools API
  slug: open-workato-tools-api
- collection_type: open
  name: Workato Agent Studio Data Tables User Groups API
  slug: open-workato-user-groups-api
common:
- group: auth
  href: https://artifacts.apis.io/workato/well-known/workato-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workato-status-security.txt
- group: build
  href: https://artifacts.apis.io/workato/integrations/workato-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/workato-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/workato/finops/workato-finops.yml
  title: ''
  type: FinOps
  url: finops/workato-finops.yml
- group: operate
  href: https://artifacts.apis.io/workato/rate-limits/workato-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workato-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workato/plans/workato-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workato-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/workato/rules/workato-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workato-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workato/rules/workato-rules.yml
  title: ''
  type: Spectral
  url: rules/workato-rules.yml
- group: design
  href: https://artifacts.apis.io/workato/rules/workato-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workato-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workato/rules/workato-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workato-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/workato/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workato/data-model/workato-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workato-data-model.yml
- group: design
  href: https://artifacts.apis.io/workato/errors/workato-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workato-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workato/conformance/workato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workato-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workato/llms/workato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workato-llms.txt
- group: agent
  href: https://artifacts.apis.io/workato/mcp/workato-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workato-mcp.yml
- group: auth
  href: https://artifacts.apis.io/workato/well-known/workato-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workato-community-security.txt
- group: auth
  href: https://artifacts.apis.io/workato/well-known/workato-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workato-app-security.txt
- group: auth
  href: https://artifacts.apis.io/workato/well-known/workato-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workato-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/workato/well-known/workato-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workato-well-known.yml
- group: other
  href: https://artifacts.apis.io/workato/hosts/workato-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workato-hosts.yml
- group: other
  href: https://artifacts.apis.io/workato/vendors/workato-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workato-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.workato.com/getting-started/what-is-workato.html
- group: other
  href: https://artifacts.apis.io/workato/capabilities/workato-capability-edges.yml
  title: Workato Business Capability Map
  type: CapabilityMap
  url: capabilities/workato-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workato/agentic-access/workato-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workato-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workato/security/workato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workato-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workato/authentication/workato-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workato-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workato/overview
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-batch-publish-events-workflow.yml
  title: Workato Batch Publish Events and Drain the Topic
  type: Arazzo
  url: arazzo/workato-batch-publish-events-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-build-and-launch-genie-workflow.yml
  title: Workato Build and Launch an AI Agent
  type: Arazzo
  url: arazzo/workato-build-and-launch-genie-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-bulk-stop-recipes-in-folder-workflow.yml
  title: Workato Stop the First Running Recipe in a Folder
  type: Arazzo
  url: arazzo/workato-bulk-stop-recipes-in-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-clone-and-activate-recipe-workflow.yml
  title: Workato Clone and Activate a Recipe
  type: Arazzo
  url: arazzo/workato-clone-and-activate-recipe-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-curate-mcp-server-tool-workflow.yml
  title: Workato Curate an MCP Server's Tools
  type: Arazzo
  url: arazzo/workato-curate-mcp-server-tool-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-decommission-genie-workflow.yml
  title: Workato Decommission an AI Agent
  type: Arazzo
  url: arazzo/workato-decommission-genie-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-equip-genie-with-knowledge-base-workflow.yml
  title: Workato Equip a Genie with a Knowledge Base
  type: Arazzo
  url: arazzo/workato-equip-genie-with-knowledge-base-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-provision-data-table-workflow.yml
  title: Workato Provision a Data Table
  type: Arazzo
  url: arazzo/workato-provision-data-table-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-provision-mcp-server-with-tools-workflow.yml
  title: Workato Provision an MCP Server with Tools
  type: Arazzo
  url: arazzo/workato-provision-mcp-server-with-tools-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-publish-and-consume-event-workflow.yml
  title: Workato Publish and Verify an Event Message
  type: Arazzo
  url: arazzo/workato-publish-and-consume-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-recipe-to-genie-skill-workflow.yml
  title: Workato Turn a Recipe into a Genie Skill
  type: Arazzo
  url: arazzo/workato-recipe-to-genie-skill-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-recipe-version-rollback-workflow.yml
  title: Workato Inspect and Roll Back a Recipe Version
  type: Arazzo
  url: arazzo/workato-recipe-version-rollback-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-reset-data-table-schema-workflow.yml
  title: Workato Reset a Data Table's Data and Schema
  type: Arazzo
  url: arazzo/workato-reset-data-table-schema-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-rotate-mcp-server-token-workflow.yml
  title: Workato Rotate an MCP Server Token
  type: Arazzo
  url: arazzo/workato-rotate-mcp-server-token-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-secure-mcp-server-access-workflow.yml
  title: Workato Secure MCP Server Access
  type: Arazzo
  url: arazzo/workato-secure-mcp-server-access-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-start-recipe-with-health-check-workflow.yml
  title: Workato Start a Recipe and Verify Its Health
  type: Arazzo
  url: arazzo/workato-start-recipe-with-health-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/workato/arazzo/workato-stop-and-delete-recipe-workflow.yml
  title: Workato Stop and Delete a Recipe
  type: Arazzo
  url: arazzo/workato-stop-and-delete-recipe-workflow.yml
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/workato
- group: commercial
  title: 'Workato Pricing Model: Here''s How It Works | Workato'
  type: Pricing
  url: https://www.workato.com/pricing
- group: auth
  title: Automation Governance and Data Security | Workato
  type: Security
  url: https://www.workato.com/platform/security
- group: other
  title: Workato Solutions
  type: Solutions
  url: https://www.workato.com/solutions/
- group: other
  title: Resources Library | Workato
  type: Resources
  url: https://www.workato.com/resources
- group: company
  title: Workato Blog | Content for IT and RevOps professionals
  type: Blog
  url: https://www.workato.com/the-connector/
- group: other
  title: Whats New | Product Hub
  type: ' WhatsNew'
  url: https://www.workato.com/product-hub/whats-new/
- group: other
  title: Whats New | Product Hub
  type: ' WhatsNew'
  url: https://www.workato.com/product-hub/whats-new/
- group: operate
  title: Changelog Archive | Workato Product Hub
  type: ChangeLog
  url: https://www.workato.com/product-hub/changelog/
- group: other
  title: Americas Archives
  type: Customers
  url: https://www.workato.com/the-connector/category/customer-stories/americas/
- group: company
  title: Find the right Workato Service Partner
  type: Partners
  url: https://partners.workato.com/consultants
- group: start
  title: Workato Docs
  type: Portal
  url: https://docs.workato.com/en/
- group: start
  title: Workato Docs
  type: Portal
  url: https://docs.workato.com/en/
- group: docs
  title: Workato Docs
  type: Documentation
  url: https://docs.workato.com/en/
- group: build
  title: Workato Community Recipes | Workato
  type: Integrations
  url: https://app.workato.com/browse/recipes
- group: commercial
  title: "Workato \x14 Connect your apps. Automate your work. | Workato"
  type: PrivacyPolicy
  url: https://www.workato.com/legal
- group: commercial
  title: "Workato \x14 Connect your apps. Automate your work. | Workato"
  type: TermsOfService
  url: https://www.workato.com/legal/terms-of-service
- group: auth
  title: "Workato \x14 Connect your apps. Automate your work. | Workato"
  type: Security
  url: https://www.workato.com/legal/security
- group: company
  title: About Us | Workato
  type: About
  url: https://www.workato.com/about_us
- group: company
  title: 'The #1 iPaaS for the AI and Agentic Era | Workato'
  type: Website
  url: https://www.workato.com/
- group: start
  title: Login to build your integrations, automations | Workato
  type: Login
  url: https://app.workato.com/users/sign_in
- group: design
  title: Workato API - Introduction | Workato Docs
  type: ErrorCodes
  url: https://docs.workato.com/en/workato-api.html#http-response-codes
- group: docs
  title: MCP | Workato Docs
  type: Documentation
  url: https://docs.workato.com/en/mcp.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.workato.com/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.workato.com/workato-api/authentication.html
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.workato.com/workato-api/rate-limiting.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workato.com/
- group: operate
  title: ''
  type: Community
  url: https://community.workato.com/
- group: operate
  title: ''
  type: Support
  url: https://support.workato.com/
- group: start
  title: ''
  type: Signup
  url: https://www.workato.com/users/sign_up
- group: company
  title: Workato on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/workato/
- group: company
  title: Workato on X (Twitter)
  type: Twitter
  url: https://twitter.com/workato
- group: learn
  title: Workato on YouTube
  type: YouTube
  url: https://www.youtube.com/user/workato
- group: company
  title: Workato on Facebook
  type: Facebook
  url: https://www.facebook.com/workato/
- group: company
  title: Workato on Instagram
  type: Instagram
  url: https://www.instagram.com/workatohq/
- group: learn
  title: Workato Academy
  type: Academy
  url: https://academy.workato.com/
- group: auth
  title: Workato Certification
  type: Certification
  url: https://www.workato.com/certification
- group: operate
  title: Workato Systematic Community
  type: Forums
  url: https://systematic.workato.com/
- group: other
  title: Workato Events
  type: Events
  url: https://www.workato.com/events
- group: auth
  title: Workato Trust Center
  type: TrustCenter
  url: https://trust.workato.com/
- group: company
  title: Workato Press
  type: Press
  url: https://www.workato.com/press
- group: company
  title: Workato Careers
  type: Careers
  url: https://www.workato.com/careers
- group: operate
  title: Contact Sales | Workato
  type: Contact
  url: https://www.workato.com/request_demo
- group: other
  title: Embedded iPaaS | Workato
  type: Product
  url: https://www.workato.com/embed-saas-integrations
- group: docs
  title: On-Prem Connectivity | Workato Docs
  type: Documentation
  url: https://docs.workato.com/on-prem.html
- group: build
  title: Connector SDK Developer Program | Workato Docs
  type: SDKs
  url: https://docs.workato.com/developing-connectors/sdk.html
- group: docs
  title: API Platform | Workato Docs
  type: Documentation
  url: https://docs.workato.com/api-management.html
- group: start
  title: API Portal | Workato Docs
  type: Portal
  url: https://docs.workato.com/api-mgmt/api-developer-portal.html
- group: company
  title: Workato Partner Directory
  type: Partners
  url: https://partners.workato.com/
- group: other
  title: Workato Automate Conference
  type: Events
  url: https://www.workato.com/events/automate
- group: design
  href: https://artifacts.apis.io/workato/json-ld/workato-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workato-context.jsonld
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-recipe-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-recipe-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-genie-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-genie-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-developer-api-recipe-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-developer-api-recipe-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-developer-api-data-table-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-developer-api-data-table-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-agent-studio-genie-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-agent-studio-genie-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-agent-studio-skill-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-agent-studio-skill-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-agent-studio-knowledge-base-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-agent-studio-knowledge-base-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-event-streams-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-event-streams-message-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-mcp-server-mcp-server-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-mcp-server-mcp-server-schema.json
- group: docs
  href: https://artifacts.apis.io/workato/json-schema/workato-mcp-server-tool-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workato-mcp-server-tool-schema.json
- group: design
  href: https://artifacts.apis.io/workato/rules/workato-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workato-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workato/vocabulary/workato-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workato-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/workato/terms/workato-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workato-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workato/compliance/workato-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workato-compliance.yml
- group: other
  href: https://artifacts.apis.io/workato/eligibility/workato-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workato-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workato/ai-preferences/workato-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workato-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workato/data-license/workato-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workato-data-license.yml
created: '2025-06-05T00:00:00.000Z'
description: Workato is an enterprise automation and integration platform that enables organizations to integrate their apps and automate business workflows without extensive coding. It provides a low-code/no-code interface for creating integrations between cloud applications, on-premises systems, and databases. The platform now layers Enterprise MCP, Workato Genies AI agents, Agent Studio, and Workato Embedded on top of its iPaaS foundation, with API Edge Gateway for on-premises deployment and RBAC 2.0 with environment- and project-scoped roles.
examples:
- key_count: 4
  name: Workato Agent Studio Data Source Example
  slug: workato-agent-studio-data-source-example
- key_count: 9
  name: Workato Agent Studio Genie Example
  slug: workato-agent-studio-genie-example
- key_count: 8
  name: Workato Agent Studio Genie Input Example
  slug: workato-agent-studio-genie-input-example
- key_count: 8
  name: Workato Agent Studio Knowledge Base Example
  slug: workato-agent-studio-knowledge-base-example
- key_count: 5
  name: Workato Agent Studio Knowledge Base Input Example
  slug: workato-agent-studio-knowledge-base-input-example
- key_count: 7
  name: Workato Agent Studio Skill Example
  slug: workato-agent-studio-skill-example
- key_count: 2
  name: Workato Agent Studio User Group Example
  slug: workato-agent-studio-user-group-example
- key_count: 4
  name: Workato Developer Api Data Table Column Example
  slug: workato-developer-api-data-table-column-example
- key_count: 6
  name: Workato Developer Api Data Table Example
  slug: workato-developer-api-data-table-example
- key_count: 3
  name: Workato Developer Api Data Table Input Example
  slug: workato-developer-api-data-table-input-example
- key_count: 11
  name: Workato Developer Api Recipe Example
  slug: workato-developer-api-recipe-example
- key_count: 1
  name: Workato Developer Api Recipe Input Example
  slug: workato-developer-api-recipe-input-example
- key_count: 4
  name: Workato Developer Api Recipe Version Example
  slug: workato-developer-api-recipe-version-example
- key_count: 1
  name: Workato Event Streams Batch Publish Request Example
  slug: workato-event-streams-batch-publish-request-example
- key_count: 2
  name: Workato Event Streams Batch Publish Response Example
  slug: workato-event-streams-batch-publish-response-example
- key_count: 4
  name: Workato Event Streams Consume Request Example
  slug: workato-event-streams-consume-request-example
- key_count: 1
  name: Workato Event Streams Consume Response Example
  slug: workato-event-streams-consume-response-example
- key_count: 3
  name: Workato Event Streams Message Example
  slug: workato-event-streams-message-example
- key_count: 1
  name: Workato Event Streams Publish Response Example
  slug: workato-event-streams-publish-response-example
- key_count: 15
  name: Workato Genie Example
  slug: workato-genie-example
- key_count: 7
  name: Workato Mcp Server Mcp Server Example
  slug: workato-mcp-server-mcp-server-example
- key_count: 3
  name: Workato Mcp Server Mcp Server Input Example
  slug: workato-mcp-server-mcp-server-input-example
- key_count: 4
  name: Workato Mcp Server Server Policy Example
  slug: workato-mcp-server-server-policy-example
- key_count: 4
  name: Workato Mcp Server Tool Example
  slug: workato-mcp-server-tool-example
- key_count: 2
  name: Workato Mcp Server User Group Example
  slug: workato-mcp-server-user-group-example
- key_count: 17
  name: Workato Recipe Example
  slug: workato-recipe-example
features:
- Base Workspace from ~$10K/year
- 'Typical mid-market: $15K-$50K/year'
- Cost based on recipes + tasks + connectors + user seats
- High-Volume Recipes (HVR) flat-rate option
- 'Enterprise: on-prem agent, dedicated support'
- 1,200+ pre-built connectors
- Recipes (workflows) and Tasks (actions)
- Workbot for chat-driven automation
- Embedded iPaaS for SaaS vendors
- AI Copilot for recipe generation
- RecipeIQ for performance tuning
- 'Recipe API trigger: 6,000 req/min/recipe'
- 'Concurrent runtime: 100 per workspace'
- Connector SDK for custom integrations
- SOC 2 Type 2 + HIPAA + GDPR compliant
- On-prem agent for behind-the-firewall systems
finops:
- has_sources: true
  method: derived
  name: Workato Finops
  primary_unit: ''
  service_category: ''
  slug: workato-finops
  template: true
image: https://www.workato.com/wp-content/uploads/2023/01/workato-logo.svg
integrations:
- aid: 0codekit
  name: 0codekit
  url: https://app.workato.com/browse/recipes?q=app:0codekit
- aid: 10,000ft
  name: 10,000ft
  url: https://app.workato.com/browse/recipes?q=app:10,000ft
- aid: 3-d-repo
  name: 3 D Repo
  url: https://app.workato.com/browse/recipes?q=app:3-d-repo
- aid: abbyy-flexicapture
  name: Abbyy Flexicapture
  url: https://app.workato.com/browse/recipes?q=app:abbyy-flexicapture
- aid: abbyy-vantage
  name: Abbyy Vantage
  url: https://app.workato.com/browse/recipes?q=app:abbyy-vantage
- aid: abuseipdb
  name: AbuseIPDB
  url: https://app.workato.com/browse/recipes?q=app:abuseipdb
- aid: accredible
  name: Accredible
  url: https://app.workato.com/browse/recipes?q=app:accredible
- aid: action-network
  name: Action Network
  url: https://app.workato.com/browse/recipes?q=app:action-network
- aid: acumatica-erp
  name: Acumatica ERP
  url: https://app.workato.com/browse/recipes?q=app:acumatica-erp
- aid: adaptive-insights
  name: Adaptive Insights
  url: https://app.workato.com/browse/recipes?q=app:adaptive-insights
- aid: adaptive-shield
  name: Adaptive Shield
  url: https://app.workato.com/browse/recipes?q=app:adaptive-shield
- aid: address-validator
  name: Address Validator
  url: https://app.workato.com/browse/recipes?q=app:address-validator
- aid: adeona-pim
  name: Adeona PIM
  url: https://app.workato.com/browse/recipes?q=app:adeona-pim
- aid: adobe-admin
  name: Adobe Admin
  url: https://app.workato.com/browse/recipes?q=app:adobe-admin
- aid: adobe-sign
  name: Adobe Sign
  url: https://app.workato.com/browse/recipes?q=app:adobe-sign
- aid: adp-wisely
  name: Adp Wisely
  url: https://app.workato.com/browse/recipes?q=app:adp-wisely
- aid: adp-workforce-now
  name: Adp Workforce Now
  url: https://app.workato.com/browse/recipes?q=app:adp-workforce-now
- aid: adyen
  name: Adyen
  url: https://app.workato.com/browse/recipes?q=app:adyen
- aid: aftership
  name: AfterShip
  url: https://app.workato.com/browse/recipes?q=app:aftership
- aid: agiloft
  name: Agiloft
  url: https://app.workato.com/browse/recipes?q=app:agiloft
- aid: aimtec-clouedi
  name: Aimtec ClouEDI
  url: https://app.workato.com/browse/recipes?q=app:aimtec-clouedi
- aid: aircall
  name: Aircall
  url: https://app.workato.com/browse/recipes?q=app:aircall
- aid: akamai-eaa
  name: Akamai EAA
  url: https://app.workato.com/browse/recipes?q=app:akamai-eaa
- aid: akeneo
  name: Akeneo
  url: https://app.workato.com/browse/recipes?q=app:akeneo
- aid: alfresco-content-services
  name: Alfresco Content Services
  url: https://app.workato.com/browse/recipes?q=app:alfresco-content-services
- aid: amazon-cloudwatch
  name: Amazon CloudWatch
  url: https://app.workato.com/browse/recipes?q=app:amazon-cloudwatch
- aid: amazon-dynamo-db
  name: Amazon Dynamo DB
  url: https://app.workato.com/browse/recipes?q=app:amazon-dynamo-db
- aid: amazon-inspector2
  name: Amazon Inspector2
  url: https://app.workato.com/browse/recipes?q=app:amazon-inspector2
- aid: amazon-kinesis
  name: Amazon Kinesis
  url: https://app.workato.com/browse/recipes?q=app:amazon-kinesis
- aid: amazon-lex
  name: Amazon Lex
  url: https://app.workato.com/browse/recipes?q=app:amazon-lex
- aid: amazon-sage-maker
  name: Amazon Sage Maker
  url: https://app.workato.com/browse/recipes?q=app:amazon-sage-maker
- aid: amazon-seller-central
  name: Amazon Seller Central
  url: https://app.workato.com/browse/recipes?q=app:amazon-seller-central
- aid: amazon-ses
  name: Amazon SES
  url: https://app.workato.com/browse/recipes?q=app:amazon-ses
- aid: amplify
  name: Amplify
  url: https://app.workato.com/browse/recipes?q=app:amplify
- aid: anonyflow
  name: AnonyFlow
  url: https://app.workato.com/browse/recipes?q=app:anonyflow
- aid: anthropic
  name: Anthropic
  url: https://app.workato.com/browse/recipes?q=app:anthropic
- aid: anvyl
  name: Anvyl
  url: https://app.workato.com/browse/recipes?q=app:anvyl
- aid: api-void
  name: Api Void
  url: https://app.workato.com/browse/recipes?q=app:api-void
- aid: apod
  name: APOD
  url: https://app.workato.com/browse/recipes?q=app:apod
- aid: apollo.io
  name: Apollo.io
  url: https://app.workato.com/browse/recipes?q=app:apollo.io
- aid: appdirect
  name: AppDirect
  url: https://app.workato.com/browse/recipes?q=app:appdirect
- aid: applaud
  name: Applaud
  url: https://app.workato.com/browse/recipes?q=app:applaud
- aid: app-store-connect
  name: App Store Connect
  url: https://app.workato.com/browse/recipes?q=app:app-store-connect
- aid: appviewx
  name: AppViewX
  url: https://app.workato.com/browse/recipes?q=app:appviewx
- aid: apromore
  name: Apromore
  url: https://app.workato.com/browse/recipes?q=app:apromore
- aid: arcanum
  name: Arcanum
  url: https://app.workato.com/browse/recipes?q=app:arcanum
- aid: ashby
  name: Ashby
  url: https://app.workato.com/browse/recipes?q=app:ashby
- aid: aspera-on-cloud
  name: Aspera on Cloud
  url: https://app.workato.com/browse/recipes?q=app:aspera-on-cloud
- aid: astra
  name: Astra
  url: https://app.workato.com/browse/recipes?q=app:astra
- aid: astrix
  name: Astrix
  url: https://app.workato.com/browse/recipes?q=app:astrix
- aid: auth0
  name: Auth0
  url: https://app.workato.com/browse/recipes?q=app:auth0
- aid: autodesk-construction-cloud-(public-beta)
  name: Autodesk Construction Cloud (Public Beta)
  url: https://app.workato.com/browse/recipes?q=app:autodesk-construction-cloud-(public-beta)
- aid: automation-anywhere
  name: Automation Anywhere
  url: https://app.workato.com/browse/recipes?q=app:automation-anywhere
- aid: awardco
  name: Awardco
  url: https://app.workato.com/browse/recipes?q=app:awardco
- aid: aws-api-gateway
  name: AWS API Gateway
  url: https://app.workato.com/browse/recipes?q=app:aws-api-gateway
- aid: aws-athena
  name: AWS Athena
  url: https://app.workato.com/browse/recipes?q=app:aws-athena
- aid: aws-bedrock
  name: AWS Bedrock
  url: https://app.workato.com/browse/recipes?q=app:aws-bedrock
- aid: aws-detective
  name: AWS Detective
  url: https://app.workato.com/browse/recipes?q=app:aws-detective
- aid: aws-guardduty
  name: AWS GuardDuty
  url: https://app.workato.com/browse/recipes?q=app:aws-guardduty
- aid: aws-key-management-service
  name: AWS Key Management Service
  url: https://app.workato.com/browse/recipes?q=app:aws-key-management-service
- aid: aws-product-advertising
  name: AWS Product Advertising
  url: https://app.workato.com/browse/recipes?q=app:aws-product-advertising
- aid: aws-secrets-manager
  name: AWS Secrets Manager
  url: https://app.workato.com/browse/recipes?q=app:aws-secrets-manager
- aid: aws-security-hub
  name: AWS Security Hub
  url: https://app.workato.com/browse/recipes?q=app:aws-security-hub
- aid: azure-active-directory
  name: Azure Active Directory
  url: https://app.workato.com/browse/recipes?q=app:azure-active-directory
- aid: azure-devops
  name: Azure DevOps
  url: https://app.workato.com/browse/recipes?q=app:azure-devops
- aid: azure-form-recognizer
  name: Azure Form Recognizer
  url: https://app.workato.com/browse/recipes?q=app:azure-form-recognizer
- aid: azure-sentinel
  name: Azure Sentinel
  url: https://app.workato.com/browse/recipes?q=app:azure-sentinel
- aid: azure-service-bus
  name: Azure Service Bus
  url: https://app.workato.com/browse/recipes?q=app:azure-service-bus
- aid: backlog
  name: Backlog
  url: https://app.workato.com/browse/recipes?q=app:backlog
- aid: bakuraku-()
  name: Bakuraku ()
  url: https://app.workato.com/browse/recipes?q=app:bakuraku-()
- aid: barista
  name: Barista
  url: https://app.workato.com/browse/recipes?q=app:barista
- aid: beaconstac
  name: Beaconstac
  url: https://app.workato.com/browse/recipes?q=app:beaconstac
- aid: benchling
  name: Benchling
  url: https://app.workato.com/browse/recipes?q=app:benchling
- aid: big-commerce
  name: Big Commerce
  url: https://app.workato.com/browse/recipes?q=app:big-commerce
- aid: biotime
  name: biotime
  url: https://app.workato.com/browse/recipes?q=app:biotime
- aid: birdview-psa
  name: Birdview PSA
  url: https://app.workato.com/browse/recipes?q=app:birdview-psa
- aid: bitlocker
  name: Bitlocker
  url: https://app.workato.com/browse/recipes?q=app:bitlocker
- aid: biz-gate
  name: Biz Gate
  url: https://app.workato.com/browse/recipes?q=app:biz-gate
- aid: bizzabo
  name: Bizzabo
  url: https://app.workato.com/browse/recipes?q=app:bizzabo
- aid: blackline
  name: BlackLine
  url: https://app.workato.com/browse/recipes?q=app:blackline
- aid: blackline-reports
  name: BlackLine Reports
  url: https://app.workato.com/browse/recipes?q=app:blackline-reports
- aid: bloomfire
  name: Bloomfire
  url: https://app.workato.com/browse/recipes?q=app:bloomfire
- aid: bluepoint
  name: Bluepoint
  url: https://app.workato.com/browse/recipes?q=app:bluepoint
- aid: bmc-helix-itsm
  name: BMC Helix ITSM
  url: https://app.workato.com/browse/recipes?q=app:bmc-helix-itsm
- aid: bmc-innovation-suite
  name: BMC Innovation Suite
  url: https://app.workato.com/browse/recipes?q=app:bmc-innovation-suite
- aid: breeze
  name: Breeze
  url: https://app.workato.com/browse/recipes?q=app:breeze
- aid: brex
  name: Brex
  url: https://app.workato.com/browse/recipes?q=app:brex
- aid: buildingconnected
  name: BuildingConnected
  url: https://app.workato.com/browse/recipes?q=app:buildingconnected
- aid: buildxact
  name: BuildXact
  url: https://app.workato.com/browse/recipes?q=app:buildxact
- aid: calendly
  name: Calendly
  url: https://app.workato.com/browse/recipes?q=app:calendly
- aid: campaign-cleaner
  name: Campaign Cleaner
  url: https://app.workato.com/browse/recipes?q=app:campaign-cleaner
- aid: campaign-monitor
  name: Campaign Monitor
  url: https://app.workato.com/browse/recipes?q=app:campaign-monitor
- aid: camplife
  name: Camplife
  url: https://app.workato.com/browse/recipes?q=app:camplife
- aid: canva
  name: Canva
  url: https://app.workato.com/browse/recipes?q=app:canva
- aid: canvas-lms
  name: Canvas LMS
  url: https://app.workato.com/browse/recipes?q=app:canvas-lms
- aid: capsule-crm
  name: Capsule CRM
  url: https://app.workato.com/browse/recipes?q=app:capsule-crm
- aid: carbone
  name: Carbone
  url: https://app.workato.com/browse/recipes?q=app:carbone
- aid: casavi
  name: Casavi
  url: https://app.workato.com/browse/recipes?q=app:casavi
- aid: caspio
  name: Caspio
  url: https://app.workato.com/browse/recipes?q=app:caspio
- aid: centric-connector
  name: Centric Connector
  url: https://app.workato.com/browse/recipes?q=app:centric-connector
- aid: ceridian-dayforce
  name: Ceridian Dayforce
  url: https://app.workato.com/browse/recipes?q=app:ceridian-dayforce
- aid: cerner
  name: Cerner
  url: https://app.workato.com/browse/recipes?q=app:cerner
- aid: channelengine
  name: ChannelEngine
  url: https://app.workato.com/browse/recipes?q=app:channelengine
- aid: chargebee
  name: Chargebee
  url: https://app.workato.com/browse/recipes?q=app:chargebee
- aid: chart-mogul
  name: Chart Mogul
  url: https://app.workato.com/browse/recipes?q=app:chart-mogul
- aid: checkr
  name: Checkr
  url: https://app.workato.com/browse/recipes?q=app:checkr
- aid: chili-piper
  name: Chili Piper
  url: https://app.workato.com/browse/recipes?q=app:chili-piper
- aid: cicd
  name: CICD
  url: https://app.workato.com/browse/recipes?q=app:cicd
- aid: circa
  name: Circa
  url: https://app.workato.com/browse/recipes?q=app:circa
- aid: cisco-amp
  name: Cisco Amp
  url: https://app.workato.com/browse/recipes?q=app:cisco-amp
- aid: cisco-meraki
  name: Cisco Meraki
  url: https://app.workato.com/browse/recipes?q=app:cisco-meraki
- aid: cisco-threat-response
  name: Cisco Threat Response
  url: https://app.workato.com/browse/recipes?q=app:cisco-threat-response
- aid: cisco-umbrella
  name: Cisco Umbrella
  url: https://app.workato.com/browse/recipes?q=app:cisco-umbrella
- aid: cisco-webex-meetings
  name: Cisco Webex Meetings
  url: https://app.workato.com/browse/recipes?q=app:cisco-webex-meetings
- aid: citeline
  name: Citeline
  url: https://app.workato.com/browse/recipes?q=app:citeline
- aid: citrix-right-signature
  name: Citrix Right Signature
  url: https://app.workato.com/browse/recipes?q=app:citrix-right-signature
- aid: citrix-sharefile
  name: Citrix Sharefile
  url: https://app.workato.com/browse/recipes?q=app:citrix-sharefile
- aid: clari
  name: Clari
  url: https://app.workato.com/browse/recipes?q=app:clari
- aid: clarizen-go
  name: Clarizen Go
  url: https://app.workato.com/browse/recipes?q=app:clarizen-go
- aid: clarizen-one
  name: Clarizen One
  url: https://app.workato.com/browse/recipes?q=app:clarizen-one
- aid: classy
  name: Classy
  url: https://app.workato.com/browse/recipes?q=app:classy
- aid: clicksend-sms
  name: ClickSend SMS
  url: https://app.workato.com/browse/recipes?q=app:clicksend-sms
- aid: clickup
  name: ClickUp
  url: https://app.workato.com/browse/recipes?q=app:clickup
- aid: cloudblue-marketplace
  name: CloudBlue Marketplace
  url: https://app.workato.com/browse/recipes?q=app:cloudblue-marketplace
- aid: cloudblue-subscription-management
  name: CloudBlue Subscription Management
  url: https://app.workato.com/browse/recipes?q=app:cloudblue-subscription-management
- aid: cloud-bot
  name: Cloud BOT
  url: https://app.workato.com/browse/recipes?q=app:cloud-bot
- aid: cloudconvert
  name: cloudconvert
  url: https://app.workato.com/browse/recipes?q=app:cloudconvert
- aid: cloudinary
  name: Cloudinary
  url: https://app.workato.com/browse/recipes?q=app:cloudinary
- aid: cloud-sign
  name: Cloud Sign
  url: https://app.workato.com/browse/recipes?q=app:cloud-sign
- aid: clover
  name: Clover
  url: https://app.workato.com/browse/recipes?q=app:clover
- aid: coax
  name: Coax
  url: https://app.workato.com/browse/recipes?q=app:coax
- aid: cobalt
  name: Cobalt
  url: https://app.workato.com/browse/recipes?q=app:cobalt
- aid: cobblestone-contract-management-software
  name: Cobblestone Contract Management Software
  url: https://app.workato.com/browse/recipes?q=app:cobblestone-contract-management-software
- aid: cobee
  name: Cobee
  url: https://app.workato.com/browse/recipes?q=app:cobee
- aid: code42-incydr
  name: Code42 Incydr
  url: https://app.workato.com/browse/recipes?q=app:code42-incydr
- aid: codility
  name: Codility
  url: https://app.workato.com/browse/recipes?q=app:codility
- aid: collibra-data-intelligence-cloud
  name: Collibra Data Intelligence Cloud
  url: https://app.workato.com/browse/recipes?q=app:collibra-data-intelligence-cloud
- aid: companies-house
  name: Companies House
  url: https://app.workato.com/browse/recipes?q=app:companies-house
- aid: complete-edi-solutions
  name: Complete EDI Solutions
  url: https://app.workato.com/browse/recipes?q=app:complete-edi-solutions
- aid: conga-composer
  name: Conga Composer
  url: https://app.workato.com/browse/recipes?q=app:conga-composer
- aid: connect-wise
  name: Connect Wise
  url: https://app.workato.com/browse/recipes?q=app:connect-wise
- aid: consensus
  name: Consensus
  url: https://app.workato.com/browse/recipes?q=app:consensus
- aid: constant-contact
  name: Constant Contact
  url: https://app.workato.com/browse/recipes?q=app:constant-contact
- aid: contentsquare
  name: Contentsquare
  url: https://app.workato.com/browse/recipes?q=app:contentsquare
- aid: contentstack
  name: Contentstack
  url: https://app.workato.com/browse/recipes?q=app:contentstack
- aid: contracts-clm
  name: ContractS CLM
  url: https://app.workato.com/browse/recipes?q=app:contracts-clm
- aid: contracts-clm-api-v2
  name: ContractS CLM API v2
  url: https://app.workato.com/browse/recipes?q=app:contracts-clm-api-v2
- aid: convertapi
  name: ConvertAPI
  url: https://app.workato.com/browse/recipes?q=app:convertapi
- aid: copper
  name: Copper
  url: https://app.workato.com/browse/recipes?q=app:copper
- aid: cornerstone-hr
  name: Cornerstone HR
  url: https://app.workato.com/browse/recipes?q=app:cornerstone-hr
- aid: couchbase-capella
  name: Couchbase Capella
  url: https://app.workato.com/browse/recipes?q=app:couchbase-capella
- aid: coupa-hiperos
  name: Coupa Hiperos
  url: https://app.workato.com/browse/recipes?q=app:coupa-hiperos
- aid: covertapi
  name: CovertAPI
  url: https://app.workato.com/browse/recipes?q=app:covertapi
- aid: creatio
  name: Creatio
  url: https://app.workato.com/browse/recipes?q=app:creatio
- aid: credly
  name: Credly
  url: https://app.workato.com/browse/recipes?q=app:credly
- aid: crelate
  name: Crelate
  url: https://app.workato.com/browse/recipes?q=app:crelate
- aid: crossbeam
  name: Crossbeam
  url: https://app.workato.com/browse/recipes?q=app:crossbeam
- aid: crowdstrike-falcon
  name: CrowdStrike Falcon
  url: https://app.workato.com/browse/recipes?q=app:crowdstrike-falcon
- aid: cupixworks
  name: CupixWorks
  url: https://app.workato.com/browse/recipes?q=app:cupixworks
- aid: cvent
  name: Cvent
  url: https://app.workato.com/browse/recipes?q=app:cvent
- aid: cybelangel
  name: CybelAngel
  url: https://app.workato.com/browse/recipes?q=app:cybelangel
- aid: cyberark-identity
  name: CyberArk Identity
  url: https://app.workato.com/browse/recipes?q=app:cyberark-identity
- aid: cybersource
  name: Cybersource
  url: https://app.workato.com/browse/recipes?q=app:cybersource
- aid: cypher-learning
  name: Cypher Learning
  url: https://app.workato.com/browse/recipes?q=app:cypher-learning
- aid: d2l-brightspace
  name: D2L Brightspace
  url: https://app.workato.com/browse/recipes?q=app:d2l-brightspace
- aid: d7sms
  name: D7SMS
  url: https://app.workato.com/browse/recipes?q=app:d7sms
- aid: data247.com
  name: Data247.Com
  url: https://app.workato.com/browse/recipes?q=app:data247.com
- aid: datacom-easipay
  name: Datacom Easipay
  url: https://app.workato.com/browse/recipes?q=app:datacom-easipay
- aid: datadog
  name: Datadog
  url: https://app.workato.com/browse/recipes?q=app:datadog
- aid: datev-data-services
  name: DATEV Data Services
  url: https://app.workato.com/browse/recipes?q=app:datev-data-services
- aid: dbt-cloud
  name: dbt Cloud
  url: https://app.workato.com/browse/recipes?q=app:dbt-cloud
- aid: deal-cloud
  name: Deal Cloud
  url: https://app.workato.com/browse/recipes?q=app:deal-cloud
- aid: deepl
  name: DeepL
  url: https://app.workato.com/browse/recipes?q=app:deepl
- aid: deepseek
  name: DeepSeek
  url: https://app.workato.com/browse/recipes?q=app:deepseek
- aid: delta-lake
  name: Delta Lake
  url: https://app.workato.com/browse/recipes?q=app:delta-lake
- aid: deltek-maconomy
  name: Deltek Maconomy
  url: https://app.workato.com/browse/recipes?q=app:deltek-maconomy
- aid: deltek-talent
  name: Deltek Talent
  url: https://app.workato.com/browse/recipes?q=app:deltek-talent
- aid: deltek-vantagepoint
  name: Deltek Vantagepoint
  url: https://app.workato.com/browse/recipes?q=app:deltek-vantagepoint
- aid: demandbase
  name: Demandbase
  url: https://app.workato.com/browse/recipes?q=app:demandbase
- aid: descartes
  name: Descartes
  url: https://app.workato.com/browse/recipes?q=app:descartes
- aid: dialogflow-cx
  name: Dialogflow CX
  url: https://app.workato.com/browse/recipes?q=app:dialogflow-cx
- aid: dirrect-supply
  name: Dirrect Supply
  url: https://app.workato.com/browse/recipes?q=app:dirrect-supply
- aid: discord
  name: Discord
  url: https://app.workato.com/browse/recipes?q=app:discord
- aid: discover-org
  name: Discover Org
  url: https://app.workato.com/browse/recipes?q=app:discover-org
- aid: dispatch
  name: Dispatch
  url: https://app.workato.com/browse/recipes?q=app:dispatch
- aid: domo
  name: DOMO
  url: https://app.workato.com/browse/recipes?q=app:domo
- aid: doubleclick
  name: Doubleclick
  url: https://app.workato.com/browse/recipes?q=app:doubleclick
- aid: drift
  name: Drift
  url: https://app.workato.com/browse/recipes?q=app:drift
- aid: dropthought
  name: DropThought
  url: https://app.workato.com/browse/recipes?q=app:dropthought
- aid: duco
  name: Duco
  url: https://app.workato.com/browse/recipes?q=app:duco
- aid: dun-and-bradstreet
  name: Dun and Bradstreet
  url: https://app.workato.com/browse/recipes?q=app:dun-and-bradstreet
- aid: duocircle
  name: DuoCircle
  url: https://app.workato.com/browse/recipes?q=app:duocircle
- aid: duo-security
  name: Duo Security
  url: https://app.workato.com/browse/recipes?q=app:duo-security
- aid: d.vinci
  name: d.vinci
  url: https://app.workato.com/browse/recipes?q=app:d.vinci
- aid: dx-suite
  name: DX Suite
  url: https://app.workato.com/browse/recipes?q=app:dx-suite
- aid: easypost
  name: EasyPost
  url: https://app.workato.com/browse/recipes?q=app:easypost
- aid: ecologi
  name: Ecologi
  url: https://app.workato.com/browse/recipes?q=app:ecologi
- aid: edcast
  name: EdCast
  url: https://app.workato.com/browse/recipes?q=app:edcast
- aid: efront
  name: eFront
  url: https://app.workato.com/browse/recipes?q=app:efront
- aid: e-gov
  name: e-Gov
  url: https://app.workato.com/browse/recipes?q=app:e-gov
- aid: eido
  name: EIDO
  url: https://app.workato.com/browse/recipes?q=app:eido
- aid: elasticsearch
  name: Elasticsearch
  url: https://app.workato.com/browse/recipes?q=app:elasticsearch
- aid: ellucian-colleague-web-apis
  name: Ellucian Colleague Web APIs
  url: https://app.workato.com/browse/recipes?q=app:ellucian-colleague-web-apis
- aid: email-(custom)
  name: Email (Custom)
  url: https://app.workato.com/browse/recipes?q=app:email-(custom)
- aid: emaint-x5
  name: eMaint X5
  url: https://app.workato.com/browse/recipes?q=app:emaint-x5
- aid: employment-hero
  name: Employment Hero
  url: https://app.workato.com/browse/recipes?q=app:employment-hero
- aid: envoy
  name: Envoy
  url: https://app.workato.com/browse/recipes?q=app:envoy
- aid: ephesoft-transact
  name: Ephesoft Transact
  url: https://app.workato.com/browse/recipes?q=app:ephesoft-transact
- aid: epic
  name: Epic
  url: https://app.workato.com/browse/recipes?q=app:epic
- aid: equipme
  name: equipme
  url: https://app.workato.com/browse/recipes?q=app:equipme
- aid: evisort
  name: Evisort
  url: https://app.workato.com/browse/recipes?q=app:evisort
- aid: exact-online
  name: Exact Online
  url: https://app.workato.com/browse/recipes?q=app:exact-online
- aid: facebook-marketing
  name: Facebook Marketing
  url: https://app.workato.com/browse/recipes?q=app:facebook-marketing
- aid: facebook-page-management
  name: Facebook Page Management
  url: https://app.workato.com/browse/recipes?q=app:facebook-page-management
- aid: fedex
  name: FedEx
  url: https://app.workato.com/browse/recipes?q=app:fedex
- aid: fhir
  name: FHIR
  url: https://app.workato.com/browse/recipes?q=app:fhir
- aid: flat-file-database
  name: Flat file database
  url: https://app.workato.com/browse/recipes?q=app:flat-file-database
- aid: floki-health
  name: FloKi Health
  url: https://app.workato.com/browse/recipes?q=app:floki-health
- aid: fonedynamics
  name: FoneDynamics
  url: https://app.workato.com/browse/recipes?q=app:fonedynamics
- aid: foqal
  name: Foqal
  url: https://app.workato.com/browse/recipes?q=app:foqal
- aid: form-assembly
  name: Form Assembly
  url: https://app.workato.com/browse/recipes?q=app:form-assembly
- aid: formstack-documents
  name: Formstack Documents
  url: https://app.workato.com/browse/recipes?q=app:formstack-documents
- aid: foundu
  name: foundU
  url: https://app.workato.com/browse/recipes?q=app:foundu
- aid: fountain
  name: Fountain
  url: https://app.workato.com/browse/recipes?q=app:fountain
- aid: freee
  name: freee
  url: https://app.workato.com/browse/recipes?q=app:freee
- aid: freee
  name: freee
  url: https://app.workato.com/browse/recipes?q=app:freee
- aid: freeeB
  name: freeeB
  url: https://app.workato.com/browse/recipes?q=app:freeeB
- aid: freshchat
  name: Freshchat
  url: https://app.workato.com/browse/recipes?q=app:freshchat
- aid: freshdesk
  name: Freshdesk
  url: https://app.workato.com/browse/recipes?q=app:freshdesk
- aid: freshsales
  name: Freshsales
  url: https://app.workato.com/browse/recipes?q=app:freshsales
- aid: freshservice
  name: Freshservice
  url: https://app.workato.com/browse/recipes?q=app:freshservice
- aid: front
  name: Front
  url: https://app.workato.com/browse/recipes?q=app:front
- aid: fullstory
  name: Fullstory
  url: https://app.workato.com/browse/recipes?q=app:fullstory
- aid: gainsight
  name: Gainsight
  url: https://app.workato.com/browse/recipes?q=app:gainsight
- aid: gender-api
  name: Gender Api
  url: https://app.workato.com/browse/recipes?q=app:gender-api
- aid: getaccept
  name: GetAccept
  url: https://app.workato.com/browse/recipes?q=app:getaccept
- aid: gitlab
  name: Gitlab
  url: https://app.workato.com/browse/recipes?q=app:gitlab
- aid: glean
  name: Glean
  url: https://app.workato.com/browse/recipes?q=app:glean
- aid: globalmeet-webcast
  name: GlobalMeet Webcast
  url: https://app.workato.com/browse/recipes?q=app:globalmeet-webcast
- aid: gocanvas
  name: GoCanvas
  url: https://app.workato.com/browse/recipes?q=app:gocanvas
- aid: goco
  name: GoCo
  url: https://app.workato.com/browse/recipes?q=app:goco
- aid: google-ads
  name: Google Ads
  url: https://app.workato.com/browse/recipes?q=app:google-ads
- aid: google-analytics
  name: Google Analytics
  url: https://app.workato.com/browse/recipes?q=app:google-analytics
- aid: google-chat
  name: Google Chat
  url: https://app.workato.com/browse/recipes?q=app:google-chat
- aid: google-cloud-functions
  name: Google Cloud Functions
  url: https://app.workato.com/browse/recipes?q=app:google-cloud-functions
- aid: google-docs
  name: Google Docs
  url: https://app.workato.com/browse/recipes?q=app:google-docs
- aid: google-document-ai
  name: Google Document AI
  url: https://app.workato.com/browse/recipes?q=app:google-document-ai
- aid: google-drive-(custom)
  name: Google Drive (Custom)
  url: https://app.workato.com/browse/recipes?q=app:google-drive-(custom)
- aid: google-enterprise-licence-manager
  name: Google Enterprise Licence Manager
  url: https://app.workato.com/browse/recipes?q=app:google-enterprise-licence-manager
- aid: google-forms
  name: Google Forms
  url: https://app.workato.com/browse/recipes?q=app:google-forms
- aid: google-gemini
  name: Google Gemini
  url: https://app.workato.com/browse/recipes?q=app:google-gemini
- aid: google-meet
  name: Google Meet
  url: https://app.workato.com/browse/recipes?q=app:google-meet
- aid: google-natural-language
  name: Google Natural Language
  url: https://app.workato.com/browse/recipes?q=app:google-natural-language
- aid: google-pubsub
  name: Google PubSub
  url: https://app.workato.com/browse/recipes?q=app:google-pubsub
- aid: google-safe-browsing
  name: Google Safe Browsing
  url: https://app.workato.com/browse/recipes?q=app:google-safe-browsing
- aid: google-slides
  name: Google Slides
  url: https://app.workato.com/browse/recipes?q=app:google-slides
- aid: google-suite-admin
  name: Google Suite Admin
  url: https://app.workato.com/browse/recipes?q=app:google-suite-admin
- aid: google-vault
  name: Google Vault
  url: https://app.workato.com/browse/recipes?q=app:google-vault
- aid: google-vertex-ai
  name: Google Vertex AI
  url: https://app.workato.com/browse/recipes?q=app:google-vertex-ai
- aid: graphql
  name: GraphQL
  url: https://app.workato.com/browse/recipes?q=app:graphql
- aid: gravity-forms
  name: Gravity Forms
  url: https://app.workato.com/browse/recipes?q=app:gravity-forms
- aid: guidecx
  name: GUIDEcx
  url: https://app.workato.com/browse/recipes?q=app:guidecx
- aid: guru
  name: Guru
  url: https://app.workato.com/browse/recipes?q=app:guru
- aid: gusto
  name: Gusto
  url: https://app.workato.com/browse/recipes?q=app:gusto
- aid: harvest
  name: Harvest
  url: https://app.workato.com/browse/recipes?q=app:harvest
- aid: hello-sign
  name: Hello Sign
  url: https://app.workato.com/browse/recipes?q=app:hello-sign
- aid: herohealth
  name: HeroHealth
  url: https://app.workato.com/browse/recipes?q=app:herohealth
- aid: heymarket
  name: HeyMarket
  url: https://app.workato.com/browse/recipes?q=app:heymarket
- aid: hibob
  name: HiBob
  url: https://app.workato.com/browse/recipes?q=app:hibob
- aid: highspot
  name: Highspot
  url: https://app.workato.com/browse/recipes?q=app:highspot
- aid: hl7
  name: HL7
  url: https://app.workato.com/browse/recipes?q=app:hl7
- aid: hopin
  name: Hopin
  url: https://app.workato.com/browse/recipes?q=app:hopin
- aid: hotelkey
  name: HotelKey
  url: https://app.workato.com/browse/recipes?q=app:hotelkey
- aid: hreasilypro
  name: HReasilyPro
  url: https://app.workato.com/browse/recipes?q=app:hreasilypro
- aid: hr-flow.ai
  name: Hr Flow.Ai
  url: https://app.workato.com/browse/recipes?q=app:hr-flow.ai
- aid: hr-partner
  name: HR Partner
  url: https://app.workato.com/browse/recipes?q=app:hr-partner
- aid: hubspot
  name: HubSpot
  url: https://app.workato.com/browse/recipes?q=app:hubspot
- aid: hunter.io
  name: Hunter.io
  url: https://app.workato.com/browse/recipes?q=app:hunter.io
- aid: ichris
  name: ichris
  url: https://app.workato.com/browse/recipes?q=app:ichris
- aid: ichris-(dynamic)
  name: iChris (Dynamic)
  url: https://app.workato.com/browse/recipes?q=app:ichris-(dynamic)
- aid: ichris-(static)
  name: iChris (Static)
  url: https://app.workato.com/browse/recipes?q=app:ichris-(static)
- aid: ilevel
  name: iLevel
  url: https://app.workato.com/browse/recipes?q=app:ilevel
- aid: infobip
  name: Infobip
  url: https://app.workato.com/browse/recipes?q=app:infobip
- aid: infor-talent-management
  name: Infor Talent Management
  url: https://app.workato.com/browse/recipes?q=app:infor-talent-management
- aid: inriver
  name: Inriver
  url: https://app.workato.com/browse/recipes?q=app:inriver
- aid: inriver-pim
  name: inRiver PIM
  url: https://app.workato.com/browse/recipes?q=app:inriver-pim
- aid: insided
  name: Insided
  url: https://app.workato.com/browse/recipes?q=app:insided
- aid: insider
  name: Insider
  url: https://app.workato.com/browse/recipes?q=app:insider
- aid: insightvm
  name: InsightVM
  url: https://app.workato.com/browse/recipes?q=app:insightvm
- aid: instabase
  name: Instabase
  url: https://app.workato.com/browse/recipes?q=app:instabase
- aid: intellum-platform
  name: Intellum Platform
  url: https://app.workato.com/browse/recipes?q=app:intellum-platform
- aid: invoiced
  name: Invoiced
  url: https://app.workato.com/browse/recipes?q=app:invoiced
- aid: iress-xplan
  name: Iress XPLAN
  url: https://app.workato.com/browse/recipes?q=app:iress-xplan
- aid: iso2handle
  name: ISO2HANDLE
  url: https://app.workato.com/browse/recipes?q=app:iso2handle
- aid: iterable
  name: Iterable
  url: https://app.workato.com/browse/recipes?q=app:iterable
- aid: ivanti-neurons
  name: Ivanti Neurons
  url: https://app.workato.com/browse/recipes?q=app:ivanti-neurons
- aid: jamf
  name: Jamf
  url: https://app.workato.com/browse/recipes?q=app:jamf
- aid: japan-corporate-numbers
  name: Japan Corporate Numbers
  url: https://app.workato.com/browse/recipes?q=app:japan-corporate-numbers
- aid: japanese-characters-converter
  name: Japanese characters converter
  url: https://app.workato.com/browse/recipes?q=app:japanese-characters-converter
- aid: jd-edwards
  name: JD Edwards
  url: https://app.workato.com/browse/recipes?q=app:jd-edwards
- aid: jha-cif2020
  name: JHA CIF2020
  url: https://app.workato.com/browse/recipes?q=app:jha-cif2020
- aid: jha-silverlake
  name: JHA Silverlake
  url: https://app.workato.com/browse/recipes?q=app:jha-silverlake
- aid: jha-symitar
  name: JHA Symitar
  url: https://app.workato.com/browse/recipes?q=app:jha-symitar
- aid: jha-synergy
  name: JHA Synergy
  url: https://app.workato.com/browse/recipes?q=app:jha-synergy
- aid: jira-assets
  name: Jira Assets
  url: https://app.workato.com/browse/recipes?q=app:jira-assets
- aid: jobadder
  name: JobAdder
  url: https://app.workato.com/browse/recipes?q=app:jobadder
- aid: jobvite-(custom)
  name: Jobvite (Custom)
  url: https://app.workato.com/browse/recipes?q=app:jobvite-(custom)
- aid: k2-workflow
  name: K2 Workflow
  url: https://app.workato.com/browse/recipes?q=app:k2-workflow
- aid: kaltura
  name: Kaltura
  url: https://app.workato.com/browse/recipes?q=app:kaltura
- aid: karte-acount
  name: KARTE Acount
  url: https://app.workato.com/browse/recipes?q=app:karte-acount
- aid: karte-action
  name: KARTE Action
  url: https://app.workato.com/browse/recipes?q=app:karte-action
- aid: karte-datahub
  name: Karte Datahub
  url: https://app.workato.com/browse/recipes?q=app:karte-datahub
- aid: karte-insight
  name: Karte Insight
  url: https://app.workato.com/browse/recipes?q=app:karte-insight
- aid: karte-proejct
  name: KARTE Proejct
  url: https://app.workato.com/browse/recipes?q=app:karte-proejct
- aid: kenna-security
  name: Kenna Security
  url: https://app.workato.com/browse/recipes?q=app:kenna-security
- aid: keycloak
  name: Keycloak
  url: https://app.workato.com/browse/recipes?q=app:keycloak
- aid: keypay
  name: KeyPay
  url: https://app.workato.com/browse/recipes?q=app:keypay
- aid: kickflow
  name: kickflow
  url: https://app.workato.com/browse/recipes?q=app:kickflow
- aid: kintone
  name: Kintone
  url: https://app.workato.com/browse/recipes?q=app:kintone
- aid: kintone-(lite)
  name: Kintone (Lite)
  url: https://app.workato.com/browse/recipes?q=app:kintone-(lite)
- aid: kissflow
  name: Kissflow
  url: https://app.workato.com/browse/recipes?q=app:kissflow
- aid: kite-platform
  name: Kite Platform
  url: https://app.workato.com/browse/recipes?q=app:kite-platform
- aid: klaviyo
  name: Klaviyo
  url: https://app.workato.com/browse/recipes?q=app:klaviyo
- aid: klippa-dochorizon
  name: Klippa DocHorizon
  url: https://app.workato.com/browse/recipes?q=app:klippa-dochorizon
- aid: knak.
  name: knak.
  url: https://app.workato.com/browse/recipes?q=app:knak.
- aid: knowbe4
  name: KnowBe4
  url: https://app.workato.com/browse/recipes?q=app:knowbe4
- aid: knowmy
  name: KnowMy
  url: https://app.workato.com/browse/recipes?q=app:knowmy
- aid: lacework
  name: Lacework
  url: https://app.workato.com/browse/recipes?q=app:lacework
- aid: lark
  name: Lark
  url: https://app.workato.com/browse/recipes?q=app:lark
- aid: launchdarkly
  name: LaunchDarkly
  url: https://app.workato.com/browse/recipes?q=app:launchdarkly
- aid: lazy-dev-asap
  name: lazy-dev-asap
  url: https://app.workato.com/browse/recipes?q=app:lazy-dev-asap
- aid: ldap
  name: LDAP
  url: https://app.workato.com/browse/recipes?q=app:ldap
- aid: leadiq-api
  name: LeadIQ API
  url: https://app.workato.com/browse/recipes?q=app:leadiq-api
- aid: leaflet-app
  name: Leaflet App
  url: https://app.workato.com/browse/recipes?q=app:leaflet-app
- aid: leapsome
  name: Leapsome
  url: https://app.workato.com/browse/recipes?q=app:leapsome
- aid: legion
  name: Legion
  url: https://app.workato.com/browse/recipes?q=app:legion
- aid: lever
  name: Lever
  url: https://app.workato.com/browse/recipes?q=app:lever
- aid: liferay
  name: Liferay
  url: https://app.workato.com/browse/recipes?q=app:liferay
- aid: lifx
  name: Lifx
  url: https://app.workato.com/browse/recipes?q=app:lifx
- aid: line
  name: LINE
  url: https://app.workato.com/browse/recipes?q=app:line
- aid: linear
  name: Linear
  url: https://app.workato.com/browse/recipes?q=app:linear
- aid: line-works
  name: LINE WORKS
  url: https://app.workato.com/browse/recipes?q=app:line-works
- aid: linked2pay
  name: linked2pay
  url: https://app.workato.com/browse/recipes?q=app:linked2pay
- aid: livechat
  name: Livechat
  url: https://app.workato.com/browse/recipes?q=app:livechat
- aid: liveperson-knowledge-articles-import
  name: Liveperson Knowledge Articles Import
  url: https://app.workato.com/browse/recipes?q=app:liveperson-knowledge-articles-import
- aid: lobster
  name: Lobster
  url: https://app.workato.com/browse/recipes?q=app:lobster
- aid: log-insight
  name: Log Insight
  url: https://app.workato.com/browse/recipes?q=app:log-insight
- aid: logisense-sdk-10.6+
  name: LogiSense SDK 10.6+
  url: https://app.workato.com/browse/recipes?q=app:logisense-sdk-10.6+
- aid: looker
  name: Looker
  url: https://app.workato.com/browse/recipes?q=app:looker
- aid: lookout
  name: Lookout
  url: https://app.workato.com/browse/recipes?q=app:lookout
- aid: loyjoy
  name: LoyJoy
  url: https://app.workato.com/browse/recipes?q=app:loyjoy
- aid: loyverse
  name: Loyverse
  url: https://app.workato.com/browse/recipes?q=app:loyverse
- aid: lucca
  name: Lucca
  url: https://app.workato.com/browse/recipes?q=app:lucca
- aid: lucidity
  name: Lucidity
  url: https://app.workato.com/browse/recipes?q=app:lucidity
- aid: lumos
  name: Lumos
  url: https://app.workato.com/browse/recipes?q=app:lumos
- aid: lusha-connect
  name: Lusha Connect
  url: https://app.workato.com/browse/recipes?q=app:lusha-connect
- aid: mac-centre-api
  name: Mac Centre API
  url: https://app.workato.com/browse/recipes?q=app:mac-centre-api
- aid: mailazy
  name: Mailazy
  url: https://app.workato.com/browse/recipes?q=app:mailazy
- aid: mastercard
  name: MasterCard
  url: https://app.workato.com/browse/recipes?q=app:mastercard
- aid: mattermost
  name: Mattermost
  url: https://app.workato.com/browse/recipes?q=app:mattermost
- aid: medallia-experience-cloud
  name: Medallia Experience Cloud
  url: https://app.workato.com/browse/recipes?q=app:medallia-experience-cloud
- aid: me-learning
  name: Me Learning
  url: https://app.workato.com/browse/recipes?q=app:me-learning
- aid: memsource
  name: Memsource
  url: https://app.workato.com/browse/recipes?q=app:memsource
- aid: mendix
  name: Mendix
  url: https://app.workato.com/browse/recipes?q=app:mendix
- aid: message-validator
  name: Message Validator
  url: https://app.workato.com/browse/recipes?q=app:message-validator
- aid: metabase
  name: Metabase
  url: https://app.workato.com/browse/recipes?q=app:metabase
- aid: metriport
  name: Metriport
  url: https://app.workato.com/browse/recipes?q=app:metriport
- aid: metro
  name: Metro
  url: https://app.workato.com/browse/recipes?q=app:metro
- aid: metronome
  name: Metronome
  url: https://app.workato.com/browse/recipes?q=app:metronome
- aid: microsoft-advertising
  name: Microsoft Advertising
  url: https://app.workato.com/browse/recipes?q=app:microsoft-advertising
- aid: microsoft-dynamics-business-central
  name: Microsoft Dynamics Business Central
  url: https://app.workato.com/browse/recipes?q=app:microsoft-dynamics-business-central
- aid: microsoft-dynamics-finance-and-operations
  name: Microsoft Dynamics Finance And Operations
  url: https://app.workato.com/browse/recipes?q=app:microsoft-dynamics-finance-and-operations
- aid: microsoft-dynamics-great-plains
  name: Microsoft Dynamics Great Plains
  url: https://app.workato.com/browse/recipes?q=app:microsoft-dynamics-great-plains
- aid: microsoft-fabric
  name: Microsoft Fabric
  url: https://app.workato.com/browse/recipes?q=app:microsoft-fabric
- aid: microsoft-graph-api
  name: Microsoft Graph Api
  url: https://app.workato.com/browse/recipes?q=app:microsoft-graph-api
- aid: microsoft-log-analytics
  name: Microsoft Log Analytics
  url: https://app.workato.com/browse/recipes?q=app:microsoft-log-analytics
- aid: microsoft-office-365-management-api
  name: Microsoft Office 365 Management Api
  url: https://app.workato.com/browse/recipes?q=app:microsoft-office-365-management-api
- aid: microsoft-power-bi
  name: Microsoft Power BI
  url: https://app.workato.com/browse/recipes?q=app:microsoft-power-bi
- aid: mindtickle
  name: Mindtickle
  url: https://app.workato.com/browse/recipes?q=app:mindtickle
- aid: mistral-ai
  name: Mistral AI
  url: https://app.workato.com/browse/recipes?q=app:mistral-ai
- aid: monday
  name: Monday
  url: https://app.workato.com/browse/recipes?q=app:monday
- aid: moveworks
  name: Moveworks
  url: https://app.workato.com/browse/recipes?q=app:moveworks
- aid: mozilla-observatory
  name: Mozilla Observatory
  url: https://app.workato.com/browse/recipes?q=app:mozilla-observatory
- aid: mural
  name: Mural
  url: https://app.workato.com/browse/recipes?q=app:mural
- aid: mvp-one
  name: MVP One
  url: https://app.workato.com/browse/recipes?q=app:mvp-one
- aid: mx-toolbox
  name: Mx Toolbox
  url: https://app.workato.com/browse/recipes?q=app:mx-toolbox
- aid: myob-acumatica
  name: MYOB Acumatica
  url: https://app.workato.com/browse/recipes?q=app:myob-acumatica
- aid: myob-business
  name: MYOB Business
  url: https://app.workato.com/browse/recipes?q=app:myob-business
- aid: nano-nets
  name: Nano Nets
  url: https://app.workato.com/browse/recipes?q=app:nano-nets
- aid: navan
  name: Navan
  url: https://app.workato.com/browse/recipes?q=app:navan
- aid: naver-searchad
  name: Naver SearchAd
  url: https://app.workato.com/browse/recipes?q=app:naver-searchad
- aid: neo4j-aura
  name: Neo4j Aura
  url: https://app.workato.com/browse/recipes?q=app:neo4j-aura
- aid: neo4j-desktop
  name: Neo4j Desktop
  url: https://app.workato.com/browse/recipes?q=app:neo4j-desktop
- aid: nested-data-helper
  name: Nested Data Helper
  url: https://app.workato.com/browse/recipes?q=app:nested-data-helper
- aid: neto
  name: Neto
  url: https://app.workato.com/browse/recipes?q=app:neto
- aid: netspi-attack-surface-management
  name: NetSPI Attack Surface Management
  url: https://app.workato.com/browse/recipes?q=app:netspi-attack-surface-management
- aid: net-suite-open-air
  name: Net Suite Open Air
  url: https://app.workato.com/browse/recipes?q=app:net-suite-open-air
- aid: netsuite-openair-(rest)
  name: NetSuite OpenAir (REST)
  url: https://app.workato.com/browse/recipes?q=app:netsuite-openair-(rest)
- aid: neverbounce
  name: NeverBounce
  url: https://app.workato.com/browse/recipes?q=app:neverbounce
- aid: nhs-electronic-staff-record-(esr)-wrapper
  name: NHS Electronic Staff Record (ESR) Wrapper
  url: https://app.workato.com/browse/recipes?q=app:nhs-electronic-staff-record-(esr)-wrapper
- aid: nightfall-ai
  name: Nightfall AI
  url: https://app.workato.com/browse/recipes?q=app:nightfall-ai
- aid: nobb
  name: Nobb
  url: https://app.workato.com/browse/recipes?q=app:nobb
- aid: nokia-sps
  name: Nokia SPS
  url: https://app.workato.com/browse/recipes?q=app:nokia-sps
- aid: notion
  name: Notion
  url: https://app.workato.com/browse/recipes?q=app:notion
- aid: novade
  name: Novade
  url: https://app.workato.com/browse/recipes?q=app:novade
- aid: nuorder
  name: NuORDER
  url: https://app.workato.com/browse/recipes?q=app:nuorder
- aid: oanda
  name: Oanda
  url: https://app.workato.com/browse/recipes?q=app:oanda
- aid: octopus-deploy
  name: Octopus Deploy
  url: https://app.workato.com/browse/recipes?q=app:octopus-deploy
- aid: odoo
  name: Odoo
  url: https://app.workato.com/browse/recipes?q=app:odoo
- aid: ollama
  name: Ollama
  url: https://app.workato.com/browse/recipes?q=app:ollama
- aid: omie
  name: Omie
  url: https://app.workato.com/browse/recipes?q=app:omie
- aid: onboard
  name: Onboard
  url: https://app.workato.com/browse/recipes?q=app:onboard
- aid: one-login
  name: One Login
  url: https://app.workato.com/browse/recipes?q=app:one-login
- aid: onemap-sg
  name: OneMap SG
  url: https://app.workato.com/browse/recipes?q=app:onemap-sg
- aid: onna
  name: Onna
  url: https://app.workato.com/browse/recipes?q=app:onna
- aid: openapi
  name: OpenAPI
  url: https://app.workato.com/browse/recipes?q=app:openapi
- aid: openlegacy
  name: Openlegacy
  url: https://app.workato.com/browse/recipes?q=app:openlegacy
- aid: openlegacy-hub-connector-
  name: 'OpenLegacy Hub Connector '
  url: https://app.workato.com/browse/recipes?q=app:openlegacy-hub-connector-
- aid: open-webui
  name: Open WebUI
  url: https://app.workato.com/browse/recipes?q=app:open-webui
- aid: ops-genie
  name: Ops Genie
  url: https://app.workato.com/browse/recipes?q=app:ops-genie
- aid: oracle-fusion-cloud-(soap)
  name: Oracle Fusion Cloud (SOAP)
  url: https://app.workato.com/browse/recipes?q=app:oracle-fusion-cloud-(soap)
- aid: oracle-hdl-file-creator
  name: Oracle HDL file creator
  url: https://app.workato.com/browse/recipes?q=app:oracle-hdl-file-creator
- aid: orderful
  name: Orderful
  url: https://app.workato.com/browse/recipes?q=app:orderful
- aid: outlaw
  name: Outlaw
  url: https://app.workato.com/browse/recipes?q=app:outlaw
- aid: pageup
  name: PageUp
  url: https://app.workato.com/browse/recipes?q=app:pageup
- aid: pandadoc
  name: Pandadoc
  url: https://app.workato.com/browse/recipes?q=app:pandadoc
- aid: partnerstack
  name: PartnerStack
  url: https://app.workato.com/browse/recipes?q=app:partnerstack
- aid: patientsource
  name: PatientSource
  url: https://app.workato.com/browse/recipes?q=app:patientsource
- aid: payhawk
  name: Payhawk
  url: https://app.workato.com/browse/recipes?q=app:payhawk
- aid: paylocity
  name: Paylocity
  url: https://app.workato.com/browse/recipes?q=app:paylocity
- aid: paypal
  name: Paypal
  url: https://app.workato.com/browse/recipes?q=app:paypal
- aid: pdfmonkey
  name: PDFMonkey
  url: https://app.workato.com/browse/recipes?q=app:pdfmonkey
- aid: pdm-automotive
  name: PDM AUTOMOTIVE
  url: https://app.workato.com/browse/recipes?q=app:pdm-automotive
- aid: pega-platform
  name: Pega Platform
  url: https://app.workato.com/browse/recipes?q=app:pega-platform
- aid: pendo
  name: Pendo
  url: https://app.workato.com/browse/recipes?q=app:pendo
- aid: peopledoc
  name: PeopleDoc
  url: https://app.workato.com/browse/recipes?q=app:peopledoc
- aid: percolate-sdk
  name: Percolate Sdk
  url: https://app.workato.com/browse/recipes?q=app:percolate-sdk
- aid: perplexity
  name: Perplexity
  url: https://app.workato.com/browse/recipes?q=app:perplexity
- aid: personio
  name: Personio
  url: https://app.workato.com/browse/recipes?q=app:personio
- aid: pigeonhole-live
  name: Pigeonhole Live
  url: https://app.workato.com/browse/recipes?q=app:pigeonhole-live
- aid: pigment
  name: Pigment
  url: https://app.workato.com/browse/recipes?q=app:pigment
- aid: pinecone
  name: Pinecone
  url: https://app.workato.com/browse/recipes?q=app:pinecone
- aid: pipefy
  name: Pipefy
  url: https://app.workato.com/browse/recipes?q=app:pipefy
- aid: plentymarkets
  name: Plentymarkets
  url: https://app.workato.com/browse/recipes?q=app:plentymarkets
- aid: positional-file-tool
  name: Positional File Tool
  url: https://app.workato.com/browse/recipes?q=app:positional-file-tool
- aid: power-automate-desktop-flow-(rpa)
  name: Power Automate Desktop Flow (RPA)
  url: https://app.workato.com/browse/recipes?q=app:power-automate-desktop-flow-(rpa)
- aid: priority-software
  name: Priority Software
  url: https://app.workato.com/browse/recipes?q=app:priority-software
- aid: process-street
  name: Process Street
  url: https://app.workato.com/browse/recipes?q=app:process-street
- aid: procore
  name: Procore
  url: https://app.workato.com/browse/recipes?q=app:procore
- aid: qdrant
  name: Qdrant
  url: https://app.workato.com/browse/recipes?q=app:qdrant
- aid: qualtrics
  name: Qualtrics
  url: https://app.workato.com/browse/recipes?q=app:qualtrics
- aid: qualys
  name: Qualys
  url: https://app.workato.com/browse/recipes?q=app:qualys
- aid: quebit-reportworq
  name: QueBit ReportWORQ
  url: https://app.workato.com/browse/recipes?q=app:quebit-reportworq
- aid: rabbitmq
  name: RabbitMQ
  url: https://app.workato.com/browse/recipes?q=app:rabbitmq
- aid: raise-custom-error
  name: Raise Custom Error
  url: https://app.workato.com/browse/recipes?q=app:raise-custom-error
- aid: rally
  name: Rally
  url: https://app.workato.com/browse/recipes?q=app:rally
- aid: ramp
  name: Ramp
  url: https://app.workato.com/browse/recipes?q=app:ramp
- aid: redox-engine
  name: Redox engine
  url: https://app.workato.com/browse/recipes?q=app:redox-engine
- aid: referoo
  name: Referoo
  url: https://app.workato.com/browse/recipes?q=app:referoo
- aid: reftab
  name: Reftab
  url: https://app.workato.com/browse/recipes?q=app:reftab
- aid: reltio
  name: Reltio
  url: https://app.workato.com/browse/recipes?q=app:reltio
- aid: rev-ops
  name: Rev Ops
  url: https://app.workato.com/browse/recipes?q=app:rev-ops
- aid: rhumbix
  name: Rhumbix
  url: https://app.workato.com/browse/recipes?q=app:rhumbix
- aid: rhythm-systems
  name: Rhythm Systems
  url: https://app.workato.com/browse/recipes?q=app:rhythm-systems
- aid: ring-central-video
  name: Ring Central Video
  url: https://app.workato.com/browse/recipes?q=app:ring-central-video
- aid: risk-cloud
  name: Risk Cloud
  url: https://app.workato.com/browse/recipes?q=app:risk-cloud
- aid: rocketlane
  name: Rocketlane
  url: https://app.workato.com/browse/recipes?q=app:rocketlane
- aid: rokt-event-api
  name: Rokt Event API
  url: https://app.workato.com/browse/recipes?q=app:rokt-event-api
- aid: rossum
  name: Rossum
  url: https://app.workato.com/browse/recipes?q=app:rossum
- aid: rss
  name: RSS
  url: https://app.workato.com/browse/recipes?q=app:rss
- aid: safetyculture
  name: SafetyCulture
  url: https://app.workato.com/browse/recipes?q=app:safetyculture
- aid: sailpoint
  name: SailPoint
  url: https://app.workato.com/browse/recipes?q=app:sailpoint
- aid: salesforce-data-cloud
  name: Salesforce Data Cloud
  url: https://app.workato.com/browse/recipes?q=app:salesforce-data-cloud
- aid: salesforce-pardot
  name: Salesforce Pardot
  url: https://app.workato.com/browse/recipes?q=app:salesforce-pardot
- aid: salesloft
  name: SalesLoft
  url: https://app.workato.com/browse/recipes?q=app:salesloft
- aid: sansan
  name: Sansan
  url: https://app.workato.com/browse/recipes?q=app:sansan
- aid: sap-ariba
  name: SAP Ariba
  url: https://app.workato.com/browse/recipes?q=app:sap-ariba
- aid: sap-business-one
  name: Sap Business One
  url: https://app.workato.com/browse/recipes?q=app:sap-business-one
- aid: sap-fieldglass
  name: SAP Fieldglass
  url: https://app.workato.com/browse/recipes?q=app:sap-fieldglass
- aid: sapling-hr
  name: Sapling HR
  url: https://app.workato.com/browse/recipes?q=app:sapling-hr
- aid: sap-sales-cloud
  name: SAP Sales Cloud
  url: https://app.workato.com/browse/recipes?q=app:sap-sales-cloud
- aid: sap-successfactors
  name: SAP SuccessFactors
  url: https://app.workato.com/browse/recipes?q=app:sap-successfactors
- aid: sap-successfactors-lms
  name: SAP SuccessFactors LMS
  url: https://app.workato.com/browse/recipes?q=app:sap-successfactors-lms
- aid: scinote
  name: SciNote
  url: https://app.workato.com/browse/recipes?q=app:scinote
- aid: scope-better
  name: SCOPE Better
  url: https://app.workato.com/browse/recipes?q=app:scope-better
- aid: scout-rfp
  name: Scout Rfp
  url: https://app.workato.com/browse/recipes?q=app:scout-rfp
- aid: scout-talent-:recruit
  name: Scout Talent :Recruit
  url: https://app.workato.com/browse/recipes?q=app:scout-talent-:recruit
- aid: seismic
  name: Seismic
  url: https://app.workato.com/browse/recipes?q=app:seismic
- aid: sendoso
  name: Sendoso
  url: https://app.workato.com/browse/recipes?q=app:sendoso
- aid: senses
  name: Senses
  url: https://app.workato.com/browse/recipes?q=app:senses
- aid: sentinel-one
  name: Sentinel One
  url: https://app.workato.com/browse/recipes?q=app:sentinel-one
- aid: servicedesk-plus
  name: ServiceDesk Plus
  url: https://app.workato.com/browse/recipes?q=app:servicedesk-plus
- aid: servicenow
  name: ServiceNow
  url: https://app.workato.com/browse/recipes?q=app:servicenow
- aid: shipmonk
  name: Shipmonk
  url: https://app.workato.com/browse/recipes?q=app:shipmonk
- aid: ship-station
  name: Ship Station
  url: https://app.workato.com/browse/recipes?q=app:ship-station
- aid: shipwire
  name: ShipWire
  url: https://app.workato.com/browse/recipes?q=app:shipwire
- aid: shopware
  name: Shopware
  url: https://app.workato.com/browse/recipes?q=app:shopware
- aid: sigma
  name: Sigma
  url: https://app.workato.com/browse/recipes?q=app:sigma
- aid: signavio
  name: Signavio
  url: https://app.workato.com/browse/recipes?q=app:signavio
- aid: signl4
  name: Signl4
  url: https://app.workato.com/browse/recipes?q=app:signl4
- aid: sign-request
  name: Sign Request
  url: https://app.workato.com/browse/recipes?q=app:sign-request
- aid: sinch-sms-&-mms
  name: Sinch SMS & MMS
  url: https://app.workato.com/browse/recipes?q=app:sinch-sms-&-mms
- aid: singlestore-management
  name: SingleStore Management
  url: https://app.workato.com/browse/recipes?q=app:singlestore-management
- aid: sirion
  name: Sirion
  url: https://app.workato.com/browse/recipes?q=app:sirion
- aid: skilljar
  name: Skilljar
  url: https://app.workato.com/browse/recipes?q=app:skilljar
- aid: skyvern
  name: Skyvern
  url: https://app.workato.com/browse/recipes?q=app:skyvern
- aid: smartcomm
  name: SmartCOMM
  url: https://app.workato.com/browse/recipes?q=app:smartcomm
- aid: smart-hr
  name: Smart Hr
  url: https://app.workato.com/browse/recipes?q=app:smart-hr
- aid: smartpm
  name: SmartPM
  url: https://app.workato.com/browse/recipes?q=app:smartpm
- aid: smartrecruiters
  name: SmartRecruiters
  url: https://app.workato.com/browse/recipes?q=app:smartrecruiters
- aid: sms77-sms-&-text2speech-gateway
  name: Sms77 Sms & Text2Speech Gateway
  url: https://app.workato.com/browse/recipes?q=app:sms77-sms-&-text2speech-gateway
- aid: soap
  name: SOAP
  url: https://app.workato.com/browse/recipes?q=app:soap
- aid: softools
  name: Softools
  url: https://app.workato.com/browse/recipes?q=app:softools
- aid: solace
  name: Solace
  url: https://app.workato.com/browse/recipes?q=app:solace
- aid: sovos
  name: Sovos
  url: https://app.workato.com/browse/recipes?q=app:sovos
- aid: spotify
  name: Spotify
  url: https://app.workato.com/browse/recipes?q=app:spotify
- aid: ssl-labs
  name: Ssl Labs
  url: https://app.workato.com/browse/recipes?q=app:ssl-labs
- aid: stackoverflow
  name: Stackoverflow
  url: https://app.workato.com/browse/recipes?q=app:stackoverflow
- aid: statuspage
  name: Statuspage
  url: https://app.workato.com/browse/recipes?q=app:statuspage
- aid: strongbox
  name: Strongbox
  url: https://app.workato.com/browse/recipes?q=app:strongbox
- aid: submittable
  name: Submittable
  url: https://app.workato.com/browse/recipes?q=app:submittable
- aid: sugar-crm
  name: Sugar CRM
  url: https://app.workato.com/browse/recipes?q=app:sugar-crm
- aid: synthesia
  name: Synthesia
  url: https://app.workato.com/browse/recipes?q=app:synthesia
- aid: tableau
  name: Tableau
  url: https://app.workato.com/browse/recipes?q=app:tableau
- aid: tadabase
  name: Tadabase
  url: https://app.workato.com/browse/recipes?q=app:tadabase
- aid: talenox
  name: Talenox
  url: https://app.workato.com/browse/recipes?q=app:talenox
- aid: talent-palette
  name: Talent Palette
  url: https://app.workato.com/browse/recipes?q=app:talent-palette
- aid: taleo-(enterprise)
  name: Taleo (Enterprise)
  url: https://app.workato.com/browse/recipes?q=app:taleo-(enterprise)
- aid: talkdesk
  name: Talkdesk
  url: https://app.workato.com/browse/recipes?q=app:talkdesk
- aid: tcp-humanity
  name: TCP Humanity
  url: https://app.workato.com/browse/recipes?q=app:tcp-humanity
- aid: tcp-|-humanity
  name: TCP | Humanity
  url: https://app.workato.com/browse/recipes?q=app:tcp-|-humanity
- aid: team-dynamix-itsm
  name: Team Dynamix ITSM
  url: https://app.workato.com/browse/recipes?q=app:team-dynamix-itsm
- aid: teamtailor
  name: Teamtailor
  url: https://app.workato.com/browse/recipes?q=app:teamtailor
- aid: telegram
  name: Telegram
  url: https://app.workato.com/browse/recipes?q=app:telegram
- aid: tempo
  name: Tempo
  url: https://app.workato.com/browse/recipes?q=app:tempo
- aid: tenable
  name: Tenable
  url: https://app.workato.com/browse/recipes?q=app:tenable
- aid: thankster
  name: Thankster
  url: https://app.workato.com/browse/recipes?q=app:thankster
- aid: threat-crowd
  name: Threat Crowd
  url: https://app.workato.com/browse/recipes?q=app:threat-crowd
- aid: threat-miner
  name: Threat Miner
  url: https://app.workato.com/browse/recipes?q=app:threat-miner
- aid: thriva
  name: Thriva
  url: https://app.workato.com/browse/recipes?q=app:thriva
- aid: tipalti-approve
  name: Tipalti Approve
  url: https://app.workato.com/browse/recipes?q=app:tipalti-approve
- aid: todoist
  name: Todoist
  url: https://app.workato.com/browse/recipes?q=app:todoist
- aid: toggl
  name: Toggl
  url: https://app.workato.com/browse/recipes?q=app:toggl
- aid: topdesk
  name: Topdesk
  url: https://app.workato.com/browse/recipes?q=app:topdesk
- aid: torque
  name: Torque
  url: https://app.workato.com/browse/recipes?q=app:torque
- aid: transmit-sms
  name: Transmit Sms
  url: https://app.workato.com/browse/recipes?q=app:transmit-sms
- aid: travelperk
  name: TravelPerk
  url: https://app.workato.com/browse/recipes?q=app:travelperk
- aid: trinet
  name: TriNet
  url: https://app.workato.com/browse/recipes?q=app:trinet
- aid: trubot-datamatics
  name: Trubot Datamatics
  url: https://app.workato.com/browse/recipes?q=app:trubot-datamatics
- aid: trustarc-integrations-[winzel]
  name: TrustArc Integrations [winzel]
  url: https://app.workato.com/browse/recipes?q=app:trustarc-integrations-[winzel]
- aid: trustcruit
  name: Trustcruit
  url: https://app.workato.com/browse/recipes?q=app:trustcruit
- aid: typeform
  name: Typeform
  url: https://app.workato.com/browse/recipes?q=app:typeform
- aid: udemy-business
  name: Udemy Business
  url: https://app.workato.com/browse/recipes?q=app:udemy-business
- aid: uipath
  name: UiPath
  url: https://app.workato.com/browse/recipes?q=app:uipath
- aid: ukg-dimensions
  name: UKG Dimensions
  url: https://app.workato.com/browse/recipes?q=app:ukg-dimensions
- aid: ukg-pro
  name: UKG Pro
  url: https://app.workato.com/browse/recipes?q=app:ukg-pro
- aid: ukg-ready
  name: UKG Ready
  url: https://app.workato.com/browse/recipes?q=app:ukg-ready
- aid: unshorten.me
  name: Unshorten.Me
  url: https://app.workato.com/browse/recipes?q=app:unshorten.me
- aid: up-keep
  name: Up Keep
  url: https://app.workato.com/browse/recipes?q=app:up-keep
- aid: urlscan.io
  name: Urlscan.Io
  url: https://app.workato.com/browse/recipes?q=app:urlscan.io
- aid: usps
  name: USPS
  url: https://app.workato.com/browse/recipes?q=app:usps
- aid: utilities
  name: Utilities
  url: https://app.workato.com/browse/recipes?q=app:utilities
- aid: utmost
  name: Utmost
  url: https://app.workato.com/browse/recipes?q=app:utmost
- aid: vendorpanel
  name: VendorPanel
  url: https://app.workato.com/browse/recipes?q=app:vendorpanel
- aid: veza
  name: Veza
  url: https://app.workato.com/browse/recipes?q=app:veza
- aid: vitally
  name: Vitally
  url: https://app.workato.com/browse/recipes?q=app:vitally
- aid: walmart-seller-center
  name: Walmart Seller Center
  url: https://app.workato.com/browse/recipes?q=app:walmart-seller-center
- aid: wasabi
  name: Wasabi
  url: https://app.workato.com/browse/recipes?q=app:wasabi
- aid: wavity
  name: Wavity
  url: https://app.workato.com/browse/recipes?q=app:wavity
- aid: webcast-event-management
  name: Webcast event management
  url: https://app.workato.com/browse/recipes?q=app:webcast-event-management
- aid: weclapp
  name: weclapp
  url: https://app.workato.com/browse/recipes?q=app:weclapp
- aid: welcome-software
  name: Welcome Software
  url: https://app.workato.com/browse/recipes?q=app:welcome-software
- aid: welltraq
  name: WellTraq
  url: https://app.workato.com/browse/recipes?q=app:welltraq
- aid: wistia
  name: Wistia
  url: https://app.workato.com/browse/recipes?q=app:wistia
- aid: wolken-itsm
  name: Wolken ITSM
  url: https://app.workato.com/browse/recipes?q=app:wolken-itsm
- aid: woocommerce
  name: WooCommerce
  url: https://app.workato.com/browse/recipes?q=app:woocommerce
- aid: woodwing-assets
  name: WoodWing Assets
  url: https://app.workato.com/browse/recipes?q=app:woodwing-assets
- aid: woodwing-studio
  name: WoodWing Studio
  url: https://app.workato.com/browse/recipes?q=app:woodwing-studio
- aid: workable
  name: Workable
  url: https://app.workato.com/browse/recipes?q=app:workable
- aid: workato-embedded
  name: Workato Embedded
  url: https://app.workato.com/browse/recipes?q=app:workato-embedded
- aid: workato-track
  name: Workato Track
  url: https://app.workato.com/browse/recipes?q=app:workato-track
- aid: workday-(custom)
  name: Workday (Custom)
  url: https://app.workato.com/browse/recipes?q=app:workday-(custom)
- aid: workday-orchestrate
  name: Workday Orchestrate
  url: https://app.workato.com/browse/recipes?q=app:workday-orchestrate
- aid: workflow-max
  name: Workflow Max
  url: https://app.workato.com/browse/recipes?q=app:workflow-max
- aid: workforce
  name: Workforce
  url: https://app.workato.com/browse/recipes?q=app:workforce
- aid: workpro
  name: WorkPro
  url: https://app.workato.com/browse/recipes?q=app:workpro
- aid: xemplo
  name: Xemplo
  url: https://app.workato.com/browse/recipes?q=app:xemplo
- aid: xmatters
  name: xMatters
  url: https://app.workato.com/browse/recipes?q=app:xmatters
- aid: xml-creator
  name: XML Creator
  url: https://app.workato.com/browse/recipes?q=app:xml-creator
- aid: xobin
  name: Xobin
  url: https://app.workato.com/browse/recipes?q=app:xobin
- aid: yarooms
  name: Yarooms
  url: https://app.workato.com/browse/recipes?q=app:yarooms
- aid: yext
  name: Yext
  url: https://app.workato.com/browse/recipes?q=app:yext
- aid: youcanbookme
  name: YouCanBookMe
  url: https://app.workato.com/browse/recipes?q=app:youcanbookme
- aid: youtube
  name: Youtube
  url: https://app.workato.com/browse/recipes?q=app:youtube
- aid: zendesk-sell
  name: Zendesk Sell
  url: https://app.workato.com/browse/recipes?q=app:zendesk-sell
- aid: zep
  name: ZEP
  url: https://app.workato.com/browse/recipes?q=app:zep
- aid: zerobounce
  name: ZeroBounce
  url: https://app.workato.com/browse/recipes?q=app:zerobounce
- aid: zoho-calendar
  name: Zoho Calendar
  url: https://app.workato.com/browse/recipes?q=app:zoho-calendar
- aid: zoho-desk
  name: Zoho Desk
  url: https://app.workato.com/browse/recipes?q=app:zoho-desk
- aid: zoho-mail
  name: Zoho Mail
  url: https://app.workato.com/browse/recipes?q=app:zoho-mail
- aid: zoho-zeptomail
  name: Zoho ZeptoMail
  url: https://app.workato.com/browse/recipes?q=app:zoho-zeptomail
- aid: zoom-contact-center
  name: Zoom Contact Center
  url: https://app.workato.com/browse/recipes?q=app:zoom-contact-center
- aid: zoom-phone
  name: Zoom Phone
  url: https://app.workato.com/browse/recipes?q=app:zoom-phone
- aid: zoom-team-chat
  name: Zoom Team Chat
  url: https://app.workato.com/browse/recipes?q=app:zoom-team-chat
- aid: zscaler-client-connector
  name: Zscaler Client Connector
  url: https://app.workato.com/browse/recipes?q=app:zscaler-client-connector
- features:
  - Salesforce
  - CRM
  - Lead Management
  - Order-To-Cash
  - Sales Automation
  - Data Synchronization
  - Workflow Automation
  name: Salesforce
  url: https://www.workato.com/integrations/salesforce
- features:
  - Slack
  - Team Messaging
  - Approval Workflows
  - ChatOps
  - Notifications
  - Workbot
  - Collaboration
  name: Slack
  url: https://www.workato.com/integrations/slack
- features:
  - Marketo
  - Marketing Automation
  - Lead Management
  - Lead Scoring
  - Campaign Management
  - Sales Alignment
  - Demand Generation
  name: Marketo
  url: https://www.workato.com/integrations/marketo
- features:
  - NetSuite
  - ERP
  - Financial Management
  - Record Management
  - SuiteQL
  - Order Management
  - Enterprise Resource Planning
  name: NetSuite REST
  url: https://www.workato.com/integrations/netsuite_rest
- features:
  - Google Drive
  - Cloud Storage
  - File Management
  - Document Automation
  - Sales Enablement
  - Folder Monitoring
  - Google Workspace
  name: Google Drive
  url: https://www.workato.com/integrations/google_drive
- features:
  - Workday
  - HRIS
  - Employee Onboarding
  - Offboarding
  - Recruiting Automation
  - HR Workflows
  - Payroll
  name: Workday
  url: https://www.workato.com/integrations/workday
- features:
  - ServiceNow
  - ITSM
  - Incident Management
  - IT Operations
  - Help Desk
  - Employee Onboarding
  - Ticket Routing
  name: ServiceNow
  url: https://www.workato.com/integrations/service_now
- features:
  - Snowflake
  - Data Warehouse
  - Data Synchronization
  - SQL Queries
  - Data Consolidation
  - Analytics
  - Cloud Database
  name: Snowflake
  url: https://www.workato.com/integrations/snowflake
- features:
  - Zendesk
  - Customer Support
  - Ticket Management
  - Help Desk
  - Cross-System Routing
  - Notifications
  - CRM Integration
  name: Zendesk
  url: https://www.workato.com/integrations/zendesk
- features:
  - Jira
  - Project Management
  - DevOps Automation
  - Issue Tracking
  - Support Escalation
  - Agile Workflows
  - ChatOps
  name: Jira
  url: https://www.workato.com/integrations/jira
- features:
  - OpenAI
  - Artificial Intelligence
  - Text Analysis
  - Content Generation
  - Image Processing
  - Language Translation
  - AI Automation
  name: OpenAI
  url: https://www.workato.com/integrations/open_ai
- features:
  - DeepSeek
  - Artificial Intelligence
  - Chat Completion
  - Large Language Model
  - AI Automation
  - Model Integration
  - Generative AI
  name: DeepSeek
  url: https://www.workato.com/integrations/deepseek
- features:
  - Google Gemini
  - Artificial Intelligence
  - Text Analysis
  - Content Generation
  - Image Analysis
  - Language Translation
  - Google AI
  name: Google Gemini
  url: https://www.workato.com/integrations/google-gemini
- features:
  - AWS Bedrock
  - Amazon Web Services
  - Foundation Models
  - Text Generation
  - Image Generation
  - AI Automation
  - Cloud AI
  name: AWS Bedrock
  url: https://www.workato.com/integrations/aws-bedrock
- features:
  - Azure OpenAI
  - Microsoft Azure
  - Artificial Intelligence
  - Text Analysis
  - Content Generation
  - Language Translation
  - Enterprise AI
  name: Azure OpenAI
  url: https://www.workato.com/integrations/azure_open_ai
- features:
  - Amazon S3
  - Cloud Storage
  - File Management
  - Data Consolidation
  - AWS
  - Object Storage
  - Data Pipeline
  name: Amazon S3
  url: https://www.workato.com/integrations/amazon_s3
- features:
  - Amazon Redshift
  - Data Warehouse
  - Cloud Analytics
  - Data Centralization
  - SQL
  - AWS
  - Business Intelligence
  name: Amazon Redshift
  url: https://www.workato.com/integrations/redshift
- features:
  - Azure Blob Storage
  - Microsoft Azure
  - Cloud Storage
  - File Management
  - Blob Management
  - Event Triggers
  - Data Pipeline
  name: Azure Blob Storage
  url: https://www.workato.com/integrations/azure_blob_storage
- features:
  - MongoDB
  - NoSQL Database
  - Document Management
  - Data Synchronization
  - Cloud Database
  - Atlas
  - Data Replication
  name: MongoDB Atlas
  url: https://www.workato.com/integrations/mongodb
- features:
  - PostgreSQL
  - Relational Database
  - Data Migration
  - SQL Queries
  - Data Pipeline
  - Backup Automation
  - Data Warehouse Integration
  name: PostgreSQL
  url: https://www.workato.com/integrations/postgresql
- features:
  - Microsoft SQL Server
  - Relational Database
  - SQL
  - Data Integration
  - Enterprise Database
  - Workflow Automation
  - Data Synchronization
  name: Microsoft SQL Server
  url: https://www.workato.com/integrations/microsoftsqlserver
json_schemas:
- name: DataSource
  property_count: 4
  slug: workato-agent-studio-data-source
- name: GenieInput
  property_count: 8
  slug: workato-agent-studio-genie-input
- name: Genie
  property_count: 9
  slug: workato-agent-studio-genie
- name: KnowledgeBaseInput
  property_count: 5
  slug: workato-agent-studio-knowledge-base-input
- name: KnowledgeBase
  property_count: 8
  slug: workato-agent-studio-knowledge-base
- name: Skill
  property_count: 7
  slug: workato-agent-studio-skill
- name: UserGroup
  property_count: 2
  slug: workato-agent-studio-user-group
- name: DataTableColumn
  property_count: 4
  slug: workato-developer-api-data-table-column
- name: DataTableInput
  property_count: 3
  slug: workato-developer-api-data-table-input
- name: DataTable
  property_count: 6
  slug: workato-developer-api-data-table
- name: RecipeInput
  property_count: 1
  slug: workato-developer-api-recipe-input
- name: Recipe
  property_count: 11
  slug: workato-developer-api-recipe
- name: RecipeVersion
  property_count: 4
  slug: workato-developer-api-recipe-version
- name: BatchPublishRequest
  property_count: 1
  slug: workato-event-streams-batch-publish-request
- name: BatchPublishResponse
  property_count: 2
  slug: workato-event-streams-batch-publish-response
- name: ConsumeRequest
  property_count: 4
  slug: workato-event-streams-consume-request
- name: ConsumeResponse
  property_count: 1
  slug: workato-event-streams-consume-response
- name: Message
  property_count: 3
  slug: workato-event-streams-message
- name: PublishResponse
  property_count: 1
  slug: workato-event-streams-publish-response
- name: Workato Genie
  property_count: 15
  slug: workato-genie
- name: McpServerInput
  property_count: 3
  slug: workato-mcp-server-mcp-server-input
- name: McpServer
  property_count: 7
  slug: workato-mcp-server-mcp-server
- name: ServerPolicy
  property_count: 4
  slug: workato-mcp-server-server-policy
- name: Tool
  property_count: 4
  slug: workato-mcp-server-tool
- name: UserGroup
  property_count: 2
  slug: workato-mcp-server-user-group
- name: Workato Recipe
  property_count: 17
  slug: workato-recipe
json_structures:
- name: Workato Agent Studio Data Source Structure
  property_count: 4
  slug: workato-agent-studio-data-source-structure
- name: Workato Agent Studio Genie Input Structure
  property_count: 8
  slug: workato-agent-studio-genie-input-structure
- name: Workato Agent Studio Genie Structure
  property_count: 9
  slug: workato-agent-studio-genie-structure
- name: Workato Agent Studio Knowledge Base Input Structure
  property_count: 5
  slug: workato-agent-studio-knowledge-base-input-structure
- name: Workato Agent Studio Knowledge Base Structure
  property_count: 8
  slug: workato-agent-studio-knowledge-base-structure
- name: Workato Agent Studio Skill Structure
  property_count: 7
  slug: workato-agent-studio-skill-structure
- name: Workato Agent Studio User Group Structure
  property_count: 2
  slug: workato-agent-studio-user-group-structure
- name: Workato Developer Api Data Table Column Structure
  property_count: 4
  slug: workato-developer-api-data-table-column-structure
- name: Workato Developer Api Data Table Input Structure
  property_count: 3
  slug: workato-developer-api-data-table-input-structure
- name: Workato Developer Api Data Table Structure
  property_count: 6
  slug: workato-developer-api-data-table-structure
- name: Workato Developer Api Recipe Input Structure
  property_count: 1
  slug: workato-developer-api-recipe-input-structure
- name: Workato Developer Api Recipe Structure
  property_count: 11
  slug: workato-developer-api-recipe-structure
- name: Workato Developer Api Recipe Version Structure
  property_count: 4
  slug: workato-developer-api-recipe-version-structure
- name: Workato Event Streams Batch Publish Request Structure
  property_count: 1
  slug: workato-event-streams-batch-publish-request-structure
- name: Workato Event Streams Batch Publish Response Structure
  property_count: 2
  slug: workato-event-streams-batch-publish-response-structure
- name: Workato Event Streams Consume Request Structure
  property_count: 4
  slug: workato-event-streams-consume-request-structure
- name: Workato Event Streams Consume Response Structure
  property_count: 1
  slug: workato-event-streams-consume-response-structure
- name: Workato Event Streams Message Structure
  property_count: 3
  slug: workato-event-streams-message-structure
- name: Workato Event Streams Publish Response Structure
  property_count: 1
  slug: workato-event-streams-publish-response-structure
- name: Workato Genie Structure
  property_count: 15
  slug: workato-genie-structure
- name: Workato Mcp Server Mcp Server Input Structure
  property_count: 3
  slug: workato-mcp-server-mcp-server-input-structure
- name: Workato Mcp Server Mcp Server Structure
  property_count: 7
  slug: workato-mcp-server-mcp-server-structure
- name: Workato Mcp Server Server Policy Structure
  property_count: 4
  slug: workato-mcp-server-server-policy-structure
- name: Workato Mcp Server Tool Structure
  property_count: 4
  slug: workato-mcp-server-tool-structure
- name: Workato Mcp Server User Group Structure
  property_count: 2
  slug: workato-mcp-server-user-group-structure
- name: Workato Recipe Structure
  property_count: 17
  slug: workato-recipe-structure
jsonld:
- class_count: 25
  name: Workato Context
  property_count: 56
  slug: workato-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.workato.com over HTTP.
  name: Workato MCP Server
  slug: workato
modified: '2026-05-22'
name: Workato
nav: Providers
network: true
overview: 'Workato publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Data Tables API, Genies API, Knowledge Bases API, and 8 more. Tagged areas include AI Agents, API Management, Automation, B2B, and Embedded iPaaS.


  The Workato catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Workato''s developer surface includes getting-started guide, authentication, pricing, engineering blog, changelog, developer portal, documentation, and 105 more developer resources.'
plans:
- name: Workato Plans Pricing
  plan_count: 4
  slug: workato-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 6
  name: Workato Rate Limits
  slug: workato-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Workato — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: workato-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Workato — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: workato-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Workato API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: workato-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Workato API Rules
  rule_count: 43
  severity_counts:
    error: 12
    hint: 0
    info: 8
    warn: 23
  slug: workato-spectral-rules
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.42
  coverage:
    artifact_dirs: 46
    catalog_earned: 65.0
    catalog_earned_first_party: 12.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 45.5
    contract_quality: 72.8
    developer_ergonomics: 75.0
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workato/workato-2026-06-20T201551.png
security:
- kind: authentication
  name: Workato Authentication
  slug: workato-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workato Domain Security
  slug: workato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: workato-create-and-retrieve-skill
  slug: workato-create-and-retrieve-skill
  url: https://artifacts.apis.io/workato/skills/workato-create-and-retrieve-skill.md
- name: workato-create-and-start-recipe
  slug: workato-create-and-start-recipe
  url: https://artifacts.apis.io/workato/skills/workato-create-and-start-recipe.md
- name: workato-data-tables-crud
  slug: workato-data-tables-crud
  url: https://artifacts.apis.io/workato/skills/workato-data-tables-crud.md
- name: workato-publish-and-consume-messages
  slug: workato-publish-and-consume-messages
  url: https://artifacts.apis.io/workato/skills/workato-publish-and-consume-messages.md
slug: workato
tags:
- AI Agents
- API Management
- Automation
- B2B
- Embedded iPaaS
- Enterprise
- Integration
- iPaaS
- Orchestration
- Workflows
- Workflow Automation
use_cases:
- description: Pre-built solution to automate enterprise action with LLM & Workato
  name: Actions by LLM Accelerator
- description: Accelerate order to cash process implementation using SAP S/4 HANA with Salesforce CRM
  name: SAP Order-to-Cash Accelerator
- description: Access Salesforce Seamlessly in Slack
  name: Salesforce Workbot Accelerator
- description: Real-time request fulfilment and response to the users from Atlassian Virtual Agent
  name: Atlassian Virtual Agent Accelerator
- description: Automate lead-to-cash processes and get real-time visibility into back-office order, fulfillment, and financial operations
  name: NetSuite to Salesforce integration Accelerator
- description: Helps organizations in syncing their CPQ orders from CRM into WRM as a contract
  name: Workday Revenue Management
- description: Elevate your Security Posture with AI-Driven SOAR Excellence
  name: Security Orchestration, Automation & Response (SOAR) (AI@Work)
- description: Experience AI-powered efficiency and superior accuracy in invoice processing with Cloudorizon's solution
  name: Intelligent Invoice Processing
- description: Provide personalized training plans based on individual learning needs
  name: Automation Training Manager
- description: The first step in achieving Pipeline Resilience
  name: Sales Process & Forecasting Alignment
- description: MindAssist automates support ticket creation & bot retriggering for Automation Anywhere A360, helping businesses build resilient automations with Workato's low-code platform.
  name: MindAssist
- description: Automate the process of identifying & deprovisioning underutilized app licenses
  name: Software License Optimization
- description: Power up your automations using AIML PLatforms within your recipe
  name: AIML Accelerator
- description: Standardize and automate quality and security best practices for your automations
  name: Automation Quality & Security
- description: Supercharge your helpdesk with self-service knowledge articles & service requests powered by intelligent bots
  name: IT Help Desk Bot
- description: A standardized approach to automate the add agents, manage and troubleshoot OPAs
  name: OPA Manager
- description: Manage user access to applications Leverage a standardized approach to manage user access to applications
  name: App Provision/Deprovisioning
- description: Take action on account signals at scale to increase customer acquisition, retention & expansion
  name: Product-Led Sales
- description: Transform your order-to-cash process into a competitive differentiator
  name: Order-to-Cash
- description: Improve the scale, speed & experience of your employee onboarding with fewer resources
  name: Employee Onboarding
- description: Supercharge your product with pre-built integrations to apps your customers need
  name: Productized Integrations
- description: Harness the power of integration + automation across teams without sacrificing agility
  name: Centralize Integration/Automation
- description: Create a standardized and trusted source of truth for your critical records
  name: Enterprise Data Hub
- description: Standardize your marketing campaign process & launch faster with automation
  name: Campaign Launchpad
- description: Error handling, logging, notification, and automated recovery framework
  name: Autonomous Operations Framework
- description: Faster and easier approvals by utilizing Slack and Teams
  name: Approvals bot for Slack/Teams
- description: Standardized framework for ingesting data into Snowflake for reporting and analytics
  name: ELT Pipeline for Snowflake
- description: Help your employees return to the office with a templatized framework
  name: Back-to-Office Process
- description: Leverage a standardized approach to manage recipe promotion between Workato environments
  name: CI/CD Automation
- features:
  - Order To Cash
  - ERP Integration
  - CRM Automation
  - Invoice Processing
  - Revenue Operations
  - Deal Desk Automation
  - Days Sales Outstanding
  name: Order-to-Cash
  url: https://www.workato.com/use_cases/order_to_cash
- features:
  - Employee Onboarding
  - HR Automation
  - ATS Integration
  - HRIS Integration
  - Application Provisioning
  - Talent Acquisition
  - Workflow Automation
  name: Employee Onboarding
  url: https://www.workato.com/use_cases/employee_onboarding
- features:
  - Product Led Sales
  - Customer 360
  - Reverse ETL
  - Go-To-Market Automation
  - Sales Signals
  - Data Synchronization
  - Revenue Operations
  name: Product-Led Sales
  url: https://www.workato.com/use_cases/product_led_sales
- features:
  - IT Automation
  - Incident Management
  - Help Desk
  - Employee Onboarding
  - ChatOps
  - Access Management
  - Workflow Automation
  name: IT Automation
  url: https://www.workato.com/editions/it
- features:
  - Finance Automation
  - Order To Cash
  - Accounts Payable
  - Financial Reporting
  - Month End Close
  - ERP Integration
  - Revenue Realization
  name: Finance Automation
  url: https://www.workato.com/editions/finance
- features:
  - HR Automation
  - Talent Acquisition
  - Employee Onboarding
  - People Operations
  - Offboarding
  - Workday Integration
  - Workflow Automation
  name: HR Automation
  url: https://www.workato.com/editions/hr
- features:
  - Sales Automation
  - Lead To Opportunity
  - Deal Desk
  - Order To Cash
  - Account Management
  - CRM Integration
  - Pipeline Management
  name: Sales Automation
  url: https://www.workato.com/editions/sales
- features:
  - Marketing Automation
  - Campaign Operations
  - Lead Management
  - Data Orchestration
  - CRM Integration
  - Demand Generation
  - Customer Journey
  name: Marketing Operations
  url: https://www.workato.com/editions/marketing
- features:
  - Support Automation
  - Customer Experience
  - Ticket Management
  - Churn Prevention
  - Customer Intelligence
  - Mean Time To Resolution
  - AI Powered Support
  name: Support Automation
  url: https://www.workato.com/editions/support
- features:
  - Revenue Operations
  - Pipeline Generation
  - Deal Management
  - Customer Retention
  - Sales Operations
  - Marketing Operations
  - Customer Success
  name: Revenue Operations
  url: https://www.workato.com/revops
- features:
  - Manufacturing Automation
  - Supply Chain
  - Factory Automation
  - ERP Integration
  - Inventory Management
  - Workforce Productivity
  - Data Integration
  name: Manufacturing
  url: https://www.workato.com/industry/manufacturing
- features:
  - Financial Services
  - Banking Automation
  - KYC AML Compliance
  - Customer Onboarding
  - Claims Processing
  - Regulatory Reporting
  - AI Agents
  name: Financial Services
  url: https://www.workato.com/industry/financial_services
- features:
  - Retail Automation
  - Order Management
  - Inventory Synchronization
  - Supply Chain
  - EDI Integration
  - E-Commerce Integration
  - Omnichannel
  name: Retail
  url: https://www.workato.com/industry/retail
- features:
  - Logistics Automation
  - Supply Chain Visibility
  - Quote To Cash
  - Workforce Optimization
  - Green Logistics
  - Partner Portal Integration
  - Administrative Automation
  name: Logistics
  url: https://www.workato.com/industry/logistics
- features:
  - Healthcare Automation
  - Patient Data Integration
  - Compliance Automation
  - Interoperability
  - Value Based Care
  - Legacy System Integration
  - Regulatory Compliance
  name: Healthcare
  url: https://www.workato.com/industry/healthcare
- features:
  - Media Automation
  - Content Distribution
  - Hyper Personalization
  - Campaign Optimization
  - Media Production
  - Data Integration
  - Workflow Automation
  name: Media
  url: https://www.workato.com/industry/media
website: https://www.workato.com/
---
