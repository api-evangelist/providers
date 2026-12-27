---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 343
  human_in_the_loop: 24
  name: SigParser Agentic Access
  operation_count: 620
  slug: sigparser-com-agentic-access
  summary_line: 620 operations · 343 acting · 24 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The AccountAPI API from SigParser — 14 operation(s) for accountapi.
  name: SigParser Account API
  slug: sigparser-com-accountapi-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Agent API from SigParser — 32 operation(s) for agent.
  name: SigParser Agent API
  slug: sigparser-com-agent-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Apis API from SigParser — 3 operation(s) for apis.
  name: SigParser APIs API
  slug: sigparser-com-apis-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Assistant API from SigParser — 5 operation(s) for assistant.
  name: SigParser Assistant API
  slug: sigparser-com-assistant-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Auth API from SigParser — 4 operation(s) for auth.
  name: SigParser Auth API
  slug: sigparser-com-auth-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Billing API from SigParser — 15 operation(s) for billing.
  name: SigParser Billing API
  slug: sigparser-com-billing-api
- baseURL: https://ipaas.sigparser.com
  baseurl_source: declared
  description: The Companies API from SigParser — 1 operation(s) for companies.
  name: SigParser Companies API
  slug: sigparser-com-companies-api
- baseURL: https://ipaas.sigparser.com
  baseurl_source: declared
  description: The Connectors API from SigParser — 1 operation(s) for connectors.
  name: SigParser Connectors API
  slug: sigparser-com-connectors-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The ContactJobExperiences API from SigParser — 6 operation(s) for contactjobexperiences.
  name: SigParser Contact Job Experiences API
  slug: sigparser-com-contactjobexperiences-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The ContactListExport API from SigParser — 6 operation(s) for contactlistexport.
  name: SigParser Contact List Export API
  slug: sigparser-com-contactlistexport-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The ContactListImport API from SigParser — 5 operation(s) for contactlistimport.
  name: SigParser Contact List Import API
  slug: sigparser-com-contactlistimport-api
- baseURL: https://ipaas.sigparser.com
  baseurl_source: declared
  description: The Contacts API from SigParser — 4 operation(s) for contacts.
  name: SigParser Contacts API
  slug: sigparser-com-contacts-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The ContactSignature API from SigParser — 4 operation(s) for contactsignature.
  name: SigParser Contact Signature API
  slug: sigparser-com-contactsignature-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Coworker API from SigParser — 1 operation(s) for coworker.
  name: SigParser Coworker API
  slug: sigparser-com-coworker-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The CrmFields API from SigParser — 3 operation(s) for crmfields.
  name: SigParser CRM Fields API
  slug: sigparser-com-crmfields-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The CustomLlmProviders API from SigParser — 7 operation(s) for customllmproviders.
  name: SigParser Custom Llm Providers API
  slug: sigparser-com-customllmproviders-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Data API from SigParser — 4 operation(s) for data.
  name: SigParser Data API
  slug: sigparser-com-data-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The DuplicateDetection API from SigParser — 16 operation(s) for duplicatedetection.
  name: SigParser Duplicate Detection API
  slug: sigparser-com-duplicatedetection-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Email API from SigParser — 1 operation(s) for email.
  name: SigParser Email API
  slug: sigparser-com-email-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The EmailAccount API from SigParser — 1 operation(s) for emailaccount.
  name: SigParser Email Account API
  slug: sigparser-com-emailaccount-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The EmailMessage API from SigParser — 3 operation(s) for emailmessage.
  name: SigParser Email Message API
  slug: sigparser-com-emailmessage-api
