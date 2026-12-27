---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1541
  human_in_the_loop: 34
  name: insureMO Agentic Access
  operation_count: 2880
  slug: insuremo-com-agentic-access
  summary_line: 2880 operations · 1541 acting · 34 human-in-the-loop
api_count: 69
apis:
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: 'insureMO''s API platform of atomic insurance APIs covering product, quote, proposal, policy, endorsement, billing, claims and servicing, plus non-insurance (workflow, document, communication, payment) '
  name: insureMO API Platform
  slug: insuremo-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: BCP stands for billing, collection and payment. This module provides an API that enables the transmission of transaction bill data from various business systems—such as policy issuance or claim settle
  name: insureMO bcp API
  slug: insuremo-bcp-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This section maintains all APIs for customer creation, maintenance and search/load through various conditions In current design, customer is an independent module which is not part of the party module
  name: insureMO customer API
  slug: insuremo-customer-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: There could be continuous business amendments to be made after policy is issued which is called an endorsement.Similar to proposal APIs for new business, endorsement transactions also have a set of ba
  name: insureMO endorsement API
  slug: insuremo-endorsement-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Different from URP module which controls the login via internal system, there are scenarios where insurer or channels need to provide API to manage external accounts especially those coming from end c
  name: insureMO member API
  slug: insuremo-member-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Party APIs are designed all actions to manage information including different types of Party (not customers) such as employee, adjuster, coinsurance company, reinsurance company etc.Party is a separat
  name: insureMO party API
  slug: insuremo-party-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This SDK API is only applicable for those transaction which happens after policy is issued.It will not include policy issue (refer to proposalSdk) or endorsement transaction (refer to endorsementSdk).
  name: insureMO policy API
  slug: insuremo-policy-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: 'This section maintain API for product related AP which mainly consists of two parts: getproduct related information which has been pre-configured in the system for runtime and save product related inf'
  name: insureMO product API
  slug: insuremo-product-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This section provides a list of all the actions of the proposal APIs to perform those such as create,save,calculate,issuance as well as proposal/policy number generation to cater the fundamental trans
  name: insureMO proposal API
  slug: insuremo-proposal-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Nowadays, insurance business is conducted more and more in a digital way. Customer can easily get insurance quote from various channels to make pricing comparision or even quote just out of curiosity.
  name: insureMO quotation API
  slug: insuremo-quotation-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This section maintains API to manage basic sales channel information. It includes basic sales channel entity mangement, sales license management and agreement & commission rate management.It targets t
  name: insureMO saleschannel API
  slug: insuremo-saleschannel-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Underwriting is a key process for risk control. Basially, there will be two types of APIs provided in this SDK. 1. Underwriting rule check API which includes underwriting rule firing for quotation, pr
  name: insureMO underwriting API
  slug: insuremo-underwriting-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the glspa service in the Life Insurance group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO glspa API
  slug: insuremo-glspa-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the liparepo service in the Life Insurance group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO liparepo API
  slug: insuremo-liparepo-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the liparty service in the Life Insurance group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO liparty API
  slug: insuremo-liparty-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This service exposes Lipd APIs based on ICS product engine and Spock calculation engine.
  name: insureMO lipd API
  slug: insuremo-lipd-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This service exposes policy administration APIs based on lipd service.
  name: insureMO lipdex API
  slug: insuremo-lipdex-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the iclaimbusiness service in the Claim group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO iclaimbusiness API
  slug: insuremo-iclaimbusiness-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the iclaimconfiguration service in the Claim group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO iclaimconfiguration API
  slug: insuremo-iclaimconfiguration-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the iclaimorchestration service in the Claim group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO iclaimorchestration API
  slug: insuremo-iclaimorchestration-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Product export service for DIPL products
  name: insureMO dipl API
  slug: insuremo-dipl-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the spock service in the Business Extensions group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO spock API
  slug: insuremo-spock-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the xri service in the Business Extensions group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO xri API
  slug: insuremo-xri-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: '. # AI QA Service <!-- ReDoc-Inject: <security-definitions> -->'
  name: insureMO genai API
  slug: insuremo-genai-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This module provides a series of APIs for user permission management, including the creation, query, and management of branches, users, and authority.
  name: insureMO appurp API
  slug: insuremo-appurp-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This document defines the API specifications for the attachment-core service, primarily used for managing and operating business-related attachments and documents. The core functionalities include upl
  name: insureMO attachment API
  slug: insuremo-attachment-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Batch is a basic module which allows certain sets of system programs to run at scheduled times. It aims to help automate the running of some system programs or withstand the pressure of system perform
  name: insureMO batch API
  slug: insuremo-batch-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: The insurance administration system necessitates storing vast amounts of configuration data. It is super important to efficiently cache these data for better system performance and experience.
  name: insureMO cache API
  slug: insuremo-cache-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the connecthub service in the Common Services group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO connecthub API
  slug: insuremo-connecthub-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This module is used for currency setting. Due to different countries using different currencies, this module can configure local currencies based on different countries or regions, or obtain locally a
  name: insureMO currency API
  slug: insuremo-currency-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the dd service in the Common Services group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO dd API
  slug: insuremo-dd-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Uploading and managing various types of business documents are crucial for conducting insurance business operations. Through our Document Management System (DMS) API, users can effortlessly upload and
  name: insureMO dms API
  slug: insuremo-dms-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This document defines the API specifications for the platform-busi-config service, focusing on internationalization (i18n) and multilingual support functionalities, including managing I18n codes, retr
  name: insureMO i18n API
  slug: insuremo-i18n-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the notifier service in the Common Services group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO notifier API
  slug: insuremo-notifier-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Numbering API can be called to generate sequence for all transaction numbers such as policy no, endorsement no, claim no etc. Normally, all our busienss API will already contain numbering generation f
  name: insureMO numbering API
  slug: insuremo-numbering-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This document defines the API specifications for the platform-pub service, providing functionalities such as diary management, letter and note task operations, data signature and masking, and upload t
  name: insureMO pub API
  slug: insuremo-pub-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: 'This document describes the API for executing business rules within a domain context. It provides endpoints to execute rules based on domain codes, returning rule results that include actions, object '
  name: insureMO rules API
  slug: insuremo-rules-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Normally, user should refer to business domain SDK to achieve business search requirement instead of this SDK.
  name: insureMO search API
  slug: insuremo-search-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Seata server provides API to ensure the transaction consistency for the remote call in the micro-service context.
  name: insureMO seata API
  slug: insuremo-seata-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: 'This section maintain API to fetch table details (code table,data table, global parameter, rate table or configuration Table) or lookup table values based on conditions. The mentioned table must have '
  name: insureMO tables API
  slug: insuremo-tables-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: For all tables (code table,data table, global parameter, rate table or configuration Table),InsureMO already provides default UI.This SDK is only useful in some cases when user might feel current user
  name: insureMO tablesmgmt API
  slug: insuremo-tablesmgmt-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This sections provides API to get workday for business related working day rule judgment.
  name: insureMO workday API
  slug: insuremo-workday-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: This section provides APIs for all workflow operations.
  name: insureMO workflow API
  slug: insuremo-workflow-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Audit service can be used to capture the operation history during business.
  name: insureMO audit API
  slug: insuremo-audit-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: A connector to AWS S3, Azure Storage, Alicloud OSS, SharePoint which allows you to configure the bucket and store physical files in any location. It is more suitable for technical scenarios such as fi
  name: insureMO clouddisk API
  slug: insuremo-clouddisk-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: A ETCD based key-value configuration service which supports multi-tenancy.
  name: insureMO configcenter API
  slug: insuremo-configcenter-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Email Channel APIs. Provides email sending, account management, sender management, template management, blacklist management, and MFA email verification.
  name: insureMO email API
  slug: insuremo-email-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Key Management Service (KMS) is a managed service that makes it easy for you to create and control the cryptographic keys that are used to protect your data.
  name: insureMO kms API
  slug: insuremo-kms-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the logv2 service in the Ecosystem group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO logv2 API
  slug: insuremo-logv2-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: 'MCP configuration management APIs of eco-service. Manage MCP Server/Tool/Prompt configurations. Not here: the APIs consumed by MCP server instances, and the export/import transfer pair whose payload s'
  name: insureMO mcp API
  slug: insuremo-mcp-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: OCR capability APIs of eco-service. Multi-vendor OCR config management and recognition processing.
  name: insureMO ocr API
  slug: insuremo-ocr-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: A service to manage the printing tasks, query out the print tasks in terms of transaction numbers. Can be used together with Document Generation Service..
  name: insureMO printv3 API
  slug: insuremo-printv3-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: SMS and Voice Channel APIs. Provides SMS/Voice message sending, account management, template management, signature management, and MFA verification via SMS and voice call.
  name: insureMO smsvoice API
  slug: insuremo-smsvoice-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Social Messaging Channel APIs. Sends WhatsApp, WeChat Official Account and LINE messages through one API, with account management (including sharing across tenants) and channel-neutral template manage
  name: insureMO social API
  slug: insuremo-social-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: Verification Service APIs. Provides unified identity verification through multiple channels including email, SMS, voice call, social messaging (WhatsApp, WeChat, LINE), TOTP authenticator apps, CAPTCH
  name: insureMO verification API
  slug: insuremo-verification-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the claimatomic service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO claimatomic API
  slug: insuremo-claimatomic-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the claimauxiliary service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO claimauxiliary API
  slug: insuremo-claimauxiliary-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the claimbusiness service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO claimbusiness API
  slug: insuremo-claimbusiness-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the claimconfiguration service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO claimconfiguration API
  slug: insuremo-claimconfiguration-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the claimorchestration service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO claimorchestration API
  slug: insuremo-claimorchestration-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the claimportal service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO claimportal API
  slug: insuremo-claimportal-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the claimpreauth service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO claimpreauth API
  slug: insuremo-claimpreauth-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the claimpurefnol service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO claimpurefnol API
  slug: insuremo-claimpurefnol-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the dorami service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO dorami API
  slug: insuremo-dorami-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the litepa service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO litepa API
  slug: insuremo-litepa-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the literepo service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO literepo API
  slug: insuremo-literepo-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the liteul service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO liteul API
  slug: insuremo-liteul-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the liteulrepo service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO liteulrepo API
  slug: insuremo-liteulrepo-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the magneto service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO magneto API
  slug: insuremo-magneto-api
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO SDK API contract for the pd service in the Legacy group, published as OpenAPI 3.1 at docs.insuremo.com.
  name: insureMO pd API
  slug: insuremo-pd-api
