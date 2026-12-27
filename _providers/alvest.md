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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Alvest Agentic Access
  operation_count: 106
  slug: alvest-agentic-access
  summary_line: 106 operations · 38 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: 'The result of analysing a PDC opening against DMS#314. Deliberately offers no field in which a legitimacy verdict or an opening decision could be expressed: the procedure reserves that decision for th'
  name: Alvest Analysis API
  slug: alvest-analysis-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'Category' operations.
  name: Alvest Category API
  slug: alvest-category-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: A user log activity.
  name: Alvest Comment API
  slug: alvest-comment-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: A TLD customer.
  name: Alvest Customer API
  slug: alvest-customer-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'customer_service_record' operations.
  name: Alvest Customer Service Record API
  slug: alvest-customer-service-record-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'CustomizedBillOfMaterials' operations.
  name: Alvest Customized Bill Of Materials API
  slug: alvest-customizedbillofmaterials-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: The delivery note of a vendor warranty claim, pre-filled for the given quality contact of the supplier (the first one by default), with the contacts it can be addressed to.
  name: Alvest Delivery Note Details API
  slug: alvest-deliverynotedetails-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'dms' operations.
  name: Alvest Dms API
  slug: alvest-dms-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'DmsSearch' operations.
  name: Alvest Dms Search API
  slug: alvest-dmssearch-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'Drawing' operations.
  name: Alvest Drawing API
  slug: alvest-drawing-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'EquipmentRecord' operations.
  name: Alvest Equipment Record API
  slug: alvest-equipmentrecord-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'EquipmentSerial' operations.
  name: Alvest Equipment Serial API
  slug: alvest-equipmentserial-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'EstimatedGreenTagDateEquipmentRecord' operations.
  name: Alvest Estimated Green Tag Date Equipment Record API
  slug: alvest-estimatedgreentagdateequipmentrecord-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'IntranetSearch' operations.
  name: Alvest Intranet Search API
  slug: alvest-intranetsearch-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: A location in the company.
  name: Alvest Location API
  slug: alvest-location-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'Manual' operations.
  name: Alvest Manual API
  slug: alvest-manual-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'ManualDocument' operations.
  name: Alvest Manual Document API
  slug: alvest-manualdocument-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'ManualPart' operations.
  name: Alvest Manual Part API
  slug: alvest-manualpart-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'Order' operations.
  name: Alvest Order API
  slug: alvest-order-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: OutOfToleranceForm.
  name: Alvest Out Of Tolerance Form API
  slug: alvest-outoftoleranceform-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'People' operations.
  name: Alvest People API
  slug: alvest-people-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'Places' operations.
  name: Alvest Places API
  slug: alvest-places-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'Product' operations.
  name: Alvest Product API
  slug: alvest-product-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Existing PDCs similar to a given one, offered to be linked to it.
  name: Alvest Product Demerit Claim Similarities API
  slug: alvest-productdemeritclaimsimilarities-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'ProductType' operations.
  name: Alvest Product Type API
  slug: alvest-producttype-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'Quote' operations.
  name: Alvest Quote API
  slug: alvest-quote-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'SalesForecast' operations.
  name: Alvest Sales Forecast API
  slug: alvest-salesforecast-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'ServiceActivity' operations.
  name: Alvest Service Activity API
  slug: alvest-serviceactivity-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'ServiceBulletin' operations.
  name: Alvest Service Bulletin API
  slug: alvest-servicebulletin-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Progress of a service bulletin on one equipment.
  name: Alvest Service Bulletin Line API
  slug: alvest-servicebulletinline-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'ShippedSalesOrder' operations.
  name: Alvest Shipped Sales Order API
  slug: alvest-shippedsalesorder-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'SparePartsRequestFromTOC' operations.
  name: Alvest Spare Parts Request From TOC API
  slug: alvest-sparepartsrequestfromtoc-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'SubCategory' operations.
  name: Alvest Sub Category API
  slug: alvest-subcategory-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: This resource is populated from Business Partners of ERP LN. We use the business partner code as an identifier of supplier code. It should never be allowed to write for users, only admin (or devs).
  name: Alvest Supplier API
  slug: alvest-supplier-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'survey_answers' operations.
  name: Alvest Survey Answers API
  slug: alvest-survey-answers-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Answer.
  name: Alvest Survey Comments API
  slug: alvest-survey-comments-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'TechnicianOnCall' operations.
  name: Alvest Technician On Call API
  slug: alvest-technicianoncall-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'TechnicianOnCallCustomerServiceRecord' operations.
  name: Alvest Technician On Call Customer Service Record API
  slug: alvest-technicianoncallcustomerservicerecord-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'TechnicianOnCallPart' operations.
  name: Alvest Technician On Call Part API
  slug: alvest-technicianoncallpart-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: TOC search, backed by Snowflake Cortex Search -- see App\AI\Service\Search\TechnicianOnCall\TechnicianOnCallSearcher.
  name: Alvest Technician On Call Search API
  slug: alvest-technicianoncallsearch-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'TechnicianOnCallSurvey' operations.
  name: Alvest Technician On Call Survey API
  slug: alvest-technicianoncallsurvey-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'TechnicianOnCallTag' operations.
  name: Alvest Technician On Call Tag API
  slug: alvest-technicianoncalltag-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'TechnicianOnCallType' operations.
  name: Alvest Technician On Call Type API
  slug: alvest-technicianoncalltype-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'TracteasyHelpdeskIssue' operations.
  name: Alvest Tracteasy Helpdesk Issue API
  slug: alvest-tracteasyhelpdeskissue-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'UnitOperationalStatus' operations.
  name: Alvest Unit Operational Status API
  slug: alvest-unitoperationalstatus-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'User' operations.
  name: Alvest User API
  slug: alvest-user-api
