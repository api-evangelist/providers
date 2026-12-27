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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 0
  name: Fixflo Agentic Access
  operation_count: 168
  slug: fixflo-agentic-access
  summary_line: 168 operations · 76 acting
api_count: 1
apis:
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Agency API from Fixflo — 5 operation(s) for agency.
  name: Fixflo Agency API
  phrasing_intents:
  - id: get-Agencies
    intent: List agencies
    question: Which agencies are set up in Fixflo?
  - id: get-Agency
    intent: Get an agency
    question: How do I look up one agency by ID?
  - id: post-Agency
    intent: Add an agency
    question: How do I add a new agency with a custom domain?
  - id: SetupAgencyIntegrationTemplates
    intent: Set up integration templates for an agency
    question: How do I set up integration templates for an existing agency?
  - id: get-Agency-Settings
    intent: Get agency settings
    question: What settings does the agency have?
  phrasing_ops: 5
  slug: fixflo-agency-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Agent API from Fixflo — 3 operation(s) for agent.
  name: Fixflo Agent API
  phrasing_intents:
  - id: post-agent
    intent: Create or update an agent
    question: How do I create an agent record for a new agent?
  - id: get-agent
    intent: Look up an agent
    question: How do I find an agent by email address?
  - id: post-Agent-Id-Brand
    intent: Set an agent's brand
    question: How do I change the brand an agent works under?
  - id: get-Agents
    intent: Find agents by keyword
    question: How do I find agents whose name contains a keyword?
  phrasing_ops: 4
  slug: fixflo-agent-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Asset API from Fixflo — 3 operation(s) for asset.
  name: Fixflo Asset API
  phrasing_intents:
  - id: get-Assets
    intent: Search assets
    question: How do I find an asset by its name or reference?
  - id: post-Asset
    intent: Create an asset
    question: How do I add a new asset to Fixflo?
  - id: get-Asset-id
    intent: Get an asset
    question: How do I look up one asset by its id?
  - id: put-Asset-id
    intent: Update an asset
    question: How do I change an asset's location or serial number?
  phrasing_ops: 4
  slug: fixflo-asset-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Block API from Fixflo — 4 operation(s) for block.
  name: Fixflo Block API
  phrasing_intents:
  - id: get-Block
    intent: Look up a block by id or reference
    question: Can I find a block using its external reference?
  - id: post-Block
    intent: Create or save a block
    question: How do I save a new block with an address and estate?
  - id: get-blocks
    intent: Find blocks matching a keyword
    question: Which blocks match a keyword?
  - id: get-Block-Id-Tags
    intent: List tags on a block
    question: What tags are attached to a block?
  - id: post-block-Id-Tags
    intent: Replace all tags on a block
    question: How do I replace every tag on a block with a new set?
  - id: get-Block-id-Brand
    intent: Get the brand assigned to a block
    question: Which brand is currently assigned to a block?
  - id: post-Block-id-Brand
    intent: Assign a brand to a block
    question: How do I assign a brand to a block?
  phrasing_ops: 7
  slug: fixflo-block-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Brand API from Fixflo — 2 operation(s) for brand.
  name: Fixflo Brand API
  phrasing_intents:
  - id: get-brand
    intent: Get a brand by ID
    question: How do I look up one brand's details by its ID?
  - id: get-brands
    intent: List brands
    question: Which brands are set up in Fixflo?
  phrasing_ops: 2
  slug: fixflo-brand-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Contractor API from Fixflo — 5 operation(s) for contractor.
  name: Fixflo Contractor API
  phrasing_intents:
  - id: get-contractor
    intent: Get a contractor
    question: Can I look up a tradesperson by their email address?
  - id: post-Contractor
    intent: Create or update a contractor
    question: How do I add a new tradesperson to Fixflo?
  - id: post-Contractor-Id-Brand
    intent: Set a contractor's brand
    question: How do I assign a brand to a tradesperson?
  - id: get-contractors
    intent: Search contractors
    question: Which contractors were added or updated recently?
  - id: get-contractor-services
    intent: List contractor services
    question: What services can a tradesperson offer?
  phrasing_ops: 5
  slug: fixflo-contractor-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Contractor networks API from Fixflo — 27 operation(s) for contractor networks.
  name: Fixflo Contractor networks API
  phrasing_intents:
  - id: post-Issue-issueid-jobjobber
    intent: Add a contractor to a job
    question: How do I assign a contractor to a job?
  - id: get-Issue-issueid-jobcompletiondetails
    intent: Get a job's completion details
    question: What completion date and feedback were recorded for a job?
  - id: post-Issue-issueid-jobcompletiondetails
    intent: Save a job's completion details
    question: How do I record that a job was completed?
  - id: post-job-completion-document
    intent: Upload a job completion document
    question: How do I upload a photo or document as proof a job was completed?
  - id: get-job-completion-document
    intent: Download a job completion document
    question: How do I download a photo or document attached to a job?
  - id: post-issue-issueid-completiondoc-mediaid
    intent: Update a job completion document
    question: How do I change the description or expiry of a job completion document?
  - id: delete-job-completion-document
    intent: Delete a job completion document
    question: How do I remove a photo or document from a job?
  - id: get-job-completion-documents
    intent: List a job's completion documents
    question: What photos and documents have been attached to a job?
  phrasing_ops: 30
  slug: fixflo-contractor-networks-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Cost code API from Fixflo — 2 operation(s) for cost code.
  name: Fixflo Cost code API
  phrasing_intents:
  - id: get-costcode
    intent: Look up one cost code
    question: How do I find a single cost code by its value?
  - id: post-CostCode
    intent: Create or update a cost code
    question: How do I create a new cost code for a block?
  - id: get-costcodes
    intent: Find cost codes
    question: Which cost codes are used on a particular block?
  phrasing_ops: 3
  slug: fixflo-cost-code-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Estate API from Fixflo — 3 operation(s) for estate.
  name: Fixflo Estate API
  phrasing_intents:
  - id: get-estate
    intent: Get an estate by id or reference
    question: Can I look up an estate by its external reference?
  - id: post-estate
    intent: Create or update an estate
    question: How do I add a new estate to Fixflo?
  - id: get-estates
    intent: Find estates by keyword
    question: Which estates match a keyword?
  phrasing_ops: 3
  slug: fixflo-estate-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The FaultTree API from Fixflo — 1 operation(s) for faulttree.
  name: Fixflo Fault Tree API
  phrasing_intents:
  - id: get-faulttree-walk
    intent: Walk a fault tree
    question: How do I walk a fault tree to find its branches and leaves?
  phrasing_ops: 1
  slug: fixflo-faulttree-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Issue API from Fixflo — 11 operation(s) for issue.
  name: Fixflo Issue API
  phrasing_intents:
  - id: get-Issue
    intent: Get an issue's details
    question: What is the status of a reported repair issue?
  - id: post-Issue
    intent: Assign an agent to an issue
    question: How do I assign a contractor to a repair issue?
  - id: post-Issue-externalref
    intent: Set an external reference on an issue
    question: How do I link my own reference number to a Fixflo issue?
  - id: get-issues
    intent: List issues
    question: What repair issues were reported this week?
  - id: get-issue-id-report
    intent: Download an issue report as PDF
    question: Can I download a PDF report of a repair issue?
  - id: get-issues-jobawarded
    intent: List issues with a job awarded
    question: Which issues have had a contractor awarded a job?
  - id: get-issues-jobcompleted
    intent: List issues with a job completed
    question: What issues have had their jobs completed?
  - id: get-issues-closed
    intent: List closed issues
    question: Which repair issues have been closed?
  phrasing_ops: 11
  slug: fixflo-issue-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Issue draft API from Fixflo — 7 operation(s) for issue draft.
  name: Fixflo Issue draft API
  phrasing_intents:
  - id: post-IssueDraft-Commit
    intent: Report a maintenance issue from a draft
    question: How do I turn a draft into a live reported issue?
  - id: get-issuedraft
    intent: Get an issue draft
    question: What is in a draft issue I created?
  - id: post-IssueDraft
    intent: Create or update an issue draft
    question: How do I create a draft issue for a fault?
  - id: get-issuedraftmedia
    intent: Get media attached to an issue draft
    question: Where are the photos attached to my issue draft?
  - id: post-IssueDraft-Delete
    intent: Delete an issue draft
    question: How do I delete a draft issue I no longer need?
  - id: get-issuedraftmedia-Id
    intent: Get an issue draft media entry
    question: How do I view the media attached to an issue draft?
  - id: post-IssueDraftMedia-Id
    intent: Attach media to an issue draft
    question: How do I attach a photo or document to an issue draft?
  - id: get-issuedraft-asset-Id
    intent: List assets on an issue draft
    question: Which assets are attached to an issue draft?
  phrasing_ops: 10
  slug: fixflo-issue-draft-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Job API from Fixflo — 1 operation(s) for job.
  name: Fixflo Job API
  phrasing_intents:
  - id: get-job-id
    intent: Get a job
    question: How do I look up a job by its id?
  phrasing_ops: 1
  slug: fixflo-job-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Landlord API from Fixflo — 8 operation(s) for landlord.
  name: Fixflo Landlord API
  phrasing_intents:
  - id: get-landlord
    intent: Get a landlord
    question: How do I look up a landlord record?
  - id: post-Landlord
    intent: Create or update a landlord
    question: How do I add a new landlord to Fixflo?
  - id: get-landlord-id-brand
    intent: Get a landlord's brand
    question: Which brand is a landlord assigned to?
  - id: landlord-brand-post
    intent: Assign a brand to a landlord
    question: How do I assign a brand to a landlord?
  - id: get-landlords
    intent: Find landlords
    question: Which landlords match a keyword?
  - id: get-landlordproperty
    intent: Get a landlord property
    question: How do I get the landlord property record for one property?
  - id: post-LandlordProperty
    intent: Link a landlord to a property
    question: How do I add a landlord's property relationship?
  - id: get-landlordpropertyJoin
    intent: Find a landlord's property link
    question: Which property does a given landlord reference?
  phrasing_ops: 12
  slug: fixflo-landlord-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Leaseholder API from Fixflo — 9 operation(s) for leaseholder.
  name: Fixflo Leaseholder API
  phrasing_intents:
  - id: post-LeaseholderPropertyJoin-Delete
    intent: Remove a leaseholder's relationship to a property
    question: How do I unlink a leaseholder from a property they no longer live in?
  - id: get-LeaseholderpropertyJoin
    intent: Look up a leaseholder-property join
    question: Which leaseholder is linked to a given property?
  - id: post-LeaseholderPropertyJoin
    intent: Link a leaseholder to a property
    question: How do I add a leaseholder to a property using external references?
  - id: get-leaseholderpropertyjoin-search
    intent: List leaseholders of a property
    question: Who are the leaseholders of a particular property?
  - id: get-leaseholder-brand
    intent: Get the brand applied to a leaseholder
    question: What brand is applied to a leaseholder?
  - id: post-Leaseholder-id-Brand
    intent: Apply a brand to a leaseholder
    question: How do I tag a leaseholder with a brand?
  - id: get-leaseholder
    intent: Look up a leaseholder
    question: How do I find a leaseholder by email address?
  - id: post-Leaseholder
    intent: Create a leaseholder
    question: How do I add a new leaseholder with a company name and email?
  phrasing_ops: 12
  slug: fixflo-leaseholder-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Media API from Fixflo — 3 operation(s) for media.
  name: Fixflo Media API
  phrasing_intents:
  - id: get-Medias
    intent: Search property certificate media
    question: How do I find the certificate media for a property?
  - id: get-Media
    intent: Get a property certificate media
    question: How do I fetch one property certificate media item?
  - id: post-Media-PropertyCertificate-Id
    intent: Upload or update a property certificate
    question: How do I upload a property certificate?
  - id: get-Media-Id-Download
    intent: Download a property certificate
    question: How do I download a property certificate as a file?
  phrasing_ops: 4
  slug: fixflo-media-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Property API from Fixflo — 15 operation(s) for property.
  name: Fixflo Property API
  phrasing_intents:
  - id: get-property-id-addresses
    intent: List a property's addresses
    question: What addresses are recorded for a property?
  - id: get-property
    intent: Find a property by id or external ref
    question: How do I look up a property when I know its Fixflo id?
  - id: post-property
    intent: Create or update a property
    question: How do I create a new property record?
  - id: get-property-Id-issues
    intent: List issues raised on a property
    question: What issues have been raised on a property?
  - id: get-property-Issues?externalPropertyRef=-ExternalPropertyRef
    intent: List issues at a property
    question: What repair issues have tenants raised at a property?
  - id: get-Property-Id-Tags
    intent: List tags on a property
    question: What tags are attached to a property?
  - id: post-property-Id-Tags
    intent: Replace all tags on a property
    question: How do I overwrite every tag on a property with a new set?
  - id: get-Property-Id-Notes
    intent: List notes on a property
    question: What notes have been recorded against a property?
  phrasing_ops: 19
  slug: fixflo-property-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Service Event API from Fixflo — 7 operation(s) for service event.
  name: Fixflo Service Event API
  phrasing_intents:
  - id: get-ServiceEvent
    intent: Get a service event
    question: How do I look up one service event by its id?
  - id: get-ServiceEvents
    intent: List a property's service events
    question: Which service events are due for a property?
  - id: get-ServiceEvent-Media
    intent: List media attached to a service event
    question: What photos or documents are attached to a service event?
  - id: post-Property-propertyId-ServiceProgramme-serviceProgrammeId-ServiceEvent
    intent: Create a service event
    question: How do I create a new service event for a property?
  - id: get-Property-propertyId-ServiceProgramme-serviceProgrammeId-ServiceEvents
    intent: List a service programme's events on a property
    question: What service events belong to a specific service programme on a property?
  - id: get-Property-propertyId-ServiceProgramme-serviceProgrammeId-ServiceEvent-serviceEventId
    intent: Get a service event on a property
    question: How do I fetch one service event by its id on a property?
  - id: post-Property-propertyId-ServiceProgramme-serviceProgrammeId-ServiceEvent-serviceEventId
    intent: Update a service event
    question: How do I change the contractor or due date of an existing service event?
  - id: options-Property-propertyId-ServiceProgramme-serviceProgrammeId-ServiceEvent-serviceEventId
    intent: Preflight CORS for a service event
    question: What does a CORS preflight to a service event endpoint return?
  phrasing_ops: 9
  slug: fixflo-service-event-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Service Programme API from Fixflo — 4 operation(s) for service programme.
  name: Fixflo Service Programme API
  phrasing_intents:
  - id: get-serviceprogramme
    intent: Get a service programme
    question: What does a specific service programme contain?
  - id: get-serviceprogrammes
    intent: List a block's service programmes
    question: Which service programmes are defined for a block?
  - id: get-serviceprogrammes-by-property
    intent: List a property's service programmes
    question: What service programmes apply to a property?
  - id: post-Property-propertyId-ServiceProgramme-serviceProgrammeId-ServiceEvent
    intent: Record a service event
    question: How do I record that a service event was completed?
  phrasing_ops: 4
  slug: fixflo-service-programme-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Service programme definition API from Fixflo — 2 operation(s) for service programme definition.
  name: Fixflo Service programme definition API
  phrasing_intents:
  - id: get-serviceprogrammedef
    intent: Get a service programme definition
    question: How do I look up one planned service programme definition by id?
  - id: post-serviceprogrammedef
    intent: Create or update a service programme definition
    question: How do I create a planned service programme definition?
  - id: get-serviceprogrammedefs?pg=-pg-&keyword=-keyword-&IsDisabled=-isDisabled
    intent: Search service programme definitions
    question: How do I search planned service programme definitions by keyword?
  phrasing_ops: 3
  slug: fixflo-service-programme-definition-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Team API from Fixflo — 2 operation(s) for team.
  name: Fixflo Team API
  phrasing_intents:
  - id: get-team
    intent: Get a team
    question: How do I look up one team by id?
  - id: post-team
    intent: Create or update a team
    question: How do I create a new team?
  - id: get-teams?pg=-pg
    intent: List teams
    question: How do I list all teams?
  phrasing_ops: 3
  slug: fixflo-team-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Tenant API from Fixflo — 7 operation(s) for tenant.
  name: Fixflo Tenant API
  phrasing_intents:
  - id: get-tenant
    intent: Look up a tenant
    question: How do I find a tenant by email address?
  - id: post-Tenant
    intent: Create or update a tenant
    question: How do I add a new tenant with their contact details?
  - id: post-tenant-id-brand
    intent: Set a tenant's brand
    question: How do I change the brand a tenant is associated with?
  - id: get-tenants
    intent: List tenants
    question: Which tenants were updated since a given date?
  - id: get-Tenant-Id-Properties
    intent: List a tenant's properties
    question: What properties are linked to a tenant?
  - id: delete-Tenant-Id-Property-PropertId
    intent: Remove a tenant's property
    question: How do I unlink a property from a tenant?
  - id: get-Tenant-Id-Property-PropertyId
    intent: Get one property of a tenant
    question: How do I view a single property a tenant owns?
  - id: post-Tenant-Id-Property
    intent: Link a property to a tenant
    question: How do I link an existing property to a tenant?
  phrasing_ops: 9
  slug: fixflo-tenant-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Warranty API from Fixflo — 3 operation(s) for warranty.
  name: Fixflo Warranty API
  phrasing_intents:
  - id: post-warranty-add
    intent: Create a new warranty
    question: How do I create a warranty for a property?
  - id: post-warranty-save
    intent: Save a warranty
    question: How do I save an existing warranty?
  - id: post-warranty-id-delete
    intent: Delete a warranty
    question: How do I delete a warranty?
  phrasing_ops: 3
  slug: fixflo-warranty-api