- baseURL: https://ipaas.sigparser.com
  baseurl_source: declared
  description: The Emails API from SigParser — 2 operation(s) for emails.
  name: SigParser Emails API
  slug: sigparser-com-emails-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Enrichment API from SigParser — 21 operation(s) for enrichment.
  name: SigParser Enrichment API
  slug: sigparser-com-enrichment-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Enterprise API from SigParser — 35 operation(s) for enterprise.
  name: SigParser Enterprise API
  slug: sigparser-com-enterprise-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The EnterpriseAccount API from SigParser — 37 operation(s) for enterpriseaccount.
  name: SigParser Enterprise Account API
  slug: sigparser-com-enterpriseaccount-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The EnterpriseAccountLocation API from SigParser — 8 operation(s) for enterpriseaccountlocation.
  name: SigParser Enterprise Account Location API
  slug: sigparser-com-enterpriseaccountlocation-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The EnterpriseContact API from SigParser — 64 operation(s) for enterprisecontact.
  name: SigParser Enterprise Contact API
  slug: sigparser-com-enterprisecontact-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The EnterpriseContactLocation API from SigParser — 4 operation(s) for enterprisecontactlocation.
  name: SigParser Enterprise Contact Location API
  slug: sigparser-com-enterprisecontactlocation-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The FieldHistory API from SigParser — 4 operation(s) for fieldhistory.
  name: SigParser Field History API
  slug: sigparser-com-fieldhistory-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The FileEnrichment API from SigParser — 2 operation(s) for fileenrichment.
  name: SigParser File Enrichment API
  slug: sigparser-com-fileenrichment-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The GridTemplates API from SigParser — 6 operation(s) for gridtemplates.
  name: SigParser Grid Templates API
  slug: sigparser-com-gridtemplates-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Home API from SigParser — 1 operation(s) for home.
  name: SigParser Home API
  slug: sigparser-com-home-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Import API from SigParser — 16 operation(s) for import.
  name: SigParser Import API
  slug: sigparser-com-import-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The ImportRecordJobs API from SigParser — 4 operation(s) for importrecordjobs.
  name: SigParser Import Record Jobs API
  slug: sigparser-com-importrecordjobs-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Integrations API from SigParser — 57 operation(s) for integrations.
  name: SigParser Integrations API
  slug: sigparser-com-integrations-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Ipaas API from SigParser — 14 operation(s) for ipaas.
  name: SigParser Ipaas API
  slug: sigparser-com-ipaas-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Jobs API from SigParser — 4 operation(s) for jobs.
  name: SigParser Jobs API
  slug: sigparser-com-jobs-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The LinkedInMonitoring API from SigParser — 4 operation(s) for linkedinmonitoring.
  name: SigParser Linked In Monitoring API
  slug: sigparser-com-linkedinmonitoring-api
- baseURL: https://ipaas.sigparser.com
  baseurl_source: declared
  description: The Meetings API from SigParser — 1 operation(s) for meetings.
  name: SigParser Meetings API
  slug: sigparser-com-meetings-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Mime API from SigParser — 1 operation(s) for mime.
  name: SigParser Mime API
  slug: sigparser-com-mime-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The NlSearch API from SigParser — 1 operation(s) for nlsearch.
  name: SigParser Nl Search API
  slug: sigparser-com-nlsearch-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The OAuthMetaDataWebsite API from SigParser — 2 operation(s) for oauthmetadatawebsite.
  name: SigParser O Auth Meta Data Website API
  slug: sigparser-com-oauthmetadatawebsite-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Objects API from SigParser — 40 operation(s) for objects.
  name: SigParser Objects API
  slug: sigparser-com-objects-api
- baseURL: https://ipaas.sigparser.com
  baseurl_source: declared
  description: The Parse API from SigParser — 9 operation(s) for parse.
  name: SigParser Parse API
  slug: sigparser-com-parse-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The PushRecordJobs API from SigParser — 4 operation(s) for pushrecordjobs.
  name: SigParser Push Record Jobs API
  slug: sigparser-com-pushrecordjobs-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Relationships API from SigParser — 4 operation(s) for relationships.
  name: SigParser Relationships API
  slug: sigparser-com-relationships-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Rules API from SigParser — 17 operation(s) for rules.
  name: SigParser Rules API
  slug: sigparser-com-rules-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Settings API from SigParser — 9 operation(s) for settings.
  name: SigParser Settings API
  slug: sigparser-com-settings-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Source API from SigParser — 15 operation(s) for source.
  name: SigParser Source API
  slug: sigparser-com-source-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The SourceDynamics API from SigParser — 2 operation(s) for sourcedynamics.
  name: SigParser Source Dynamics API
  slug: sigparser-com-sourcedynamics-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The SourceFieldMappingApprovalQueue API from SigParser — 2 operation(s) for sourcefieldmappingapprovalqueue.
  name: SigParser Source Field Mapping Approval Queue API
  slug: sigparser-com-sourcefieldmappingapprovalqueue-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The SourceGoogleSheets API from SigParser — 4 operation(s) for sourcegooglesheets.
  name: SigParser Source Google Sheets API
  slug: sigparser-com-sourcegooglesheets-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The SourceHubSpot API from SigParser — 2 operation(s) for sourcehubspot.
  name: SigParser Source Hub Spot API
  slug: sigparser-com-sourcehubspot-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The SourceOneDrive API from SigParser — 2 operation(s) for sourceonedrive.
  name: SigParser Source One Drive API
  slug: sigparser-com-sourceonedrive-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The SourceScore API from SigParser — 4 operation(s) for sourcescore.
  name: SigParser Source Score API
  slug: sigparser-com-sourcescore-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The SourceVuture API from SigParser — 2 operation(s) for sourcevuture.
  name: SigParser Source Vuture API
  slug: sigparser-com-sourcevuture-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Stripe API from SigParser — 6 operation(s) for stripe.
  name: SigParser Stripe API
  slug: sigparser-com-stripe-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Tracking API from SigParser — 1 operation(s) for tracking.
  name: SigParser Tracking API
  slug: sigparser-com-tracking-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Update API from SigParser — 3 operation(s) for update.
  name: SigParser Update API
  slug: sigparser-com-update-api
