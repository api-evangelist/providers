---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Companies House Agentic Access
  operation_count: 28
  slug: companies-house-agentic-access
  summary_line: 28 operations
api_count: 3
apis:
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Charges
  name: Companies House Charges API
  slug: companies-house-charges-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Company profile
  name: Companies House Company Profile API
  slug: companies-house-companyprofile-api
- baseURL: https://document-api.company-information.service.gov.uk
  baseurl_source: declared
  description: Document Location
  name: Companies House Document Location API
  slug: companies-house-documentlocation-api
- baseURL: https://document-api.company-information.service.gov.uk
  baseurl_source: declared
  description: Document Metadata
  name: Companies House Document Metadata API
  slug: companies-house-documentmetadata-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Exemptions
  name: Companies House Exemptions API
  slug: companies-house-exemptions-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Filing history
  name: Companies House Filing History API
  slug: companies-house-filinghistory-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Insolvency
  name: Companies House Insolvency API
  slug: companies-house-insolvency-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Officer appointments
  name: Companies House Officer Appointments API
  slug: companies-house-officerappointments-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Officer disqualifications
  name: Companies House Officer Disqualifications API
  slug: companies-house-officerdisqualifications-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Officers
  name: Companies House Officers API
  slug: companies-house-officers-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Persons with significant control
  name: Companies House Persons With Significant Control API
  slug: companies-house-personswithsignificantcontrol-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Persons with significant control notifications
  name: Companies House Persons With Significant Control Notifications API
  slug: companies-house-personswithsignificantcontrolnotifications-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Registered office address
  name: Companies House Registered Office Address API
  slug: companies-house-registeredofficeaddress-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Registers
  name: Companies House Registers API
  slug: companies-house-registers-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: Search
  name: Companies House Search API
  slug: companies-house-search-api
- baseURL: https://api.company-information.service.gov.uk/
  baseurl_source: declared
  description: UK Establishments
  name: Companies House UK Establishments API
  slug: companies-house-ukestablishments-api
artifact_total: 166
collections:
- collection_type: open
  name: Companies House Public Data charges API
  slug: open-companies-house-charges-api
- collection_type: open
  name: Companies House Public Data charges filingHistory API
  slug: open-companies-house-filinghistory-api
- collection_type: open
  name: Companies House Public Data charges insolvency API
  slug: open-companies-house-insolvency-api
- collection_type: open
  name: Companies House Public Data charges officerDisqualifications API
  slug: open-companies-house-officerdisqualifications-api
- collection_type: open
  name: Companies House Public Data charges officers API
  slug: open-companies-house-officers-api
- collection_type: open
  name: Companies House Public Data charges personsWithSignificantControl API
  slug: open-companies-house-personswithsignificantcontrol-api
- collection_type: open
  name: Companies House Public Data charges registeredOfficeAddress API
  slug: open-companies-house-registeredofficeaddress-api
- collection_type: open
  name: Companies House Public Data charges search API
  slug: open-companies-house-search-api
common:
- group: design
  href: https://artifacts.apis.io/companies-house/rules/companies-house-rules.yml
  title: ''
  type: Spectral
  url: rules/companies-house-rules.yml
- group: design
  href: https://artifacts.apis.io/companies-house/rules/companies-house-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/companies-house-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/companies-house/json-ld/companies-house-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/companies-house-context.jsonld
- group: agent
  href: https://artifacts.apis.io/companies-house/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/companies-house/data-model/companies-house-data-model.yml
  title: ''
  type: DataModel
  url: data-model/companies-house-data-model.yml
- group: operate
  href: https://artifacts.apis.io/companies-house/changelog/companies-house-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/companies-house-changelog.yml
- group: design
  href: https://artifacts.apis.io/companies-house/conventions/companies-house-conventions.yml
  title: ''
  type: Conventions
  url: conventions/companies-house-conventions.yml
- group: start
  href: https://artifacts.apis.io/companies-house/sandbox/companies-house-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/companies-house-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gov.uk/help/report-vulnerability
- group: operate
  href: https://artifacts.apis.io/companies-house/lifecycle/companies-house-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/companies-house-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/companies-house/lifecycle/companies-house-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/companies-house-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/companies-house/errors/companies-house-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/companies-house-problem-types.yml