- baseURL: https://api-sandbox.fixflo.com/api/v2
  baseurl_source: declared
  description: The Webhook API from Fixflo — 4 operation(s) for webhook.
  name: Fixflo Webhook API
  phrasing_intents:
  - id: get-webhooks
    intent: List webhooks set up for my agency
    question: Which webhooks are set up for my agency?
  - id: get-webhook-activity
    intent: List activity for a webhook
    question: What has happened with a particular webhook, failed attempts only?
  - id: get-webhook-subscribe
    intent: Subscribe a webhook to events
    question: How do I get Fixflo to send property or issue events to my own URL?
  - id: get-webhook-unsubscribe
    intent: Unsubscribe a webhook
    question: How do I stop a webhook from sending events to my URL?
  phrasing_ops: 4
  slug: fixflo-webhook-api
artifact_total: 86
asyncapis:
- description: ''
  name: Fixflo Webhooks
  slug: fixflo-webhooks
collections:
- collection_type: open
  name: Fixflo
  slug: open-fixflo-api-v2
common:
- group: commercial
  href: https://artifacts.apis.io/fixflo/finops/fixflo-finops.yml
  title: ''
  type: FinOps
  url: finops/fixflo-finops.yml
- group: design
  href: https://artifacts.apis.io/fixflo/rules/fixflo-rules.yml
  title: ''
  type: Spectral
  url: rules/fixflo-rules.yml
