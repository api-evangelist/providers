---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 34.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Auth API from Wayflyer — 2 operation(s) for auth.
  name: Wayflyer Auth API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_company_token_create_company_token
    intent: Create a company token for embedded finance
    question: How do I get a company token to call company-scoped endpoints for a business?
  - id: wf_embedded_finance_service_apps_sandbox_views_partner_token_create_partner_token
    intent: Create a partner token for partner scoped endpoints
    question: How do I get a partner token to call partner-scoped endpoints?
  phrasing_ops: 2
  slug: wayflyer-auth-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Company Details API from Wayflyer — 3 operation(s) for company details.
  name: Wayflyer Company Details API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_company_details_get_company_details
    intent: Get my company's details
    question: What details have I already saved for my company?
  - id: wf_embedded_finance_service_apps_sandbox_views_company_details_update_company_details
    intent: Update my company's details
    question: Can I change the legal name or revenue on my company details?
  - id: wf_embedded_finance_service_apps_sandbox_views_company_details_get_business_types
    intent: List valid business types
    question: Which business types can I choose for my company?
  - id: wf_embedded_finance_service_apps_sandbox_views_company_details_determine_business_models
    intent: See which business models I qualify for
    question: Which business models am I eligible for based on my customer segments and sales channels?
  phrasing_ops: 4
  slug: wayflyer-company-details-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Company Search API from Wayflyer — 1 operation(s) for company search.
  name: Wayflyer Company Search API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_company_details_search_search_company_details
    intent: Search company registration details
    question: How do I look up a company's registration details by name and country?
  phrasing_ops: 1
  slug: wayflyer-company-search-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The CTA API from Wayflyer — 4 operation(s) for cta.
  name: Wayflyer CTA API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_cta_get_banner
    intent: Get the finance offer banner for a company
    question: What offer banner should I show a company in the embedded finance sandbox?
  - id: wf_embedded_finance_service_apps_sandbox_views_cta_dismiss_banner
    intent: Record a company's banner dismissal
    question: How do I track that a company dismissed the finance offer banner?
  - id: wf_embedded_finance_service_apps_sandbox_views_hosted_application_start_hosted_application
    intent: Start a hosted funding application
    question: How do I launch a hosted funding application for a company?
  - id: wf_embedded_finance_service_apps_sandbox_views_hosted_application_continue_hosted_application
    intent: Continue a hosted funding application
    question: How do I get the next URL to continue a company's hosted application?
  phrasing_ops: 4
  slug: wayflyer-cta-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Data Upload API from Wayflyer — 3 operation(s) for data upload.
  name: Wayflyer Data Upload API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_anonymous_upload_initiate_file_upload
    intent: Start an upload of anonymised company data
    question: How do I upload a large anonymised file of company data?
  - id: wf_embedded_finance_service_apps_sandbox_views_anonymous_upload_initiate_batch_upload
    intent: Start a batch upload of company revenue data
    question: Can I upload revenue data for many companies in one batch?
  - id: wf_embedded_finance_service_apps_sandbox_views_anonymous_upload_get_status
    intent: Check an anonymised data upload's status
    question: Has my anonymised company data upload finished processing?
  - id: wf_embedded_finance_service_apps_sandbox_views_anonymous_upload_complete_file_upload
    intent: Finish a multipart anonymised data upload
    question: How do I tell Wayflyer the parts of my large file are all uploaded?
  phrasing_ops: 4
  slug: wayflyer-data-upload-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Documents API from Wayflyer — 3 operation(s) for documents.
  name: Wayflyer Documents API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_document_upload_create_document_upload_url
    intent: Get a URL to upload a document
    question: How do I upload a proof-of-registration document?
  - id: wf_embedded_finance_service_apps_sandbox_views_document_upload_list_document_uploads
    intent: List the company's uploaded documents
    question: Which documents has my company uploaded?
  - id: wf_embedded_finance_service_apps_sandbox_views_document_upload_confirm_document_upload
    intent: Confirm a document upload
    question: How do I mark a document as uploaded after I upload it?
  - id: wf_embedded_finance_service_apps_sandbox_views_document_upload_delete_document_upload
    intent: Delete a document
    question: Can I delete a document that's already in an application?
  phrasing_ops: 4
  slug: wayflyer-documents-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Handover API from Wayflyer — 1 operation(s) for handover.
  name: Wayflyer Handover API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_handover_handover
    intent: Hand a user over to Wayflyer
    question: How do I send a company user to Wayflyer to finish their funding application?
  phrasing_ops: 1
  slug: wayflyer-handover-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Industry Classification API from Wayflyer — 1 operation(s) for industry classification.
  name: Wayflyer Industry Classification API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_industry_classification_search_industry_classifications
    intent: Search industry classifications by keyword
    question: Which industry classifications match a company name like 'coffee roaster'?
  phrasing_ops: 1
  slug: wayflyer-industry-classification-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Simulation API from Wayflyer — 1 operation(s) for simulation.
  name: Wayflyer Simulation API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_hosted_application_hosted_application_simulation_status
    intent: Check the hosted application simulation status
    question: What is the current status of the hosted application simulation?
  - id: wf_embedded_finance_service_apps_sandbox_views_hosted_application_hosted_application_simulation_action
    intent: Perform a hosted application simulation action
    question: How do I simulate a customer action in the hosted application?
  phrasing_ops: 2
  slug: wayflyer-simulation-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The Tracked Login API from Wayflyer — 1 operation(s) for tracked login.
  name: Wayflyer Tracked Login API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_tracked_login_create_tracked_login_token_view
    intent: Create a tracked login token
    question: How do I hand a logged-in user over to Wayflyer for embedded finance?
  phrasing_ops: 1
  slug: wayflyer-tracked-login-api