- group: design
  href: https://artifacts.apis.io/companies-house/conformance/companies-house-conformance.yml
  title: ''
  type: Conformance
  url: conformance/companies-house-conformance.yml
- group: other
  href: https://artifacts.apis.io/companies-house/overlays/companies-house-document-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/companies-house-document-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/companies-house/hosts/companies-house-hosts.yml
  title: ''
  type: Hosts
  url: hosts/companies-house-hosts.yml
- group: build
  href: https://artifacts.apis.io/companies-house/integrations/companies-house-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/companies-house-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/companies-house/vendors/companies-house-vendors.yml
  title: ''
  type: Vendors
  url: vendors/companies-house-vendors.yml
- group: build
  href: https://artifacts.apis.io/companies-house/packages/companies-house-packages.yml
  title: ''
  type: SDKs
  url: packages/companies-house-packages.yml
- group: build
  href: https://artifacts.apis.io/companies-house/packages/companies-house-packages.yml
  title: ''
  type: Packages
  url: packages/companies-house-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gov.uk/help/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.gov.uk/help
- group: start
  title: ''
  type: SignUp
  url: https://developer.company-information.service.gov.uk/how-to-create-an-application
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gov.uk/help/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.gov.uk/search/news-and-communications?organisations%5B%5D=companies-house&parent=companies-house
- group: company
  title: ''
  type: NewsroomRSS
  url: https://www.gov.uk/government/organisations/companies-house.atom
- group: other
  href: https://artifacts.apis.io/companies-house/capabilities/companies-house-capability-edges.yml
  title: Companies House Business Capability Map
  type: CapabilityMap
  url: capabilities/companies-house-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/companies-house/agentic-access/companies-house-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/companies-house-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/companies-house/security/companies-house-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/companies-house-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/companies-house/security/companies-house-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/companies-house-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/companies-house/authentication/companies-house-authentication.yml
  title: ''
  type: Authentication
  url: authentication/companies-house-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gov.uk/government/organisations/companies-house
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.company-information.service.gov.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.company-information.service.gov.uk/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer-specs.company-information.service.gov.uk/companies-house-public-data-api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.company-information.service.gov.uk/get-started
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/companieshouse
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/companies-house
- group: company
  title: ''
  type: Blog
  url: https://companieshouse.blog.gov.uk
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.company-information.service.gov.uk/overview
- group: operate
  title: ''
  type: StatusPage
  url: https://forum.companieshouse.gov.uk/c/api-changes/7
- group: other
  title: ''
  type: X
  url: https://x.com/CompaniesHouse
- group: operate
  title: ''
  type: Forums
  url: https://forum.companieshouse.gov.uk
- group: auth
  title: ''
  type: Authentication
  url: https://developer-specs.company-information.service.gov.uk/guides/authorisation
- group: commercial
  href: https://artifacts.apis.io/companies-house/plans/companies-house-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/companies-house-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/companies-house/rate-limits/companies-house-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/companies-house-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/companies-house/finops/companies-house-finops.yml
  title: ''
  type: FinOps
  url: finops/companies-house-finops.yml
- group: design
  href: https://artifacts.apis.io/companies-house/vocabulary/companies-house-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/companies-house-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/companies-house/json-ld/companies-house-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/companies-house-context.jsonld
- group: company
  title: ''
  type: BlogRSS
  url: https://companieshouse.blog.gov.uk/feed/
- group: start
  href: https://artifacts.apis.io/companies-house/blogs/blogs.json
  title: ''
  type: BlogIndex
  url: blogs/blogs.json
created: '2026-06-12'
description: Companies House is the UK government executive agency and trading fund responsible for incorporating and dissolving limited companies and registering company information in Great Britain. The Companies House REST API provides a free, open, and standardised way to search and retrieve company registration data, including company profiles, officer appointments, persons of significant control, filing history, charges, and insolvency records. Developers can also access a real-time Streaming API that delivers changes to Companies House data as they happen, enabling applications to stay up-to-date without polling. Authentication is handled via API key using HTTP Basic Auth, and all access is provided free of charge with a generous rate limit.
examples:
- key_count: 28
  name: Companies House Examples
  slug: companies-house-examples
finops:
- has_sources: false
  method: generated
  name: Companies House Finops
  primary_unit: ''
  service_category: ''
  slug: companies-house-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/companies-house.png