- group: design
  href: https://artifacts.apis.io/fixflo/json-ld/fixflo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fixflo-context.jsonld
- group: design
  href: https://artifacts.apis.io/fixflo/vocabulary/fixflo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixflo-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/fixflo/hosts/fixflo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fixflo-hosts.yml
- group: build
  href: https://artifacts.apis.io/fixflo/integrations/fixflo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fixflo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fixflo/vendors/fixflo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fixflo-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.fixflo.com/about/team
- group: commercial
  href: https://artifacts.apis.io/fixflo/plans/fixflo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixflo-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fixflo/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fixflo.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/fixflo/capabilities/fixflo-capability-edges.yml
  title: Fixflo Business Capability Map
  type: X-CapabilityMap
  url: capabilities/fixflo-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/fixflo/security/fixflo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixflo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fixflo/agentic-access/fixflo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fixflo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fixflo/authentication/fixflo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixflo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fixflo/scopes/fixflo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fixflo-scopes.yml
- group: agent
  href: https://artifacts.apis.io/fixflo/well-known/fixflo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixflo-well-known.yml
- group: design
  href: https://artifacts.apis.io/fixflo/conventions/fixflo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fixflo-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixflo/conventions/fixflo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fixflo-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixflo/errors/fixflo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fixflo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fixflo/lifecycle/fixflo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fixflo-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://api-docs.fixflo.com/72b66de24898e-welcome-to-fixflo