artifact_total: 323
collections:
- collection_type: postman
  name: InsureMO API
  slug: postman-insuremo-com-api-sample
common:
- group: other
  href: https://artifacts.apis.io/insuremo-com/vendors/insuremo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insuremo-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/insuremo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/conventions/insuremo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/insuremo-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/insuremo-com/agentic-access/insuremo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/insuremo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/errors/insuremo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insuremo-com-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/insuremo-com/authentication/insuremo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insuremo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/insuremo-com/scopes/insuremo-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/insuremo-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/rules/insuremo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/insuremo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/json-ld/insuremo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insuremo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/insuremo-com/vocabulary/insuremo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insuremo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/data-model/insuremo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insuremo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/conformance/insuremo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insuremo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insuremo-com/well-known/insuremo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insuremo-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/insuremo-com/llms/insuremo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insuremo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/insuremo-com/mcp/insuremo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/insuremo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/insuremo-com/hosts/insuremo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insuremo-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://insuremo.com/en/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InsureMO
- group: auth
  href: https://artifacts.apis.io/insuremo-com/security/insuremo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insuremo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insuremo.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.insuremo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.insuremo.com/
- group: company
  title: ''
  type: Blog
  url: https://insuremo.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insuremo.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insuremo.com/en/site-terms
- group: commercial
  href: https://artifacts.apis.io/insuremo-com/terms/insuremo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insuremo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insuremo-com/privacy/insuremo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insuremo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/insuremo-com/eligibility/insuremo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/insuremo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/insuremo-com/ai-preferences/insuremo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/insuremo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/insuremo-com/data-license/insuremo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/insuremo-com-data-license.yml