json_schemas:
- name: accountInformation
  property_count: 3
  slug: accountinformation
- name: accountingReferenceDate
  property_count: 2
  slug: accountingreferencedate
- name: accountPeriodFrom
  property_count: 2
  slug: accountperiodfrom
- name: accountPeriodTo
  property_count: 2
  slug: accountperiodto
- name: accountsInformation
  property_count: 6
  slug: accountsinformation
- name: accountsRequired
  property_count: 2
  slug: accountsrequired
- name: address
  property_count: 9
  slug: address
- name: Registered Office Address
  property_count: 6
  slug: advanced_company_registered_office_address
- name: advanced_top_hit
  property_count: 0
  slug: advanced_top_hit
- name: advancedCompany
  property_count: 11
  slug: advancedcompany
- name: A list of companies
  property_count: 5
  slug: advancedcompanysearch
- name: alphabetical_top_hit
  property_count: 0
  slug: alphabetical_top_hit
- name: Alphabetical company
  property_count: 7
  slug: alphabeticalcompany
- name: List of companies
  property_count: 3
  slug: alphabeticalcompanysearch
- name: alterationsDesc
  property_count: 3
  slug: alterationsdesc
- name: annotation
  property_count: 3
  slug: annotation
- name: annualReturnInformation
  property_count: 4
  slug: annualreturninformation
- name: appointedTo
  property_count: 3
  slug: appointedto
- name: appointmentLinkTypes
  property_count: 1
  slug: appointmentlinktypes
- name: appointmentList
  property_count: 10
  slug: appointmentlist
- name: associatedFiling
  property_count: 3
  slug: associatedfiling
- name: branchCompanyDetails
  property_count: 3
  slug: branchcompanydetails
- name: case
  property_count: 6
  slug: case
- name: caseDates
  property_count: 2
  slug: casedates
- name: charge_links
  property_count: 1
  slug: charge_links
- name: chargeDetails
  property_count: 21
  slug: chargedetails
- name: chargeList
  property_count: 6
  slug: chargelist
- name: classificationDesc
  property_count: 2
  slug: classificationdesc
- name: CommonSearch
  property_count: 4
  slug: commonsearch
- name: CommonSearchItems
  property_count: 6
  slug: commonsearchitems
- name: companyDetails
  property_count: 5
  slug: companydetails
- name: companyExemptions
  property_count: 4
  slug: companyexemptions
- name: companyInsolvency
  property_count: 3
  slug: companyinsolvency
- name: companyProfile
  property_count: 32
  slug: companyprofile
- name: companyRegister
  property_count: 5
  slug: companyregister
- name: CompanySearch
  property_count: 2
  slug: companysearch
- name: CompanySearchItems
  property_count: 8
  slug: companysearchitems
- name: companyUKEstablishments
  property_count: 4
  slug: companyukestablishments
- name: confirmationOfStatementInformation
  property_count: 4
  slug: confirmationofstatementinformation
- name: contactDetails
  property_count: 1
  slug: contactdetails
- name: corporateAnnotation
  property_count: 3
  slug: corporateannotation
- name: corporateDisqualification
  property_count: 9
  slug: corporatedisqualification
- name: corporateIdent
  property_count: 5
  slug: corporateident
- name: dateOfBirth
  property_count: 2
  slug: dateofbirth
- name: diclosureTransparencyRulesChapterFiveAppliesItem
  property_count: 2
  slug: diclosuretransparencyruleschapterfiveappliesitem
- name: disqualification
  property_count: 11
  slug: disqualification
- name: DisqualifiedOfficerAddress
  property_count: 7
  slug: disqualifiedofficeraddress
- name: DisqualifiedOfficerSearch
  property_count: 2
  slug: disqualifiedofficersearch
- name: DisqualifiedOfficerSearchItems
  property_count: 4
  slug: disqualifiedofficersearchitems
- name: Registered Office Address
  property_count: 4
  slug: dissolved_company_registered_office_address
- name: dissolved_top_hit
  property_count: 0
  slug: dissolved_top_hit
- name: Dissolved company
  property_count: 10
  slug: dissolvedcompany
- name: List of dissolved companies
  property_count: 5
  slug: dissolvedcompanysearch
