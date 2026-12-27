---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 967
  human_in_the_loop: 65
  name: Oracle Transportation Management Agentic Access
  operation_count: 1561
  slug: oracle-transportation-management-agentic-access
  summary_line: 1561 operations · 967 acting · 65 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{host}/GC3/glog.integration.servlet.WMServlet/otm/rest/v1
  baseurl_source: declared
  description: Carrier master data
  name: Oracle Transportation Management Carriers API
  slug: oracle-transportation-management-carriers-api
- baseURL: https://{host}/GC3/glog.integration.servlet.WMServlet/otm/rest/v1
  baseurl_source: declared
  description: Location master data
  name: Oracle Transportation Management Locations API
  slug: oracle-transportation-management-locations-api
- baseURL: https://{host}/GC3/glog.integration.servlet.WMServlet/otm/rest/v1
  baseurl_source: declared
  description: Rate records and freight costs
  name: Oracle Transportation Management Rates API
  slug: oracle-transportation-management-rates-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Actions/Business Actions/Order Releases category.
  name: Oracle Transportation Management Actions/Business Actions/Order Releases API
  slug: oracle-transportation-management-actions-business-actions-order-releases-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Actions/Business Actions/Shipments category.
  name: Oracle Transportation Management Actions/Business Actions/Shipments API
  slug: oracle-transportation-management-actions-business-actions-shipments-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Actions/Business Actions/Tenders category.
  name: Oracle Transportation Management Actions/Business Actions/Tenders API
  slug: oracle-transportation-management-actions-business-actions-tenders-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Actions/Utility Actions category.
  name: Oracle Transportation Management Actions/Utility Actions API
  slug: oracle-transportation-management-actions-utility-actions-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Batch Processing/Transmission Reports/Logs/Details category.
  name: Oracle Transportation Management Batch Processing/Transmission Reports/Logs/Details API
  slug: oracle-transportation-management-batch-processing-transmission-reports-logs-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Batch Processing/Transmission Reports/Transactions category.
  name: Oracle Transportation Management Batch Processing/Transmission Reports/Transactions API
  slug: oracle-transportation-management-batch-processing-transmission-reports-transactions-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Bills/Allocations category.
  name: Oracle Transportation Management Business Objects/Bills/Allocations API
  slug: oracle-transportation-management-business-objects-bills-allocations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Bills/Line Items/Vouchers category.
  name: Oracle Transportation Management Business Objects/Bills/Line Items/Vouchers API
  slug: oracle-transportation-management-business-objects-bills-line-items-vouchers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Bills/Summaries category.
  name: Oracle Transportation Management Business Objects/Bills/Summaries API
  slug: oracle-transportation-management-business-objects-bills-summaries-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Calendars/Details category.
  name: Oracle Transportation Management Business Objects/Calendars/Details API
  slug: oracle-transportation-management-business-objects-calendars-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Campaigns/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Campaigns/Involved Parties API
  slug: oracle-transportation-management-business-objects-campaigns-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Campaigns/Lines/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Campaigns/Lines/Involved Parties API
  slug: oracle-transportation-management-business-objects-campaigns-lines-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Campaigns/Lines/Required Documents/Texts category.
  name: Oracle Transportation Management Business Objects/Campaigns/Lines/Required Documents/Texts API
  slug: oracle-transportation-management-business-objects-campaigns-lines-required-documents-texts-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Campaigns/Remarks category.
  name: Oracle Transportation Management Business Objects/Campaigns/Remarks API
  slug: oracle-transportation-management-business-objects-campaigns-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Consols/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Consols/Reference Numbers API
  slug: oracle-transportation-management-business-objects-consols-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Consols/Remarks category.
  name: Oracle Transportation Management Business Objects/Consols/Remarks API
  slug: oracle-transportation-management-business-objects-consols-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Contacts/Communication Methods category.
  name: Oracle Transportation Management Business Objects/Contacts/Communication Methods API
  slug: oracle-transportation-management-business-objects-contacts-communication-methods-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Corporations category.
  name: Oracle Transportation Management Business Objects/Corporations API
  slug: oracle-transportation-management-business-objects-corporations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Involved Locations category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Involved Locations API
  slug: oracle-transportation-management-business-objects-customs-declarations-involved-locations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Control Screens category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Control Screens API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-control-screens-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Licenses/Trade Licenses category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Licenses/Trade Licenses API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-licenses-trade-licenses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Other Controls category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Other Controls API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-other-controls-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Quantities category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Quantities API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-quantities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Reference Numbers API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Required Classifications category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Required Classifications API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-required-classifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Required Document Links category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Required Document Links API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-required-document-links-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Sanctions category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Sanctions API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-sanctions-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Lines/Values/Value Details category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Lines/Values/Value Details API
  slug: oracle-transportation-management-business-objects-customs-declarations-lines-values-value-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Documents category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Documents API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-documents-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Involved Locations category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Involved Locations API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-involved-locations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines/Line Codes category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines/Line Codes API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-line-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines/Notes category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines/Notes API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-notes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines/Other Controls category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines/Other Controls API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-other-controls-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines/Percentage Values category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines/Percentage Values API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-percentage-values-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines/Refnums category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines/Refnums API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-refnums-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines/Report Quantities category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines/Report Quantities API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-report-quantities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines/Reqd Classifications category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines/Reqd Classifications API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-reqd-classifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Lines/Statuses category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Lines/Statuses API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-lines-statuses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations No Trade Licenses/Ports category.
  name: Oracle Transportation Management Business Objects/Customs Declarations No Trade Licenses/Ports API
  slug: oracle-transportation-management-business-objects-customs-declarations-no-trade-licenses-ports-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Customs Declarations/Transaction Values category.
  name: Oracle Transportation Management Business Objects/Customs Declarations/Transaction Values API
  slug: oracle-transportation-management-business-objects-customs-declarations-transaction-values-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Damage Claims/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Damage Claims/Involved Parties API
  slug: oracle-transportation-management-business-objects-damage-claims-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Damage Claims/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Damage Claims/Reference Numbers API
  slug: oracle-transportation-management-business-objects-damage-claims-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Damage Claims/Statuses category.
  name: Oracle Transportation Management Business Objects/Damage Claims/Statuses API
  slug: oracle-transportation-management-business-objects-damage-claims-statuses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Drivers/Assignments category.
  name: Oracle Transportation Management Business Objects/Drivers/Assignments API
  slug: oracle-transportation-management-business-objects-drivers-assignments-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Drivers/Remarks category.
  name: Oracle Transportation Management Business Objects/Drivers/Remarks API
  slug: oracle-transportation-management-business-objects-drivers-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Emission Activities category.
  name: Oracle Transportation Management Business Objects/Emission Activities API
  slug: oracle-transportation-management-business-objects-emission-activities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Equipment category.
  name: Oracle Transportation Management Business Objects/Equipment API
  slug: oracle-transportation-management-business-objects-equipment-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Equipment Groups/Axle Loading Weights category.
  name: Oracle Transportation Management Business Objects/Equipment Groups/Axle Loading Weights API
  slug: oracle-transportation-management-business-objects-equipment-groups-axle-loading-weights-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Equipment Groups/Compartments category.
  name: Oracle Transportation Management Business Objects/Equipment Groups/Compartments API
  slug: oracle-transportation-management-business-objects-equipment-groups-compartments-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Equipment Groups/Compartments/Packaged Items category.
  name: Oracle Transportation Management Business Objects/Equipment Groups/Compartments/Packaged Items API
  slug: oracle-transportation-management-business-objects-equipment-groups-compartments-packaged-items-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Equipment/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Equipment/Reference Numbers API
  slug: oracle-transportation-management-business-objects-equipment-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Equipment Types/Remarks category.
  name: Oracle Transportation Management Business Objects/Equipment Types/Remarks API
  slug: oracle-transportation-management-business-objects-equipment-types-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Exchange Rates category.
  name: Oracle Transportation Management Business Objects/Exchange Rates API
  slug: oracle-transportation-management-business-objects-exchange-rates-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Exchange Rates/Exchange Rate by Dates/Currency Exchange Rates category.
  name: Oracle Transportation Management Business Objects/Exchange Rates/Exchange Rate by Dates/Currency Exchange Rates API
  slug: oracle-transportation-management-business-objects-exchange-rates-exchange-rate-by-dates-currency-exchange-rates-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Invoices/Involved Parties API
  slug: oracle-transportation-management-business-objects-invoices-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Line Items category.
  name: Oracle Transportation Management Business Objects/Invoices/Line Items API
  slug: oracle-transportation-management-business-objects-invoices-line-items-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Line Items/Cost References category.
  name: Oracle Transportation Management Business Objects/Invoices/Line Items/Cost References API
  slug: oracle-transportation-management-business-objects-invoices-line-items-cost-references-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Line Items/VATs category.
  name: Oracle Transportation Management Business Objects/Invoices/Line Items/VATs API
  slug: oracle-transportation-management-business-objects-invoices-line-items-vats-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Line Items/Vouchers category.
  name: Oracle Transportation Management Business Objects/Invoices/Line Items/Vouchers API
  slug: oracle-transportation-management-business-objects-invoices-line-items-vouchers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Ports category.
  name: Oracle Transportation Management Business Objects/Invoices/Ports API
  slug: oracle-transportation-management-business-objects-invoices-ports-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Invoices/Reference Numbers API
  slug: oracle-transportation-management-business-objects-invoices-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Remarks category.
  name: Oracle Transportation Management Business Objects/Invoices/Remarks API
  slug: oracle-transportation-management-business-objects-invoices-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Stops/Seals category.
  name: Oracle Transportation Management Business Objects/Invoices/Stops/Seals API
  slug: oracle-transportation-management-business-objects-invoices-stops-seals-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Invoices/Texts category.
  name: Oracle Transportation Management Business Objects/Invoices/Texts API
  slug: oracle-transportation-management-business-objects-invoices-texts-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Item Structures category.
  name: Oracle Transportation Management Business Objects/Item Structures API
  slug: oracle-transportation-management-business-objects-item-structures-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Item Structures/Values category.
  name: Oracle Transportation Management Business Objects/Item Structures/Values API
  slug: oracle-transportation-management-business-objects-item-structures-values-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/BOMs category.
  name: Oracle Transportation Management Business Objects/Items/BOMs API
  slug: oracle-transportation-management-business-objects-items-boms-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Classifications/Code Attributes category.
  name: Oracle Transportation Management Business Objects/Items/Classifications/Code Attributes API
  slug: oracle-transportation-management-business-objects-items-classifications-code-attributes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Descriptions category.
  name: Oracle Transportation Management Business Objects/Items/Descriptions API
  slug: oracle-transportation-management-business-objects-items-descriptions-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Item Origins/Origin Qualifications category.
  name: Oracle Transportation Management Business Objects/Items/Item Origins/Origin Qualifications API
  slug: oracle-transportation-management-business-objects-items-item-origins-origin-qualifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Item Origins/Origin Qualifications/Remarks category.
  name: Oracle Transportation Management Business Objects/Items/Item Origins/Origin Qualifications/Remarks API
  slug: oracle-transportation-management-business-objects-items-item-origins-origin-qualifications-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Item Origins/Origin Qualifications/Standard Documents/Documents category.
  name: Oracle Transportation Management Business Objects/Items/Item Origins/Origin Qualifications/Standard Documents/Documents API
  slug: oracle-transportation-management-business-objects-items-item-origins-origin-qualifications-standard-documents-documents-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Item Value Sets/Item Values category.
  name: Oracle Transportation Management Business Objects/Items/Item Value Sets/Item Values API
  slug: oracle-transportation-management-business-objects-items-item-value-sets-item-values-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Packaged Items/Package Reference Units category.
  name: Oracle Transportation Management Business Objects/Items/Packaged Items/Package Reference Units API
  slug: oracle-transportation-management-business-objects-items-packaged-items-package-reference-units-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Required Document Reviewers category.
  name: Oracle Transportation Management Business Objects/Items/Required Document Reviewers API
  slug: oracle-transportation-management-business-objects-items-required-document-reviewers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Required Document Subscribers category.
  name: Oracle Transportation Management Business Objects/Items/Required Document Subscribers API
  slug: oracle-transportation-management-business-objects-items-required-document-subscribers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Required Document Texts category.
  name: Oracle Transportation Management Business Objects/Items/Required Document Texts API
  slug: oracle-transportation-management-business-objects-items-required-document-texts-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Special Services category.
  name: Oracle Transportation Management Business Objects/Items/Special Services API
  slug: oracle-transportation-management-business-objects-items-special-services-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items/Statuses category.
  name: Oracle Transportation Management Business Objects/Items/Statuses API
  slug: oracle-transportation-management-business-objects-items-statuses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Boms category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Boms API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-boms-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Classifications category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Classifications API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-classifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Classifications/Code Attributes category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Classifications/Code Attributes API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-classifications-code-attributes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Classifications/Remarks category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Classifications/Remarks API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-classifications-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Documents category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Documents API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-documents-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Item Origins category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Item Origins API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-item-origins-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Item Origins/Qualifications category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Item Origins/Qualifications API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-item-origins-qualifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Item Origins/Qualifications/Reqdocs/Docs/Reviewers category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Item Origins/Qualifications/Reqdocs/Docs/Reviewers API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-item-origins-qualifications-reqdocs-docs-reviewers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Packaged Items/Equipment Ref Units category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Packaged Items/Equipment Ref Units API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-packaged-items-equipment-ref-units-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Relationships category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Relationships API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-relationships-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Items With Prod Class Code Gid/Reqdoc Texts category.
  name: Oracle Transportation Management Business Objects/Items With Prod Class Code Gid/Reqdoc Texts API
  slug: oracle-transportation-management-business-objects-items-with-prod-class-code-gid-reqdoc-texts-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Itineraries/Legs category.
  name: Oracle Transportation Management Business Objects/Itineraries/Legs API
  slug: oracle-transportation-management-business-objects-itineraries-legs-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Lnm Shipments category.
  name: Oracle Transportation Management Business Objects/Lnm Shipments API
  slug: oracle-transportation-management-business-objects-lnm-shipments-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Locations category.
  name: Oracle Transportation Management Business Objects/Locations API
  slug: oracle-transportation-management-business-objects-locations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Locations/Contacts category.
  name: Oracle Transportation Management Business Objects/Locations/Contacts API
  slug: oracle-transportation-management-business-objects-locations-contacts-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Locations/Role Profiles category.
  name: Oracle Transportation Management Business Objects/Locations/Role Profiles API
  slug: oracle-transportation-management-business-objects-locations-role-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Locations/Role Profiles/Transport Handling Unit Capacities/Packaging Reference Unit Capacities category.
  name: Oracle Transportation Management Business Objects/Locations/Role Profiles/Transport Handling Unit Capacities/Packaging Reference Unit Capacities API
  slug: oracle-transportation-management-business-objects-locations-role-profiles-transport-handling-unit-capacities-packaging-reference-unit-capacities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Order Bases/Involved Parties API
  slug: oracle-transportation-management-business-objects-order-bases-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Lines/Allocations category.
  name: Oracle Transportation Management Business Objects/Order Bases/Lines/Allocations API
  slug: oracle-transportation-management-business-objects-order-bases-lines-allocations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Lines/Attributes category.
  name: Oracle Transportation Management Business Objects/Order Bases/Lines/Attributes API
  slug: oracle-transportation-management-business-objects-order-bases-lines-attributes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Lines/Equipment Reference Units category.
  name: Oracle Transportation Management Business Objects/Order Bases/Lines/Equipment Reference Units API
  slug: oracle-transportation-management-business-objects-order-bases-lines-equipment-reference-units-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Lines/Package Reference Units category.
  name: Oracle Transportation Management Business Objects/Order Bases/Lines/Package Reference Units API
  slug: oracle-transportation-management-business-objects-order-bases-lines-package-reference-units-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Ship Units/Accessorials category.
  name: Oracle Transportation Management Business Objects/Order Bases/Ship Units/Accessorials API
  slug: oracle-transportation-management-business-objects-order-bases-ship-units-accessorials-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Ship Units/Contents category.
  name: Oracle Transportation Management Business Objects/Order Bases/Ship Units/Contents API
  slug: oracle-transportation-management-business-objects-order-bases-ship-units-contents-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Ship Units/Contents/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Order Bases/Ship Units/Contents/Reference Numbers API
  slug: oracle-transportation-management-business-objects-order-bases-ship-units-contents-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Ship Units/Release Instructions/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Order Bases/Ship Units/Release Instructions/Reference Numbers API
  slug: oracle-transportation-management-business-objects-order-bases-ship-units-release-instructions-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Ship Units/Release Instructions/Remarks category.
  name: Oracle Transportation Management Business Objects/Order Bases/Ship Units/Release Instructions/Remarks API
  slug: oracle-transportation-management-business-objects-order-bases-ship-units-release-instructions-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Ship Units/Statuses category.
  name: Oracle Transportation Management Business Objects/Order Bases/Ship Units/Statuses API
  slug: oracle-transportation-management-business-objects-order-bases-ship-units-statuses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Bases/Special Services category.
  name: Oracle Transportation Management Business Objects/Order Bases/Special Services API
  slug: oracle-transportation-management-business-objects-order-bases-special-services-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Movements/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Order Movements/Involved Parties API
  slug: oracle-transportation-management-business-objects-order-movements-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Movements/S Ship Units category.
  name: Oracle Transportation Management Business Objects/Order Movements/S Ship Units API
  slug: oracle-transportation-management-business-objects-order-movements-s-ship-units-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Movements/S Ship Units/Seals category.
  name: Oracle Transportation Management Business Objects/Order Movements/S Ship Units/Seals API
  slug: oracle-transportation-management-business-objects-order-movements-s-ship-units-seals-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Release Lines/Allocations/Allocation Bases category.
  name: Oracle Transportation Management Business Objects/Order Release Lines/Allocations/Allocation Bases API
  slug: oracle-transportation-management-business-objects-order-release-lines-allocations-allocation-bases-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Release Lines/Allocations/Allocation Details category.
  name: Oracle Transportation Management Business Objects/Order Release Lines/Allocations/Allocation Details API
  slug: oracle-transportation-management-business-objects-order-release-lines-allocations-allocation-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Release Lines/Allocations category.
  name: Oracle Transportation Management Business Objects/Order Release Lines/Allocations API
  slug: oracle-transportation-management-business-objects-order-release-lines-allocations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Release Lines category.
  name: Oracle Transportation Management Business Objects/Order Release Lines API
  slug: oracle-transportation-management-business-objects-order-release-lines-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Release Lines/Remarks category.
  name: Oracle Transportation Management Business Objects/Order Release Lines/Remarks API
  slug: oracle-transportation-management-business-objects-order-release-lines-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Releases/Accruals category.
  name: Oracle Transportation Management Business Objects/Order Releases/Accruals API
  slug: oracle-transportation-management-business-objects-order-releases-accruals-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Releases/Allocations/Allocation Bases category.
  name: Oracle Transportation Management Business Objects/Order Releases/Allocations/Allocation Bases API
  slug: oracle-transportation-management-business-objects-order-releases-allocations-allocation-bases-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Releases/Equipment/Seals category.
  name: Oracle Transportation Management Business Objects/Order Releases/Equipment/Seals API
  slug: oracle-transportation-management-business-objects-order-releases-equipment-seals-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Releases/Lines/Allocations/Allocation Bases category.
  name: Oracle Transportation Management Business Objects/Order Releases/Lines/Allocations/Allocation Bases API
  slug: oracle-transportation-management-business-objects-order-releases-lines-allocations-allocation-bases-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Releases/Lines/Allocations/Allocation Details category.
  name: Oracle Transportation Management Business Objects/Order Releases/Lines/Allocations/Allocation Details API
  slug: oracle-transportation-management-business-objects-order-releases-lines-allocations-allocation-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Releases/Services category.
  name: Oracle Transportation Management Business Objects/Order Releases/Services API
  slug: oracle-transportation-management-business-objects-order-releases-services-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Releases/Ship Units/Loading Splits category.
  name: Oracle Transportation Management Business Objects/Order Releases/Ship Units/Loading Splits API
  slug: oracle-transportation-management-business-objects-order-releases-ship-units-loading-splits-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Order Releases/Stops category.
  name: Oracle Transportation Management Business Objects/Order Releases/Stops API
  slug: oracle-transportation-management-business-objects-order-releases-stops-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Packaged Items/Accessorials/Remarks category.
  name: Oracle Transportation Management Business Objects/Packaged Items/Accessorials/Remarks API
  slug: oracle-transportation-management-business-objects-packaged-items-accessorials-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Packaged Items/Package Reference Units category.
  name: Oracle Transportation Management Business Objects/Packaged Items/Package Reference Units API
  slug: oracle-transportation-management-business-objects-packaged-items-package-reference-units-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Partner Items/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Partner Items/Reference Numbers API
  slug: oracle-transportation-management-business-objects-partner-items-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Quotes/Statuses category.
  name: Oracle Transportation Management Business Objects/Quotes/Statuses API
  slug: oracle-transportation-management-business-objects-quotes-statuses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Quotes/Texts category.
  name: Oracle Transportation Management Business Objects/Quotes/Texts API
  slug: oracle-transportation-management-business-objects-quotes-texts-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Rate Offerings category.
  name: Oracle Transportation Management Business Objects/Rate Offerings API
  slug: oracle-transportation-management-business-objects-rate-offerings-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Rate Records/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Rate Records/Reference Numbers API
  slug: oracle-transportation-management-business-objects-rate-records-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Rate Records/Remarks category.
  name: Oracle Transportation Management Business Objects/Rate Records/Remarks API
  slug: oracle-transportation-management-business-objects-rate-records-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Allocations/Order Release Allocations category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Allocations/Order Release Allocations API
  slug: oracle-transportation-management-business-objects-sell-shipments-allocations-order-release-allocations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Container Groups category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Container Groups API
  slug: oracle-transportation-management-business-objects-sell-shipments-container-groups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Container Groups/Details category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Container Groups/Details API
  slug: oracle-transportation-management-business-objects-sell-shipments-container-groups-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Costs category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Costs API
  slug: oracle-transportation-management-business-objects-sell-shipments-costs-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Informational Costs category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Informational Costs API
  slug: oracle-transportation-management-business-objects-sell-shipments-informational-costs-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Informational Costs/Remarks category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Informational Costs/Remarks API
  slug: oracle-transportation-management-business-objects-sell-shipments-informational-costs-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Required Documents category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Required Documents API
  slug: oracle-transportation-management-business-objects-sell-shipments-required-documents-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Required Documents/Texts category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Required Documents/Texts API
  slug: oracle-transportation-management-business-objects-sell-shipments-required-documents-texts-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Shipment Equipment category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Shipment Equipment API
  slug: oracle-transportation-management-business-objects-sell-shipments-shipment-equipment-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Stops/Details/Shipment Ship Units/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Stops/Details/Shipment Ship Units/Reference Numbers API
  slug: oracle-transportation-management-business-objects-sell-shipments-stops-details-shipment-ship-units-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Stops/Details/Shipment Ship Units/Special Services category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Stops/Details/Shipment Ship Units/Special Services API
  slug: oracle-transportation-management-business-objects-sell-shipments-stops-details-shipment-ship-units-special-services-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Sell Shipments/Stops/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Sell Shipments/Stops/Involved Parties API
  slug: oracle-transportation-management-business-objects-sell-shipments-stops-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment Equipment/Seals category.
  name: Oracle Transportation Management Business Objects/Shipment Equipment/Seals API
  slug: oracle-transportation-management-business-objects-shipment-equipment-seals-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment Groups/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Shipment Groups/Reference Numbers API
  slug: oracle-transportation-management-business-objects-shipment-groups-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment No S S Us/Accessorials/Remarks category.
  name: Oracle Transportation Management Business Objects/Shipment No S S Us/Accessorials/Remarks API
  slug: oracle-transportation-management-business-objects-shipment-no-s-s-us-accessorials-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment No S S Us/Reqdocs/Docs/Reviews category.
  name: Oracle Transportation Management Business Objects/Shipment No S S Us/Reqdocs/Docs/Reviews API
  slug: oracle-transportation-management-business-objects-shipment-no-s-s-us-reqdocs-docs-reviews-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment No S S Us/Stops/Debriefs category.
  name: Oracle Transportation Management Business Objects/Shipment No S S Us/Stops/Debriefs API
  slug: oracle-transportation-management-business-objects-shipment-no-s-s-us-stops-debriefs-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment No S S Us/Stops/Details/S Ship Units/Accessorials category.
  name: Oracle Transportation Management Business Objects/Shipment No S S Us/Stops/Details/S Ship Units/Accessorials API
  slug: oracle-transportation-management-business-objects-shipment-no-s-s-us-stops-details-s-ship-units-accessorials-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment No S S Us/Stops/Details/S Ship Units/S Equipments category.
  name: Oracle Transportation Management Business Objects/Shipment No S S Us/Stops/Details/S Ship Units/S Equipments API
  slug: oracle-transportation-management-business-objects-shipment-no-s-s-us-stops-details-s-ship-units-s-equipments-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment No S S Us/Stops/Details/S Ship Units/Seals category.
  name: Oracle Transportation Management Business Objects/Shipment No S S Us/Stops/Details/S Ship Units/Seals API
  slug: oracle-transportation-management-business-objects-shipment-no-s-s-us-stops-details-s-ship-units-seals-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment No S S Us/Stops/Remarks category.
  name: Oracle Transportation Management Business Objects/Shipment No S S Us/Stops/Remarks API
  slug: oracle-transportation-management-business-objects-shipment-no-s-s-us-stops-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment Ship Units/Equipment category.
  name: Oracle Transportation Management Business Objects/Shipment Ship Units/Equipment API
  slug: oracle-transportation-management-business-objects-shipment-ship-units-equipment-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipment Ship Units/Pieces category.
  name: Oracle Transportation Management Business Objects/Shipment Ship Units/Pieces API
  slug: oracle-transportation-management-business-objects-shipment-ship-units-pieces-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/Allocations category.
  name: Oracle Transportation Management Business Objects/Shipments/Allocations API
  slug: oracle-transportation-management-business-objects-shipments-allocations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Shipments/Involved Parties API
  slug: oracle-transportation-management-business-objects-shipments-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/S Ship Units/Lines/Accessorials category.
  name: Oracle Transportation Management Business Objects/Shipments/S Ship Units/Lines/Accessorials API
  slug: oracle-transportation-management-business-objects-shipments-s-ship-units-lines-accessorials-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/S Ship Units/Remarks category.
  name: Oracle Transportation Management Business Objects/Shipments/S Ship Units/Remarks API
  slug: oracle-transportation-management-business-objects-shipments-s-ship-units-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/Shipment Equipment category.
  name: Oracle Transportation Management Business Objects/Shipments/Shipment Equipment API
  slug: oracle-transportation-management-business-objects-shipments-shipment-equipment-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/Special Services category.
  name: Oracle Transportation Management Business Objects/Shipments/Special Services API
  slug: oracle-transportation-management-business-objects-shipments-special-services-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/Special Services/Remarks category.
  name: Oracle Transportation Management Business Objects/Shipments/Special Services/Remarks API
  slug: oracle-transportation-management-business-objects-shipments-special-services-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/Stops/Details category.
  name: Oracle Transportation Management Business Objects/Shipments/Stops/Details API
  slug: oracle-transportation-management-business-objects-shipments-stops-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/Stops/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Shipments/Stops/Reference Numbers API
  slug: oracle-transportation-management-business-objects-shipments-stops-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Shipments/Tracking Events category.
  name: Oracle Transportation Management Business Objects/Shipments/Tracking Events API
  slug: oracle-transportation-management-business-objects-shipments-tracking-events-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Tenders/Service Providers/Comments category.
  name: Oracle Transportation Management Business Objects/Tenders/Service Providers/Comments API
  slug: oracle-transportation-management-business-objects-tenders-service-providers-comments-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Tenders/Service Providers/Refnums category.
  name: Oracle Transportation Management Business Objects/Tenders/Service Providers/Refnums API
  slug: oracle-transportation-management-business-objects-tenders-service-providers-refnums-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Tip Inventory Movements/Refnums category.
  name: Oracle Transportation Management Business Objects/Tip Inventory Movements/Refnums API
  slug: oracle-transportation-management-business-objects-tip-inventory-movements-refnums-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Tracking Events/Matched Order Release Lines category.
  name: Oracle Transportation Management Business Objects/Tracking Events/Matched Order Release Lines API
  slug: oracle-transportation-management-business-objects-tracking-events-matched-order-release-lines-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Tracking Events/Remarks category.
  name: Oracle Transportation Management Business Objects/Tracking Events/Remarks API
  slug: oracle-transportation-management-business-objects-tracking-events-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Licenses/Lines/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Trade Licenses/Lines/Reference Numbers API
  slug: oracle-transportation-management-business-objects-trade-licenses-lines-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Licenses/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Trade Licenses/Reference Numbers API
  slug: oracle-transportation-management-business-objects-trade-licenses-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transaction Lines/Dates category.
  name: Oracle Transportation Management Business Objects/Trade Transaction Lines/Dates API
  slug: oracle-transportation-management-business-objects-trade-transaction-lines-dates-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transaction Lines/Percentage Values category.
  name: Oracle Transportation Management Business Objects/Trade Transaction Lines/Percentage Values API
  slug: oracle-transportation-management-business-objects-trade-transaction-lines-percentage-values-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transaction Lines/Quantities category.
  name: Oracle Transportation Management Business Objects/Trade Transaction Lines/Quantities API
  slug: oracle-transportation-management-business-objects-trade-transaction-lines-quantities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transaction Lines/Report Quantities category.
  name: Oracle Transportation Management Business Objects/Trade Transaction Lines/Report Quantities API
  slug: oracle-transportation-management-business-objects-trade-transaction-lines-report-quantities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transaction Lines/Reqdoc Links category.
  name: Oracle Transportation Management Business Objects/Trade Transaction Lines/Reqdoc Links API
  slug: oracle-transportation-management-business-objects-trade-transaction-lines-reqdoc-links-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transaction Lines/Values category.
  name: Oracle Transportation Management Business Objects/Trade Transaction Lines/Values API
  slug: oracle-transportation-management-business-objects-trade-transaction-lines-values-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transaction Lines/Values/Value Details category.
  name: Oracle Transportation Management Business Objects/Trade Transaction Lines/Values/Value Details API
  slug: oracle-transportation-management-business-objects-trade-transaction-lines-values-value-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Involved Locations category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Involved Locations API
  slug: oracle-transportation-management-business-objects-trade-transactions-involved-locations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Lines/Codes category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Lines/Codes API
  slug: oracle-transportation-management-business-objects-trade-transactions-lines-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Lines/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Lines/Involved Parties API
  slug: oracle-transportation-management-business-objects-trade-transactions-lines-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Lines/Party Screens category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Lines/Party Screens API
  slug: oracle-transportation-management-business-objects-trade-transactions-lines-party-screens-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Lines/Quantities category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Lines/Quantities API
  slug: oracle-transportation-management-business-objects-trade-transactions-lines-quantities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Lines/Reference Numbers category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Lines/Reference Numbers API
  slug: oracle-transportation-management-business-objects-trade-transactions-lines-reference-numbers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Lines/Required Classifications category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Lines/Required Classifications API
  slug: oracle-transportation-management-business-objects-trade-transactions-lines-required-classifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Lines/Sanctions category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Lines/Sanctions API
  slug: oracle-transportation-management-business-objects-trade-transactions-lines-sanctions-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Lines/Statuses category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Lines/Statuses API
  slug: oracle-transportation-management-business-objects-trade-transactions-lines-statuses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Involved Parties API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines/Codes category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines/Codes API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines/Involved Parties category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines/Involved Parties API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-involved-parties-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines/Party Screens category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines/Party Screens API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-party-screens-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines/Percentage Values category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines/Percentage Values API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-percentage-values-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines/Prod Classifications category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines/Prod Classifications API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-prod-classifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines/Report Quantities category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines/Report Quantities API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-report-quantities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines/Reqdoc Links category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines/Reqdoc Links API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-reqdoc-links-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Lines/Text Links category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Lines/Text Links API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-lines-text-links-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Ports category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Ports API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-ports-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Remarks category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Remarks API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions No Trade Licenses/Reqdocs/Statuses category.
  name: Oracle Transportation Management Business Objects/Trade Transactions No Trade Licenses/Reqdocs/Statuses API
  slug: oracle-transportation-management-business-objects-trade-transactions-no-trade-licenses-reqdocs-statuses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Ports category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Ports API
  slug: oracle-transportation-management-business-objects-trade-transactions-ports-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Trade Transactions/Quantities category.
  name: Oracle Transportation Management Business Objects/Trade Transactions/Quantities API
  slug: oracle-transportation-management-business-objects-trade-transactions-quantities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Vouchers/Statuses category.
  name: Oracle Transportation Management Business Objects/Vouchers/Statuses API
  slug: oracle-transportation-management-business-objects-vouchers-statuses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Business Objects/Work Invoices category.
  name: Oracle Transportation Management Business Objects/Work Invoices API
  slug: oracle-transportation-management-business-objects-work-invoices-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Export Requests/Custom Actions category.
  name: Oracle Transportation Management Export Requests/Custom Actions API
  slug: oracle-transportation-management-export-requests-custom-actions-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Accessorial Costs/Unit Breaks category.
  name: Oracle Transportation Management Power Data/Accessorial Costs/Unit Breaks API
  slug: oracle-transportation-management-power-data-accessorial-costs-unit-breaks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Activity Types category.
  name: Oracle Transportation Management Power Data/Activity Types API
  slug: oracle-transportation-management-power-data-activity-types-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Appointment Priorities category.
  name: Oracle Transportation Management Power Data/Appointment Priorities API
  slug: oracle-transportation-management-power-data-appointment-priorities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Authorities category.
  name: Oracle Transportation Management Power Data/Authorities API
  slug: oracle-transportation-management-power-data-authorities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Bulk Plans/Service Providers category.
  name: Oracle Transportation Management Power Data/Bulk Plans/Service Providers API
  slug: oracle-transportation-management-power-data-bulk-plans-service-providers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Campaign Line Reference Number Qualifiers category.
  name: Oracle Transportation Management Power Data/Campaign Line Reference Number Qualifiers API
  slug: oracle-transportation-management-power-data-campaign-line-reference-number-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Capacity Limit Group category.
  name: Oracle Transportation Management Power Data/Capacity Limit Group API
  slug: oracle-transportation-management-power-data-capacity-limit-group-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Capacity Usages category.
  name: Oracle Transportation Management Power Data/Capacity Usages API
  slug: oracle-transportation-management-power-data-capacity-usages-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Claim Reference Number Qualifiers category.
  name: Oracle Transportation Management Power Data/Claim Reference Number Qualifiers API
  slug: oracle-transportation-management-power-data-claim-reference-number-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Commitment Allocation Usages category.
  name: Oracle Transportation Management Power Data/Commitment Allocation Usages API
  slug: oracle-transportation-management-power-data-commitment-allocation-usages-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Commodities category.
  name: Oracle Transportation Management Power Data/Commodities API
  slug: oracle-transportation-management-power-data-commodities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Compartment Types category.
  name: Oracle Transportation Management Power Data/Compartment Types API
  slug: oracle-transportation-management-power-data-compartment-types-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Compatibility Rules category.
  name: Oracle Transportation Management Power Data/Compatibility Rules API
  slug: oracle-transportation-management-power-data-compatibility-rules-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/County Overrides/Details category.
  name: Oracle Transportation Management Power Data/County Overrides/Details API
  slug: oracle-transportation-management-power-data-county-overrides-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Cr Outlier Rules category.
  name: Oracle Transportation Management Power Data/Cr Outlier Rules API
  slug: oracle-transportation-management-power-data-cr-outlier-rules-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Cutoff Recovery Times category.
  name: Oracle Transportation Management Power Data/Cutoff Recovery Times API
  slug: oracle-transportation-management-power-data-cutoff-recovery-times-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Damage Natures category.
  name: Oracle Transportation Management Power Data/Damage Natures API
  slug: oracle-transportation-management-power-data-damage-natures-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Damage Types category.
  name: Oracle Transportation Management Power Data/Damage Types API
  slug: oracle-transportation-management-power-data-damage-types-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Declaration Type Profiles category.
  name: Oracle Transportation Management Power Data/Declaration Type Profiles API
  slug: oracle-transportation-management-power-data-declaration-type-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Declared Value Qualifiers category.
  name: Oracle Transportation Management Power Data/Declared Value Qualifiers API
  slug: oracle-transportation-management-power-data-declared-value-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Delivery Window Profiles category.
  name: Oracle Transportation Management Power Data/Delivery Window Profiles API
  slug: oracle-transportation-management-power-data-delivery-window-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Distance Lookups category.
  name: Oracle Transportation Management Power Data/Distance Lookups API
  slug: oracle-transportation-management-power-data-distance-lookups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Document Types category.
  name: Oracle Transportation Management Power Data/Document Types API
  slug: oracle-transportation-management-power-data-document-types-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Driver Types/Remarks category.
  name: Oracle Transportation Management Power Data/Driver Types/Remarks API
  slug: oracle-transportation-management-power-data-driver-types-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Equipment Reference Number Qualifiers category.
  name: Oracle Transportation Management Power Data/Equipment Reference Number Qualifiers API
  slug: oracle-transportation-management-power-data-equipment-reference-number-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Equipment Reference Units/Transport Handling Units category.
  name: Oracle Transportation Management Power Data/Equipment Reference Units/Transport Handling Units API
  slug: oracle-transportation-management-power-data-equipment-reference-units-transport-handling-units-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Equipment Type Profiles/Details category.
  name: Oracle Transportation Management Power Data/Equipment Type Profiles/Details API
  slug: oracle-transportation-management-power-data-equipment-type-profiles-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Event Groups/Attributes category.
  name: Oracle Transportation Management Power Data/Event Groups/Attributes API
  slug: oracle-transportation-management-power-data-event-groups-attributes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Event Groups/Classifications category.
  name: Oracle Transportation Management Power Data/Event Groups/Classifications API
  slug: oracle-transportation-management-power-data-event-groups-classifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/External Distance Engines category.
  name: Oracle Transportation Management Power Data/External Distance Engines API
  slug: oracle-transportation-management-power-data-external-distance-engines-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/External Systems/Services category.
  name: Oracle Transportation Management Power Data/External Systems/Services API
  slug: oracle-transportation-management-power-data-external-systems-services-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Flex Commodity Profiles category.
  name: Oracle Transportation Management Power Data/Flex Commodity Profiles API
  slug: oracle-transportation-management-power-data-flex-commodity-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/General Ledger Codes category.
  name: Oracle Transportation Management Power Data/General Ledger Codes API
  slug: oracle-transportation-management-power-data-general-ledger-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/General Ledger Codes/Sell Orders category.
  name: Oracle Transportation Management Power Data/General Ledger Codes/Sell Orders API
  slug: oracle-transportation-management-power-data-general-ledger-codes-sell-orders-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Hazmat External Distance Engine Mappings category.
  name: Oracle Transportation Management Power Data/Hazmat External Distance Engine Mappings API
  slug: oracle-transportation-management-power-data-hazmat-external-distance-engine-mappings-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Hazmat Technical Names category.
  name: Oracle Transportation Management Power Data/Hazmat Technical Names API
  slug: oracle-transportation-management-power-data-hazmat-technical-names-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/IATA SCR Codes category.
  name: Oracle Transportation Management Power Data/IATA SCR Codes API
  slug: oracle-transportation-management-power-data-iata-scr-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Junction Codes category.
  name: Oracle Transportation Management Power Data/Junction Codes API
  slug: oracle-transportation-management-power-data-junction-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Leg Consolidation Groups category.
  name: Oracle Transportation Management Power Data/Leg Consolidation Groups API
  slug: oracle-transportation-management-power-data-leg-consolidation-groups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Level of Services category.
  name: Oracle Transportation Management Power Data/Level of Services API
  slug: oracle-transportation-management-power-data-level-of-services-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/License Codes/Options category.
  name: Oracle Transportation Management Power Data/License Codes/Options API
  slug: oracle-transportation-management-power-data-license-codes-options-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Load Config Profiles category.
  name: Oracle Transportation Management Power Data/Load Config Profiles API
  slug: oracle-transportation-management-power-data-load-config-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Load Configuration Engine Types category.
  name: Oracle Transportation Management Power Data/Load Configuration Engine Types API
  slug: oracle-transportation-management-power-data-load-configuration-engine-types-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Location Overrides/Addresses category.
  name: Oracle Transportation Management Power Data/Location Overrides/Addresses API
  slug: oracle-transportation-management-power-data-location-overrides-addresses-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Location Overrides category.
  name: Oracle Transportation Management Power Data/Location Overrides API
  slug: oracle-transportation-management-power-data-location-overrides-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Location Profiles/Details category.
  name: Oracle Transportation Management Power Data/Location Profiles/Details API
  slug: oracle-transportation-management-power-data-location-profiles-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Location Resource Groups category.
  name: Oracle Transportation Management Power Data/Location Resource Groups API
  slug: oracle-transportation-management-power-data-location-resource-groups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Location Roles category.
  name: Oracle Transportation Management Power Data/Location Roles API
  slug: oracle-transportation-management-power-data-location-roles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Logic Configurations category.
  name: Oracle Transportation Management Power Data/Logic Configurations API
  slug: oracle-transportation-management-power-data-logic-configurations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Message Profiles category.
  name: Oracle Transportation Management Power Data/Message Profiles API
  slug: oracle-transportation-management-power-data-message-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Move Perspectives category.
  name: Oracle Transportation Management Power Data/Move Perspectives API
  slug: oracle-transportation-management-power-data-move-perspectives-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Order Configurations category.
  name: Oracle Transportation Management Power Data/Order Configurations API
  slug: oracle-transportation-management-power-data-order-configurations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Orientations category.
  name: Oracle Transportation Management Power Data/Orientations API
  slug: oracle-transportation-management-power-data-orientations-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Other Latitude Longitudes category.
  name: Oracle Transportation Management Power Data/Other Latitude Longitudes API
  slug: oracle-transportation-management-power-data-other-latitude-longitudes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Party Groups category.
  name: Oracle Transportation Management Power Data/Party Groups API
  slug: oracle-transportation-management-power-data-party-groups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Planning Parameter Sets/Parameters category.
  name: Oracle Transportation Management Power Data/Planning Parameter Sets/Parameters API
  slug: oracle-transportation-management-power-data-planning-parameter-sets-parameters-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Power Unit Types/Remarks category.
  name: Oracle Transportation Management Power Data/Power Unit Types/Remarks API
  slug: oracle-transportation-management-power-data-power-unit-types-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Processing Codes category.
  name: Oracle Transportation Management Power Data/Processing Codes API
  slug: oracle-transportation-management-power-data-processing-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Product Classification Groups category.
  name: Oracle Transportation Management Power Data/Product Classification Groups API
  slug: oracle-transportation-management-power-data-product-classification-groups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Product Classification Hierarchy Codes category.
  name: Oracle Transportation Management Power Data/Product Classification Hierarchy Codes API
  slug: oracle-transportation-management-power-data-product-classification-hierarchy-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Product Classification Hierarchy Codes/Descriptions category.
  name: Oracle Transportation Management Power Data/Product Classification Hierarchy Codes/Descriptions API
  slug: oracle-transportation-management-power-data-product-classification-hierarchy-codes-descriptions-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Rate Distances category.
  name: Oracle Transportation Management Power Data/Rate Distances API
  slug: oracle-transportation-management-power-data-rate-distances-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Rate Record Reference Number Qualifiers category.
  name: Oracle Transportation Management Power Data/Rate Record Reference Number Qualifiers API
  slug: oracle-transportation-management-power-data-rate-record-reference-number-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Rate Services/Repetition Schedule Service Maps category.
  name: Oracle Transportation Management Power Data/Rate Services/Repetition Schedule Service Maps API
  slug: oracle-transportation-management-power-data-rate-services-repetition-schedule-service-maps-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Rate Services/Service Times category.
  name: Oracle Transportation Management Power Data/Rate Services/Service Times API
  slug: oracle-transportation-management-power-data-rate-services-service-times-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Rates Classifications category.
  name: Oracle Transportation Management Power Data/Rates Classifications API
  slug: oracle-transportation-management-power-data-rates-classifications-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Reason Code Profiles category.
  name: Oracle Transportation Management Power Data/Reason Code Profiles API
  slug: oracle-transportation-management-power-data-reason-code-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Reason Codes category.
  name: Oracle Transportation Management Power Data/Reason Codes API
  slug: oracle-transportation-management-power-data-reason-codes-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Reason Groups category.
  name: Oracle Transportation Management Power Data/Reason Groups API
  slug: oracle-transportation-management-power-data-reason-groups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Region Groups category.
  name: Oracle Transportation Management Power Data/Region Groups API
  slug: oracle-transportation-management-power-data-region-groups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Resource Schedule Instances category.
  name: Oracle Transportation Management Power Data/Resource Schedule Instances API
  slug: oracle-transportation-management-power-data-resource-schedule-instances-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Route Execution Reference Number Qualifiers category.
  name: Oracle Transportation Management Power Data/Route Execution Reference Number Qualifiers API
  slug: oracle-transportation-management-power-data-route-execution-reference-number-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Routing Constraints/Details category.
  name: Oracle Transportation Management Power Data/Routing Constraints/Details API
  slug: oracle-transportation-management-power-data-routing-constraints-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Routing Networks/Details category.
  name: Oracle Transportation Management Power Data/Routing Networks/Details API
  slug: oracle-transportation-management-power-data-routing-networks-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Rush Hours category.
  name: Oracle Transportation Management Power Data/Rush Hours API
  slug: oracle-transportation-management-power-data-rush-hours-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Service Provider Profiles category.
  name: Oracle Transportation Management Power Data/Service Provider Profiles API
  slug: oracle-transportation-management-power-data-service-provider-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Ship Unit Specifications/Accessorials/Remarks category.
  name: Oracle Transportation Management Power Data/Ship Unit Specifications/Accessorials/Remarks API
  slug: oracle-transportation-management-power-data-ship-unit-specifications-accessorials-remarks-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Shipment Ship Unit Reference Number Qualifiers category.
  name: Oracle Transportation Management Power Data/Shipment Ship Unit Reference Number Qualifiers API
  slug: oracle-transportation-management-power-data-shipment-ship-unit-reference-number-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Special Services/Attribute Rules category.
  name: Oracle Transportation Management Power Data/Special Services/Attribute Rules API
  slug: oracle-transportation-management-power-data-special-services-attribute-rules-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Status Groups category.
  name: Oracle Transportation Management Power Data/Status Groups API
  slug: oracle-transportation-management-power-data-status-groups-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Status Groups/Reason Group Profiles category.
  name: Oracle Transportation Management Power Data/Status Groups/Reason Group Profiles API
  slug: oracle-transportation-management-power-data-status-groups-reason-group-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Status Types/Status Values category.
  name: Oracle Transportation Management Power Data/Status Types/Status Values API
  slug: oracle-transportation-management-power-data-status-types-status-values-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Time Qualifiers category.
  name: Oracle Transportation Management Power Data/Time Qualifiers API
  slug: oracle-transportation-management-power-data-time-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Trade Agreement Types category.
  name: Oracle Transportation Management Power Data/Trade Agreement Types API
  slug: oracle-transportation-management-power-data-trade-agreement-types-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Trade Procedures/Allowed Prior Procedures category.
  name: Oracle Transportation Management Power Data/Trade Procedures/Allowed Prior Procedures API
  slug: oracle-transportation-management-power-data-trade-procedures-allowed-prior-procedures-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Trade Program Profiles category.
  name: Oracle Transportation Management Power Data/Trade Program Profiles API
  slug: oracle-transportation-management-power-data-trade-program-profiles-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Trade Program Types category.
  name: Oracle Transportation Management Power Data/Trade Program Types API
  slug: oracle-transportation-management-power-data-trade-program-types-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Transaction Line Reference Number Qualifiers category.
  name: Oracle Transportation Management Power Data/Transaction Line Reference Number Qualifiers API
  slug: oracle-transportation-management-power-data-transaction-line-reference-number-qualifiers-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/User Defined Code Types/Details category.
  name: Oracle Transportation Management Power Data/User Defined Code Types/Details API
  slug: oracle-transportation-management-power-data-user-defined-code-types-details-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/User Defined Commodities category.
  name: Oracle Transportation Management Power Data/User Defined Commodities API
  slug: oracle-transportation-management-power-data-user-defined-commodities-api