created: '2026-10-28'
description: insureMO is an AI-ready insurance middle-office platform offering API, data and AI services for insurers, channels, tech companies and partners. Its API platform exposes atomic insurance APIs for product, quote, proposal, policy, endorsement, billing, claims and servicing, published per service as OpenAPI 3.1 on docs.insuremo.com, alongside pre-built agent capabilities, rule checking and integration tools that accelerate product development and digital distribution.
image: https://insuremo.com/og-default.jpg
json_schemas:
- name: AddEmailAccountRequest
  property_count: 23
  slug: insuremo-com-add-email-account-request
- name: AddSmsAccountRequest
  property_count: 14
  slug: insuremo-com-add-sms-account-request
- name: AddSocialAccountRequest
  property_count: 7
  slug: insuremo-com-add-social-account-request
- name: AddTOTPModuleRequest
  property_count: 9
  slug: insuremo-com-add-totpmodule-request
- name: AllTrans
  property_count: 3
  slug: insuremo-com-all-trans
- name: ApplyInvestPremRequest
  property_count: 17
  slug: insuremo-com-apply-invest-prem-request
- name: AppraisalApprovalSaveRequest
  property_count: 4
  slug: insuremo-com-appraisal-approval-save-request
- name: Arap
  property_count: 90
  slug: insuremo-com-arap
- name: AssignTaskPayload
  property_count: 8
  slug: insuremo-com-assign-task-payload
- name: AttachDocTypeVO
  property_count: 5
  slug: insuremo-com-attach-doc-type-vo
- name: AttachInfo
  property_count: 21
  slug: insuremo-com-attach-info
- name: AttachShareCreateRequest
  property_count: 7
  slug: insuremo-com-attach-share-create-request
- name: AttachmentCopyVO
  property_count: 7
  slug: insuremo-com-attachment-copy-vo
- name: AuditSyncMessageV2
  property_count: 12
  slug: insuremo-com-audit-sync-message-v2
- name: AutoUnderwriting
  property_count: 20
  slug: insuremo-com-auto-underwriting
- name: BatchExecutionBase
  property_count: 50
  slug: insuremo-com-batch-execution-base
- name: BizTransaction
  property_count: 96
  slug: insuremo-com-biz-transaction
- name: BlackList
  property_count: 26
  slug: insuremo-com-black-list
- name: BranchEntity
  property_count: 26
  slug: insuremo-com-branch-entity
- name: BucketRecallReFillingServiceResponse
  property_count: 15
  slug: insuremo-com-bucket-recall-re-filling-service-response
- name: BusinessCodeTable
  property_count: 35
  slug: insuremo-com-business-code-table