- baseURL: https://api.alvest.fr
  baseurl_source: declared
  description: Resource 'WarrantyClaim' operations.
  name: Alvest Warranty Claim API
  slug: alvest-warrantyclaim-api
artifact_total: 57
common:
- group: agent
  href: https://artifacts.apis.io/alvest/agentic-access/alvest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alvest-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/alvest/rules/alvest-rules.yml
  title: ''
  type: Spectral
  url: rules/alvest-rules.yml
- group: design
  href: https://artifacts.apis.io/alvest/json-ld/alvest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alvest-context.jsonld
- group: design
  href: https://artifacts.apis.io/alvest/vocabulary/alvest-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alvest-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alvest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alvest/data-model/alvest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alvest-data-model.yml
- group: design
  href: https://artifacts.apis.io/alvest/conventions/alvest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alvest-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alvest/authentication/alvest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alvest-authentication.yml
- group: design
  href: https://artifacts.apis.io/alvest/errors/alvest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alvest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alvest/conformance/alvest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alvest-conformance.yml
- group: other
  href: https://artifacts.apis.io/alvest/overlays/alvest-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alvest-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/alvest/hosts/alvest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alvest-hosts.yml
- group: build
  href: https://artifacts.apis.io/alvest/integrations/alvest-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alvest-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/alvest/security/alvest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alvest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alvest.fr
- group: company
  title: ''
  type: Blog
  url: https://alvest.fr/articles/
- group: other
  title: ''
  type: Leadership
  url: https://alvest.fr/team/
- group: operate
  title: ''
  type: Contact
  url: https://alvest.fr/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alvest.fr/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alvest.fr/terms-of-use/
created: '2026-12-09'
description: 'Alvest is a French industrial group dedicated to the design, manufacture and distribution of technical products for the aviation industry, including airport ground support equipment (GSE), spare parts and services. Its companies include TLD (ground support equipment), Sage Parts (GSE and airport replacement parts), Smart Airport Systems (SAS, fuel-saving and emissions-reducing solutions) and Alvest Equipment Services (AES, GSE services). No public developer API, documentation or developer portal was found on alvest.fr; the company was surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight).'
image: https://alvest.fr/wp-content/uploads/2023/04/cropped-favicon_alvest_blanc-270x270.png
jsonld:
- class_count: 120
  name: Alvest Context
  property_count: 104
  slug: alvest-context
layout: provider
modified: '2026-12-09'
name: Alvest
nav: Providers
network: true
overview: 'Alvest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Analysis API, Category API, Comment API, and 44 more. Tagged areas include Company, Aviation, Airport Ground Support Equipment, Aerospace, and Manufacturing.


  The Alvest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alvest''s developer surface includes authentication, engineering blog, and 18 more developer resources.'
plans:
- name: Alvest Plans Pricing
  plan_count: 0
  slug: alvest-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Alvest Rate Limits
  slug: alvest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Alvest API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 11
  slug: alvest-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 31.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 15.7
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Alvest Authentication
  slug: alvest-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alvest Domain Security
  slug: alvest-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: alvest-look-up-equipment-and-manuals
  slug: alvest-look-up-equipment-and-manuals
  url: https://artifacts.apis.io/alvest/skills/alvest-look-up-equipment-and-manuals.md
- name: alvest-search-the-intranet
  slug: alvest-search-the-intranet
  url: https://artifacts.apis.io/alvest/skills/alvest-search-the-intranet.md
- name: alvest-triage-a-technician-on-call-ticket
  slug: alvest-triage-a-technician-on-call-ticket
  url: https://artifacts.apis.io/alvest/skills/alvest-triage-a-technician-on-call-ticket.md
slug: alvest
tags:
- Company
- Aviation
- Airport Ground Support Equipment
- Aerospace
- Manufacturing
- Spare Parts
- France
website: https://alvest.fr
---