- name: exemptionItem
  property_count: 2
  slug: exemptionitem
- name: exemptions
  property_count: 5
  slug: exemptions
- name: fileWithin
  property_count: 1
  slug: filewithin
- name: filingHistoryItem
  property_count: 13
  slug: filinghistoryitem
- name: filingHistoryItemLinks
  property_count: 2
  slug: filinghistoryitemlinks
- name: filingHistoryList
  property_count: 7
  slug: filinghistorylist
- name: foreignCompanyDetails
  property_count: 8
  slug: foreigncompanydetails
- name: formerNames
  property_count: 2
  slug: formernames
- name: insolvency_case_links
  property_count: 1
  slug: insolvency_case_links
- name: insolvency_cases
  property_count: 2
  slug: insolvency_cases
- name: itemLinkTypes
  property_count: 2
  slug: itemlinktypes
- name: last_variation
  property_count: 3
  slug: last_variation
- name: lastAccounts
  property_count: 4
  slug: lastaccounts
- name: links
  property_count: 1
  slug: links
- name: linksDirectorsRegister
  property_count: 1
  slug: linksdirectorsregister
- name: linksItems
  property_count: 1
  slug: linksitems
- name: linksListLLPMembers
  property_count: 1
  slug: linkslistllpmembers
- name: linksListLLPUsualResidentialAddress
  property_count: 1
  slug: linkslistllpusualresidentialaddress
- name: linksListMembers
  property_count: 1
  slug: linkslistmembers
- name: linksListUsualResidentialAddress
  property_count: 1
  slug: linkslistusualresidentialaddress
- name: LinksModel
  property_count: 1
  slug: linksmodel
- name: linksPersonsWithSignificantControlRegister
  property_count: 1
  slug: linkspersonswithsignificantcontrolregister
- name: linksSecretaryRegister
  property_count: 1
  slug: linkssecretaryregister
- name: linksType
  property_count: 11
  slug: linkstype
- name: linkTypes
  property_count: 1
  slug: linktypes
- name: MatchesModel
  property_count: 3
  slug: matchesmodel
- name: nameElements
  property_count: 5
  slug: nameelements
- name: naturalDisqualification
  property_count: 13
  slug: naturaldisqualification
- name: nextAccounts
  property_count: 4
  slug: nextaccounts
- name: notificationList
  property_count: 11
  slug: notificationlist
- name: OfficerAddress
  property_count: 9
  slug: officeraddress
- name: officerAppointmentSummary
  property_count: 19
  slug: officerappointmentsummary
- name: OfficerDateOfBirth
  property_count: 2
  slug: officerdateofbirth
- name: officerLinkTypes
  property_count: 1
  slug: officerlinktypes
- name: officerList
  property_count: 9
  slug: officerlist
- name: OfficerSearch
  property_count: 2
  slug: officersearch
- name: OfficerSearchItems
  property_count: 5
  slug: officersearchitems
- name: officerSummary
  property_count: 20
  slug: officersummary
- name: originatingRegistry
  property_count: 2
  slug: originatingregistry
- name: particularDesc
  property_count: 7
  slug: particulardesc
- name: permission_to_act
  property_count: 4
  slug: permission_to_act
- name: persons_entitled
  property_count: 1
  slug: persons_entitled
- name: PersonswithsignificantcontrolAddress
  property_count: 9
  slug: personswithsignificantcontroladdress
- name: PersonswithsignificantcontrolDateOfBirth
  property_count: 2
  slug: personswithsignificantcontroldateofbirth
- name: PersonswithsignificantcontrolSearch
  property_count: 2
  slug: personswithsignificantcontrolsearch
- name: PersonswithsignificantcontrolSearchItems
  property_count: 5
  slug: personswithsignificantcontrolsearchitems
- name: practitionerAddress
  property_count: 6
  slug: practitioneraddress
- name: practitioners
  property_count: 5
  slug: practitioners
- name: Previous company name
  property_count: 4
  slug: previous_company_name
- name: previousCompanyNames
  property_count: 3
  slug: previouscompanynames
- name: principalOfficeAddress
  property_count: 9
  slug: principalofficeaddress
- name: pscExemptAsSharesAdmittedOnMarketItem
  property_count: 2
  slug: pscexemptassharesadmittedonmarketitem