- name: BusinessCodeTableValue
  property_count: 6
  slug: insuremo-com-business-code-table-value
- name: BusinessDataTableRecord
  property_count: 9
  slug: insuremo-com-business-data-table-record
- name: BusinessDataTable
  property_count: 18
  slug: insuremo-com-business-data-table
- name: CacheBroadcastMessage
  property_count: 11
  slug: insuremo-com-cache-broadcast-message
- name: CalculateAlterationRequest
  property_count: 12
  slug: insuremo-com-calculate-alteration-request
- name: CalculateExtraPremiumByMembersResponse
  property_count: 11
  slug: insuremo-com-calculate-extra-premium-by-members-response
- name: CalculatePremiumByMembersResponse
  property_count: 11
  slug: insuremo-com-calculate-premium-by-members-response
- name: ChangeBenefitPlanResponse
  property_count: 11
  slug: insuremo-com-change-benefit-plan-response
- name: ChangeDobOrGenderResponse
  property_count: 11
  slug: insuremo-com-change-dob-or-gender-response
- name: ChangeFamilyTypeResponse
  property_count: 11
  slug: insuremo-com-change-family-type-response
- name: ClaimAccumulation
  property_count: 27
  slug: insuremo-com-claim-accumulation
- name: ClaimCasePayee
  property_count: 53
  slug: insuremo-com-claim-case-payee
- name: ClaimCase
  property_count: 111
  slug: insuremo-com-claim-case
- name: ClaimPolicy
  property_count: 72
  slug: insuremo-com-claim-policy
- name: ClaimRequestForm
  property_count: 76
  slug: insuremo-com-claim-request-form
- name: ClaimTaskInstance
  property_count: 38
  slug: insuremo-com-claim-task-instance
- name: CloudCompleteTaskPayload
  property_count: 8
  slug: insuremo-com-cloud-complete-task-payload
- name: CloudStartProcessPayload
  property_count: 7
  slug: insuremo-com-cloud-start-process-payload
- name: CloudTask
  property_count: 21
  slug: insuremo-com-cloud-task
- name: CloudUpdateTaskPayload
  property_count: 10
  slug: insuremo-com-cloud-update-task-payload
- name: CodeTableConditionRuntimeVo
  property_count: 8
  slug: insuremo-com-code-table-condition-runtime-vo
- name: CodeTableConditionVo
  property_count: 8
  slug: insuremo-com-code-table-condition-vo
- name: CodeTableResult
  property_count: 2
  slug: insuremo-com-code-table-result
- name: CodeTableVo
  property_count: 6
  slug: insuremo-com-code-table-vo
- name: Collection
  property_count: 85
  slug: insuremo-com-collection
- name: CommBindingSaveRequest
  property_count: 26
  slug: insuremo-com-comm-binding-save-request
- name: CommContextDefinitionSaveRequest
  property_count: 9
  slug: insuremo-com-comm-context-definition-save-request
- name: CommDefinitionSaveRequest
  property_count: 15
  slug: insuremo-com-comm-definition-save-request
- name: CommExecutionDetail
  property_count: 67
  slug: insuremo-com-comm-execution-detail
- name: CommInteraction
  property_count: 26
  slug: insuremo-com-comm-interaction
- name: CommTaskSubmitRequest
  property_count: 13
  slug: insuremo-com-comm-task-submit-request
- name: CommissionSettlement
  property_count: 45
  slug: insuremo-com-commission-settlement
- name: CommonModel
  property_count: 4
  slug: insuremo-com-common-model
- name: CompanyCustomer
  property_count: 32
  slug: insuremo-com-company-customer
- name: CompressObjectsRequest
  property_count: 4
  slug: insuremo-com-compress-objects-request
- name: ConfigTableDefinition
  property_count: 11
  slug: insuremo-com-config-table-definition
- name: ConfigsDataResponse
  property_count: 7
  slug: insuremo-com-configs-data-response
- name: Configs
  property_count: 8
  slug: insuremo-com-configs
- name: Content
  property_count: 9
  slug: insuremo-com-content
- name: CopyFileDto
  property_count: 7
  slug: insuremo-com-copy-file-dto
- name: CopyObjectRequest
  property_count: 9
  slug: insuremo-com-copy-object-request
- name: CreateBucketRequest
  property_count: 10
  slug: insuremo-com-create-bucket-request
- name: CreateConfigRequest
  property_count: 9
  slug: insuremo-com-create-config-request
- name: CreatePrintTask
  property_count: 23
  slug: insuremo-com-create-print-task
- name: CsApplication
  property_count: 33
  slug: insuremo-com-cs-application
- name: CurrencyExchangeRate
  property_count: 7
  slug: insuremo-com-currency-exchange-rate
- name: CurrencySetting
  property_count: 3
  slug: insuremo-com-currency-setting
- name: CurrencyType
  property_count: 5
  slug: insuremo-com-currency-type
- name: Customer
  property_count: 41
  slug: insuremo-com-customer