- baseURL: https://{servername}/logisticsRestApi/data/v1
  baseurl_source: declared
  description: The operations from the Power Data/Vessel Reference Number Qualifiers category.
  name: Oracle Transportation Management Power Data/Vessel Reference Number Qualifiers API
  slug: oracle-transportation-management-power-data-vessel-reference-number-qualifiers-api
- baseURL: https://{host}/GC3/glog.integration.servlet.WMServlet/otm/rest/v1
  baseurl_source: declared
  description: Shipment order management
  name: Oracle Transportation Management Shipment Orders API
  slug: oracle-transportation-management-shipment-orders-api
artifact_total: 335
collections:
- collection_type: open
  name: Oracle Transportation Management Business Object Resources REST API
  slug: open-oracle-otm-business-objects
- collection_type: open
  name: Oracle Transportation Management Business Object Resources REST Carriers API
  slug: open-oracle-transportation-management-carriers-api
- collection_type: open
  name: Oracle Transportation Management Business Object Resources REST Carriers Locations API
  slug: open-oracle-transportation-management-locations-api
- collection_type: open
  name: Oracle Transportation Management Business Object Resources REST Carriers Rates API
  slug: open-oracle-transportation-management-rates-api
- collection_type: open
  name: Oracle Transportation Management Business Object Resources REST Carriers ShipmentOrders API
  slug: open-oracle-transportation-management-shipmentorders-api