- group: design
  href: https://artifacts.apis.io/fixflo/conformance/fixflo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixflo-conformance.yml
- group: design
  href: https://artifacts.apis.io/fixflo/data-model/fixflo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fixflo-data-model.yml
- group: start
  href: https://artifacts.apis.io/fixflo/sandbox/fixflo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fixflo-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/fixflo/rate-limits/fixflo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fixflo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fixflo/asyncapi/fixflo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fixflo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fixflo/mcp/fixflo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fixflo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fixflo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/fixflo/overlays/fixflo-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fixflo-api-v2-overlay.yaml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/fixflo/fixflo-public/collection/glxckcp/fixflo-docs
- group: company
  title: ''
  type: Website
  url: https://www.fixflo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.fixflo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.fixflo.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.fixflo.com/72b66de24898e-welcome-to-fixflo
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.fixflo.com/5aaf5f6f6bc52-fixflo
- group: company
  title: ''
  type: Blog
  url: https://www.fixflo.com/blog
- group: build
  title: ''
  type: Integrations
  url: https://www.fixflo.com/integrations
- group: operate
  title: ''
  type: SupportKnowledgeBase
  url: https://help.fixflo.com/support/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fixflo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fixflo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.fixflo.com/support/fixflo-login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fixflo.com/legal-and-patents
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fixflo.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fixflo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fixflo
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Fixflo
- group: commercial
  href: https://artifacts.apis.io/fixflo/terms/fixflo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fixflo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fixflo/privacy/fixflo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fixflo-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/fixflo/deprecation/fixflo-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/fixflo-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/fixflo/eligibility/fixflo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fixflo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fixflo/ai-preferences/fixflo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fixflo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fixflo/data-license/fixflo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fixflo-data-license.yml