- baseURL: https://api.wayflyer.com/financing/
  baseurl_source: declared
  description: The User Details API from Wayflyer — 4 operation(s) for user details.
  name: Wayflyer User Details API
  phrasing_intents:
  - id: wf_embedded_finance_service_apps_sandbox_views_embedded_application_start_embedded_application
    intent: Start an embedded application
    question: How do I open an embedded application for my company?
  - id: wf_embedded_finance_service_apps_sandbox_views_embedded_application_get_embedded_application
    intent: Get the open embedded finance application
    question: What is the status of my company's embedded application?
  - id: wf_embedded_finance_service_apps_sandbox_views_embedded_application_submit_embedded_application
    intent: Submit an embedded application
    question: How do I submit my embedded application for review?
  - id: wf_embedded_finance_service_apps_sandbox_views_embedded_application_mark_ineligible
    intent: Mark an embedded application ineligible
    question: How do I mark an embedded application as ineligible?
  - id: wf_embedded_finance_service_apps_sandbox_views_user_details_get_user_details
    intent: Get the authenticated user's details
    question: What email and phone number are on file for me?
  - id: wf_embedded_finance_service_apps_sandbox_views_user_details_update_user_details
    intent: Update the authenticated user's details
    question: How do I change the email on my user details?
  phrasing_ops: 6
  slug: wayflyer-user-details-api
artifact_total: 32
collections:
- collection_type: open
  name: Embedded Finance Auth API
  slug: open-wayflyer-auth-api
- collection_type: open
  name: Embedded Finance Auth Company Details API
  slug: open-wayflyer-company-details-api
- collection_type: open
  name: Embedded Finance Auth Company Search API
  slug: open-wayflyer-company-search-api
- collection_type: open
  name: Embedded Finance Auth CTA API
  slug: open-wayflyer-cta-api
- collection_type: open
  name: Embedded Finance Auth Data Upload API
  slug: open-wayflyer-data-upload-api
- collection_type: open
  name: Embedded Finance Auth Documents API
  slug: open-wayflyer-documents-api
- collection_type: open
  name: Embedded Finance Auth Embedded Application API
  slug: open-wayflyer-embedded-application-api
- collection_type: open
  name: Embedded Finance Auth Handover API
  slug: open-wayflyer-handover-api
- collection_type: open
  name: Embedded Finance Auth Industry Classification API
  slug: open-wayflyer-industry-classification-api
- collection_type: open
  name: Embedded Finance Auth Simulation API
  slug: open-wayflyer-simulation-api
- collection_type: open
  name: Embedded Finance Auth Tracked Login API
  slug: open-wayflyer-tracked-login-api
- collection_type: open
  name: Embedded Finance Auth User Details API
  slug: open-wayflyer-user-details-api
common:
- group: commercial
  href: https://artifacts.apis.io/wayflyer/plans/wayflyer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wayflyer-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wayflyer/overlays/wayflyer-embedded-finance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wayflyer-embedded-finance-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://wayflyer.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wayflyer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wayflyer.com/embedded-journey-v5-overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wayflyer.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wayflyer.com/embedded-journey-v5-overview
- group: auth
  href: https://artifacts.apis.io/wayflyer/authentication/wayflyer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wayflyer-authentication.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.wayflyer.com/embedded-journey-v5-overview/shared/rate-limiting
- group: start
  href: https://artifacts.apis.io/wayflyer/sandbox/wayflyer-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wayflyer-sandbox.yml
- group: build
  href: https://artifacts.apis.io/wayflyer/packages/wayflyer-packages.yml
  title: ''
  type: Packages
  url: packages/wayflyer-packages.yml