common:
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/human-capital-management/taleo/signin/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oracle.com/database/free/get-started/
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/rules/oracle-transportation-management-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-transportation-management-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/rules/oracle-transportation-management-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-transportation-management-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/json-ld/oracle-transportation-management-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-transportation-management-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/json-ld/oracle-otm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-otm-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/vocabulary/oracle-transportation-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-transportation-management-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/data-model/oracle-transportation-management-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-transportation-management-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oracle-transportation-management/changelog/oracle-transportation-management-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oracle-transportation-management-changelog.yml
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/conventions/oracle-transportation-management-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-transportation-management-conventions.yml
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/lifecycle/oracle-transportation-management-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oracle-transportation-management-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/errors/oracle-transportation-management-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-transportation-management-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/conformance/oracle-transportation-management-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-transportation-management-conformance.yml
- group: other
  href: https://artifacts.apis.io/oracle-transportation-management/hosts/oracle-transportation-management-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-transportation-management-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-transportation-management/vendors/oracle-transportation-management-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-transportation-management-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-transportation-management/overview
- group: commercial
  href: https://artifacts.apis.io/oracle-transportation-management/plans/oracle-transportation-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-transportation-management-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-transportation-management/rate-limits/oracle-transportation-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-transportation-management-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-transportation-management/finops/oracle-transportation-management-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-transportation-management-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-transportation-management/capabilities/oracle-transportation-management-capability-edges.yml
  title: Oracle Transportation Management Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-transportation-management-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: agent
  href: https://artifacts.apis.io/oracle-transportation-management/agentic-access/oracle-transportation-management-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-transportation-management-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-transportation-management/security/oracle-transportation-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-transportation-management-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-transportation-management/authentication/oracle-transportation-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-transportation-management-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oracle-transportation-management/scopes/oracle-transportation-management-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oracle-transportation-management-scopes.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/cloud/saas/logistics-cloud-suite/index.html
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/scm/transportation-management/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/portal/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/scm/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oracle.com/developer/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: docs
  href: https://artifacts.apis.io/oracle-transportation-management/openapi/_original/oracle-otm-business-objects-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/oracle-otm-business-objects-openapi.yml