created: '2026-07-26'
description: Fixflo (a trading name of Tactile Limited, London, United Kingdom, acquired by Aareon in 2021) is a UK repairs, maintenance and compliance management platform for lettings agents, block managers and commercial property managers. Occupiers report issues through a guided fault tree, and Fixflo routes the work to contractors, tracks jobs, service programmes, warranties and invoices, and syncs the resulting records back into the agency CRM. It sits in the post-tenancy operations layer of the UK property value chain rather than the listings layer — the UK has no MLS and no RESO, so there is no industry-mandated machine-readable listing contract here and Fixflo makes no RESO claim. Its API posture is unusually open for the sector in one respect and closed in another. A genuinely public Stoplight developer portal at api-docs.fixflo.com publishes a complete OpenAPI 3.0 description of the v2 API (135 paths, 164 operations, 25 resource tags) that anyone can read and download without logging
  in, but actually calling it is licensed. Every use of the API is subject to the signed Fixflo Application Developer and API Licence Agreement, keys are issued by support after a review of the use case, and the runtime base URL is the customer's own per-tenant subdomain. Read the contract freely; sign an agreement to use it.
finops:
- has_sources: true
  method: derived
  name: Fixflo Finops
  primary_unit: unit
  service_category: ''
  slug: fixflo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fixflo.png