- name: DataResponseModel-array_PrintTaskHistory
  property_count: 7
  slug: insuremo-com-data-response-model-array-print-task-history
- name: DataResponseModel-ReturnResultFileBase64
  property_count: 7
  slug: insuremo-com-data-response-model-return-result-file-base64
- name: DataResponseModel
  property_count: 7
  slug: insuremo-com-data-response-model
- name: DDObjectFieldBindingMetadata
  property_count: 30
  slug: insuremo-com-ddobject-field-binding-metadata
- name: DecryptRequest
  property_count: 4
  slug: insuremo-com-decrypt-request
- name: DeleteConfigRequest
  property_count: 3
  slug: insuremo-com-delete-config-request
- name: DiaryEntity
  property_count: 19
  slug: insuremo-com-diary-entity
- name: DmsDocument
  property_count: 24
  slug: insuremo-com-dms-document
- name: DoIndexDataVo
  property_count: 4
  slug: insuremo-com-do-index-data-vo
- name: DocAddMeta
  property_count: 1
  slug: insuremo-com-doc-add-meta
- name: DocumentUpdateDto
  property_count: 5
  slug: insuremo-com-document-update-dto
- name: EClaimAppraisal
  property_count: 27
  slug: insuremo-com-eclaim-appraisal
- name: EClaimBcpFeeInfo
  property_count: 32
  slug: insuremo-com-eclaim-bcp-fee-info
- name: EClaimCalculation
  property_count: 32
  slug: insuremo-com-eclaim-calculation
- name: EClaimPaPolicy
  property_count: 34
  slug: insuremo-com-eclaim-pa-policy
- name: EClaimParty
  property_count: 44
  slug: insuremo-com-eclaim-party
- name: EClaimSettlement
  property_count: 31
  slug: insuremo-com-eclaim-settlement
- name: EmailRequest
  property_count: 13
  slug: insuremo-com-email-request
- name: Employee
  property_count: 58
  slug: insuremo-com-employee
- name: EncryptRequest
  property_count: 4
  slug: insuremo-com-encrypt-request
- name: Endorsement
  property_count: 104
  slug: insuremo-com-endorsement
- name: Fee
  property_count: 62
  slug: insuremo-com-fee
- name: FundTransResponse
  property_count: 13
  slug: insuremo-com-fund-trans-response
- name: GenerateDataKeyPairRequest
  property_count: 3
  slug: insuremo-com-generate-data-key-pair-request
- name: GenerateDataKeyRequest
  property_count: 4
  slug: insuremo-com-generate-data-key-request
- name: GlobalBeginResponse
  property_count: 5
  slug: insuremo-com-global-begin-response
- name: GlobalCommitResponse
  property_count: 4
  slug: insuremo-com-global-commit-response
- name: GlobalLockQueryRequest
  property_count: 9
  slug: insuremo-com-global-lock-query-request
- name: GlobalLockQueryResponse
  property_count: 4
  slug: insuremo-com-global-lock-query-response
- name: GlobalRollbackResponse
  property_count: 4
  slug: insuremo-com-global-rollback-response
- name: GlobalStatusResponse
  property_count: 4
  slug: insuremo-com-global-status-response
- name: GrantEmailSenderRequest
  property_count: 7
  slug: insuremo-com-grant-email-sender-request
- name: GroupPolicy
  property_count: 19
  slug: insuremo-com-group-policy
- name: I18nCode
  property_count: 13
  slug: insuremo-com-i18n-code
- name: IClaimResponseListOwnerReassignResponse
  property_count: 3
  slug: insuremo-com-iclaim-response-list-owner-reassign-response
- name: IllustrationRequest
  property_count: 13
  slug: insuremo-com-illustration-request
- name: IndiCustomer
  property_count: 25
  slug: insuremo-com-indi-customer
- name: InvestAccountAmountWithdrawRequest
  property_count: 16
  slug: insuremo-com-invest-account-amount-withdraw-request
- name: InvestAccountFullWithdrawResponse
  property_count: 13
  slug: insuremo-com-invest-account-full-withdraw-response
- name: InvestmentTransResponse
  property_count: 13
  slug: insuremo-com-investment-trans-response
- name: Language
  property_count: 10
  slug: insuremo-com-language
- name: LogQueryConditions
  property_count: 18
  slug: insuremo-com-log-query-conditions
- name: MailMessage
  property_count: 11
  slug: insuremo-com-mail-message
- name: MandatoryAnnouncementVo
  property_count: 7
  slug: insuremo-com-mandatory-announcement-vo
- name: ManualUnderwritingResult
  property_count: 3
  slug: insuremo-com-manual-underwriting-result
- name: ManualUnderwriting
  property_count: 36
  slug: insuremo-com-manual-underwriting
- name: ManualUnderwritingTrack
  property_count: 24
  slug: insuremo-com-manual-underwriting-track
- name: McpPromptRequest
  property_count: 9
  slug: insuremo-com-mcp-prompt-request