- group: docs
  href: https://artifacts.apis.io/oracle-transportation-management/json-schema/oracle-otm-shipment-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-otm-shipment-order-schema.json
- group: design
  href: https://artifacts.apis.io/oracle-transportation-management/json-ld/oracle-otm-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/oracle-otm-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/oracle-transportation-management/terms/oracle-transportation-management-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-transportation-management-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-transportation-management/eligibility/oracle-transportation-management-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-transportation-management-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-transportation-management/ai-preferences/oracle-transportation-management-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-transportation-management-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-transportation-management/data-license/oracle-transportation-management-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-transportation-management-data-license.yml
created: '2024-01-01'
description: Oracle Transportation Management (OTM) is a logistics platform delivered as part of Oracle Fusion Cloud Transportation and Global Trade Management. OTM APIs provide programmatic access to shipment orders, carriers, lanes, rates, transportation plans, and logistics data, plus table-centric data export for integration with reporting, analytics, and data warehouse systems.
finops:
- has_sources: false
  method: generated
  name: Oracle Transportation Management Finops
  primary_unit: request
  service_category: API
  slug: oracle-transportation-management-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-transportation-management.png
json_schemas:
- name: Oracle OTM Shipment Order
  property_count: 17
  slug: oracle-otm-shipment-order
- name: Carrier
  property_count: 10
  slug: oracle-transportation-management-carrier