json_schemas:
- name: Agency
  property_count: 12
  slug: fixflo-agency
- name: AgencySettings
  property_count: 2
  slug: fixflo-agency-settings
- name: Asset
  property_count: 17
  slug: fixflo-asset-read
- name: Asset
  property_count: 15
  slug: fixflo-asset-write
- name: AssignedAgent
  property_count: 8
  slug: fixflo-assigned-agent
- name: Block
  property_count: 18
  slug: fixflo-block
- name: Brand
  property_count: 2
  slug: fixflo-brand
- name: Comment
  property_count: 6
  slug: fixflo-comment
- name: Contractor
  property_count: 17
  slug: fixflo-contractor
- name: ContractorService
  property_count: 3
  slug: fixflo-contractor-service
- name: CostCode
  property_count: 7
  slug: fixflo-cost-code
- name: Envelope
  property_count: 4
  slug: fixflo-envelope
- name: Estate
  property_count: 6
  slug: fixflo-estate
- name: FaultTreeBranch
  property_count: 2
  slug: fixflo-fault-tree-branch
- name: IssueDraftAsset
  property_count: 3
  slug: fixflo-issue-draft-asset
- name: IssueDraftMedia
  property_count: 6
  slug: fixflo-issue-draft-media
- name: IssueDraft
  property_count: 21
  slug: fixflo-issue-draft
- name: IssueMergeRequest
  property_count: 3
  slug: fixflo-issue-merge-request
- name: IssueMergeResponse
  property_count: 3
  slug: fixflo-issue-merge-response
- name: Issue
  property_count: 41
  slug: fixflo-issue
- name: IssueSummary
  property_count: 8
  slug: fixflo-issue-summary
- name: Job
  property_count: 29
  slug: fixflo-job
- name: LandlordPropertyJoin
  property_count: 4
  slug: fixflo-landlord-property-join
- name: LandlordProperty
  property_count: 7
  slug: fixflo-landlord-property
- name: Landlord
  property_count: 17
  slug: fixflo-landlord