- name: McpServerRequest
  property_count: 9
  slug: insuremo-com-mcp-server-request
- name: McpToolRequest
  property_count: 16
  slug: insuremo-com-mcp-tool-request
- name: MemberCheckResult
  property_count: 3
  slug: insuremo-com-member-check-result
- name: MemberCustomerBinding
  property_count: 6
  slug: insuremo-com-member-customer-binding
- name: MemberTransactionBinding
  property_count: 6
  slug: insuremo-com-member-transaction-binding
- name: MemberUser
  property_count: 16
  slug: insuremo-com-member-user
- name: MessageVo
  property_count: 16
  slug: insuremo-com-message-vo
- name: MoClaimBlocklist
  property_count: 24
  slug: insuremo-com-mo-claim-blocklist
- name: MoClaimCalculation
  property_count: 32
  slug: insuremo-com-mo-claim-calculation
- name: MoClaimCasePayee
  property_count: 38
  slug: insuremo-com-mo-claim-case-payee
- name: MoClaimCase
  property_count: 83
  slug: insuremo-com-mo-claim-case
- name: MoClaimCatastrophe
  property_count: 16
  slug: insuremo-com-mo-claim-catastrophe
- name: MoClaimCommonHistory
  property_count: 18
  slug: insuremo-com-mo-claim-common-history
- name: MoClaimCptCategory
  property_count: 15
  slug: insuremo-com-mo-claim-cpt-category
- name: MoClaimPartyDef
  property_count: 43
  slug: insuremo-com-mo-claim-party-def
- name: MoClaimPolicy
  property_count: 53
  slug: insuremo-com-mo-claim-policy
- name: MoClaimProduct
  property_count: 25
  slug: insuremo-com-mo-claim-product
- name: MoClaimSettlement
  property_count: 36
  slug: insuremo-com-mo-claim-settlement
- name: MoClaimTaskInfo
  property_count: 32
  slug: insuremo-com-mo-claim-task-info
- name: model.ChatForm
  property_count: 9
  slug: insuremo-com-model-chat-form
- name: model.FaqQueryReq
  property_count: 6
  slug: insuremo-com-model-faq-query-req
- name: model.FaqQueryResponse
  property_count: 1
  slug: insuremo-com-model-faq-query-response
- name: model.Faq
  property_count: 11
  slug: insuremo-com-model-faq
- name: model.Prompt
  property_count: 15
  slug: insuremo-com-model-prompt
- name: model.RagSearchReq
  property_count: 8
  slug: insuremo-com-model-rag-search-req
- name: MsgCenterSearchParam
  property_count: 22
  slug: insuremo-com-msg-center-search-param
- name: NumberingFactors
  property_count: 2
  slug: insuremo-com-numbering-factors
- name: NumberingSequenceInitRequest
  property_count: 3
  slug: insuremo-com-numbering-sequence-init-request
- name: OrgCustomer
  property_count: 18
  slug: insuremo-com-org-customer
- name: PageDiaryEntity
  property_count: 3
  slug: insuremo-com-page-diary-entity
- name: PageResultContent
  property_count: 3
  slug: insuremo-com-page-result-content
- name: PagedResponseModel-Bucket
  property_count: 10
  slug: insuremo-com-paged-response-model-bucket
- name: PagedResponseModel-Config
  property_count: 10
  slug: insuremo-com-paged-response-model-config
- name: PagedResponseModel-PrintTask
  property_count: 10
  slug: insuremo-com-paged-response-model-print-task
- name: PagedResultMapStringObject
  property_count: 5
  slug: insuremo-com-paged-result-map-string-object
- name: PagedResultMessageVo
  property_count: 5
  slug: insuremo-com-paged-result-message-vo
- name: PartyFatca
  property_count: 30
  slug: insuremo-com-party-fatca
- name: PartyRelation
  property_count: 30
  slug: insuremo-com-party-relation
- name: Party
  property_count: 23
  slug: insuremo-com-party
- name: Payment
  property_count: 77
  slug: insuremo-com-payment
- name: PermissionInfo
  property_count: 31
  slug: insuremo-com-permission-info
- name: PermissionVO
  property_count: 21
  slug: insuremo-com-permission-vo
- name: PolicyAlterations
  property_count: 18
  slug: insuremo-com-policy-alterations
- name: PolicyFeeInfo
  property_count: 74
  slug: insuremo-com-policy-fee-info
- name: PolicyPremiumChange
  property_count: 21
  slug: insuremo-com-policy-premium-change
- name: PolicyRisk
  property_count: 72
  slug: insuremo-com-policy-risk
- name: PolicySchedule
  property_count: 37
  slug: insuremo-com-policy-schedule
- name: Policy
  property_count: 117
  slug: insuremo-com-policy
- name: PostApiPlatformPaCorePolicyfeeinfoV1CreateRequest
  property_count: 19
  slug: insuremo-com-post-api-platform-pa-core-policyfeeinfo-v1-create-request