- baseURL: https://ipaas.sigparser.com
  baseurl_source: declared
  description: The User API from SigParser — 3 operation(s) for user.
  name: SigParser User API
  slug: sigparser-com-user-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The UserEnterprises API from SigParser — 6 operation(s) for userenterprises.
  name: SigParser User Enterprises API
  slug: sigparser-com-userenterprises-api
- baseURL: https://ipaas.sigparser.com
  baseurl_source: declared
  description: The Webhooks API from SigParser — 2 operation(s) for webhooks.
  name: SigParser Webhooks API
  slug: sigparser-com-webhooks-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Contact List API from SigParser — 17 operation(s) for contact list.
  name: SigParser Contact List API
  slug: sigparser-com-contact-list-api
- baseURL: https://api.sigparser.com
  baseurl_source: declared
  description: The Custom Fields API from SigParser — 16 operation(s) for custom fields.
  name: SigParser Custom Fields API
  slug: sigparser-com-custom-fields-api
artifact_total: 74
common:
- group: other
  href: https://artifacts.apis.io/sigparser-com/capabilities/sigparser-com-capability-edges.yml
  title: SigParser Business Capability Map
  type: CapabilityMap
  url: capabilities/sigparser-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sigparser-com/agentic-access/sigparser-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sigparser-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sigparser-com/plans/sigparser-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sigparser-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sigparser-com/rules/sigparser-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sigparser-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sigparser-com/json-ld/sigparser-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sigparser-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sigparser-com/vocabulary/sigparser-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sigparser-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sigparser-com/data-model/sigparser-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sigparser-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sigparser-com/authentication/sigparser-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sigparser-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sigparser-com/errors/sigparser-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigparser-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sigparser-com/conformance/sigparser-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigparser-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sigparser-com/llms/sigparser-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigparser-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sigparser-com/well-known/sigparser-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sigparser-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/sigparser-com/well-known/sigparser-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sigparser-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sigparser-com/hosts/sigparser-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigparser-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sigparser-com/vendors/sigparser-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sigparser-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sigparser.com/security/team-addendum
- group: start
  title: ''
  type: Login
  url: https://app.sigparser.com/Home/Login
- group: auth
  href: https://artifacts.apis.io/sigparser-com/security/sigparser-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigparser-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sigparser.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sigparser.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.sigparser.com/platform/export/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sigparser.com/pricing-new
- group: operate
  title: ''
  type: Support
  url: https://support.sigparser.com
- group: company
  title: ''
  type: Blog
  url: https://www.sigparser.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sigparser.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sigparser.com/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sigparser.com/privacy
created: '2026-11-24'
description: SigParser provides AI‑powered email, calendar and address‑book parsing to automatically extract contacts, companies and relationship data. It scans mailboxes, calendars and other sources, enriches records with LinkedIn and other signals, and exports to CRMs, data warehouses and marketing tools. The service emphasizes security, GDPR compliance and SOC 2 certification, and is used by thousands of businesses to build contact lists, monitor relationships and automate outreach.
image: https://cdn.prod.website-files.com/679150d1ea387fb3694f4787/679151a903527141cd33b416_sigparser-logo-wide-black.png
json_schemas:
- name: EmailParsingAPI.Controllers.EmailController+GetResponseModel
  property_count: 1
  slug: sigparser-com-email-parsing-api-controllers-email-controller-get-response-model
- name: EmailParsingAPI.EmailInputModel
  property_count: 9
  slug: sigparser-com-email-parsing-api-email-input-model
- name: EmailParsingAPI.Models.Email.FullAPIOutputModel_LegacyCase
  property_count: 29
  slug: sigparser-com-email-parsing-api-models-email-full-apioutput-model-legacy-case
- name: SigParser.EmailParsing.Models.CleanedBodyOutput
  property_count: 12
  slug: sigparser-com-sig-parser-email-parsing-models-cleaned-body-output
jsonld:
- class_count: 13
  name: Sigparser Com Context
  property_count: 94
  slug: sigparser-com-context
layout: provider
modified: '2026-11-24'
name: SigParser
nav: Providers
network: true
overview: 'SigParser publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Account API, Agent API, APIs API, and 61 more. Tagged areas include Email Parsing, Data Enrichment, CRM Integration, Security, and Software-as-a-Service.


  The SigParser catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SigParser''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: SigParser Plans Pricing
  plan_count: 10
  slug: sigparser-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: SigParser API Rules
  rule_count: 36
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 5
  slug: sigparser-com-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 50.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.74
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 57.3
    developer_ergonomics: 46.5
    discoverability: 89.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 12.5
      derived: 0
      marker_coverage: 0.0
      total: 64
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: SigParser Authentication
  slug: sigparser-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SigParser Domain Security
  slug: sigparser-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sigparser-com
tags:
- Email Parsing
- Data Enrichment
- CRM Integration
- Security
- Software-as-a-Service
website: https://www.sigparser.com/
---
