---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 2
  name: SoilOptix Agentic Access
  operation_count: 85
  slug: soiloptix-agentic-access
  summary_line: 85 operations · 38 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: 'Create a new analysis for a field, make changes to an existing Analysis, or view Messages and Files related to an Analysis. To submit a new Analysis, you would generally follow these steps: - **Create'
  name: SoilOptix Analyses - Billable API
  phrasing_intents:
  - id: create_analysis_api_v4_analyses__post
    intent: Create a new soil analysis
    question: How do I start a new soil analysis for a field?
  - id: update_analysis_api_v4_analyses__analysis_id__patch
    intent: Update an existing soil analysis
    question: Can I change the field or resample settings of an analysis I already created?
  - id: list_all_files_in_analysis_api_v4_analyses__analysis_id__files_get
    intent: List all files uploaded to an analysis
    question: What files have been uploaded to an analysis?
  - id: list_files_in_analysis_api_v4_analyses__analysis_id__files__subfolder__get
    intent: List files in a folder of an analysis
    question: Which files are in a particular folder of an analysis?
  - id: download_analysis_file_api_v4_analyses__analysis_id__files__subfolder___filename__get
    intent: Download a file from an analysis
    question: How do I download a specific file from an analysis?
  - id: delete_raw_upload_file_api_v4_analyses__analysis_id__files__subfolder___filename__delete
    intent: Delete a file from an analysis
    question: Can I remove an uploaded file from an analysis?
  - id: save_boundary_wkt_api_v4_analyses__analysis_id__boundary_post
    intent: Save a field boundary in WKT format
    question: How do I save a field boundary as WKT for an analysis?
  - id: select_packages_api_v4_analyses__analysis_id__packages_patch
    intent: Select packages for an analysis
    question: How do I choose which packages to run on an analysis?
  phrasing_ops: 13
  slug: soiloptix-analyses-billable-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: View general information about an Analysis and the available Models. A Model represents a soil property, such as Sand, Silt, or Clay. Exports provides a number of standard export formats for your conv
  name: SoilOptix Analyses - Read API
  phrasing_intents:
  - id: get_analyses_api_v4_analyses__get
    intent: List field soil analyses
    question: Which soil analyses have I run on a field?
  - id: get_analysis_by_id_api_v4_analyses__analysis_id__get
    intent: Get one soil analysis
    question: What does a single soil analysis contain?
  - id: get_analysis_models_api_v4_analyses__analysis_id__models__get
    intent: List models for a soil analysis
    question: Which predictive models were built for my soil analysis?
  - id: get_analysis_model_regression_heatmap_api_v4_analyses__analysis_id__models__model_id__geojson_get
    intent: Get a model's heatmap as GeoJSON
    question: Can I download the prediction map for a soil model as GeoJSON?
  - id: get_sample_point_locations_by_analysis_id_api_v4_analyses__analysis_id__samplePoints_get
    intent: Get sample point locations
    question: Where were the soil samples taken for my analysis?
  - id: get_analysis_exports_api_v4_analyses__analysis_id__exports__get
    intent: List exports available for an analysis
    question: What export files exist for my soil analysis?
  - id: get_regression_csv_api_v4_analyses__analysis_id__exports_csv_get
    intent: Download a model's data as CSV
    question: Can I download the model predictions as a CSV?
  - id: get_shp_export_api_v4_analyses__analysis_id__exports_shp_get
    intent: Download a shapefile export
    question: Can I download the analysis boundary as a shapefile?
  phrasing_ops: 12
  slug: soiloptix-analyses-read-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: 'Follows the OAuth 2.0 Specification and adds additional forgot password functionality. New users can only be registered with a valid business invitation key. (**Tip:** Create a new Business Invite to '
  name: SoilOptix Authentication API
  phrasing_intents:
  - id: login_direct_flow_api_v4_auth_token_post
    intent: Log in a user with email and password
    question: How do I get an access token for the SoilOptix client portal?
  - id: refresh_api_v4_auth_refresh_post
    intent: Refresh an expired access token
    question: How do I get a new access token when the old one expired?
  - id: reset_password_api_v4_auth_resetPassword_post
    intent: Change a user's password
    question: How do I change a user's password?
  - id: forgot_password_api_v4_auth_forgotPassword_get
    intent: Request a password reset email
    question: How do I send a password reset email to a user?
  - id: reset_forgotten_password_api_v4_auth_resetForgottenPassword_post
    intent: Set a new password with a reset key
    question: How do I set a new password after a user clicked a reset link?
  - id: register_user_api_v4_auth_registerUser_post
    intent: Register a new user with an invite key
    question: How do I register a new user who got an invite?
  phrasing_ops: 6
  slug: soiloptix-authentication-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: Distributors, Providers, and Clients are all Businesses. If you have admin access to a Business you will be able to view and modify Invitations and Customers for that business, as well as have admin a
  name: SoilOptix Businesses API
  phrasing_intents:
  - id: get_businesses_api_v4_businesses__get
    intent: List businesses
    question: Which businesses are connected to my account?
  - id: create_business_api_v4_businesses__post
    intent: Create a child business
    question: How do I add a new business under an existing one?
  - id: get_business_api_v4_businesses__business_id__get
    intent: Get a business
    question: What are the details of one business?
  - id: update_business_api_v4_businesses__business_id__patch
    intent: Update a business
    question: How do I change a business's contact email?
  - id: delete_business_api_v4_businesses__business_id__delete
    intent: Delete a business
    question: How do I delete a business I no longer need?
  - id: remove_customer_business_relationship_api_v4_businesses__business_id__customers__customer_id__delete
    intent: Remove a customer from a business
    question: How do I stop a customer from being associated with a business?
  - id: modify_customer_business_relationship_api_v4_businesses__business_id__customers__customer_id__patch
    intent: Change a customer's role on a business
    question: How do I make a customer an admin of a business?
  - id: get_invites_api_v4_businesses__business_id__invites__get
    intent: List business invites
    question: Who has been invited to my business?
  phrasing_ops: 14
  slug: soiloptix-businesses-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: Businesses, Farms, and Fields accept a CountryId to help you filter and find your data.
  name: SoilOptix Countries API
  phrasing_intents:
  - id: get_countries_api_v4_countries__get
    intent: List countries for business attachments
    question: Which countries can I attach to a business?
  phrasing_ops: 1
  slug: soiloptix-countries-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: Farms are attached directly to a Business and provide a level of organization within a Business.
  name: SoilOptix Farms API
  phrasing_intents:
  - id: get_farms_api_v4_farms__get
    intent: List my farms
    question: Which farms do I have in SoilOptix?
  - id: create_farm_api_v4_farms__post
    intent: Create a farm
    question: How do I add a new farm to my account?
  - id: get_farm_by_id_api_v4_farms__farm_id__get
    intent: Get a farm
    question: How do I look up one farm's details?
  - id: update_farm_api_v4_farms__farm_id__patch
    intent: Update a farm
    question: How do I rename an existing farm?
  - id: delete_farm_api_v4_farms__farm_id__delete
    intent: Delete a farm
    question: How do I delete a farm I no longer use?
  phrasing_ops: 5
  slug: soiloptix-farms-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: 'Fields are attached directly to a Farm and provide a level of organization within a Farm. When requesting the Boundary of a Field, the Boundary of the active Analysis for this Field will be returned. '
  name: SoilOptix Fields API
  phrasing_intents:
  - id: get_fields_api_v4_fields__get
    intent: List fields
    question: Which fields do I have in SoilOptix?
  - id: create_field_api_v4_fields__post
    intent: Create a field
    question: How do I add a new field to a farm?
  - id: get_field_api_v4_fields__field_id__get
    intent: Get a field
    question: What are the details of one field?
  - id: update_field_api_v4_fields__field_id__patch
    intent: Update a field
    question: Can I rename a field?
  - id: delete_field_api_v4_fields__field_id__delete
    intent: Delete a field
    question: How do I delete a field?
  phrasing_ops: 5
  slug: soiloptix-fields-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: View and make changes to your customer profile. Businesses will show what businesses you have been granted access to along with your level of permission. Invites show the active invitations you've rec
  name: SoilOptix My Account API
  phrasing_intents:
  - id: get_account_information_api_v4_myaccount_get
    intent: Get my account information
    question: What name and contact details are on my SoilOptix account?
  - id: update_my_account_api_v4_myaccount_patch
    intent: Update my account details
    question: How do I change my first or last name on my account?
  - id: get_business_relationships_api_v4_myaccount_businesses__get
    intent: List my business relationships
    question: Which businesses am I linked to?
  - id: update_business_relationship_api_v4_myaccount_businesses__business_id__patch
    intent: Change a business relationship
    question: How do I change whether I'm subscribed to a business?
  - id: remove_business_relationship_api_v4_myaccount_businesses__business_id__delete
    intent: Remove a business relationship
    question: How do I disconnect from a business I'm linked to?
  - id: get_my_invites_api_v4_myaccount_invites__get
    intent: List my pending business invites
    question: Which business invites have I received?
  - id: accept_invite_api_v4_myaccount_invites__invite_id__post
    intent: Accept a business invitation
    question: How do I accept a business invite?
  - id: decline_invite_api_v4_myaccount_invites__invite_id__delete
    intent: Decline a business invitation
    question: How do I turn down a business invite?
  phrasing_ops: 10
  slug: soiloptix-my-account-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: The v3 - Boundaries API from SoilOptix — 2 operation(s) for v3 - boundaries.
  name: SoilOptix v3 - Boundaries API
  phrasing_intents:
  - id: get_boundaries_api_v3_boundaries__get
    intent: List soil boundaries
    question: Which soil boundaries have been mapped for my fields?
  - id: get_boundary_by_id_api_v3_boundaries__boundary_id__get
    intent: Get one soil boundary
    question: How do I fetch a single boundary by its ID?
  phrasing_ops: 2
  slug: soiloptix-v3-boundaries-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: The v3 - Customers API from SoilOptix — 3 operation(s) for v3 - customers.
  name: SoilOptix v3 - Customers API
  phrasing_intents:
  - id: get_customers_api_v3_customers__get
    intent: List customers
    question: Which customers are set up in SoilOptix?
  - id: get_customer_by_id_api_v3_customers__customer_id__get
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: get_farms_by_customer_id_api_v3_customers__customer_id__farms_get
    intent: List a customer's farms
    question: Which farms belong to a customer?
  phrasing_ops: 3
  slug: soiloptix-v3-customers-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: The v3 - Farms API from SoilOptix — 3 operation(s) for v3 - farms.
  name: SoilOptix v3 - Farms API
  phrasing_intents:
  - id: get_farms_api_v3_farms__get
    intent: List my farms
    question: Which farms are registered to my account?
  - id: get_farm_by_id_api_v3_farms__farm_id__get
    intent: Get one farm
    question: How do I look up a single farm by its ID?
  - id: get_fields_by_farm_id_api_v3_farms__farm_id__fields_get
    intent: List the fields on a farm
    question: Which fields are on a given farm?
  phrasing_ops: 3
  slug: soiloptix-v3-farms-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: The v3 - Fields API from SoilOptix — 3 operation(s) for v3 - fields.
  name: SoilOptix v3 - Fields API
  phrasing_intents:
  - id: get_fields_api_v3_fields__get
    intent: List my fields
    question: Which fields do I have in SoilOptix?
  - id: get_field_by_id_api_v3_fields__field_id__get
    intent: Get one field
    question: How do I look up a single field by its ID?
  - id: get_sets_by_field_id_api_v3_fields__field_id__sets_get
    intent: List the sets in a field
    question: What sets are stored in a given field?
  phrasing_ops: 3
  slug: soiloptix-v3-fields-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: The v3 - Identity API from SoilOptix — 2 operation(s) for v3 - identity.
  name: SoilOptix v3 - Identity API
  phrasing_intents:
  - id: login_direct_flow_api_v3_login_post
    intent: Log in with email and password
    question: How do I sign in to the client portal with my email and password?
  - id: refresh_api_v3_refresh_post
    intent: Refresh an access token
    question: How do I get a new access token when my current one expires?
  phrasing_ops: 2
  slug: soiloptix-v3-identity-api