- name: PostApiPlatformPaCorePolicyfeeinfoV1UpdateRequest
  property_count: 23
  slug: insuremo-com-post-api-platform-pa-core-policyfeeinfo-v1-update-request
- name: PostApiPlatformProposalCorePrepayV1CreateRequest
  property_count: 19
  slug: insuremo-com-post-api-platform-proposal-core-prepay-v1-create-request
- name: PostProposalUnderwritingManualSaveRequest
  property_count: 15
  slug: insuremo-com-post-proposal-underwriting-manual-save-request
- name: PostProposalUnderwritingManualSaveTrackRequest
  property_count: 12
  slug: insuremo-com-post-proposal-underwriting-manual-save-track-request
- name: PostProposalUnderwritingManualUpdateRequest
  property_count: 19
  slug: insuremo-com-post-proposal-underwriting-manual-update-request
- name: PrePay
  property_count: 60
  slug: insuremo-com-pre-pay
- name: PremSACalcRequest
  property_count: 8
  slug: insuremo-com-prem-sacalc-request
- name: ProcessOCRJSONRequest
  property_count: 7
  slug: insuremo-com-process-ocrjsonrequest
- name: ProductDocument
  property_count: 14
  slug: insuremo-com-product-document
- name: ProductElementRelation
  property_count: 22
  slug: insuremo-com-product-element-relation
- name: ProductElement
  property_count: 35
  slug: insuremo-com-product-element
- name: ProductPlanDef
  property_count: 63
  slug: insuremo-com-product-plan-def
- name: Product
  property_count: 64
  slug: insuremo-com-product
- name: PtyChangeRecord
  property_count: 15
  slug: insuremo-com-pty-change-record
- name: PubMessage
  property_count: 12
  slug: insuremo-com-pub-message
- name: QueryCondition
  property_count: 19
  slug: insuremo-com-query-condition
- name: QueryLogResult
  property_count: 8
  slug: insuremo-com-query-log-result
- name: QueryParam
  property_count: 18
  slug: insuremo-com-query-param
- name: QueryResult
  property_count: 9
  slug: insuremo-com-query-result
- name: QuerySCListByPageRequest
  property_count: 21
  slug: insuremo-com-query-sclist-by-page-request
- name: QueryTransResult
  property_count: 5
  slug: insuremo-com-query-trans-result
- name: QuotationQueryParameterVO
  property_count: 16
  slug: insuremo-com-quotation-query-parameter-vo
- name: RateTableData
  property_count: 11
  slug: insuremo-com-rate-table-data
- name: RateTableDefinition
  property_count: 22
  slug: insuremo-com-rate-table-definition
- name: RateTableVersion
  property_count: 18
  slug: insuremo-com-rate-table-version
- name: RatingModel
  property_count: 0
  slug: insuremo-com-rating-model
- name: ReEncryptRequest
  property_count: 7
  slug: insuremo-com-re-encrypt-request
- name: RegistrationSaveRequest
  property_count: 4
  slug: insuremo-com-registration-save-request
- name: RegistrationSubmitRequest
  property_count: 4
  slug: insuremo-com-registration-submit-request
- name: Reinsurer
  property_count: 38
  slug: insuremo-com-reinsurer
- name: RestrictSumAssuredResponse
  property_count: 11
  slug: insuremo-com-restrict-sum-assured-response
- name: RiClaimCession
  property_count: 106
  slug: insuremo-com-ri-claim-cession
- name: RiPolicy
  property_count: 176
  slug: insuremo-com-ri-policy
- name: RiPtyReinsurer
  property_count: 83
  slug: insuremo-com-ri-pty-reinsurer
- name: RiRiskUnit
  property_count: 148
  slug: insuremo-com-ri-risk-unit
- name: RiTreaty
  property_count: 122
  slug: insuremo-com-ri-treaty
- name: RoleBO
  property_count: 22
  slug: insuremo-com-role-bo
- name: RuleResult
  property_count: 10
  slug: insuremo-com-rule-result
- name: SalesAgreement
  property_count: 24
  slug: insuremo-com-sales-agreement
- name: SalesCommission
  property_count: 71
  slug: insuremo-com-sales-commission
- name: SearchConditionRequest
  property_count: 15
  slug: insuremo-com-search-condition-request
- name: SearchCondition
  property_count: 32
  slug: insuremo-com-search-condition
- name: SearchIndex
  property_count: 24
  slug: insuremo-com-search-index
- name: SearchRequest
  property_count: 14
  slug: insuremo-com-search-request
- name: SendEmailRequest
  property_count: 16
  slug: insuremo-com-send-email-request
- name: SendMFAEmailRequest
  property_count: 20
  slug: insuremo-com-send-mfaemail-request
- name: SendMFASMSRequest
  property_count: 19
  slug: insuremo-com-send-mfasmsrequest
- name: SendMFASocialRequest
  property_count: 17
  slug: insuremo-com-send-mfasocial-request
- name: SendMFAVoiceRequest
  property_count: 16
  slug: insuremo-com-send-mfavoice-request