- name: exportRequests
  property_count: 17
  slug: oracle-transportation-management-export-requests
- name: exportStatuses
  property_count: 7
  slug: oracle-transportation-management-export-statuses
- name: links
  property_count: 2
  slug: oracle-transportation-management-links
- name: Location
  property_count: 12
  slug: oracle-transportation-management-location
- name: locations
  property_count: 158
  slug: oracle-transportation-management-locations
- name: orderReleases.lines
  property_count: 184
  slug: oracle-transportation-management-order-releases-lines
- name: orderReleases
  property_count: 274
  slug: oracle-transportation-management-order-releases
- name: Rate
  property_count: 8
  slug: oracle-transportation-management-rate
- name: sellShipments
  property_count: 333
  slug: oracle-transportation-management-sell-shipments
- name: shipmentNoSSUs
  property_count: 335
  slug: oracle-transportation-management-shipment-no-ssus
- name: ShipmentOrderCreate
  property_count: 9
  slug: oracle-transportation-management-shipment-order-create
- name: ShipmentOrderDetail
  property_count: 18
  slug: oracle-transportation-management-shipment-order-detail
- name: ShipmentOrder
  property_count: 16
  slug: oracle-transportation-management-shipment-order
- name: ShipmentOrderUpdate
  property_count: 4
  slug: oracle-transportation-management-shipment-order-update