- baseURL: https://api.soiloptix.com
  baseurl_source: declared
  description: The v3 - Sets API from SoilOptix — 6 operation(s) for v3 - sets.
  name: SoilOptix v3 - Sets API
  phrasing_intents:
  - id: get_sets_api_v3_sets__get
    intent: List soil sampling sets
    question: Which soil sampling sets have I uploaded?
  - id: get_set_by_id_api_v3_sets__set_id__get
    intent: Get a soil sampling set
    question: What are the details of one soil sampling set?
  - id: get_points_by_set_id_api_v3_sets__set_id__points_get
    intent: Get points in a soil sampling set
    question: What point data is in a soil sampling set?
  - id: get_points_by_set_id_column_specific_api_v3_sets__set_id__points__column_index__get
    intent: Read one point from a soil sampling set
    question: How do I read a single point from a soil sampling set in a column?
  - id: get_shapefile_by_set_id_api_v3_sets__set_id__shapefile_get
    intent: Download a soil sampling set as a shapefile
    question: Can I download a soil sampling set as a shapefile?
  - id: get_samples_by_set_id_api_v3_sets__set_id__samples_get
    intent: Get samples in a soil sampling set
    question: What lab samples were taken in a soil sampling set?
  phrasing_ops: 6
  slug: soiloptix-v3-sets-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/soiloptix/capabilities/soiloptix-capability-edges.yml
  title: SoilOptix Business Capability Map
  type: CapabilityMap
  url: capabilities/soiloptix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soiloptix/agentic-access/soiloptix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soiloptix-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/soiloptix/rules/soiloptix-rules.yml
  title: ''
  type: Spectral
  url: rules/soiloptix-rules.yml