- name: pscExemptAsTradingOnEuRegualatedMarketItem
  property_count: 2
  slug: pscexemptastradingoneuregualatedmarketitem
- name: pscExemptAsTradingOnRegulatedMarketItem
  property_count: 2
  slug: pscexemptastradingonregulatedmarketitem
- name: pscExemptAsTradingOnUkRegualatedMarketItem
  property_count: 2
  slug: pscexemptastradingonukregualatedmarketitem
- name: reason
  property_count: 4
  slug: reason
- name: registeredItems
  property_count: 3
  slug: registereditems
- name: registeredOfficeAddress
  property_count: 9
  slug: registeredofficeaddress
- name: registerListDirectors
  property_count: 3
  slug: registerlistdirectors
- name: registerListLLPMembers
  property_count: 3
  slug: registerlistllpmembers
- name: registerListLLPUsualResidentialAddress
  property_count: 3
  slug: registerlistllpusualresidentialaddress
- name: registerListMembers
  property_count: 3
  slug: registerlistmembers
- name: registerListPersonsWithSignificantControl
  property_count: 3
  slug: registerlistpersonswithsignificantcontrol
- name: registerListSecretaries
  property_count: 3
  slug: registerlistsecretaries
- name: registerListUsualResidentialAddress
  property_count: 3
  slug: registerlistusualresidentialaddress
- name: registers
  property_count: 7
  slug: registers
- name: resolution
  property_count: 6
  slug: resolution
- name: Search
  property_count: 2
  slug: search
- name: SearchItems
  property_count: 3
  slug: searchitems
- name: securedDetailsDesc
  property_count: 2
  slug: secureddetailsdesc
- name: self_links
  property_count: 1
  slug: self_links
- name: serviceAddress
  property_count: 8
  slug: serviceaddress
- name: transaction_links
  property_count: 2
  slug: transaction_links
- name: transactions
  property_count: 4
  slug: transactions
jsonld:
- class_count: 0
  name: Companies House Context
  property_count: 60
  slug: companies-house-context
layout: provider
modified: '2026-06-12'
name: Companies House
nav: Providers
network: true
overview: 'Companies House publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Charges API, Company Profile API, Document Location API, and 13 more. Tagged areas include Companies, UK Government, Business Registration, Company Search, and Officers.


  The Companies House catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Companies House''s developer surface includes changelog, sandbox, support, signup flow, authentication, documentation, API reference, and 43 more developer resources.'
plans:
- name: Companies House Plans Pricing
  plan_count: 2
  slug: companies-house-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Companies House Rate Limits
  slug: companies-house-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Companies House — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: companies-house-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Companies House API Rules
  rule_count: 34
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 13
  slug: companies-house-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 13.3
      score: 29.8
      weight: 0.15
    base: 59.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.18
  coverage:
    artifact_dirs: 39
    catalog_earned: 72.4
    catalog_earned_first_party: 8.0
    catalog_gap: 42.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 45.5
    contract_quality: 62.3
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/companies-house/companies-house-2026-06-20T174828.png
security:
- kind: authentication
  name: Companies House Authentication
  slug: companies-house-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Companies House Domain Security
  slug: companies-house-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Companies House Vulnerability Disclosure
  slug: companies-house-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: companies-house-enrich-company-due-diligence
  slug: companies-house-enrich-company-due-diligence
  url: https://artifacts.apis.io/companies-house/skills/companies-house-enrich-company-due-diligence.md
- name: companies-house-find-and-profile-company
  slug: companies-house-find-and-profile-company
  url: https://artifacts.apis.io/companies-house/skills/companies-house-find-and-profile-company.md
- name: companies-house-retrieve-filing-document
  slug: companies-house-retrieve-filing-document
  url: https://artifacts.apis.io/companies-house/skills/companies-house-retrieve-filing-document.md
- name: companies-house-screen-officer-disqualifications
  slug: companies-house-screen-officer-disqualifications
  url: https://artifacts.apis.io/companies-house/skills/companies-house-screen-officer-disqualifications.md
slug: companies-house
tags:
- Companies
- UK Government
- Business Registration
- Company Search
- Officers
- Filing History
- Insolvency
- Charges
- Persons of Significant Control
- Open Data
website: https://www.gov.uk/government/organisations/companies-house
---