- name: shipments
  property_count: 336
  slug: oracle-transportation-management-shipments
jsonld:
- class_count: 0
  name: Oracle Otm Context
  property_count: 24
  slug: oracle-otm-context
- class_count: 120
  name: Oracle Transportation Management Context
  property_count: 1013
  slug: oracle-transportation-management-context
layout: provider
modified: '2026-08-21'
name: Oracle Transportation Management
nav: Providers
network: true
overview: 'Oracle Transportation Management publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 302 APIs, including Carriers API, Locations API, Rates API, and 299 more. Tagged areas include Logistics, Transportation, Freight, Supply Chain, and Shipping.


  The Oracle Transportation Management catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Oracle Transportation Management''s developer surface includes getting-started guide, changelog, pricing, authentication, documentation, support, engineering blog, and 37 more developer resources.'
plans:
- name: Oracle Transportation Management Plans Pricing
  plan_count: 3
  slug: oracle-transportation-management-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Oracle Transportation Management Rate Limits
  slug: oracle-transportation-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oracle Transportation Management — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: oracle-transportation-management-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Oracle Transportation Management API Rules
  rule_count: 36
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 5
  slug: oracle-transportation-management-rules
scopes:
- name: Oracle Transportation Management Scopes
  scope_count: 2
  slug: oracle-transportation-management-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.9
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 57.0
    discoverability: 66.1
    operational_transparency: 54.8
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 302
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oracle-transportation-management/oracle-transportation-management-2026-06-20T191148.png
security:
- kind: authentication
  name: Oracle Transportation Management Authentication
  slug: oracle-transportation-management-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Oracle Transportation Management Domain Security
  slug: oracle-transportation-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oracle-transportation-management
tags:
- Logistics
- Transportation
- Freight
- Supply Chain
- Shipping
- Global Trade
- Oracle
website: https://www.oracle.com/scm/transportation-management/
---