- group: design
  href: https://artifacts.apis.io/soiloptix/json-ld/soiloptix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soiloptix-context.jsonld
- group: design
  href: https://artifacts.apis.io/soiloptix/vocabulary/soiloptix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soiloptix-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/soiloptix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soiloptix/data-model/soiloptix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soiloptix-data-model.yml
- group: design
  href: https://artifacts.apis.io/soiloptix/errors/soiloptix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soiloptix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soiloptix/conformance/soiloptix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soiloptix-conformance.yml
- group: other
  href: https://artifacts.apis.io/soiloptix/overlays/soiloptix-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/soiloptix-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/soiloptix/hosts/soiloptix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soiloptix-hosts.yml
- group: other
  href: https://artifacts.apis.io/soiloptix/vendors/soiloptix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soiloptix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soiloptix.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://soiloptix.com/registered/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soiloptix.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://soiloptix.com/resources/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soiloptix
- group: auth
  href: https://artifacts.apis.io/soiloptix/security/soiloptix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soiloptix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soiloptix.com/
- group: commercial
  href: https://artifacts.apis.io/soiloptix/terms/soiloptix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soiloptix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soiloptix/privacy/soiloptix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soiloptix-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/soiloptix/data-license/soiloptix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soiloptix-data-license.yml
created: '2026-10-28'
description: SoilOptix® has been working for decades on soil analysis, setting the standard for accuracy and precision in soil and field mapping for agriculture. Research began in Europe in 2003 on gamma radiation in agriculture, leading to the founding of Practical Precision Inc. in 2009 and the introduction of SoilOptix® technology to North America in 2010. Today the company provides advanced soil mapping solutions that help growers optimize inputs, improve yields, and promote sustainable farming practices.
image: https://soiloptix.com/wp-content/uploads/2024/04/SO_2024_whitetext_682x202.png
json_schemas:
- name: Analysis
  property_count: 17
  slug: soiloptix-analysis