- group: build
  href: https://artifacts.apis.io/wayflyer/packages/wayflyer-packages.yml
  title: ''
  type: SDKs
  url: packages/wayflyer-packages.yml
- group: design
  href: https://artifacts.apis.io/wayflyer/components/wayflyer-components.yml
  title: ''
  type: Components
  url: components/wayflyer-components.yml
- group: design
  href: https://artifacts.apis.io/wayflyer/conventions/wayflyer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wayflyer-conventions.yml
- group: design
  href: https://artifacts.apis.io/wayflyer/errors/wayflyer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wayflyer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wayflyer/lifecycle/wayflyer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wayflyer-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wayflyer.com/
- group: design
  href: https://artifacts.apis.io/wayflyer/conformance/wayflyer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wayflyer-conformance.yml
- group: design
  href: https://artifacts.apis.io/wayflyer/data-model/wayflyer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wayflyer-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wayflyer/mcp/wayflyer-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wayflyer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wayflyer/llms/wayflyer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wayflyer-llms.txt
- group: agent
  href: https://artifacts.apis.io/wayflyer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/wayflyer/security/wayflyer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wayflyer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wayflyer/security/wayflyer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wayflyer-trust-center.yml
- group: operate
  title: ''
  type: Support
  url: https://help-center.wayflyer.com/
- group: company
  title: ''
  type: Blog
  url: https://wayflyer.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wayflyer
- group: commercial
  title: ''
  type: Pricing
  url: https://wayflyer.com/how-our-financing-offers-work
- group: start
  title: ''
  type: SignUp
  url: https://app.wayflyer.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wayflyer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wayflyer.com/privacy-notice
- group: company
  title: ''
  type: PartnerProgram
  url: https://wayflyer.com/hosted-capital
- group: commercial
  href: https://artifacts.apis.io/wayflyer/terms/wayflyer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wayflyer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wayflyer/privacy/wayflyer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wayflyer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wayflyer/compliance/wayflyer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wayflyer-compliance.yml
- group: other
  href: https://artifacts.apis.io/wayflyer/eligibility/wayflyer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wayflyer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wayflyer/data-license/wayflyer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wayflyer-data-license.yml
created: '2026-07-17'
description: Wayflyer provides revenue-based financing and growth capital for e-commerce businesses, and exposes its funding products to software platforms through the Hosted Capital / Embedded Finance API. Partners upload anonymized merchant revenue data to generate personalised indicative offers, render a Wayflyer CTA banner in their own UI, and run the full funding application as an embedded (v5) or hosted (v4 legacy) journey — with JavaScript UI and headless SDKs on npm, a production-parity sandbox with application-state simulation, and OpenAPI 3.1 contracts published on a Kong Konnect developer portal at docs.wayflyer.com.
finops:
- has_sources: true
  method: derived
  name: Wayflyer Finops
  primary_unit: ''
  service_category: ''
  slug: wayflyer-finops
  template: true
image: https://avatars.githubusercontent.com/u/56260407
layout: provider
modified: '2026-07-21'
name: Wayflyer
nav: Providers
network: true
overview: 'Wayflyer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Company Details API, Company Search API, and 8 more. Tagged areas include Company, E-Commerce, Fintech, Embedded Finance, and Lending.


  The Wayflyer catalog on APIs.io includes 1 Spectral governance ruleset.


  Wayflyer''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, support, engineering blog, and 30 more developer resources.'
plans:
- name: Wayflyer Plans Pricing
  plan_count: 0
  slug: wayflyer-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Wayflyer API Rules
  rule_count: 49
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 8
  slug: wayflyer-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.87
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 56.2
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 49.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wayflyer/wayflyer-2026-08-17T082841.png
security:
- kind: authentication
  name: Wayflyer Authentication
  slug: wayflyer-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Wayflyer Domain Security
  slug: wayflyer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wayflyer Trust Center
  slug: wayflyer-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Upload anonymized revenue data for indicative offers
  slug: wayflyer-anonymized-data-upload
  url: https://artifacts.apis.io/wayflyer/skills/wayflyer-anonymized-data-upload.md
- name: Complete application details and upload supporting documents
  slug: wayflyer-application-details-and-documents
  url: https://artifacts.apis.io/wayflyer/skills/wayflyer-application-details-and-documents.md
- name: Render a Wayflyer funding offer and run the embedded application
  slug: wayflyer-offer-cta-and-embedded-application
  url: https://artifacts.apis.io/wayflyer/skills/wayflyer-offer-cta-and-embedded-application.md
slug: wayflyer
tags:
- Company
- E-Commerce
- Fintech
- Embedded Finance
- Lending
- Revenue-Based Financing
- Financing
website: https://wayflyer.com
---