- name: LeaseholderPropertyJoin
  property_count: 3
  slug: fixflo-leaseholder-property-join
- name: LeaseholderProperty
  property_count: 10
  slug: fixflo-leaseholder-property
- name: Leaseholder
  property_count: 15
  slug: fixflo-leaseholder
- name: Media
  property_count: 11
  slug: fixflo-media
- name: PrevNextPager
  property_count: 5
  slug: fixflo-prev-next-pager
- name: PropertyAddress
  property_count: 5
  slug: fixflo-property-address
- name: Property
  property_count: 14
  slug: fixflo-property
- name: QuoteFurtherWorks
  property_count: 10
  slug: fixflo-quote-further-works
- name: Quote
  property_count: 13
  slug: fixflo-quote
- name: ServiceEventComplete
  property_count: 2
  slug: fixflo-service-event-complete
- name: ServiceEvent
  property_count: 22
  slug: fixflo-service-event
- name: ServiceProgrammeDef
  property_count: 14
  slug: fixflo-service-programme-def
- name: ServiceProgramme
  property_count: 15
  slug: fixflo-service-programme
- name: Tag
  property_count: 1
  slug: fixflo-tag
- name: Team
  property_count: 3
  slug: fixflo-team
- name: TenantProperty
  property_count: 4
  slug: fixflo-tenant-property
- name: Tenant
  property_count: 15
  slug: fixflo-tenant
- name: Warranty
  property_count: 7
  slug: fixflo-warranty
- name: WebhookDeliveryItem
  property_count: 8
  slug: fixflo-webhook-delivery-item
- name: Webhook
  property_count: 2
  slug: fixflo-webhook
jsonld:
- class_count: 54
  name: Fixflo Context
  property_count: 242
  slug: fixflo-context
layout: provider
modified: '2026-10-06'
name: Fixflo
nav: Providers
network: true
overview: 'Fixflo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agency API, Agent API, Asset API, and 21 more. Tagged areas include Real Estate, United Kingdom, Property Management, PropTech, and Repairs and Maintenance.


  The Fixflo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fixflo''s developer surface includes authentication, sandbox, documentation, getting-started guide, API reference, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: Fixflo Plans Pricing
  plan_count: 5
  slug: fixflo-plans-pricing
- name: Fixflo Price Estimates
  plan_count: 0
  slug: fixflo-price-estimates
random_paper: 8
rate_limits:
- limit_count: 1
  name: Fixflo Rate Limits
  slug: fixflo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Fixflo API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 10
  slug: fixflo-rules
scopes:
- name: Fixflo Scopes
  scope_count: 4
  slug: fixflo-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.3
  coverage:
    artifact_dirs: 47
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.9
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 66.9
    developer_ergonomics: 36.5
    discoverability: 67.9
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/fixflo/fixflo-2026-08-07T165332.png
security:
- kind: authentication
  name: Fixflo Authentication
  slug: fixflo-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: Fixflo Domain Security
  slug: fixflo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: run-planned-maintenance-and-compliance-programmes-in-fixflo
  slug: fixflo-planned-maintenance-compliance
  url: https://artifacts.apis.io/fixflo/skills/fixflo-planned-maintenance-compliance.md
- name: report-a-repair-issue-through-the-fixflo-fault-tree
  slug: fixflo-report-an-issue
  url: https://artifacts.apis.io/fixflo/skills/fixflo-report-an-issue.md
- name: subscribe-to-fixflo-webhooks-and-verify-their-signatures
  slug: fixflo-subscribe-to-webhooks
  url: https://artifacts.apis.io/fixflo/skills/fixflo-subscribe-to-webhooks.md
- name: sync-a-property-portfolio-from-a-crm-into-fixflo
  slug: fixflo-sync-property-portfolio
  url: https://artifacts.apis.io/fixflo/skills/fixflo-sync-property-portfolio.md
- name: track-a-fixflo-repair-from-quote-to-completed-job-and-invoice
  slug: fixflo-track-jobs-to-invoice
  url: https://artifacts.apis.io/fixflo/skills/fixflo-track-jobs-to-invoice.md
slug: fixflo
tags:
- Real Estate
- United Kingdom
- Property Management
- PropTech
- Repairs and Maintenance
- Block Management
- Lettings
- Rentals
- Commercial Real Estate
- Contractors
website: https://www.fixflo.com/
---