- name: BusinessCreate
  property_count: 10
  slug: soiloptix-business-create
- name: Business
  property_count: 21
  slug: soiloptix-business
- name: BusinessUpdate
  property_count: 10
  slug: soiloptix-business-update
- name: CustomerBusinessRelationship
  property_count: 6
  slug: soiloptix-customer-business-relationship
- name: Customer
  property_count: 7
  slug: soiloptix-customer
- name: CustomerUpdate
  property_count: 2
  slug: soiloptix-customer-update
- name: EnumEntity
  property_count: 2
  slug: soiloptix-enum-entity
- name: Farm
  property_count: 10
  slug: soiloptix-farm
- name: Field
  property_count: 12
  slug: soiloptix-field
- name: Invite
  property_count: 4
  slug: soiloptix-invite
- name: LoginRequest
  property_count: 2
  slug: soiloptix-login-request
- name: LoginSuccess
  property_count: 4
  slug: soiloptix-login-success
- name: LoginSuccessV3
  property_count: 2
  slug: soiloptix-login-success-v3
- name: Notification
  property_count: 9
  slug: soiloptix-notification
- name: RefreshRequest
  property_count: 1
  slug: soiloptix-refresh-request
- name: RefreshRequestV3
  property_count: 2
  slug: soiloptix-refresh-request-v3
- name: RegisterUserRequest
  property_count: 3
  slug: soiloptix-register-user-request
- name: ResetForgottenPasswordRequest
  property_count: 3
  slug: soiloptix-reset-forgotten-password-request
- name: ResetRequest
  property_count: 2
  slug: soiloptix-reset-request
- name: UpdateCustomerBusinessSubscription
  property_count: 1
  slug: soiloptix-update-customer-business-subscription
jsonld:
- class_count: 54
  name: Soiloptix Context
  property_count: 73
  slug: soiloptix-context
layout: provider
modified: '2026-10-28'
name: SoilOptix
nav: Providers
network: true
overview: 'SoilOptix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Analyses - Billable API, Analyses - Read API, Authentication API, and 11 more. Tagged areas include Agriculture, Soil-Analysis, Precision Agriculture, Mapping, and Technology.


  The SoilOptix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoilOptix''s developer surface includes signup flow and 21 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: SoilOptix API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 2
  slug: soiloptix-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.68
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 11.0
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/soiloptix/soiloptix-2026-11-03T143456.png
security:
- kind: authentication
  name: SoilOptix Authentication
  slug: soiloptix-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SoilOptix Domain Security
  slug: soiloptix-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-account-info
  slug: soiloptix-get-account-info
  url: https://artifacts.apis.io/soiloptix/skills/soiloptix-get-account-info.md
slug: soiloptix
tags:
- Agriculture
- Soil-Analysis
- Precision Agriculture
- Mapping
- Technology
website: https://soiloptix.com/
---
