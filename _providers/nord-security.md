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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Remote MCP server that lets any MCP-compatible assistant query the NordStellar platform in natural language. Clients connect through the open-source nordstellar-mcp auth proxy (PyPI, run via uvx, or a
  name: NordStellar MCP Server
  slug: nordstellar-mcp-server
- description: Partner-facing API behind the NordLayer Service Management Portal. API keys are self-issued in the SMP Integrations tab with expiry and one-time visibility, and let MSPs create client organizations, r
  name: NordLayer Partner / MSP API
  slug: nordlayer-partner-msp-api
- description: 'SCIM-based user provisioning surface used to create users, update user attributes, deactivate users and push groups from Okta and Microsoft Entra ID into NordLayer. The SCIM secret token is issued in '
  name: NordLayer SCIM 2.0 Provisioning
  slug: nordlayer-scim-20-provisioning
- description: Usage-reporting API for NordPass provider/MSP partners, documented in the NordPass help centre. NordPass separately supports SCIM provisioning from Okta and Microsoft Entra ID for NordPass Business. T
  name: NordPass Provider API
  slug: nordpass-provider-api
- description: 'Unauthenticated JSON API that NordVPN''s own clients and the open-source Linux client use to enumerate the server estate — servers, countries, cities, groups and technologies. It is publicly reachable '
  name: NordVPN Public Server API
  slug: nordvpn-public-server-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for administering API keys, and web hook settings. These operations enable administrators to list and manage API keys, update webhook configuration.
  name: Nord Security API User Management API
  phrasing_intents:
  - id: getUserDetails
    intent: Get the user profile behind my credentials
    question: What profile information is tied to the credentials I used to call the API?
  - id: updateUserEndpointDetails
    intent: Update my subscription webhook endpoint
    question: How do I change the webhook URL where subscription notifications are sent?
  - id: createAccessToken
    intent: Create an API access token
    question: How do I get an API key to call non-admin endpoints?
  - id: deleteAccessToken
    intent: Delete an API access token
    question: How do I revoke an API access token I no longer need?
  - id: getAccessToken
    intent: Get an API access token
    question: What is the value of an access token I already created?
  phrasing_ops: 5
  slug: nord-security-api-user-management-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Applications API from Nord Security — 1 operation(s) for applications.
  name: Nord Security Applications API
  phrasing_intents:
  - id: applicationsCheck
    intent: Check applications for vulnerabilities
    question: Can I check a list of applications for known vulnerabilities?
  phrasing_ops: 1
  slug: nord-security-applications-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The AUC API from Nord Security — 2 operation(s) for auc.
  name: Nord Security AUC API
  phrasing_intents:
  - id: aucLists
    intent: Get the deprecated AUC lists
    question: What does the deprecated AUC lists endpoint return?
  - id: aucListsHashed
    intent: Get the deprecated hashed AUC lists
    question: Where are the hashed AUC lists?
  phrasing_ops: 2
  slug: nord-security-auc-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for retrieving detailed metadata about breach origins, including databases. These operations provide comprehensive context about database breach incidents, affected platforms, and exposure s
  name: Nord Security Breached Databases API
  phrasing_intents:
  - id: singleEmailDatabases
    intent: Look up a hashed email address across breached databases
    question: Has this email address been exposed in a data breach?
  - id: emailDatabases
    intent: Look up hashed email addresses in data breach databases
    question: Has my company's email been exposed in any data breaches?
  - id: singlePhoneDatabases
    intent: Look up a hashed phone number in data breach databases
    question: Has this phone number been found in any data breach databases?
  - id: phonesDatabases
    intent: Look up hashed phone numbers in data breach databases
    question: Can I bulk check a list of hashed phone numbers against breach databases?
  - id: database
    intent: Look up one breached database by ID
    question: When was a specific breached database published?
  - id: databaseByDomain
    intent: Look up breached databases by domain
    question: Which breached databases contain data from a given domain?
  - id: databases
    intent: Bulk look up breached databases by ID or date
    question: Can I find breached databases published since a certain date?
  phrasing_ops: 7
  slug: nord-security-breached-databases-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Company Details API from Nord Security — 4 operation(s) for company details.
  name: Nord Security Company Details API
  phrasing_intents:
  - id: list_company_details_api_b2b_crs_company_details_list_get
    intent: List companies with risk details
    question: Which companies in our vendor list have cybersecurity risk details?
  - id: domain_company_details_api_b2b_crs_company_details__domain__get
    intent: Get risk details for a company by domain
    question: What cybersecurity risk score does a particular company have?
  - id: onboard_company_api_b2b_crs_company_details_onboard__domain__post
    intent: Onboard a company for risk scoring
    question: How do I add a new vendor to the risk scoring system?
  - id: manual_onboard_company_api_b2b_crs_company_details_manual_onboard__post
    intent: Manually onboard a company with headcount
    question: Can I add a company to risk scoring with its employee count?
  phrasing_ops: 4
  slug: nord-security-company-details-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive cookie data monitoring in data breaches, including zero-knowledge search capabilities. These operations enable robust cookie security protection and exposure assessment.
  name: Nord Security Cookie Intelligence API
  phrasing_intents:
  - id: cookiesSearch
    intent: Check if a cookie hash was compromised
    question: Has this cookie value been leaked in a data breach?
  - id: cookiesBulkSearch
    intent: Bulk check many cookie hashes for breaches
    question: Can I check a batch of cookie hashes for breaches at once?
  phrasing_ops: 2
  slug: nord-security-cookie-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Cookies API from Nord Security — 1 operation(s) for cookies.
  name: Nord Security Cookies API
  phrasing_intents:
  - id: cookiesCheck
    intent: Check whether a cookie hash has leaked
    question: Has this cookie hash been leaked?
  phrasing_ops: 1
  slug: nord-security-cookies-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: 'Endpoints for retrieving detailed metadata about breach origins, including credential lists. These operations provide comprehensive context about credential list breach incidents, affected platforms, '
  name: Nord Security Credential Lists API
  phrasing_intents:
  - id: singleEmailCredentialLists
    intent: Look up credential lists for an email
    question: Has this email address been leaked in a data breach?
  - id: emailCredentialLists
    intent: Look up credential lists for many emails
    question: Can I check a batch of email addresses against credential lists at once?
  - id: credentialList
    intent: Look up a credential list
    question: Where did a particular credential list come from?
  - id: credentialLists
    intent: Look up several credential lists
    question: Can I fetch metadata for a batch of credential lists?
  phrasing_ops: 4
  slug: nord-security-credential-lists-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive credit card data monitoring in data breaches, including zero-knowledge search capabilities. These operations enable robust credit card security protection and exposure asse
  name: Nord Security Credit Card Intelligence API
  phrasing_intents:
  - id: creditCardSearch
    intent: Check one credit card hash
    question: Has this card number's hash been seen in any breaches?
  - id: creditCardsSearch
    intent: Look up cards by first 5 hash chars
    question: Which of my customers' card numbers match a partial hash?
  - id: creditCardsBulkSearch
    intent: Bulk check many credit card hash ranges
    question: Can I check a large list of credit card hash ranges for breaches in one request?
  - id: creditCardsBulkSearchLite
    intent: Bulk search card hashes
    question: How do I check many card hashes at once without sending the numbers?
  - id: partialCreditCardSearch
    intent: Count compromised cards matching a partial hash
    question: How many credit cards match a partial hash of the first 6 and last 4 digits?
  - id: salt
    intent: Get a salt for a zero-knowledge lookup
    question: What salt do I need before looking up a credit card hash?
  - id: salts
    intent: Get many salts for zero-knowledge lookups
    question: Can I get salts for a batch of SHA256 prefixes at once?
  phrasing_ops: 7
  slug: nord-security-credit-card-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Crypto Addresses API from Nord Security — 1 operation(s) for crypto addresses.
  name: Nord Security Crypto Addresses API
  phrasing_intents:
  - id: cryptoAddressesCheck
    intent: Check crypto addresses for threats
    question: Are these cryptocurrency addresses flagged for phishing?
  phrasing_ops: 1
  slug: nord-security-crypto-addresses-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for searching scraped content from the dark web
  name: Nord Security Dark Web Intelligence API
  phrasing_intents:
  - id: forumSearch
    intent: Search scraped dark web forum content
    question: How do I find posts on dark web forums that mention a specific malware name?
  - id: telegramSearch
    intent: Search scraped Telegram content
    question: Can I search through scraped messages from Telegram channels?
  - id: ransomwareSearch
    intent: Search scraped ransomware blog content
    question: How do I search for leaked data on ransomware groups' dark web blogs?
  - id: marketplaceSearch
    intent: Search scraped dark web marketplace content
    question: Can I search for stolen data listings on dark web marketplaces?
  - id: scrapedContentTags
    intent: List tags used for scraped content
    question: Which tags are used to classify scraped dark web content?
  - id: scrapedContentScreenshot
    intent: Get a screenshot of scraped dark web content
    question: Can I get a JPEG screenshot of a scraped dark web post?
  phrasing_ops: 6
  slug: nord-security-dark-web-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for investigating domain exposure in data breaches, including detailed breach information and compromise analysis. These operations support protection against domain hijacking, phishing atta
  name: Nord Security Domain Intelligence API
  phrasing_intents:
  - id: domain
    intent: Look up every email address at a domain
    question: How do I see every email address that has leaked for one domain?
  - id: domainLite
    intent: Look up email addresses at a domain (lite)
    question: Is there a lighter version of the domain email lookup?
  - id: emailDomainStatistics
    intent: Get breach statistics for a domain
    question: How many breaches, malware infections and stolen credentials affect a domain?
  - id: emailDomainBlacklist
    intent: List blacklisted email domains
    question: Which email domains are blacklisted and can't be looked up?
  - id: databaseByDomain
    intent: Look up breached databases for a domain
    question: Which breached databases contain emails from a given domain?
  phrasing_ops: 5
  slug: nord-security-domain-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive email address monitoring in data breaches, including detailed breach information, password exposure, and statistical analysis. These operations enable robust email security
  name: Nord Security Email Intelligence API
  phrasing_intents:
  - id: domain
    intent: Look up every email address at a domain
    question: How do I find all the email addresses that exist for a domain?
  - id: domainLite
    intent: Look up email addresses at a domain, lite
    question: Is there a lighter version of the domain email lookup?
  - id: singleEmail
    intent: Look up a hashed email address
    question: Has this email address been leaked in a data breach?
  - id: singleEmailLite
    intent: Look up a single email, malware logs only
    question: Can I get just the malware logs for one email address?
  - id: singleEmailDatabases
    intent: Look up databases an email address appears in
    question: Which data breaches contain a particular email address?
  - id: singleEmailMalwareLogs
    intent: Look up malware logs for an email address
    question: What malware infections are linked to an email address?
  - id: singleEmailCredentialLists
    intent: Look up credential lists an email address appears in
    question: Which credential lists contain a specific email address?
  - id: singleEmailPassword
    intent: Generate fuzzed passwords for an email
    question: How do I generate fuzzed passwords for a leaked email address?
  phrasing_ops: 19
  slug: nord-security-email-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Events API from Nord Security — 36 operation(s) for events.
  name: Nord Security Events API
  phrasing_intents:
  - id: getV1EventsComboListsByEventId
    intent: Get a dark web combo list event
    question: What did the dark web combo list event reveal about leaked credentials?
  - id: getV1EventsDarkWebForumPostsByEventId
    intent: Get a dark web forum post event
    question: What did the dark web forum post event say about a leaked account?
  - id: getV1EventsDarkWebMarketplacePostsByEventId
    intent: Get a dark web marketplace post event
    question: What did the dark web marketplace post event reveal about stolen goods?
  - id: getV1EventsDarkWebRansomwarePostsByEventId
    intent: Get a dark web ransomware post event
    question: What did the dark web ransomware post event say about a data leak?
  - id: getV1EventsDarkWebTelegramPostsByEventId
    intent: Get a dark web Telegram post event
    question: What did the dark web Telegram post event reveal about a leaked account?
  - id: getV1EventsDataBreachesByEventId
    intent: Get a data breach event
    question: What did the data breach event reveal about leaked records?
  - id: getV1EventsDomainPermutationsByEventId
    intent: Get a domain permutation event
    question: What domain permutations did the domain permutation event find?
  - id: getV1EventsMalwareInfectionsByEventId
    intent: Get a malware infection event
    question: What malware infections did the malware infection event report?
  phrasing_ops: 36
  slug: nord-security-events-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Files API from Nord Security — 8 operation(s) for files.
  name: Nord Security Files API
  phrasing_intents:
  - id: fileExtensions
    intent: List portable and non-portable executable file extensions
    question: Which file extensions are considered portable or non-portable executables?
  - id: fileCheckV2
    intent: Check a file hash against the malware database (v2)
    question: How do I check a file hash against the malware database with the v2 endpoint?
  - id: fileUploadV2
    intent: Upload a file for a v2 malware check
    question: What's the v2 upload call for a file I already checked?
  - id: mlFileUploadV2
    intent: Upload malware for ML training (v2)
    question: Can I send malware samples to train the v2 ML models?
  - id: fileMimeTypes
    intent: List scan and deep-scan MIME types
    question: Which MIME types are scanned or deep-scanned for malware?
  - id: fileCheckV3
    intent: Check files against the malware database
    question: How do I check a batch of file hashes against the malware database?
  - id: fileUploadV3
    intent: Upload a file for a v3 malware check
    question: What does v3 use to upload a file for malware inspection?
  - id: mlFileUploadV3
    intent: Upload malware for ML training (v3)
    question: Can I upload malware samples to train the v3 ML models?
  phrasing_ops: 8
  slug: nord-security-files-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Lists API from Nord Security — 3 operation(s) for lists.
  name: Nord Security Lists API
  phrasing_intents:
  - id: lists
    intent: List cybersec block lists
    question: Which cybersec block lists are available?
  - id: listGet
    intent: Get a cybersec list's content
    question: How do I download the latest content of a threat block list?
  - id: listGetDiff
    intent: Get differences between list versions
    question: How do I see what changed between two versions of a threat list?
  phrasing_ops: 3
  slug: nord-security-lists-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for retrieving detailed metadata about breach origins, including malware logs. These operations provide comprehensive context about malware logs breach incidents, affected platforms, and exp
  name: Nord Security Malware Logs Intelligence API
  phrasing_intents:
  - id: singleEmailMalwareLogs
    intent: Look up malware logs for an email
    question: Has this email address been compromised in a malware attack?
  - id: emailMalwareLogs
    intent: Look up malware logs for many emails
    question: Can I check several email addresses for malware logs in one request?
  - id: singlePhoneMalwareLogs
    intent: Look up malware logs for a phone number
    question: Can I check whether a phone number has infected malware logs?
  - id: phonesMalwareLogs
    intent: Look up malware logs for many phone numbers
    question: Can I check several phone numbers for malware logs in one request?
  - id: malwareLog
    intent: Look up a malware log by ID
    question: What credentials and cookies were stolen in a specific malware log?
  - id: malwareLogs
    intent: Look up several malware logs by ID
    question: Can I fetch the full malware logs for a batch of IDs at once?
  - id: malwareLogDetails
    intent: Get lightweight details for malware logs
    question: Can I get just the identifier, malware type and published date for malware logs without the full data?
  - id: malwareLogStatistics
    intent: Count artifacts in malware logs
    question: How many credentials, cookies and credit cards were recovered from each malware log?
  phrasing_ops: 16
  slug: nord-security-malware-logs-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The ML Models API from Nord Security — 2 operation(s) for ml models.
  name: Nord Security ML Models API
  phrasing_intents:
  - id: mlModels
    intent: List available ML models
    question: Which machine learning models are available for threat detection?
  - id: mlModelGet
    intent: Get an ML model version's details
    question: Where do I download a specific model version?
  phrasing_ops: 2
  slug: nord-security-ml-models-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive national identification number data monitoring in data breaches, including zero-knowledge search capabilities. These operations enable robust national identification number
  name: Nord Security National Identification Number Intelligence API
  phrasing_intents:
  - id: ninSearch
    intent: Check a national ID hash against data breaches
    question: Has a national identification number hash been found in a data breach?
  - id: ninsSearch
    intent: Search national ID hashes by prefix range
    question: Can I find national ID hashes that start with a given prefix range?
  - id: ninsBulkSearch
    intent: Bulk search national ID prefixes for breaches
    question: Can I check many national ID prefixes against breach data at once?
  - id: salt
    intent: Get a salt for zero-knowledge NIN lookups
    question: What salt do I need to look up a national ID hash in breach data?
  - id: salts
    intent: Get many salts for zero-knowledge NIN lookups
    question: Can I get salts for several national ID prefixes in one request?
  phrasing_ops: 5
  slug: nord-security-national-identification-number-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Partners API from Nord Security — 4 operation(s) for partners.
  name: Nord Security Partners API
  phrasing_intents:
  - id: postV1PartnersByPartnerIdAdministratorInvitations
    intent: Invite several administrators to a partner
    question: How do I invite several people to administer my partner account?
  - id: getV1PartnersByPartnerIdUsageReports
    intent: Get a partner's historical usage data
    question: How many billable assets did a partner have each day last month?
  - id: getV1PartnersByPartnerId
    intent: Get detailed information about a partner
    question: What is the full profile and asset count of a partner?
  - id: getV1Partners
    intent: List partner organizations
    question: Which partner organizations exist under my organization?
  - id: postV1Partners
    intent: Create a partner organization
    question: How do I create a new partner organization?
  phrasing_ops: 5
  slug: nord-security-partners-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive password data monitoring in data breaches, including zero-knowledge search capabilities. These operations enable robust password security protection and exposure assessment
  name: Nord Security Password Intelligence API
  phrasing_intents:
  - id: singleEmailPassword
    intent: Check one email's passwords
    question: Has this email address been compromised?
  - id: emailAtoPrevention
    intent: Generate fuzzed passwords for emails
    question: Can I get every way a leaked password could be fuzzed for a list of emails?
  - id: singleEmailFilteredAtoPrevention
    intent: Check one email's passwords from sources
    question: Can I restrict the passwords returned for one email to certain databases?
  - id: emailFilteredAtoPrevention
    intent: Fuzzed passwords filtered by source
    question: Can I limit fuzzed password generation to sources I control?
  - id: passwordsSearch
    intent: Check a password hash range
    question: Has a password been leaked before?
  - id: passwordsBulkSearch
    intent: Check many password hash ranges
    question: Can I check several password hash ranges at once?
  phrasing_ops: 6
  slug: nord-security-password-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for investigating phone number exposure in data breaches, including detailed breach information and compromise analysis. These operations support protection against SIM swapping, phone-based
  name: Nord Security Phone Intelligence API
  phrasing_intents:
  - id: singlePhone
    intent: Look up a single phone number
    question: Is a particular phone number in any data breaches?
  - id: singlePhoneDatabases
    intent: List databases a phone number was found in
    question: Which breach databases contain a given phone number?
  - id: singlePhoneMalwareLogs
    intent: Get malware logs for a phone number
    question: Has a specific phone number been linked to malware?
  - id: phone
    intent: Look up many phone numbers at once
    question: Can I check a batch of phone numbers for breaches?
  - id: phonesDatabases
    intent: List databases for many phone numbers
    question: Which databases contain a batch of phone numbers?
  - id: phonesMalwareLogs
    intent: Get malware logs for many phone numbers
    question: Can I pull malware logs for a batch of phone numbers?
  phrasing_ops: 6
  slug: nord-security-phone-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for generating OSINT-based profiling reports on email addresses and phone numbers. Reports aggregate data from external intelligence sources, enrich it with internal breach data, and produce
  name: Nord Security Profiling API
  phrasing_intents:
  - id: generateReport
    intent: Generate a profiling report
    question: How do I profile an employee's email or phone for data breaches?
  - id: listReports
    intent: List profiling reports for a user
    question: Which profiling reports exist for a given employee?
  - id: getReport
    intent: Get a profiling report
    question: Has my profiling report finished?
  - id: regenerateReport
    intent: Regenerate a profiling report
    question: Can I refresh a stale profiling report?
  phrasing_ops: 4
  slug: nord-security-profiling-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Projects API from Nord Security — 6 operation(s) for projects.
  name: Nord Security Projects API
  phrasing_intents:
  - id: getV1ProjectsByProjectIdEvents
    intent: List events for a project (v1)
    question: What happened in a project between two dates, per the v1 API?
  - id: getV1Projects
    intent: List projects (v1)
    question: How do I list all projects with the v1 API?
  - id: getV2ProjectsByProjectIdEvents
    intent: List events for a project (v2)
    question: What events happened in a project between two dates, per the v2 API?
  - id: getV2Projects
    intent: List projects (v2)
    question: How do I list all projects with the v2 API?
  - id: getV3ProjectsByProjectIdEvents
    intent: List security events for a project
    question: How do I see the security events logged for a project?
  - id: getV3Projects
    intent: List projects (v3)
    question: How do I list all projects with the v3 API?
  phrasing_ops: 6
  slug: nord-security-projects-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Results API from Nord Security — 8 operation(s) for results.
  name: Nord Security Results API
  phrasing_intents:
  - id: domain_software_patching_api_b2b_crs_software_patching__domain__get
    intent: Check a domain's software patching
    question: How up to date is a company's software?
  - id: domain_web_application_security_api_b2b_crs_web_application_security__domain__get
    intent: Check a domain's web app security
    question: How secure are a company's web applications?
  - id: domain_email_security_api_b2b_crs_email_security__domain__get
    intent: Check a domain's email security
    question: Is a company's email infrastructure secure?
  - id: domain_system_reputation_api_b2b_crs_system_reputation__domain__get
    intent: Check a domain's system reputation
    question: Does a company have a bad system reputation?
  - id: domain_ssl_configuration_api_b2b_crs_ssl_configuration__domain__get
    intent: Check a domain's SSL configuration
    question: Is a company's SSL setup secure?
  - id: domain_system_hosting_api_b2b_crs_system_hosting__domain__get
    intent: Check a domain's system hosting
    question: Where is a company's system hosted?
  - id: domain_data_breach_api_b2b_crs_data_breach__domain__get
    intent: Check a domain's data breach history
    question: Has a company had data breaches?
  - id: domain_results_combined_api_b2b_crs_combined__domain__get
    intent: Get a domain's combined risk score
    question: What is the overall risk score for a company?
  phrasing_ops: 8
  slug: nord-security-results-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Scanning API from Nord Security — 2 operation(s) for scanning.
  name: Nord Security Scanning API
  phrasing_intents:
  - id: submit_scan_api_b2b_crs_scan_submit__domain__post
    intent: Submit a company for risk scanning
    question: How do I get a company's cybersecurity risk score by domain?
  - id: get_scan_jobs_for_domain_api_b2b_crs_scan_jobs__domain__get
    intent: Get risk scan jobs for a domain
    question: Which risk scan jobs have been run on a domain?
  phrasing_ops: 2
  slug: nord-security-scanning-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for managing user subscriptions to data breach monitoring services. These operations enable administrators to create, update, and delete subscriptions for email addresses, phone numbers, dom
  name: Nord Security Subscription Management API
  phrasing_intents:
  - id: getSubscriptions
    intent: List my data breach subscriptions
    question: Which email, phone, domain or credit card subscriptions do I have set up?
  - id: createEmailSubscription
    intent: Subscribe an email to breach alerts
    question: How do I get notified when my email address is found in a data breach?
  - id: createPhoneSubscription
    intent: Subscribe a phone number to breach alerts
    question: Can I subscribe a phone number so I'm alerted if it's in a breach?
  - id: createDomainSubscription
    intent: Subscribe to data breach alerts for a domain
    question: How do I get notified when my company's domain is in a new data breach?
  - id: createZkCcSubscription
    intent: Subscribe a credit card hash to breach alerts
    question: Can I subscribe a credit card hash so I'm alerted if it's in a breach?
  - id: createZkNinSubscription
    intent: Subscribe a national ID hash to breach alerts
    question: How do I subscribe a national ID number so I'm alerted if it's in a breach?
  - id: createEmailSubscriptions
    intent: Subscribe many emails to breach alerts
    question: Can I subscribe a batch of email addresses to breach alerts at once?
  - id: createPhoneSubscriptions
    intent: Bulk-subscribe phone numbers to breach alerts
    question: How do I get alerted when any of my users' phone numbers show up in a breach?
  phrasing_ops: 14
  slug: nord-security-subscription-management-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The URL scanner API from Nord Security — 1 operation(s) for url scanner.
  name: Nord Security URL scanner API
  phrasing_intents:
  - id: urlScannerConfig
    intent: Get the URL scanner config
    question: What settings does the URL scanner use?
  phrasing_ops: 1
  slug: nord-security-url-scanner-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Urls API from Nord Security — 4 operation(s) for urls.
  name: Nord Security URLS API
  phrasing_intents:
  - id: getV2CybersecUrlsAllowedDomains
    intent: Get the domain whitelist and URL exceptions
    question: Where are the allowed domains and URL exceptions for my country?
  - id: getV2CybersecUrlsAllowedDomainsHashed
    intent: Get the hashed allowed domains list
    question: Can I get a hashed version of the allowed domains list?
  - id: urlCategories
    intent: Get URL category IDs and descriptions
    question: Which URL categories should be blocked on my client?
  - id: urlCheck
    intent: Check URLs for fraudulent content
    question: How do I check a list of URLs for fraudulent content?
  phrasing_ops: 4
  slug: nord-security-urls-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Utility endpoints for supporting zero-knowledge functionalities, such as retrieving salts. These operations are essential for the proper functioning of zero-knowledge security features.
  name: Nord Security Utility Endpoints API
  phrasing_intents:
  - id: salt
    intent: Get a zero-knowledge salt for a hash prefix
    question: How do I get the salt needed to check a credit card or national ID against the breach database?
  - id: salts
    intent: Get many zero-knowledge salts at once
    question: Can I fetch salts for several hash prefixes in one request?
  phrasing_ops: 2
  slug: nord-security-utility-endpoints-api
artifact_total: 68
collections:
- collection_type: open
  name: Company Risk Scoring API
  slug: open-nord-security-nordstellar-company-risk-scoring-api
- collection_type: open
  name: Cybersec API
  slug: open-nord-security-nordstellar-cybersec-api
- collection_type: open
  name: NordStellar Enterprise Data API
  slug: open-nord-security-nordstellar-enterprise-data-api
- collection_type: open
  name: Nordstellar Partners API
  slug: open-nord-security-nordstellar-partners-api
- collection_type: open
  name: Platform Integration API
  slug: open-nord-security-nordstellar-platform-integration-api-v1
- collection_type: open
  name: Platform Integration API
  slug: open-nord-security-nordstellar-platform-integration-api-v2
- collection_type: open
  name: Platform Integration API
  slug: open-nord-security-nordstellar-platform-integration-api-v3
common:
- group: commercial
  href: https://artifacts.apis.io/nord-security/plans/nord-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nord-security-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://nordsecurity.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://nordsecurity.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/nord-security/capabilities/nord-security-capability-edges.yml
  title: Nord Security Business Capability Map
  type: CapabilityMap
  url: capabilities/nord-security-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nord-security/overlays/nord-security-nordstellar-enterprise-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nord-security-nordstellar-enterprise-data-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nord-security/overlays/nord-security-nordstellar-platform-integration-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nord-security-nordstellar-platform-integration-api-v3-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/NordStellar/nordstellar-mcp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/NordStellar/nordstellar-mcp/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/NordStellar/nordstellar-mcp/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/NordStellar/nordstellar-mcp/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/NordStellar/nordstellar-mcp/blob/main/CONTRIBUTING.md
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/NordStellar/nordstellar-mcp/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://nordsecurity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nordstellar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nordstellar.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nordstellar.com/enterprise-apis/product-integrations/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nordstellar.com/quick-start
- group: operate
  title: ''
  type: Support
  url: https://nordsecurity.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.nordlayer.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://nordsecurity.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NordSecurity
- group: commercial
  title: ''
  type: Pricing
  url: https://nordstellar.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://platform.nordstellar.com/login
- group: start
  title: ''
  type: Login
  url: https://platform.nordstellar.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://business.nordsec.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nordsecurity.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nordvpn.com/
- group: auth
  title: ''
  type: Compliance
  url: https://nordlayer.com/compliance/
- group: auth
  title: ''
  type: Security
  url: https://nordlayer.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/nord-security/well-known/nord-security-nordlayer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nord-security-nordlayer-security.txt
- group: agent
  href: https://artifacts.apis.io/nord-security/well-known/nord-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nord-security-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nord-security/security/nord-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nord-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nord-security/security/nord-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nord-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nord-security/security/nord-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nord-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nord-security/authentication/nord-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nord-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/nord-security/conventions/nord-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nord-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/nord-security/conformance/nord-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nord-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/nord-security/errors/nord-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nord-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nord-security/data-model/nord-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nord-security-data-model.yml
- group: design
  href: https://artifacts.apis.io/nord-security/lifecycle/nord-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nord-security-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nord-security/changelog/nord-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nord-security-changelog.yml
- group: operate
  href: https://artifacts.apis.io/nord-security/rate-limits/nord-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nord-security-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/nord-security/packages/nord-security-packages.yml
  title: ''
  type: Packages
  url: packages/nord-security-packages.yml
- group: build
  href: https://artifacts.apis.io/nord-security/packages/nord-security-packages.yml
  title: ''
  type: SDKs
  url: packages/nord-security-packages.yml
- group: agent
  href: https://artifacts.apis.io/nord-security/mcp/nord-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nord-security-mcp.yml
- group: build
  href: https://artifacts.apis.io/nord-security/mcp/nord-security-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nord-security-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nord-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nord-security/llms/nord-security-nordvpn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nord-security-nordvpn-llms.txt
- group: agent
  href: https://artifacts.apis.io/nord-security/llms/nord-security-nordlayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nord-security-nordlayer-llms.txt
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-daemon-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-daemon-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-meshnet-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-meshnet-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-fileshare-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-fileshare-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-norduser-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-norduser-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-daemon-telemetry-v1-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-daemon-telemetry-v1-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-llt-ens.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-llt-ens.proto
- group: commercial
  href: https://artifacts.apis.io/nord-security/terms/nord-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nord-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nord-security/compliance/nord-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nord-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/nord-security/eligibility/nord-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nord-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nord-security/ai-preferences/nord-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nord-security-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nordstellar/nordstellar-mcp
created: '2026-08-01'
description: Nord Security is a Lithuania-founded digital security and privacy company whose consumer and business portfolio spans NordVPN, NordPass, NordLocker, NordLayer (network access security for business), NordProtect/Coveron, Saily (eSIM) and NordStellar (external threat exposure management). Its developer-facing surface is concentrated in NordStellar, which publishes five OpenAPI-described enterprise APIs — the Enterprise Data (Dark Web) API, Company Risk Scoring API, Cybersec API, Partners API and Platform Integrations API — plus a remote MCP server, sixteen provider-published agent skills, an n8n community node and SIEM integrations (Microsoft Sentinel, CrowdStrike). NordLayer adds SCIM 2.0 user provisioning and a partner/MSP API key surface, while the NordSecurity GitHub organization publishes the NordVPN Linux client together with 43 gRPC/protobuf service definitions covering the daemon, meshnet, fileshare, norduser and telemetry surfaces.
finops:
- has_sources: true
  method: derived
  name: Nord Security Finops
  primary_unit: monitored assets
  service_category: ''
  slug: nord-security-finops
  template: false
image: https://res.cloudinary.com/nordsec/image/upload/q_auto,f_auto/v1/nord-security-web/global/meta/social-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at platform-mcp.nordstellar.com over HTTP; 4 tools listed.
  name: Nord Security MCP Server
  slug: nordstellar
modified: '2026-10-06'
name: Nord Security
nav: Providers
network: true
overview: 'Nord Security publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including API User Management API, Applications API, AUC API, and 32 more. Tagged areas include Cybersecurity, Threat Intelligence, Dark Web Monitoring, Attack Surface Management, and Breach Intelligence.


  The Nord Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Nord Security''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 53 more developer resources.'
plans:
- name: Nord Security Plans Pricing
  plan_count: 3
  slug: nord-security-plans-pricing
- name: Nord Security Price Estimates
  plan_count: 0
  slug: nord-security-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: Nord Security Rate Limits
  slug: nord-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Nord Security API Rules
  rule_count: 53
  severity_counts:
    error: 29
    hint: 0
    info: 5
    warn: 19
  slug: nord-security-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: base
      contribution: 4.0
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.5
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 100.0
  previous_composite: 66.5
  provenance:
    conformance: derived
    contracts:
      callable: 10.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nord-security/nord-security-2026-08-07T185512.png
security:
- kind: authentication
  name: Nord Security Authentication
  slug: nord-security-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Nord Security Domain Security
  slug: nord-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nord Security Vulnerability Disclosure
  slug: nord-security-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Nord Security Trust Center
  slug: nord-security-trust-center
  summary_line: ISO 27001, SOC 2 Type II, HIPAA, PCI DSS
skill_count: 16
skills:
- name: asset-dark-web-research
  slug: nord-security-asset-dark-web-research
  url: https://artifacts.apis.io/nord-security/skills/nord-security-asset-dark-web-research.md
- name: attack-surface-management
  slug: nord-security-attack-surface-management
  url: https://artifacts.apis.io/nord-security/skills/nord-security-attack-surface-management.md
- name: cis-controls-audit
  slug: nord-security-cis-controls-audit
  url: https://artifacts.apis.io/nord-security/skills/nord-security-cis-controls-audit.md
- name: company-compliance-review
  slug: nord-security-company-compliance-review
  url: https://artifacts.apis.io/nord-security/skills/nord-security-company-compliance-review.md
- name: dark-web-search
  slug: nord-security-dark-web-search
  url: https://artifacts.apis.io/nord-security/skills/nord-security-dark-web-search.md
- name: data-center-compliance-review
  slug: nord-security-data-center-compliance-review
  url: https://artifacts.apis.io/nord-security/skills/nord-security-data-center-compliance-review.md
- name: domain-squatting
  slug: nord-security-domain-squatting
  url: https://artifacts.apis.io/nord-security/skills/nord-security-domain-squatting.md
- name: externally-exposed-network-overview
  slug: nord-security-externally-exposed-network-overview
  url: https://artifacts.apis.io/nord-security/skills/nord-security-externally-exposed-network-overview.md
- name: iso-27001-audit
  slug: nord-security-iso-27001-audit
  url: https://artifacts.apis.io/nord-security/skills/nord-security-iso-27001-audit.md
- name: malware-infection-analysis
  slug: nord-security-malware-infection-analysis
  url: https://artifacts.apis.io/nord-security/skills/nord-security-malware-infection-analysis.md
- name: nist-800-53-audit
  slug: nord-security-nist-800-53-audit
  url: https://artifacts.apis.io/nord-security/skills/nord-security-nist-800-53-audit.md
- name: nist-csf-audit
  slug: nord-security-nist-csf-audit
  url: https://artifacts.apis.io/nord-security/skills/nord-security-nist-csf-audit.md
- name: nordstellar
  slug: nord-security-nordstellar-general
  url: https://artifacts.apis.io/nord-security/skills/nord-security-nordstellar-general.md
- name: pci-dss-audit
  slug: nord-security-pci-dss-audit
  url: https://artifacts.apis.io/nord-security/skills/nord-security-pci-dss-audit.md
- name: soc-2-audit
  slug: nord-security-soc-2-audit
  url: https://artifacts.apis.io/nord-security/skills/nord-security-soc-2-audit.md
- name: web-application-review
  slug: nord-security-web-application-review
  url: https://artifacts.apis.io/nord-security/skills/nord-security-web-application-review.md
slug: nord-security
tags:
- Cybersecurity
- Threat Intelligence
- Dark Web Monitoring
- Attack Surface Management
- Breach Intelligence
- VPN
- Password Management
- Network Security
- Zero Trust
- Privacy
- MCP
- Agent Skills
- gRPC
- Company
website: https://nordsecurity.com/
---
