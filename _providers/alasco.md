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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Alasco Agentic Access
  operation_count: 178
  slug: alasco-agentic-access
  summary_line: 178 operations · 70 acting
api_count: 5
apis:
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: '**Annual Consumption** is the system-computed consumption per meter and calendar year, including emission factors and tenant allocations. The figures are derived from readings rather than written dire'
  name: Alasco Annual Consumption API
  phrasing_intents:
  - id: get_annual_consumption_consumption_annual__get
    intent: Get a building's annual energy consumption
    question: How much energy did a building use last year?
  - id: update_annual_consumption_consumption_annual__annual_consumption_id___patch
    intent: Update an annual consumption record
    question: How do I correct the annual energy consumption for a building?
  phrasing_ops: 2
  slug: alasco-annual-consumption-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: contract
  description: 'An **Asset** is a property you manage capital expenditure for, mirrored from your Alasco asset register. Assets are read-only through this API: capital work on an asset is organised into **Measures**,'
  name: Alasco Asset API
  phrasing_intents:
  - id: get_assets_assets__get
    intent: List capital assets
    question: What capital equipment assets do we have in CAPEX?
  - id: get_asset_details_assets__id___get
    intent: Get an asset's details
    question: What are the details of a specific asset?
  phrasing_ops: 2
  slug: alasco-asset-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: 'The **Audit Log** is a read-only account-level trail of changes. A raw audit feed reports table-level inserts, updates and deletes, and a user audit feed reports user- and API-triggered changes; both '
  name: Alasco Audit Log API
  phrasing_intents:
  - id: get_events_raw_audit__get
    intent: Get raw audit events
    question: Can I pull raw audit events for a time range?
  - id: get_user_events_raw_user_audit__get
    intent: Get a user's raw audit events
    question: Can I see the raw audit trail for one user?
  phrasing_ops: 2
  slug: alasco-audit-log-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: A **Budget Shift** is a record of budget moved between **Contract Units** in a **Project** (or added from reserve), with a type, amount and reason. Budget shifts are read-only through this API.
  name: Alasco Budget Shift API
  phrasing_intents:
  - id: get_budget_shifts_budget_shifts__get
    intent: List budget shifts
    question: Which budget shifts have been recorded?
  phrasing_ops: 1
  slug: alasco-budget-shift-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: A **Building** is a property in your Alasco asset register and the anchor for ESG data - its **Utility Meters**, **Tenants** and **Documents** all attach to it. Buildings are read-only here, identifie
  name: Alasco Buildings API
  phrasing_intents:
  - id: get_buildings_buildings__get
    intent: List buildings
    question: Which buildings are in my ESG portfolio?
  - id: get_analysis_result_buildings__building_uuid__analysis_result__get
    intent: Get a building's ESG analysis
    question: What is the ESG analysis result for a specific building?
  - id: get_custom_data_buildings__building_uuid__custom_data__get
    intent: Get a building's custom data
    question: Can I read custom data stored on a building?
  phrasing_ops: 3
  slug: alasco-buildings-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view of actual cash outflows (paid invoices) allocated per **Cost Element**.
  name: Alasco Cash Outflow Cost Element View API
  phrasing_intents:
  - id: get_cash_outflow_cost_element_view_reporting_cash_outflow_cost_elements__get
    intent: View a project's cash outflow cost elements
    question: How do I see the cost elements driving a project's cash outflow?
  phrasing_ops: 1
  slug: alasco-cash-outflow-cost-element-view-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: A **Consumption Interval** is a consumption total for a period (start to end date) for a meter. Intervals are created individually or in bulk - all-or-nothing (`/bulk/`) or per-item (`/bulk-partial/`)
  name: Alasco Consumption Intervals API
  phrasing_intents:
  - id: create_consumption_interval_consumption_intervals__post
    intent: Create one consumption interval
    question: How do I record a single energy consumption interval for a meter?
  - id: bulk_create_consumption_intervals_partial_consumption_intervals_bulk_partial__post
    intent: Create consumption intervals with partial success
    question: Can I create many consumption intervals and get partial results back?
  - id: bulk_create_consumption_intervals_consumption_intervals_bulk__post
    intent: Create many consumption intervals
    question: How do I load a batch of consumption intervals for a device?
  phrasing_ops: 3
  slug: alasco-consumption-intervals-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: A **Contact** is a person or organisation used in invoicing and correspondence, with name, address and contact details. Contacts can be created and updated through the API.
  name: Alasco Contact API
  phrasing_intents:
  - id: get_contacts_contacts__get
    intent: List contacts
    question: Who are my contacts?
  - id: create_contact_contacts__post
    intent: Create a contact
    question: How do I add a new contact to my account?
  - id: get_contact_details_contacts__id___get
    intent: Get a contact's details
    question: How do I look up one contact by ID?
  - id: update_contact_contacts__id___patch
    intent: Update a contact
    question: How do I change an existing contact's details?
  phrasing_ops: 4
  slug: alasco-contact-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view with one row per **Contract**, summarising its amount, invoiced, approved, paid and outstanding figures.
  name: Alasco Contract Financials API
  phrasing_intents:
  - id: get_contract_financials_reporting_contracts__get
    intent: Get contract financials
    question: How do I get the financial records for a contract's reporting period?
  phrasing_ops: 1
  slug: alasco-contract-financials-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: A **Contract Unit** is a budget package within a **Project** (the FinCon counterpart of a CapEx Measure), carrying an initial budget and a lifecycle **state**. **Contracts** are assigned to a contract
  name: Alasco Contract Unit API
  phrasing_intents:
  - id: get_contract_units_contract_units__get
    intent: List contract units
    question: Which contract units exist in my FinCon account?
  - id: create_contract_unit_contract_units__post
    intent: Create a contract unit
    question: How do I create a new contract unit?
  - id: get_contract_unit_details_contract_units__id___get
    intent: Get a contract unit
    question: What are the details of one contract unit?
  - id: patch_contract_unit_contract_units__id___patch
    intent: Update a contract unit
    question: How do I change an existing contract unit?
  phrasing_ops: 4
  slug: alasco-contract-unit-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view with one row per **Contract Unit**, summarising its budget against the spend of the contracts assigned to it.
  name: Alasco Contract Unit Financials API
  phrasing_intents:
  - id: get_contract_unit_financials_reporting_contract_units__get
    intent: Get financials for contract units
    question: What are the financials for each contract unit?
  phrasing_ops: 1
  slug: alasco-contract-unit-financials-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: A **Cost Element** is a node in a hierarchical cost structure (a cost group) belonging to a **Cost Element Tree Template**. Cost elements classify a project's budget and costs and can be created and u
  name: Alasco Cost Element API
  phrasing_intents:
  - id: get_cost_elements_cost_elements__get
    intent: List cost elements
    question: Which cost elements are defined in FinCon?
  - id: get_cost_element_cost_elements__id__get
    intent: Get a cost element
    question: What are the details of one cost element?
  phrasing_ops: 2
  slug: alasco-cost-element-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view breaking down each **Contract**'s costs across the **Cost Elements** they are allocated to.
  name: Alasco Cost Element Contract Financials API
  phrasing_intents:
  - id: get_cost_element_contract_financials_reporting_cost_elements_contracts__get
    intent: Get cost element contract financials
    question: Can I pull financials for cost element contracts?
  phrasing_ops: 1
  slug: alasco-cost-element-contract-financials-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view breaking down **Contract Unit** budget and spend across **Cost Elements**.
  name: Alasco Cost Element Contract Unit Financials API
  phrasing_intents:
  - id: get_cost_element_contract_unit_financials_reporting_cost_elements_contract_units__get
    intent: Get financials for cost element contract units
    question: How do I report the financials for a customer's cost element contract units?
  phrasing_ops: 1
  slug: alasco-cost-element-contract-unit-financials-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view of budget and cost aggregated per **Cost Element** within a project.
  name: Alasco Cost Element Financials API
  phrasing_intents:
  - id: get_cost_element_financials_reporting_cost_elements__get
    intent: Get cost element financials
    question: How do I pull the financials for cost elements?
  phrasing_ops: 1
  slug: alasco-cost-element-financials-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: A **Cost Element Tree Template** is a reusable hierarchy of **Cost Elements** that defines a project's cost structure. A template can back many **Projects**, can be created and updated through the API
  name: Alasco Cost Element Tree Template API
  phrasing_intents:
  - id: get_cost_element_tree_templates_cost_element_tree_templates__get
    intent: List cost element tree templates
    question: Which cost element tree templates are available in Alasco?
  - id: get_cost_element_tree_template_cost_element_tree_templates__id___get
    intent: Get a cost element tree template
    question: What does one cost element tree template contain?
  - id: get_cost_elements_by_tree_template_cost_element_tree_templates__id__cost_elements__get
    intent: List cost elements of a tree template
    question: Which cost elements belong to a given tree template?
  phrasing_ops: 3
  slug: alasco-cost-element-tree-template-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: A **Custom Field Definition** describes a custom field - its name, type and which object it applies to (contract or project). Definitions are configured in Alasco and are read-only through this API.
  name: Alasco Custom Field Definition API
  phrasing_intents:
  - id: get_custom_field_definitions_custom_field_definitions__get
    intent: List custom field definitions
    question: Which custom field definitions are available for my FinCon account?
  - id: get_custom_field_definition_details_custom_field_definitions__id___get
    intent: Get a custom field definition
    question: What type and settings does a particular custom field have?
  phrasing_ops: 2
  slug: alasco-custom-field-definition-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: A **Document** is a file attached to one or more **Buildings** (certificates, leases and similar). Documents can be uploaded, downloaded, given an external id, have their metadata read and updated, an
  name: Alasco Documents API
  phrasing_intents:
  - id: get_file_events_file_events__get
    intent: List file events over a time range
    question: Which files were uploaded or deleted between two dates?
  - id: delete_file_files__delete
    intent: Delete a file by external ID
    question: How do I delete a file using its external ID?
  - id: upload_file_files__post
    intent: Upload a file
    question: How do I upload a document to Alasco?
  - id: get_file_metadata_files_metadata__get
    intent: Get a file's metadata
    question: What metadata is stored for a file?
  - id: patch_file_metadata_files_metadata__patch
    intent: Update a file's metadata
    question: How do I change the metadata of an existing file?
  - id: get_file_files__file_id___get
    intent: Get a file
    question: How do I download a file by its ID?
  - id: create_file_external_id_files__file_id__external_id__post
    intent: Add an external ID to a file
    question: How do I link an external ID to an existing file?
  phrasing_ops: 7
  slug: alasco-documents-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: contract
  description: A **Measure** is a planned package of capital work on an **Asset** (for example a renovation or a fit-out), carrying a status, category and priority. Measures are read-only here and group the **Contra
  name: Alasco Measure API
  phrasing_intents:
  - id: get_measures_measures__get
    intent: List measures
    question: How do I list all the measures registered in CAPEX?
  - id: get_measure_measures__id___get
    intent: Get a measure
    question: How do I look up one measure by ID?
  phrasing_ops: 2
  slug: alasco-measure-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view for outright (whole-asset) sales, showing total planned revenues against recorded payments.
  name: Alasco Outright Sale API
  phrasing_intents:
  - id: get_outright_sales_reporting_outright_sales__get
    intent: List outright sales
    question: What outright sales have been recorded?
  - id: get_outright_sale_details_reporting_outright_sales__id___get
    intent: Get an outright sale
    question: What details are on one outright sale?
  phrasing_ops: 2
  slug: alasco-outright-sale-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: A **Project** is the top-level container for a construction or development engagement. It optionally references a **Property** and a **Cost Element Tree Template**, and organises spend through **Contr
  name: Alasco Project API
  phrasing_intents:
  - id: get_projects_by_contracting_entity_contracting_entities__contracting_entity_id__projects__get
    intent: List projects for a contracting entity
    question: Which projects are assigned to a contracting entity?
  - id: get_projects_projects__get
    intent: List projects
    question: What projects exist across the whole system?
  - id: create_project_projects__post
    intent: Create a project
    question: How do I create a new project?
  - id: get_project_details_projects__id___get
    intent: Get a project's details
    question: What are the details of one project?
  - id: update_project_projects__id___patch
    intent: Update a project
    question: How do I change an existing project?
  - id: get_projects_by_property_properties__property_id__projects__get
    intent: List projects for a property
    question: Which projects are tied to a property?
  phrasing_ops: 6
  slug: alasco-project-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: 'Read-only reporting view with one row per **Project**, summarising budget against cost: current budget, contracted amount, change orders, approved and paid amounts, forecast and budget deviation.'
  name: Alasco Project Financials API
  phrasing_intents:
  - id: get_project_financials_reporting_projects__get
    intent: Get project financial reporting
    question: Can I pull financial reporting data for all projects?
  phrasing_ops: 1
  slug: alasco-project-financials-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: A **Property** is the real-estate asset a **Project** is carried out on, holding its address and location. A project references one property, and the same property can back several projects. Propertie
  name: Alasco Property API
  phrasing_intents:
  - id: get_properties_properties__get
    intent: List properties in FinCon
    question: What properties do I have in my FinCon account?
  - id: create_property_properties__post
    intent: Create a property
    question: How do I add a new property to FinCon?
  - id: get_property_details_properties__id___get
    intent: Get a property's details
    question: What are the details of a specific property?
  - id: update_property_properties__id___patch
    intent: Update a property
    question: How do I edit an existing property?
  phrasing_ops: 4
  slug: alasco-property-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view of rental units, showing each unit's rent status and projected totals.
  name: Alasco Rent Unit API
  phrasing_intents:
  - id: get_rent_units_reporting_rent_units__get
    intent: List rent units
    question: Which rent units are available in FinCon?
  - id: get_rent_unit_details_reporting_rent_units__id___get
    intent: Get a rent unit
    question: What are the details of one rent unit?
  phrasing_ops: 2
  slug: alasco-rent-unit-api