- name: SendSocialMessageRequest
  property_count: 7
  slug: insuremo-com-send-social-message-request
- name: ShareConfigRequest
  property_count: 4
  slug: insuremo-com-share-config-request
- name: SpringBatchJobExecutionVO
  property_count: 18
  slug: insuremo-com-spring-batch-job-execution-vo
- name: StatisticsMessage
  property_count: 9
  slug: insuremo-com-statistics-message
- name: Struct
  property_count: 10
  slug: insuremo-com-struct
- name: Submission
  property_count: 29
  slug: insuremo-com-submission
- name: Task
  property_count: 15
  slug: insuremo-com-task
- name: TransactionBinding
  property_count: 9
  slug: insuremo-com-transaction-binding
- name: TreatyCondition
  property_count: 43
  slug: insuremo-com-treaty-condition
- name: UpdateCaptchaScenarioRequest
  property_count: 7
  slug: insuremo-com-update-captcha-scenario-request
- name: UpdateConfigRequest
  property_count: 6
  slug: insuremo-com-update-config-request
- name: UpdateEmailAccountRequest
  property_count: 23
  slug: insuremo-com-update-email-account-request
- name: UpdateEmailTemplateRequest
  property_count: 7
  slug: insuremo-com-update-email-template-request
- name: UpdateMcpPromptRequest
  property_count: 10
  slug: insuremo-com-update-mcp-prompt-request
- name: UpdateMcpServerRequest
  property_count: 10
  slug: insuremo-com-update-mcp-server-request
- name: UpdateMcpToolRequest
  property_count: 17
  slug: insuremo-com-update-mcp-tool-request
- name: UpdatePrintTask
  property_count: 24
  slug: insuremo-com-update-print-task
- name: UpdateSmsAccountRequest
  property_count: 15
  slug: insuremo-com-update-sms-account-request
- name: UpdateSmsTemplateRequest
  property_count: 6
  slug: insuremo-com-update-sms-template-request
- name: UpdateSocialAccountRequest
  property_count: 10
  slug: insuremo-com-update-social-account-request
- name: UpdateSocialTemplateRequest
  property_count: 6
  slug: insuremo-com-update-social-template-request
- name: UpdateVoiceAccountRequest
  property_count: 10
  slug: insuremo-com-update-voice-account-request
- name: UserEntity
  property_count: 81
  slug: insuremo-com-user-entity
- name: UserQuery
  property_count: 87
  slug: insuremo-com-user-query
- name: VerifyMFASocialRequest
  property_count: 6
  slug: insuremo-com-verify-mfasocial-request
- name: VerifyRequest
  property_count: 7
  slug: insuremo-com-verify-request
- name: WorkDay
  property_count: 7
  slug: insuremo-com-work-day
jsonld:
- class_count: 44
  name: Insuremo Com Context
  property_count: 87
  slug: insuremo-com-context
layout: provider
mcp_servers:
- description: Official remote MCP server (serverInfo docs-mcp-server 1.0.0) that lets AI coding assistants list, search, read and download insureMO documentation. It is a documentation server, not a transactional i
  name: insureMO Docsite MCP Server
  slug: insuremo-docsite-mcp-server
modified: '2026-12-02'
name: insureMO
nav: Providers
network: true
overview: 'insureMO publishes 69 API contracts, indexed on the [APIs.io](https://apis.io/) network as 70 APIs, including API Platform, bcp API, customer API, and 67 more. Tagged areas include Company, Insurance, Artificial Intelligence, Platform, and Insurance APIs.


  The insureMO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  insureMO''s developer surface includes authentication, documentation, engineering blog, and 27 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: insureMO API Rules
  rule_count: 58
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 22
  slug: insuremo-com-rules
scopes:
- name: insureMO Scopes
  scope_count: 3
  slug: insuremo-com-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.18
      facet: regulatory
      mean: 16.6
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 39.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.1
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 58.7
    developer_ergonomics: 36.2
    discoverability: 81.7
    operational_transparency: 4.8
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 4.3
      total: 69
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
screenshot: https://apis.io/screenshots/insuremo-com/insuremo-com-2026-11-03T133913.png
security:
- kind: authentication
  name: insureMO Authentication
  slug: insuremo-com-authentication
  summary_line: apiKey/http · 7 schemes
- kind: domain-security
  name: insureMO Domain Security
  slug: insuremo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: insuremo-endorse-policy
  slug: insuremo-com-endorse-policy
  url: https://artifacts.apis.io/insuremo-com/skills/insuremo-com-endorse-policy.md
- name: insuremo-quote-and-issue-policy
  slug: insuremo-com-quote-and-issue-policy
  url: https://artifacts.apis.io/insuremo-com/skills/insuremo-com-quote-and-issue-policy.md
slug: insuremo-com
tags:
- Company
- Insurance
- Artificial Intelligence
- Platform
- Insurance APIs
- Insurtech
website: https://insuremo.com
---