- baseURL: https://api.alasco.de/fincon/v1
  baseurl_source: declared
  description: Read-only reporting view of sales units, showing listed and sold prices.
  name: Alasco Sales Unit API
  phrasing_intents:
  - id: get_sales_units_reporting_sales_units__get
    intent: List sales units in reporting
    question: Which sales units show up in my FinCon reporting?
  - id: get_sales_unit_details_reporting_sales_units__id___get
    intent: Get a sales unit
    question: What are the details of one sales unit?
  phrasing_ops: 2
  slug: alasco-sales-unit-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: A **Tenant Consumption Link** attributes a year's **Annual Consumption** to a **Tenant**. Links are created and deleted through the API by tenant external id and annual-consumption id (both must belon
  name: Alasco Tenant Consumption Links API
  phrasing_intents:
  - id: delete_tenant_consumption_link_tenant_consumption_links__delete
    intent: Unlink a tenant consumption entry
    question: How do I unlink a tenant's consumption from an annual entry?
  - id: create_tenant_consumption_link_tenant_consumption_links__post
    intent: Create a tenant consumption link
    question: How do I link a tenant's consumption to an annual entry?
  phrasing_ops: 2
  slug: alasco-tenant-consumption-links-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: A **Tenant** is an occupant of a **Building**, identified by your `external_id` and linked to a building by `external_building_id`. Tenants are upserted through the API (created or updated by external
  name: Alasco Tenants API
  phrasing_intents:
  - id: upsert_tenant_tenants__post
    intent: Create or update a tenant
    question: How do I create a tenant in Alasco?
  - id: create_tenant_attachment_tenants__external_tenant_id__attachments__post
    intent: Attach a file to a tenant
    question: How do I upload a file for a tenant?
  phrasing_ops: 2
  slug: alasco-tenants-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: '**Utility Data Batch Info** records the source and label of a batch of imported utility data. Create one and reference it (via `batch_info_uuid`) when writing meters, readings or consumption intervals'
  name: Alasco Utility Data Batch Info API
  phrasing_intents:
  - id: add_utility_data_batch_info_utility_data_batch_info__post
    intent: Add utility data batch info
    question: How do I record the details of a batch of utility data?
  phrasing_ops: 1
  slug: alasco-utility-data-batch-info-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: A **Utility Meter Reading** is a timestamped meter value. Readings are written individually or in bulk (upsert), keyed by the meter's external id, and feed the derived consumption figures.
  name: Alasco Utility Meter Readings API
  phrasing_intents:
  - id: create_utility_meter_reading_buildings__building_uuid__utility_meters__meter_uuid__readings__post
    intent: Record a utility meter reading
    question: How do I record a gas or electricity reading from a meter in a building?
  - id: create_utility_meter_reading_with_external_id_meter_readings__post
    intent: Record a meter reading with an external ID
    question: Can I record a utility reading using my own external ID?
  - id: bulk_create_utility_meter_readings_meter_readings_bulk__post
    intent: Bulk record utility meter readings
    question: How do I upload many utility meter readings at once?
  phrasing_ops: 3
  slug: alasco-utility-meter-readings-api
- baseURL: https://api.alasco.de/esg/v1
  baseurl_source: contract
  description: A **Utility Meter** measures consumption (electricity, gas, water, heating or cooling) for a **Building**. Meters are created and updated through the API, identified by your `external_id`, and own the
  name: Alasco Utility Meters API
  phrasing_intents:
  - id: get_utility_meters_buildings__building_uuid__utility_meters__get
    intent: List utility meters in a building
    question: Which gas and electricity meters are installed in a building?
  - id: add_utility_meter_utility_meters__post
    intent: Add a utility meter
    question: How do I add a new gas meter to the system?
  - id: bulk_add_utility_meter_import_partial_utility_meters_bulk_import_partial__post
    intent: Import meters in bulk
    question: Can I import many utility meters at once?
  - id: add_utility_meter_import_utility_meters_import__post
    intent: Import meters from a file
    question: How do I import meters from a CSV file?
  - id: update_utility_meter_utility_meters__meter_external_id___patch
    intent: Update a utility meter
    question: How do I change the address on an existing meter?
  phrasing_ops: 5
  slug: alasco-utility-meters-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: An **Invoice Payment** is a single payment registered against an **Invoice**. An invoice may be settled by several partial payments, each with its own date, amount and comment. The invoice's own payme
  name: Alasco Invoice Payment API
  slug: alasco-invoice-payment-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: A **Change Order** is a formal amendment to a **Contract** - a cost or scope change - carrying claimed, audited and approved amounts and an approval state. Change orders are read-only through this API
  name: Alasco Change Order API
  phrasing_intents:
  - id: get_change_orders_change_orders__get
    intent: List change orders in CAPEX
    question: Which change orders have been raised in CAPEX?
  - id: get_change_order_details_change_orders__id___get
    intent: Get a change order
    question: What are the details of a specific change order?
  - id: get_change_orders_by_contract_contracts__contract_id__change_orders__get
    intent: List change orders for a contract
    question: Which change orders apply to a given contract?
  phrasing_ops: 3
  slug: alasco-change-order-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: A **Change Order Document** is a file attached to a **Change Order** (for example the amendment offer or supporting evidence). You can upload and download them; a document left unlinked is removed aut
  name: Alasco Change Order Document API
  phrasing_intents:
  - id: get_change_order_documents_change_orders__change_order_id__documents__get
    intent: List documents attached to a change order
    question: Which documents are attached to a change order?
  - id: create_change_order_document_change_orders__change_order_id__documents__post
    intent: Attach a document to a change order
    question: How do I attach a PDF to a change order?
  - id: get_change_order_document_change_orders__change_order_id__documents__document_id___get
    intent: Get one change order document
    question: What type and size is a specific document on a change order?
  - id: download_annotated_change_order_document_change_orders__change_order_id__documents__document_id__download_annotated__get
    intent: Download an annotated change order document
    question: Can I download a change order document with annotations?
  - id: download_change_order_document_change_orders__change_order_id__documents__document_id__download__get
    intent: Download a change order document
    question: How do I download the original file of a change order document?
  phrasing_ops: 5
  slug: alasco-change-order-document-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: 'A **Contract** is an agreement with a **Contractor** to deliver work, tracking the committed amount and reserve. In CapEx a contract belongs to a **Measure**; it accumulates **Invoices** and **Change '
  name: Alasco Contract API
  phrasing_intents:
  - id: get_contracts_by_contracting_entity_contracting_entities__contracting_entity_id__contracts__get
    intent: List contracts for a contracting entity
    question: Which contracts has a particular contracting entity signed?
  - id: get_contracts_by_contractor_contractors__contractor_id__contracts__get
    intent: List contracts for a contractor
    question: What contracts has a given contractor been awarded?
  - id: get_contracts_contracts__get
    intent: List all contracts
    question: Which contracts exist across the whole system?
  - id: create_contract_contracts__post
    intent: Create a contract
    question: How do I add a new contract to the system?
  - id: get_contract_terms_contracts__contract_id__contract_terms__get
    intent: Get the terms of a contract
    question: What are the terms and conditions of a contract?
  - id: get_contract_details_contracts__id___get
    intent: Get a contract's details
    question: What are the full details of a contract?
  - id: update_contract_contracts__id___patch
    intent: Update a contract
    question: How do I change a contract's details?
  - id: get_contracts_by_measure_measures__id__contracts__get
    intent: List contracts for a measure
    question: Which contracts are tied to a specific measure?
  phrasing_ops: 9
  slug: alasco-contract-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: A **Contract Document** is a file (such as the signed contract or its terms) attached to a **Contract**. You can upload and download them; a document left unlinked from a contract is removed automatic
  name: Alasco Contract Document API
  phrasing_intents:
  - id: get_contract_documents_contracts__contract_id__documents__get
    intent: List documents attached to a contract
    question: What documents are attached to a contract?
  - id: create_contract_document_contracts__contract_id__documents__post
    intent: Attach a document to a contract
    question: How do I attach a PDF to a contract?
  - id: get_contract_document_contracts__contract_id__documents__document_id___get
    intent: Get a contract document
    question: What type is a particular document on a contract?
  - id: download_contract_document_contracts__contract_id__documents__document_id__download__get
    intent: Download a contract document
    question: How do I download a contract document?
  phrasing_ops: 4
  slug: alasco-contract-document-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: A **Contracting Entity** is the legal entity on your side that commissions contracts, holding company and commercial-register details. Names are unique per account, and entities can be created and upd
  name: Alasco Contracting Entity API
  phrasing_intents:
  - id: get_contracting_entities_contracting_entities__get
    intent: List all contracting entities
    question: Which contracting entities are set up in CAPEX?
  - id: create_contracting_entity_contracting_entities__post
    intent: Create a contracting entity
    question: How do I add a contracting entity?
  - id: get_contracting_entity_details_contracting_entities__id___get
    intent: Get a contracting entity
    question: What are the details of one contracting entity?
  - id: update_contracting_entity_contracting_entities__id___patch
    intent: Update a contracting entity
    question: How do I change an existing contracting entity?
  phrasing_ops: 4
  slug: alasco-contracting-entity-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: A **Contractor** is a supplier engaged to carry out contracted work, holding master data such as its identifier, VAT ID and bank details. A contractor can hold many **Contracts**, its tax-waiver docum
  name: Alasco Contractor API
  phrasing_intents:
  - id: get_contractors_contractors__get
    intent: List contractors
    question: Which contractors are registered with CAPEX?
  - id: create_contractor_contractors__post
    intent: Create a contractor
    question: How do I add a new contractor to CAPEX?
  - id: get_contractor_details_contractors__id___get
    intent: Get a contractor's details
    question: What details are stored for a particular contractor?
  - id: update_contractor_contractors__id___patch
    intent: Update a contractor
    question: How do I correct a contractor's details?
  - id: download_tax_waiver_contractors__id__download_tax_waiver__get
    intent: Download a contractor's tax waiver
    question: Can I download the tax waiver a contractor uploaded?
  - id: upload_tax_waiver_contractors__id__upload_tax_waiver__post
    intent: Upload a contractor's tax waiver
    question: How do I upload a tax waiver for a contractor?
  phrasing_ops: 6
  slug: alasco-contractor-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: A **Custom Field** holds your account's user-defined values on a **Contract** or **Invoice** (the fields themselves are configured in Alasco). It is read-only here and retrieved per contract (`GET /co
  name: Alasco Custom Field API
  phrasing_intents:
  - id: get_custom_fields_by_contract_contracts__contract_id__custom_fields__get
    intent: List a contract's custom fields
    question: What custom fields are set on a contract?
  - id: get_custom_fields_by_project_projects__project_id__custom_fields__get
    intent: List a project's custom fields
    question: Which custom fields are attached to a project?
  phrasing_ops: 2
  slug: alasco-custom-field-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: An **Invoice** is a contractor's request for payment that moves through states from `NEW` to `PAID`. Submitting an invoice against an **Asset** creates it in `NEW`, linked only to the asset's project;
  name: Alasco Invoice API
  phrasing_intents:
  - id: submit_invoice_assets__id__submit_invoice__post
    intent: Submit an invoice for an asset
    question: How do I submit a new invoice for an asset?
  - id: get_invoices_by_contract_contracts__contract_id__invoices__get
    intent: List invoices for a contract
    question: What invoices have been issued against a contract?
  - id: get_invoices_invoices__get
    intent: List invoices
    question: Which invoices have been submitted?
  - id: add_paid_invoice_invoices_add_paid_invoice__post
    intent: Add a paid invoice
    question: How do I record a payment that was received but not yet matched to an invoice?
  - id: delete_paid_invoice_invoices__id___delete
    intent: Delete a paid invoice
    question: How do I remove a paid invoice I added by mistake?
  - id: get_invoice_details_invoices__id___get
    intent: Get an invoice's details
    question: What are the details of a specific invoice?
  - id: register_payment_invoices__id__register_payment__post
    intent: Register a payment against an invoice
    question: How do I mark a payment as received against an invoice?
  - id: update_new_invoices__id__update_new__post
    intent: Update an invoice still in New status
    question: Can I edit an invoice that is still New?
  phrasing_ops: 10
  slug: alasco-invoice-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: An **Invoice Document** is a file attached to an **Invoice**, such as the invoice PDF or supporting evidence. At least one document is required before an invoice can be checked; documents can be uploa
  name: Alasco Invoice Document API
  phrasing_intents:
  - id: get_invoice_documents_invoices__invoice_id__documents__get
    intent: List documents attached to an invoice
    question: Which documents are attached to an invoice?
  - id: create_invoice_document_invoices__invoice_id__documents__post
    intent: Attach a document to an invoice
    question: How do I attach a scanned invoice PDF to an invoice?
  - id: get_invoice_document_invoices__invoice_id__documents__document_id___get
    intent: Get an invoice document
    question: What type and size is a specific document on an invoice?
  - id: download_annotated_invoice_document_invoices__invoice_id__documents__document_id__download_annotated__get
    intent: Download an annotated invoice document
    question: Can I download an invoice document with its annotations?
  - id: download_invoice_document_invoices__invoice_id__documents__document_id__download__get
    intent: Download an invoice document
    question: How do I download the original scanned invoice PDF?
  phrasing_ops: 5
  slug: alasco-invoice-document-api
- baseURL: https://api.alasco.de/capex/v1
  baseurl_source: declared
  description: 'An **Invoice Tag** is a coloured label (with a name unique per account) you assign to **Invoices** for organisation and filtering. Tags can be created, updated and deleted, and assigned to or removed '
  name: Alasco Invoice Tag API
  phrasing_intents:
  - id: get_tags_by_invoice_invoices__invoice_id__tags__get
    intent: List tags on an invoice
    question: Which tags are attached to a specific invoice?
  - id: assign_tag_invoices__invoice_id__tags_assign__post
    intent: Assign a tag to an invoice
    question: How do I tag an invoice with a project or cost centre?
  - id: unassign_tag_invoices__invoice_id__tags_unassign__post
    intent: Remove a tag from an invoice
    question: Can I take a tag off an invoice?
  - id: get_tags_tags__get
    intent: List all tags
    question: What tags exist in the system?
  - id: create_tag_tags__post
    intent: Create a tag
    question: How do I add a new tag like project or cost centre?
  - id: delete_tag_tags__id___delete
    intent: Delete a tag
    question: Can I delete a tag that is no longer used?
  - id: update_tag_tags__id___patch
    intent: Rename or edit a tag
    question: Can I rename an existing tag?
  phrasing_ops: 7
  slug: alasco-invoice-tag-api
artifact_total: 214
collections:
- collection_type: open
  name: CAPEX Annual Consumption API
  slug: open-alasco-annual-consumption-api
- collection_type: open
  name: CAPEX Annual Consumption Asset API
  slug: open-alasco-asset-api
- collection_type: open
  name: CAPEX Annual Consumption Audit Log API
  slug: open-alasco-audit-log-api
- collection_type: open
  name: CAPEX Annual Consumption Budget Shift API
  slug: open-alasco-budget-shift-api
- collection_type: open
  name: CAPEX Annual Consumption Buildings API
  slug: open-alasco-buildings-api
- collection_type: open
  name: CAPEX Annual Consumption Cash Outflow Cost Element View API
  slug: open-alasco-cash-outflow-cost-element-view-api
- collection_type: open
  name: CAPEX Annual Consumption Change Order API
  slug: open-alasco-change-order-api
- collection_type: open
  name: CAPEX Annual Consumption Change Order Document API
  slug: open-alasco-change-order-document-api
- collection_type: open
  name: CAPEX Annual Consumption Consumption Intervals API
  slug: open-alasco-consumption-intervals-api
- collection_type: open
  name: CAPEX Annual Consumption Contact API
  slug: open-alasco-contact-api
- collection_type: open
  name: CAPEX Annual Consumption Contract API
  slug: open-alasco-contract-api
- collection_type: open
  name: CAPEX Annual Consumption Contract Document API
  slug: open-alasco-contract-document-api
- collection_type: open
  name: CAPEX Annual Consumption Contract Financials API
  slug: open-alasco-contract-financials-api
- collection_type: open
  name: CAPEX Annual Consumption Contract Unit API
  slug: open-alasco-contract-unit-api
- collection_type: open
  name: CAPEX Annual Consumption Contract Unit Financials API
  slug: open-alasco-contract-unit-financials-api
- collection_type: open
  name: CAPEX Annual Consumption Contracting Entity API
  slug: open-alasco-contracting-entity-api
- collection_type: open
  name: CAPEX Annual Consumption Contractor API
  slug: open-alasco-contractor-api
- collection_type: open
  name: CAPEX Annual Consumption Cost Element API
  slug: open-alasco-cost-element-api
- collection_type: open
  name: CAPEX Annual Consumption Cost Element Contract Financials API
  slug: open-alasco-cost-element-contract-financials-api
- collection_type: open
  name: CAPEX Annual Consumption Cost Element Contract Unit Financials API
  slug: open-alasco-cost-element-contract-unit-financials-api
- collection_type: open
  name: CAPEX Annual Consumption Cost Element Financials API
  slug: open-alasco-cost-element-financials-api
- collection_type: open
  name: CAPEX Annual Consumption Cost Element Tree Template API
  slug: open-alasco-cost-element-tree-template-api
- collection_type: open
  name: CAPEX Annual Consumption Custom Field API
  slug: open-alasco-custom-field-api
- collection_type: open
  name: CAPEX Annual Consumption Custom Field Definition API
  slug: open-alasco-custom-field-definition-api
- collection_type: open
  name: CAPEX Annual Consumption Documents API
  slug: open-alasco-documents-api
- collection_type: open
  name: CAPEX Annual Consumption Invoice API
  slug: open-alasco-invoice-api
- collection_type: open
  name: CAPEX Annual Consumption Invoice Document API
  slug: open-alasco-invoice-document-api
- collection_type: open
  name: CAPEX Annual Consumption Invoice Tag API
  slug: open-alasco-invoice-tag-api
- collection_type: open
  name: CAPEX Annual Consumption Measure API
  slug: open-alasco-measure-api
- collection_type: open
  name: CAPEX Annual Consumption Outright Sale API
  slug: open-alasco-outright-sale-api
- collection_type: open
  name: CAPEX Annual Consumption Project API
  slug: open-alasco-project-api
- collection_type: open
  name: CAPEX Annual Consumption Project Financials API
  slug: open-alasco-project-financials-api
- collection_type: open
  name: CAPEX Annual Consumption Property API
  slug: open-alasco-property-api
- collection_type: open
  name: CAPEX Annual Consumption Rent Unit API
  slug: open-alasco-rent-unit-api
- collection_type: open
  name: CAPEX Annual Consumption Sales Unit API
  slug: open-alasco-sales-unit-api
- collection_type: open
  name: CAPEX Annual Consumption Tenant Consumption Links API
  slug: open-alasco-tenant-consumption-links-api
- collection_type: open
  name: CAPEX Annual Consumption Tenants API
  slug: open-alasco-tenants-api
- collection_type: open
  name: CAPEX Annual Consumption Utility Data Batch Info API
  slug: open-alasco-utility-data-batch-info-api
- collection_type: open
  name: CAPEX Annual Consumption Utility Meter Readings API
  slug: open-alasco-utility-meter-readings-api
- collection_type: open
  name: CAPEX Annual Consumption Utility Meters API
  slug: open-alasco-utility-meters-api
common:
- group: build
  href: https://artifacts.apis.io/alasco/packages/alasco-packages.yml
  title: ''
  type: SDKs
  url: packages/alasco-packages.yml
- group: build
  href: https://artifacts.apis.io/alasco/packages/alasco-packages.yml
  title: ''
  type: Packages
  url: packages/alasco-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alasco.com/legal/privacy-notes
- group: company
  title: ''
  type: Newsroom
  url: https://www.alasco.com/news/interview-at-esg-factory-2024
- group: commercial
  href: https://artifacts.apis.io/alasco/finops/alasco-finops.yml
  title: ''
  type: FinOps
  url: finops/alasco-finops.yml
- group: design
  href: https://artifacts.apis.io/alasco/rules/alasco-rules.yml
  title: ''
  type: Spectral
  url: rules/alasco-rules.yml
- group: design
  href: https://artifacts.apis.io/alasco/json-ld/alasco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alasco-context.jsonld
- group: design
  href: https://artifacts.apis.io/alasco/vocabulary/alasco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alasco-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/alasco/hosts/alasco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alasco-hosts.yml
- group: other
  href: https://artifacts.apis.io/alasco/vendors/alasco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alasco-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/alasco/plans/alasco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alasco-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/alasco/capabilities/alasco-capability-edges.yml
  title: Alasco Business Capability Map
  type: CapabilityMap
  url: capabilities/alasco-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/alasco/overlays/alasco-capex-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alasco-capex-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.alasco.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.alasco.de/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.alasco.de/getstarted.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.alasco.de/getstarted.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.alasco.de/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.alasco.de/changelog.html
- group: agent
  href: https://artifacts.apis.io/alasco/mcp/alasco-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alasco-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alasco/well-known/alasco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alasco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/alasco/authentication/alasco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alasco-authentication.yml
- group: design
  href: https://artifacts.apis.io/alasco/conventions/alasco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alasco-conventions.yml
- group: design
  href: https://artifacts.apis.io/alasco/errors/alasco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alasco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alasco/lifecycle/alasco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alasco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alasco/conformance/alasco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alasco-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.alasco.com/security-trust
- group: design
  href: https://artifacts.apis.io/alasco/data-model/alasco-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alasco-data-model.yml
- group: agent
  href: https://artifacts.apis.io/alasco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/alasco/agentic-access/alasco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alasco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alasco/security/alasco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alasco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alasco/security/alasco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alasco-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.alasco.com/security-trust
- group: auth
  href: https://artifacts.apis.io/alasco/security/alasco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alasco-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/alasco/changelog/alasco-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alasco-changelog.yml
- group: company
  title: ''
  type: Blog
  url: https://www.alasco.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alasco.com/pricing/financial-management
- group: start
  title: ''
  type: SignUp
  url: https://www.alasco.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://login.alasco.de/u/login/identifier
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alasco.com/legal/general-terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.alasco.de/hc/de
- group: other
  href: https://artifacts.apis.io/alasco/compliance/alasco-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alasco-compliance.yml
coverage:
  checked: '2026-12-07'
  detail: API endpoints require authentication, returning 401 for OpenAPI spec requests.
  evidence:
  - status: 401
    url: https://api.alasco.de/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: 'Alasco is a Munich-based real-estate financial management platform for developers, asset managers, and construction teams, replacing spreadsheet-based cost control with integrated workflows across the development lifecycle. It spans three products - FinCon (financial controlling: projects, properties, contracts, invoices, change orders, cost elements, and financial reporting), CapEx (capital-expenditure planning and cost processing across assets and measures), and ESG (environmental data: buildings, utility meters, tenants, and consumption data). Alasco exposes a REST Public API that follows JSON:API principles, plus an official hosted MCP server for AI-agent integrations. It is ISO/IEC 27001 certified and serves institutional real-estate firms including Hines, JLL, and Ardian.'
finops:
- has_sources: true
  method: derived
  name: Alasco Finops
  primary_unit: ''
  service_category: ''
  slug: alasco-finops
  template: true
image: https://cdn.prod.website-files.com/656ef2eb27ad41897248f866/6a50ff4e64f5c6a6cb6d2dd5_Alasco_Logo_Full_Blue%20(1).svg
json_schemas:
- name: AnalysisResultResponse
  property_count: 4
  slug: alasco-analysis-result-response
- name: AnnualConsumptionListResponse
  property_count: 4
  slug: alasco-annual-consumption-list-response
- name: AnnualConsumptionPatchPayload
  property_count: 1
  slug: alasco-annual-consumption-patch-payload
- name: AnnualConsumptionResponse
  property_count: 4
  slug: alasco-annual-consumption-response
- name: AssetDetailsResponse
  property_count: 4
  slug: alasco-asset-details-response
- name: AssetListResponse
  property_count: 4
  slug: alasco-asset-list-response
- name: AuditLogListResponse
  property_count: 4
  slug: alasco-audit-log-list-response
- name: Body_create_change_order_document_change_orders__change_order_id__documents__post
  property_count: 2
  slug: alasco-body-create-change-order-document-change-orders-change-order-id-documents-post
- name: Body_create_contract_document_contracts__contract_id__documents__post
  property_count: 2
  slug: alasco-body-create-contract-document-contracts-contract-id-documents-post
- name: Body_create_invoice_document_invoices__invoice_id__documents__post
  property_count: 2
  slug: alasco-body-create-invoice-document-invoices-invoice-id-documents-post
- name: Body_submit_invoice_assets__id__submit_invoice__post
  property_count: 1
  slug: alasco-body-submit-invoice-assets-id-submit-invoice-post
- name: Body_submit_invoice_projects__id__submit_invoice__post
  property_count: 1
  slug: alasco-body-submit-invoice-projects-id-submit-invoice-post
- name: Body_upload_file_files__post
  property_count: 1
  slug: alasco-body-upload-file-files-post
- name: Body_upload_tax_waiver_contractors__id__upload_tax_waiver__post
  property_count: 1
  slug: alasco-body-upload-tax-waiver-contractors-id-upload-tax-waiver-post
- name: BudgetShiftListResponse
  property_count: 4
  slug: alasco-budget-shift-list-response
- name: BuildingListResponse
  property_count: 4
  slug: alasco-building-list-response
- name: BulkConsumptionIntervalPayload
  property_count: 1
  slug: alasco-bulk-consumption-interval-payload
- name: BulkConsumptionIntervalResponse
  property_count: 4
  slug: alasco-bulk-consumption-interval-response
- name: BulkPartialConsumptionIntervalResponse
  property_count: 4
  slug: alasco-bulk-partial-consumption-interval-response
- name: BulkPartialUtilityMeterImportResponse
  property_count: 4
  slug: alasco-bulk-partial-utility-meter-import-response
- name: BulkUtilityMeterReadingPayload
  property_count: 1
  slug: alasco-bulk-utility-meter-reading-payload
- name: BulkUtilityMeterReadingResponse
  property_count: 4
  slug: alasco-bulk-utility-meter-reading-response
- name: ChangeOrderDocumentListResponse
  property_count: 4
  slug: alasco-change-order-document-list-response
- name: ChangeOrderDocumentResponse
  property_count: 4
  slug: alasco-change-order-document-response
- name: ConsumptionIntervalPayload
  property_count: 1
  slug: alasco-consumption-interval-payload
- name: ConsumptionIntervalResponse
  property_count: 4
  slug: alasco-consumption-interval-response
- name: ContractDetailsResponseCapex
  property_count: 4
  slug: alasco-contract-details-response-capex
- name: ContractDocumentListResponse
  property_count: 4
  slug: alasco-contract-document-list-response
- name: ContractDocumentResponse
  property_count: 4
  slug: alasco-contract-document-response
- name: ContractListResponseCapex
  property_count: 4
  slug: alasco-contract-list-response-capex
- name: ContractListResponseFincon
  property_count: 4
  slug: alasco-contract-list-response-fincon
- name: ContractTermsResponse
  property_count: 4
  slug: alasco-contract-terms-response
- name: ContractUnitCreateRequest
  property_count: 1
  slug: alasco-contract-unit-create-request
- name: ContractUnitPatchRequest
  property_count: 1
  slug: alasco-contract-unit-patch-request
- name: CreateContractRequestCapex
  property_count: 1
  slug: alasco-create-contract-request-capex
- name: CustomDataListResponse
  property_count: 4
  slug: alasco-custom-data-list-response
- name: DocumentEventsResponse
  property_count: 4
  slug: alasco-document-events-response
- name: ExternalIdResponse
  property_count: 4
  slug: alasco-external-id-response
- name: FileGetResponse
  property_count: 4
  slug: alasco-file-get-response
- name: FileMetadataResponse
  property_count: 4
  slug: alasco-file-metadata-response
- name: FileUploadResponse
  property_count: 4
  slug: alasco-file-upload-response
- name: InvoiceDocumentListResponse
  property_count: 4
  slug: alasco-invoice-document-list-response
- name: InvoiceDocumentResponse
  property_count: 4
  slug: alasco-invoice-document-response
- name: InvoiceListResponse
  property_count: 4
  slug: alasco-invoice-list-response
- name: InvoiceResponse
  property_count: 4
  slug: alasco-invoice-response
- name: 'ListResponse[CashOutflowNodeAttributes, Literal[<ResourceType.CASH_OUTFLOW_NODE: ''CASH_OUTFLOW_NODE''>]]'
  property_count: 4
  slug: alasco-list-response-cash-outflow-node-attributes-literal-cash-outflow-node
- name: 'ListResponse[ChangeOrderAttributes, Literal[<ResourceType.CHANGE_ORDER: ''CHANGE_ORDER''>]]'
  property_count: 4
  slug: alasco-list-response-change-order-attributes-literal-change-order
- name: 'ListResponse[ContactAttributes, Literal[<ResourceType.CONTACT: ''CONTACT''>]]'
  property_count: 4
  slug: alasco-list-response-contact-attributes-literal-contact
- name: 'ListResponse[ContractFinancialsAttributes, Literal[<ResourceType.CONTRACT_FINANCIALS: ''CONTRACT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-contract-financials-attributes-literal-contract-financials
- name: 'ListResponse[ContractUnitAttributes, Literal[<ResourceType.CONTRACT_UNIT: ''CONTRACT_UNIT''>]]'
  property_count: 4
  slug: alasco-list-response-contract-unit-attributes-literal-contract-unit
- name: 'ListResponse[ContractUnitFinancialsAttributes, Literal[<ResourceType.CONTRACT_UNIT_FINANCIALS: ''CONTRACT_UNIT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-contract-unit-financials-attributes-literal-contract-unit-financials
- name: 'ListResponse[ContractingEntityAttributes, Literal[<ResourceType.CONTRACTING_ENTITY: ''CONTRACTING_ENTITY''>]]'
  property_count: 4
  slug: alasco-list-response-contracting-entity-attributes-literal-contracting-entity
- name: 'ListResponse[ContractorAttributes, Literal[<ResourceType.CONTRACTOR: ''CONTRACTOR''>]]'
  property_count: 4
  slug: alasco-list-response-contractor-attributes-literal-contractor
- name: 'ListResponse[CostElementAttributes, Literal[<ResourceType.COST_ELEMENT: ''COST_ELEMENT''>]]'
  property_count: 4
  slug: alasco-list-response-cost-element-attributes-literal-cost-element
- name: 'ListResponse[CostElementContractFinancialsAttributes, Literal[<ResourceType.COST_ELEMENT_CONTRACT_FINANCIALS: ''COST_ELEMENT_CONTRACT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-cost-element-contract-financials-attributes-literal-cost-element-contract-financials
- name: 'ListResponse[CostElementContractUnitFinancialsAttributes, Literal[<ResourceType.COST_ELEMENT_CONTRACT_UNIT_FINANCIALS: ''COST_ELEMENT_CONTRACT_UNIT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-cost-element-contract-unit-financials-attributes-literal-cost-element-contract-unit-financials
- name: 'ListResponse[CostElementFinancialsAttributes, Literal[<ResourceType.COST_ELEMENT_FINANCIALS: ''COST_ELEMENT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-cost-element-financials-attributes-literal-cost-element-financials
- name: 'ListResponse[CostElementTreeTemplateAttributes, Literal[<ResourceType.COST_ELEMENT_TREE_TEMPLATE: ''COST_ELEMENT_TREE_TEMPLATE''>]]'
  property_count: 4
  slug: alasco-list-response-cost-element-tree-template-attributes-literal-cost-element-tree-template
- name: 'ListResponse[CustomFieldAttributes, Literal[<ResourceType.CUSTOM_FIELD: ''CUSTOM_FIELD''>]]'
  property_count: 4
  slug: alasco-list-response-custom-field-attributes-literal-custom-field
- name: 'ListResponse[CustomFieldDefinitionAttributes, Literal[<ResourceType.CUSTOM_FIELD_DEFINITION: ''CUSTOM_FIELD_DEFINITION''>]]'
  property_count: 4
  slug: alasco-list-response-custom-field-definition-attributes-literal-custom-field-definition
- name: 'ListResponse[OutrightSaleAttributes, Literal[<ResourceType.OUTRIGHT_SALE_FINANCIALS: ''OUTRIGHT_SALE_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-outright-sale-attributes-literal-outright-sale-financials
- name: 'ListResponse[ProjectAttributes, Literal[<ResourceType.PROJECT: ''PROJECT''>]]'
  property_count: 4
  slug: alasco-list-response-project-attributes-literal-project
- name: 'ListResponse[ProjectFinancialsAttributes, Literal[<ResourceType.PROJECT_FINANCIALS: ''PROJECT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-project-financials-attributes-literal-project-financials
- name: 'ListResponse[PropertyAttributes, Literal[<ResourceType.PROPERTY: ''PROPERTY''>]]'
  property_count: 4
  slug: alasco-list-response-property-attributes-literal-property
- name: 'ListResponse[RentUnitAttributes, Literal[<ResourceType.RENT_UNIT_FINANCIALS: ''RENT_UNIT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-rent-unit-attributes-literal-rent-unit-financials
- name: 'ListResponse[SalesUnitAttributes, Literal[<ResourceType.SALES_UNIT_FINANCIALS: ''SALES_UNIT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-list-response-sales-unit-attributes-literal-sales-unit-financials
- name: ListResponse
  property_count: 4
  slug: alasco-list-response
- name: 'ListResponse[TagAttributes, Literal[<ResourceType.TAG: ''TAG''>]]'
  property_count: 4
  slug: alasco-list-response-tag-attributes-literal-tag
- name: MeasureDetailResponse
  property_count: 4
  slug: alasco-measure-detail-response
- name: PaymentListResponse
  property_count: 4
  slug: alasco-payment-list-response
- name: PaymentResponse
  property_count: 4
  slug: alasco-payment-response
- name: 'Request[ContactCreateAttributes, Literal[<ResourceType.CONTACT: ''CONTACT''>]]'
  property_count: 1
  slug: alasco-request-contact-create-attributes-literal-contact
- name: 'Request[ContactUpdateAttributes, Literal[<ResourceType.CONTACT: ''CONTACT''>]]'
  property_count: 1
  slug: alasco-request-contact-update-attributes-literal-contact
- name: 'Request[ContractingEntityCreateAttributes, Literal[<ResourceType.CONTRACTING_ENTITY: ''CONTRACTING_ENTITY''>]]'
  property_count: 1
  slug: alasco-request-contracting-entity-create-attributes-literal-contracting-entity
- name: 'Request[ContractingEntityUpdateAttributes, Literal[<ResourceType.CONTRACTING_ENTITY: ''CONTRACTING_ENTITY''>]]'
  property_count: 1
  slug: alasco-request-contracting-entity-update-attributes-literal-contracting-entity
- name: 'Request[ContractorCreateAttributes, Literal[<ResourceType.CONTRACTOR: ''CONTRACTOR''>]]'
  property_count: 1
  slug: alasco-request-contractor-create-attributes-literal-contractor
- name: 'Request[ContractorUpdateAttributes, Literal[<ResourceType.CONTRACTOR: ''CONTRACTOR''>]]'
  property_count: 1
  slug: alasco-request-contractor-update-attributes-literal-contractor
- name: 'Request[ProjectCreateAttributes, Literal[<ResourceType.PROJECT: ''PROJECT''>]]'
  property_count: 1
  slug: alasco-request-project-create-attributes-literal-project
- name: 'Request[ProjectUpdateAttributes, Literal[<ResourceType.PROJECT: ''PROJECT''>]]'
  property_count: 1
  slug: alasco-request-project-update-attributes-literal-project
- name: 'Request[PropertyCreateAttributes, Literal[<ResourceType.PROPERTY: ''PROPERTY''>]]'
  property_count: 1
  slug: alasco-request-property-create-attributes-literal-property
- name: 'Request[PropertyUpdateAttributes, Literal[<ResourceType.PROPERTY: ''PROPERTY''>]]'
  property_count: 1
  slug: alasco-request-property-update-attributes-literal-property
- name: 'Request[TagAssignAttributes, Literal[<ResourceType.TAG: ''TAG''>]]'
  property_count: 1
  slug: alasco-request-tag-assign-attributes-literal-tag
- name: 'Request[TagCreateAttributes, Literal[<ResourceType.TAG: ''TAG''>]]'
  property_count: 1
  slug: alasco-request-tag-create-attributes-literal-tag
- name: 'Request[TagUpdateAttributes, Literal[<ResourceType.TAG: ''TAG''>]]'
  property_count: 1
  slug: alasco-request-tag-update-attributes-literal-tag
- name: 'Response[ChangeOrderAttributes, Literal[<ResourceType.CHANGE_ORDER: ''CHANGE_ORDER''>]]'
  property_count: 4
  slug: alasco-response-change-order-attributes-literal-change-order
- name: 'Response[ContactAttributes, Literal[<ResourceType.CONTACT: ''CONTACT''>]]'
  property_count: 4
  slug: alasco-response-contact-attributes-literal-contact
- name: 'Response[ContractUnitAttributes, Literal[<ResourceType.CONTRACT_UNIT: ''CONTRACT_UNIT''>]]'
  property_count: 4
  slug: alasco-response-contract-unit-attributes-literal-contract-unit
- name: 'Response[ContractingEntityAttributes, Literal[<ResourceType.CONTRACTING_ENTITY: ''CONTRACTING_ENTITY''>]]'
  property_count: 4
  slug: alasco-response-contracting-entity-attributes-literal-contracting-entity
- name: 'Response[ContractorAttributes, Literal[<ResourceType.CONTRACTOR: ''CONTRACTOR''>]]'
  property_count: 4
  slug: alasco-response-contractor-attributes-literal-contractor
- name: 'Response[CostElementAttributes, Literal[<ResourceType.COST_ELEMENT: ''COST_ELEMENT''>]]'
  property_count: 4
  slug: alasco-response-cost-element-attributes-literal-cost-element
- name: 'Response[CostElementTreeTemplateAttributes, Literal[<ResourceType.COST_ELEMENT_TREE_TEMPLATE: ''COST_ELEMENT_TREE_TEMPLATE''>]]'
  property_count: 4
  slug: alasco-response-cost-element-tree-template-attributes-literal-cost-element-tree-template
- name: 'Response[OutrightSaleAttributes, Literal[<ResourceType.OUTRIGHT_SALE_FINANCIALS: ''OUTRIGHT_SALE_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-response-outright-sale-attributes-literal-outright-sale-financials
- name: 'Response[ProjectAttributes, Literal[<ResourceType.PROJECT: ''PROJECT''>]]'
  property_count: 4
  slug: alasco-response-project-attributes-literal-project
- name: 'Response[PropertyAttributes, Literal[<ResourceType.PROPERTY: ''PROPERTY''>]]'
  property_count: 4
  slug: alasco-response-property-attributes-literal-property
- name: 'Response[RentUnitAttributes, Literal[<ResourceType.RENT_UNIT_FINANCIALS: ''RENT_UNIT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-response-rent-unit-attributes-literal-rent-unit-financials
- name: 'Response[SalesUnitAttributes, Literal[<ResourceType.SALES_UNIT_FINANCIALS: ''SALES_UNIT_FINANCIALS''>]]'
  property_count: 4
  slug: alasco-response-sales-unit-attributes-literal-sales-unit-financials
- name: 'Response[TagAttributes, Literal[<ResourceType.TAG: ''TAG''>]]'
  property_count: 4
  slug: alasco-response-tag-attributes-literal-tag
- name: TaxWaiverDocumentCreatedResponse
  property_count: 4
  slug: alasco-tax-waiver-document-created-response
- name: TenantAttachmentPayload
  property_count: 1
  slug: alasco-tenant-attachment-payload
- name: TenantAttachmentResponse
  property_count: 4
  slug: alasco-tenant-attachment-response
- name: TenantConsumptionLinkPayload
  property_count: 1
  slug: alasco-tenant-consumption-link-payload
- name: TenantConsumptionLinkResponse
  property_count: 4
  slug: alasco-tenant-consumption-link-response
- name: TenantPayload
  property_count: 1
  slug: alasco-tenant-payload
- name: TenantResponse
  property_count: 4
  slug: alasco-tenant-response
- name: UpdateContractRequest
  property_count: 1
  slug: alasco-update-contract-request
- name: UpdateNewInvoiceDetailsRequest
  property_count: 1
  slug: alasco-update-new-invoice-details-request
- name: UpdatePaidInvoiceRequest
  property_count: 1
  slug: alasco-update-paid-invoice-request
- name: UpdatePaymentRequest
  property_count: 1
  slug: alasco-update-payment-request
- name: UserAuditLogListResponse
  property_count: 4
  slug: alasco-user-audit-log-list-response
- name: UtilityDataBatchInfoPayload
  property_count: 1
  slug: alasco-utility-data-batch-info-payload
- name: UtilityDataBatchInfoResponse
  property_count: 4
  slug: alasco-utility-data-batch-info-response
- name: UtilityMeterImportBulkPayload
  property_count: 1
  slug: alasco-utility-meter-import-bulk-payload
- name: UtilityMeterImportPayload
  property_count: 1
  slug: alasco-utility-meter-import-payload
- name: UtilityMeterImportResponse
  property_count: 4
  slug: alasco-utility-meter-import-response
- name: UtilityMeterListResponse
  property_count: 4
  slug: alasco-utility-meter-list-response
- name: UtilityMeterReadingPayload
  property_count: 1
  slug: alasco-utility-meter-reading-payload
- name: UtilityMeterReadingResponse
  property_count: 4
  slug: alasco-utility-meter-reading-response
- name: UtilityMeterReadingWithExternalIdPayload
  property_count: 1
  slug: alasco-utility-meter-reading-with-external-id-payload
- name: UtilityMeterResponse
  property_count: 4
  slug: alasco-utility-meter-response
jsonld:
- class_count: 120
  name: Alasco Context
  property_count: 153
  slug: alasco-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.alasco.de over HTTP.
  name: Alasco MCP Server
  slug: alasco
modified: '2026-07-17'
name: Alasco
nav: Providers
network: true
overview: 'Alasco publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Annual Consumption API, Asset API, Audit Log API, and 38 more. Tagged areas include Company, Ai Enterprise Software, Real Estate, Construction, and PropTech.


  The Alasco catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alasco''s developer surface includes documentation, getting-started guide, API reference, changelog, authentication, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Alasco Plans Pricing
  plan_count: 3
  slug: alasco-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Alasco API Rules
  rule_count: 58
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 15
  slug: alasco-rules
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 60.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.81
  coverage:
    artifact_dirs: 40
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 73.2
    developer_ergonomics: 69.1
    discoverability: 81.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 66.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/alasco/alasco-2026-07-25T195534.png
security:
- kind: authentication
  name: Alasco Authentication
  slug: alasco-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Alasco Domain Security
  slug: alasco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alasco Vulnerability Disclosure
  slug: alasco-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Alasco Trust Center
  slug: alasco-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: record-and-pay-an-invoice-against-a-contract-fincon
  slug: alasco-process-invoice
  url: https://artifacts.apis.io/alasco/skills/alasco-process-invoice.md
- name: pull-project-and-cost-element-financial-reporting-fincon
  slug: alasco-pull-cost-reporting
  url: https://artifacts.apis.io/alasco/skills/alasco-pull-cost-reporting.md
- name: set-up-a-project-property-and-contract-fincon
  slug: alasco-setup-project-and-contract
  url: https://artifacts.apis.io/alasco/skills/alasco-setup-project-and-contract.md
- name: submit-esg-utility-meters-and-consumption-data
  slug: alasco-submit-esg-consumption
  url: https://artifacts.apis.io/alasco/skills/alasco-submit-esg-consumption.md
slug: alasco
tags:
- Company
- Ai Enterprise Software
- Real Estate
- Construction
- PropTech
- Financial Management
- Cost Management
- Capital Expenditure
- ESG
- Sustainability
website: https://www.alasco.com
---
