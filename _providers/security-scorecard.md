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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 0
  name: SecurityScorecard Agentic Access
  operation_count: 580
  slug: security-scorecard-agentic-access
  summary_line: 580 operations · 98 acting
api_count: 8
apis:
- description: REST API for security ratings, portfolios, scorecards, factor and issue data, historical scores, industry benchmarks, reporting, and webhook Rules.
  name: SecurityScorecard API
  slug: securityscorecard-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Scorecard Multiscores API from SecurityScorecard — 4 operation(s) for scorecard multiscores.
  name: SecurityScorecard Scorecard Multiscores API
  phrasing_intents:
  - id: postMultiscoresPortfolioBatch
    intent: Batch-fetch multiscores across portfolios
    question: Can I pull multiscores for several portfolios in one request?
  - id: getMultiscoresPortfolioByPortfolioId
    intent: Get multiscores for one portfolio
    question: What are the multiscores for every scorecard in a portfolio?
  - id: getMultiscoresByScorecardId
    intent: Get a scorecard's current multiscores
    question: What are a single scorecard's current multiscores?
  - id: getMultiscoresByScorecardIdHistory
    intent: Get a scorecard's multiscore history
    question: How have a company's multiscores changed over time?
  phrasing_ops: 4
  slug: security-scorecard-multiscores-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The action plans API from SecurityScorecard — 12 operation(s) for action plans.
  name: SecurityScorecard action plans API
  phrasing_intents:
  - id: getPlans
    intent: List my action plans
    question: What action plans do I have open?
  - id: postPlansArchive
    intent: Archive action plans
    question: How do I archive several action plans at once?
  - id: postPlansFactorScoreImprovement
    intent: Create a factor score improvement plan
    question: How do I set up a plan to raise a specific factor score?
  - id: patchPlansFactorScoreImprovementById
    intent: Update a factor score improvement plan
    question: How do I change the target on an existing factor improvement plan?
  - id: postPlansIssueResolution
    intent: Create an issue resolution plan
    question: How do I create a plan to resolve specific security issues?
  - id: patchPlansIssueResolutionById
    intent: Update an issue resolution plan
    question: How do I edit an issue resolution plan I already created?
  - id: postPlansOverallScoreImprovement
    intent: Create an overall score improvement plan
    question: How do I create a plan to raise a company's overall score?
  - id: patchPlansOverallScoreImprovementById
    intent: Update an overall score improvement plan
    question: How do I change the target of an overall score plan?
  phrasing_ops: 14
  slug: security-scorecard-action-plans-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The active findings API from SecurityScorecard — 193 operation(s) for active findings.
  name: SecurityScorecard active findings API
  phrasing_intents:
  - id: getCompaniesByDomainIssueContextByIssueType
    intent: Explain how an issue type affects a company's score
    question: What context does SecurityScorecard give for how an issue type weighs on a domain's score?
  - id: getCompaniesByScorecardIdentifierIssuesActiveCveExploitationAttempted
    intent: List attempted CVE exploitation findings
    question: Has anyone tried to exploit a known CVE against my company?
  - id: getCompaniesByScorecardIdentifierIssuesAdwareInstallation
    intent: List adware installation findings
    question: Are any of my company's machines showing adware installs?
  - id: getCompaniesByScorecardIdentifierIssuesAdwareInstallationTrail
    intent: List historical adware installation trail findings
    question: What does the adware installation trail show for my company's past infections?
  - id: getCompaniesByScorecardIdentifierIssuesAllegedBreachIncident
    intent: List alleged breach incidents
    question: Has my company been named in an alleged data breach?
  - id: getCompaniesByScorecardIdentifierIssuesAttackDetected
    intent: List detected attack findings
    question: Were any attacks detected coming from my company's network?
  - id: getCompaniesByScorecardIdentifierIssuesAttemptedInformationLeak
    intent: List attempted information leak findings
    question: Did anyone attempt to leak information from my organization?
  - id: getCompaniesByScorecardIdentifierIssuesBrowserLogsContainDebugMessage
    intent: List sites whose browser logs show debug messages
    question: Are any of our websites printing debug messages to the browser console?
  phrasing_ops: 193
  slug: security-scorecard-active-findings-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: Active Infections
  name: SecurityScorecard Active Infections API
  phrasing_intents:
  - id: getAsiDetailsActiveInfectionsByFamily
    intent: Get details on a malware infection family
    question: What do we know about an active malware infection family?
  phrasing_ops: 1
  slug: security-scorecard-active-infections-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The alerts API from SecurityScorecard — 1 operation(s) for alerts.
  name: SecurityScorecard Alerts API
  phrasing_intents:
  - id: getUsersByUsernameByUsernameNotificationsRecent
    intent: List a user's recent notifications
    question: What alerts has a user received in the last 7 days?
  phrasing_ops: 1
  slug: security-scorecard-alerts-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: Operations about all followed companies
  name: SecurityScorecard All Companies API
  phrasing_intents:
  - id: findFollowedCompanies
    intent: Search followed companies
    question: How do I find a followed company by domain or name?
  - id: executeFollowedCompaniesBulkDeleteOperation
    intent: Bulk-delete followed companies
    question: How do I stop following many companies at once?
  - id: executeFollowedCompaniesBulkUpdateOperation
    intent: Bulk-update followed companies
    question: How do I set the same risk or business unit on many followed companies?
  - id: getFollowedCompanyByDomain
    intent: Get a followed company
    question: How do I fetch the record of a company I follow?
  - id: updateFollowedCompanyByDomain
    intent: Update a followed company
    question: How do I record a vendor's contract end date or internal contact?
  - id: deleteFollowedCompanyByDomain
    intent: Unfollow and delete a company
    question: How do I stop following a single company and drop its data?
  phrasing_ops: 6
  slug: security-scorecard-all-companies-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Apps API from SecurityScorecard — 2 operation(s) for apps.
  name: SecurityScorecard Apps API
  phrasing_intents:
  - id: postAppsByAppidJobs
    intent: Create a job for a marketplace app
    question: How do I start a new job run for my app?
  - id: putAppsByAppidJobsByJobid
    intent: Update an app job's status
    question: How do I report a job's progress back for my app?
  phrasing_ops: 2
  slug: security-scorecard-apps-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: asset behind the IP address
  name: SecurityScorecard Asset API
  phrasing_intents:
  - id: getAsiDetailsAssetByAssetPortByPort
    intent: Get attack surface details for an asset port
    question: What's running on a specific port of an internet-facing asset?
  - id: getAsiDetailsAssetByIp
    intent: Get attack surface details for an IP
    question: What do we know about an IP address's attack surface?
  phrasing_ops: 2
  slug: security-scorecard-asset-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The compliance API from SecurityScorecard — 2 operation(s) for compliance.
  name: SecurityScorecard Compliance API
  phrasing_intents:
  - id: getComplianceFrameworks
    intent: List compliance frameworks
    question: Which compliance frameworks are available?
  - id: getComplianceFrameworksByKey
    intent: Get a compliance framework
    question: What does a specific compliance framework include?
  phrasing_ops: 2
  slug: security-scorecard-compliance-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The custom scorecards API from SecurityScorecard — 4 operation(s) for custom scorecards.
  name: SecurityScorecard custom scorecards API
  phrasing_intents:
  - id: postCustomScorecards
    intent: Create a custom scorecard
    question: How do I build a custom scorecard from a subset of my assets?
  - id: getCustomScorecardsById
    intent: Get a custom scorecard
    question: How do I look up one custom scorecard's settings?
  - id: putCustomScorecardsById
    intent: Replace a custom scorecard's definition
    question: Can I overwrite an existing custom scorecard's definition?
  - id: deleteCustomScorecardsById
    intent: Delete a custom scorecard
    question: How do I delete a custom scorecard I no longer need?
  - id: patchCustomScorecardsByIdFilters
    intent: Add or change custom scorecard filters
    question: How do I change the filters on a custom scorecard?
  - id: deleteCustomScorecardsByIdFilters
    intent: Remove filters from a custom scorecard
    question: Can I drop specific filters from a custom scorecard?
  - id: patchCustomScorecardsByIdSources
    intent: Add or change custom scorecard sources
    question: How do I add sources to a custom scorecard?
  - id: deleteCustomScorecardsByIdSources
    intent: Remove sources from a custom scorecard
    question: Can I take sources out of a custom scorecard?
  phrasing_ops: 8
  slug: security-scorecard-custom-scorecards-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The customer API from SecurityScorecard — 10 operation(s) for customer.
  name: SecurityScorecard Customer API
  phrasing_intents:
  - id: getMaxCustomerBreaches
    intent: List breaches affecting my vendors
    question: Have any of my vendors been involved in a recent breach?
  - id: getMaxCustomerDocuments
    intent: List my documents
    question: Which documents have been shared with my organization?
  - id: postMaxCustomerDocuments
    intent: Upload a document
    question: How do I upload a file to my customer account?
  - id: putMaxCustomerDocuments
    intent: Edit one of my document's metadata
    question: Can I rename a document in my customer account?
  - id: getMaxCustomerDocumentsById
    intent: Get the download URL of a document
    question: How do I get a download link for one of my documents?
  - id: getMaxCustomerFindings
    intent: List triaged findings on my vendors
    question: What triaged and reported findings exist on my vendors?
  - id: getMaxCustomerReportsRemediationPlans
    intent: List remediation plans for my vendors
    question: Which managed action plans are open for my vendors?
  - id: getMaxCustomerUpdates
    intent: List updates sent to me
    question: What updates has my managed service partner posted for me?
  phrasing_ops: 12
  slug: security-scorecard-customer-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: Vulnerabilities
  name: SecurityScorecard Cve API
  phrasing_intents:
  - id: getAsiDetailsCveDomainByDomain
    intent: List vulnerabilities on a domain's IPs
    question: Which IPs on a domain are affected by known CVEs?
  - id: getAsiDetailsCveByCve
    intent: Get details for a CVE
    question: What does attack surface intelligence know about a specific CVE?
  phrasing_ops: 2
  slug: security-scorecard-cve-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The event log API from SecurityScorecard — 2 operation(s) for event log.
  name: SecurityScorecard event log API
  phrasing_intents:
  - id: getCompaniesByDomainHistoryEventsBreaches
    intent: List a company's past breaches
    question: Has this company had any data breaches?
  - id: getCompaniesByScorecardIdentifierHistoryEvents
    intent: List a company's historical events
    question: What events have changed a company's scorecard over time?
  phrasing_ops: 2
  slug: security-scorecard-event-log-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The feedback API from SecurityScorecard — 2 operation(s) for feedback.
  name: SecurityScorecard Feedback API
  phrasing_intents:
  - id: postCompaniesByDomainIssuesByTypeFeedbackValidationRequest
    intent: Request validation of feedback on findings
    question: How do I ask for my findings feedback to be validated?
  - id: postCompaniesByDomainIssuesByTypeFeedback
    intent: Send feedback on findings
    question: How do I dispute a finding on my company's scorecard?
  phrasing_ops: 2
  slug: security-scorecard-feedback-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The footprint API from SecurityScorecard — 1 operation(s) for footprint.
  name: SecurityScorecard Footprint API
  phrasing_intents:
  - id: getFootprintByParentDomainAttributionLog
    intent: Get a parent domain's attribution log
    question: Why were certain domains attributed to my company's footprint?
  phrasing_ops: 1
  slug: security-scorecard-footprint-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The historical findings API from SecurityScorecard — 192 operation(s) for historical findings.
  name: SecurityScorecard historical findings API
  phrasing_intents:
  - id: getCompaniesByScorecardIdentifierHistoryEventsByEffectiveDateIssuesActiveCveExploitationAttempted
    intent: Review past attempts to exploit active CVEs
    question: Were attackers trying to exploit known CVEs against this company on a past date?
  - id: getCompaniesByScorecardIdentifierHistoryEventsByEffectiveDateIssuesAdwareInstallation
    intent: Review past adware installation findings
    question: Did SecurityScorecard detect adware installed on this company's devices historically?
  - id: getCompaniesByScorecardIdentifierHistoryEventsByEffectiveDateIssuesAdwareInstallationTrail
    intent: Review the past adware installation trail
    question: Is there a historical trail of adware installations tied to this company?
  - id: getCompaniesByScorecardIdentifierHistoryEventsByEffectiveDateIssuesAllegedBreachIncident
    intent: Review past alleged breach incidents
    question: Was this company named in an alleged breach incident on a past date?
  - id: getCompaniesByScorecardIdentifierHistoryEventsByEffectiveDateIssuesAttackDetected
    intent: Review past attacks detected from a company
    question: Were attacks detected coming from this company's IPs historically?
  - id: getCompaniesByScorecardIdentifierHistoryEventsByEffectiveDateIssuesAttemptedInformationLeak
    intent: Review past attempted information leaks
    question: Did anyone attempt to leak information from this company on a past date?
  - id: getCompaniesByScorecardIdentifierHistoryEventsByEffectiveDateIssuesBrowserLogsContainDebugMessage
    intent: Review past debug messages in browser logs
    question: Did this company's websites print debug messages to the browser console historically?
  - id: getCompaniesByScorecardIdentifierHistoryEventsByEffectiveDateIssuesCdnHosting
    intent: Review past CDN hosting findings
    question: Was this company's web content served from a CDN on a past date?
  phrasing_ops: 192
  slug: security-scorecard-historical-findings-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The invites API from SecurityScorecard — 1 operation(s) for invites.
  name: SecurityScorecard Invites API
  phrasing_intents:
  - id: postInvitations
    intent: Invite a user or vendor
    question: How do I invite a vendor to view and fix their scorecard?
  phrasing_ops: 1
  slug: security-scorecard-invites-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The ip-domain-tags API from SecurityScorecard — 11 operation(s) for ip-domain-tags.
  name: SecurityScorecard Ip Domain Tags API
  phrasing_intents:
  - id: getApi
    intent: List all IP and domain tags
    question: What IP and domain tags have we defined in SecurityScorecard?
  - id: postApi
    intent: Create an IP/domain tag
    question: How do I create a new tag for labeling IPs and domains?
  - id: getByParentdomainTagGroups
    intent: List IP/domain tag groups
    question: Which groups have I set up to organize my IP and domain tags?
  - id: postApiTagGroups
    intent: Create an IP/domain tag group
    question: How do I make a group to organize my IP and domain tags?
  - id: getApiTagGroupsById
    intent: Get an IP/domain tag group
    question: How do I look up one IP/domain tag group by its ID?
  - id: putApiTagGroupsById
    intent: Edit an IP/domain tag group
    question: How do I rename an existing IP/domain tag group?
  - id: deleteApiTagGroupsById
    intent: Delete an IP/domain tag group
    question: How do I delete an IP/domain tag group I no longer need?
  - id: getApiByParentdomainDomainRelatedTags
    intent: List domain tags under a parent domain
    question: Which tags are applied to the domains under my parent domain?
  phrasing_ops: 19
  slug: security-scorecard-ip-domain-tags-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The issues API from SecurityScorecard — 1 operation(s) for issues.
  name: SecurityScorecard Issues API
  phrasing_intents:
  - id: getCompaniesByScorecardIdentifierActiveIssues
    intent: Get a company's active issues
    question: Which security issues are currently active on a company's scorecard?
  phrasing_ops: 1
  slug: security-scorecard-issues-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  conformant_ops: 2
  description: The metadata API from SecurityScorecard — 3 operation(s) for metadata.
  name: SecurityScorecard Metadata API
  phrasing_intents:
  - id: getMetadataFactors
    intent: List scoring factors
    question: What risk factors does SecurityScorecard use to score companies?
  - id: getMetadataIssueTypes
    intent: List detectable issue types
    question: What kinds of security issues can be detected in a company?
  - id: getMetadataIssueTypesByType
    intent: Describe one issue type
    question: What does a specific issue type mean and how is it detected?
  phrasing_ops: 3
  slug: security-scorecard-metadata-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The partner API from SecurityScorecard — 35 operation(s) for partner.
  name: SecurityScorecard Partner API
  phrasing_intents:
  - id: getMaxPartnerBreaches
    intent: List breaches across my managed customers
    question: Which breaches affect vendors of the customers I manage as a MAX partner?
  - id: putMaxPartnerBreaches
    intent: Mark breach findings as reported to customers
    question: How do I publish a breach finding so my customer can see it on their dashboard?
  - id: postMaxPartnerDocuments
    intent: Upload a document for a managed customer
    question: How do I upload a file to share with a customer I manage?
  - id: putMaxPartnerDocuments
    intent: Edit a partner document's metadata
    question: Can I rename a document I already uploaded for a customer?
  - id: deleteMaxPartnerDocuments
    intent: Delete partner documents
    question: Can I delete several uploaded partner documents in one call?
  - id: getMaxPartnerDocumentsById
    intent: Get the download URL of a partner document
    question: How do I get a link to download a document I uploaded as a partner?
  - id: getMaxPartnerFindings
    intent: List findings across managed customers
    question: What security findings exist for the vendors my customers rely on?
  - id: putMaxPartnerFindings
    intent: Mark findings as reported to customers
    question: How do I make a triaged finding visible on my customer's dashboard?
  phrasing_ops: 47
  slug: security-scorecard-partner-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The portfolios API from SecurityScorecard — 8 operation(s) for portfolios.
  name: SecurityScorecard Portfolios API
  phrasing_intents:
  - id: getV2PortfoliosByPortfolioIdCompanies
    intent: List portfolio companies (v2, paginated)
    question: Can I filter a portfolio's companies by score change last month or business impact?
  - id: getPortfolios
    intent: List my portfolios
    question: Which portfolios do I have access to?
  - id: postPortfolios
    intent: Create a portfolio
    question: How do I create a new portfolio to track vendors?
  - id: putPortfoliosCompaniesBulkUpload
    intent: Bulk-add companies to portfolios
    question: How do I add a long list of vendors to portfolios at once?
  - id: putPortfoliosByPortfolioId
    intent: Edit a portfolio
    question: How do I rename a portfolio?
  - id: deletePortfoliosByPortfolioId
    intent: Delete a portfolio
    question: How do I delete a portfolio?
  - id: getPortfoliosByPortfolioIdCompanies
    intent: List companies in a portfolio
    question: Which companies are in my portfolio?
  - id: deletePortfoliosByPortfolioIdCompaniesAll
    intent: Empty a portfolio
    question: How do I remove every company from a portfolio at once?
  phrasing_ops: 11
  slug: security-scorecard-portfolios-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: Ransomware
  name: SecurityScorecard Ransomware API
  phrasing_intents:
  - id: getAsiDetailsRansomwareByRansomware
    intent: Get ransomware group details
    question: What does SecurityScorecard know about a ransomware group?
  phrasing_ops: 1
  slug: security-scorecard-ransomware-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The reports API from SecurityScorecard — 13 operation(s) for reports.
  name: SecurityScorecard Reports API
  phrasing_intents:
  - id: postReportsComplianceCsvExport
    intent: Generate a compliance framework report as CSV
    question: How do I export a company's compliance framework mapping to CSV?
  - id: postReportsDetailed
    intent: Generate a company detailed report
    question: How do I produce a detailed security report for a company's scorecard?
  - id: postReportsEventsJson
    intent: Generate a company events report
    question: How do I get a JSON report of scorecard events for a company?
  - id: getReportsFilesByFilePath
    intent: Download a generated report file
    question: Where do I download a report once it has finished generating?
  - id: postReportsFootprintDomains
    intent: Generate a CSV of a scorecard's domains
    question: Can I export every domain attributed to a company's scorecard as CSV?
  - id: postReportsFootprintIps
    intent: Generate a CSV of a scorecard's IPs
    question: Can I export every IP address attributed to a company as CSV?
  - id: postReportsFullScorecardJson
    intent: Generate a full scorecard report
    question: How do I get the complete scorecard for a company as JSON?
  - id: postReportsIssues
    intent: Generate a company issues report
    question: How do I export all the issues found on a company's scorecard?
  phrasing_ops: 13
  slug: security-scorecard-reports-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The SAML API from SecurityScorecard — 1 operation(s) for saml.
  name: SecurityScorecard SAML API
  phrasing_intents:
  - id: getV1SamlMetadataServiceProvider
    intent: Get SAML service provider metadata
    question: Where do I get the SAML metadata to set up single sign-on?
  phrasing_ops: 1
  slug: security-scorecard-saml-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: Operations about scorecard notes
  name: SecurityScorecard Scorecard Notes API
  phrasing_intents:
  - id: findScorecardNotes
    intent: Find notes on a company's scorecard
    question: What notes has my team left on a company's scorecard?
  phrasing_ops: 1
  slug: security-scorecard-scorecard-notes-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: Operations about scorecard tags
  name: SecurityScorecard Scorecard Tags API
  phrasing_intents:
  - id: executeCustomTagsFollowedCompaniesBulkCreateOperation
    intent: Bulk-tag followed companies
    question: How do I apply several scorecard tags to many companies at once?
  - id: executeCustomTagsFollowedCompaniesBulkDeleteOperation
    intent: Bulk-remove tags from followed companies
    question: How do I strip scorecard tags from many companies in one go?
  - id: getScorecardTags
    intent: List all scorecard tags
    question: What scorecard tags exist in my account?
  - id: postScorecardTags
    intent: Create a scorecard tag
    question: How do I create a new tag for labeling companies?
  - id: postScorecardTagsBulkDelete
    intent: Bulk-delete scorecard tags
    question: How do I delete several scorecard tags in a single request?
  - id: getScorecardTagsGroups
    intent: List scorecard tag groups
    question: Which groups organize my company scorecard tags?
  - id: postScorecardTagsGroups
    intent: Create a scorecard tag group
    question: How do I create a group for my company scorecard tags?
  - id: getScorecardTagsGroupsById
    intent: Get a scorecard tag group
    question: How do I look up a single scorecard tag group?
  phrasing_ops: 17
  slug: security-scorecard-scorecard-tags-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The scores API from SecurityScorecard — 13 operation(s) for scores.
  name: SecurityScorecard Scores API
  phrasing_intents:
  - id: postCompaniesBulkSearches
    intent: Search many companies at once
    question: How do I look up scorecards for a list of companies in one call?
  - id: getCompaniesByDomainScorePlansByTargetByScore
    intent: Get a plan to reach a target score
    question: What would a company need to fix to reach a target score?
  - id: getCompaniesByScorecardIdentifier
    intent: Get a company's scorecard summary
    question: What is a company's current security grade and score?
  - id: getCompaniesByScorecardIdentifierExpandedRisk
    intent: Get a company's expanded risk
    question: What expanded risk findings exist for a vendor?
  - id: getCompaniesByScorecardIdentifierFactors
    intent: Get a company's factor scores
    question: How does a company score on each risk factor?
  - id: getCompaniesByScorecardIdentifierHistoryFactorsScore
    intent: Get a company's factor score history
    question: How have a company's individual factor scores changed over time?
  - id: getCompaniesByScorecardIdentifierHistoryScore
    intent: Get a company's overall score history
    question: How has a company's overall score trended?
  - id: getCompanyScoreByType
    intent: Get a company's Breach Susceptibility Indicator
    question: How likely is a company to be breached according to its BSI?
  phrasing_ops: 13
  slug: security-scorecard-scores-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: Search endpoint
  name: SecurityScorecard Search API
  phrasing_intents:
  - id: postAsiFacets
    intent: Get attack surface search facets
    question: What facet values can I filter attack surface searches by?
  - id: postAsiSearch
    intent: Search attack surface intelligence
    question: How do I search the internet-exposed assets SecurityScorecard has observed?
  phrasing_ops: 2
  slug: security-scorecard-search-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: Threat-actors
  name: SecurityScorecard Threat Actors API
  phrasing_intents:
  - id: getAsiDetailsThreatActorByThreatActor
    intent: Get details on a threat actor
    question: What is known about a particular threat actor?
  phrasing_ops: 1
  slug: security-scorecard-threat-actors-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The vendor-detection API from SecurityScorecard — 5 operation(s) for vendor-detection.
  name: SecurityScorecard Vendor Detection API
  phrasing_intents:
  - id: getVendorDetectionPortfoliosByPortfolioId
    intent: List third-party vendors used across a portfolio
    question: Which third-party vendors do the companies in my portfolio rely on?
  - id: getVendorDetectionByDomainFourthParty
    intent: List a company's fourth-party vendors
    question: Who are my vendor's vendors?
  - id: getVendorDetectionByDomainProducts
    intent: List products a company uses
    question: What software products does a given company use?
  - id: getVendorDetectionByDomainRisk
    intent: Get a company's supply chain risk score
    question: How risky is a company's supply chain?
  - id: getVendorDetectionByDomainThirdParty
    intent: List a company's third-party vendors
    question: Which third-party vendors is a single company connected to?
  phrasing_ops: 5
  slug: security-scorecard-vendor-detection-api
artifact_total: 121
asyncapis:
- description: ''
  name: Security Scorecard Webhooks
  slug: security-scorecard-webhooks
common:
- group: other
  href: https://artifacts.apis.io/security-scorecard/capabilities/security-scorecard-capability-edges.yml
  title: SecurityScorecard Business Capability Map
  type: CapabilityMap
  url: capabilities/security-scorecard-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/security-scorecard/plans/security-scorecard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/security-scorecard-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/security-scorecard/agentic-access/security-scorecard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/security-scorecard-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/security-scorecard/rules/security-scorecard-rules.yml
  title: ''
  type: Spectral
  url: rules/security-scorecard-rules.yml
- group: design
  href: https://artifacts.apis.io/security-scorecard/json-ld/security-scorecard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/security-scorecard-context.jsonld
- group: design
  href: https://artifacts.apis.io/security-scorecard/vocabulary/security-scorecard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/security-scorecard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/security-scorecard/data-model/security-scorecard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/security-scorecard-data-model.yml
- group: design
  href: https://artifacts.apis.io/security-scorecard/conformance/security-scorecard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/security-scorecard-conformance.yml
- group: other
  href: https://artifacts.apis.io/security-scorecard/hosts/security-scorecard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/security-scorecard-hosts.yml
- group: build
  href: https://artifacts.apis.io/security-scorecard/integrations/security-scorecard-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/security-scorecard-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/security-scorecard/vendors/security-scorecard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/security-scorecard-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.securityscorecard.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://securityscorecard.com/company/press
- group: other
  title: ''
  type: Leadership
  url: https://securityscorecard.com/company/leadership
- group: company
  title: ''
  type: BlogRSS
  url: https://securityscorecard.com/feed/
- group: company
  title: ''
  type: Website
  url: https://securityscorecard.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://securityscorecard.readme.io
- group: docs
  title: ''
  type: Documentation
  url: https://securityscorecard.readme.io/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://securityscorecard.readme.io/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://securityscorecard.readme.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://securityscorecard.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://securityscorecard.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://securityscorecard.com/free-account-trial/
- group: start
  title: ''
  type: Login
  url: https://platform.securityscorecard.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://securityscorecard.com/eusa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://securityscorecard.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/securityscorecard
- group: operate
  title: ''
  type: StatusPage
  url: https://securityscorecard.statuspage.io/
- group: operate
  title: ''
  type: Deprecation
  url: https://securityscorecard.readme.io/reference/backwards-compatibility
- group: agent
  href: https://artifacts.apis.io/security-scorecard/llms/security-scorecard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/security-scorecard-llms.txt
- group: auth
  href: https://artifacts.apis.io/security-scorecard/authentication/security-scorecard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/security-scorecard-authentication.yml
- group: design
  href: https://artifacts.apis.io/security-scorecard/conventions/security-scorecard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/security-scorecard-conventions.yml
- group: design
  href: https://artifacts.apis.io/security-scorecard/errors/security-scorecard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/security-scorecard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/security-scorecard/lifecycle/security-scorecard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/security-scorecard-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/security-scorecard/asyncapi/security-scorecard-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/security-scorecard-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/security-scorecard/well-known/security-scorecard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/security-scorecard-well-known.yml
- group: build
  href: https://artifacts.apis.io/security-scorecard/packages/security-scorecard-packages.yml
  title: ''
  type: Packages
  url: packages/security-scorecard-packages.yml
- group: build
  href: https://artifacts.apis.io/security-scorecard/packages/security-scorecard-packages.yml
  title: ''
  type: SDKs
  url: packages/security-scorecard-packages.yml
- group: build
  href: https://artifacts.apis.io/security-scorecard/cli/security-scorecard-cli.yml
  title: ''
  type: CLI
  url: cli/security-scorecard-cli.yml
- group: agent
  href: https://artifacts.apis.io/security-scorecard/mcp/security-scorecard-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/security-scorecard-mcp.yml
- group: auth
  href: https://artifacts.apis.io/security-scorecard/security/security-scorecard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/security-scorecard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/security-scorecard/security/security-scorecard-trust-center.yml
  title: ''
  type: Compliance
  url: security/security-scorecard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/security-scorecard/security/security-scorecard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/security-scorecard-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/security-scorecard/terms/security-scorecard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/security-scorecard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/security-scorecard/privacy/security-scorecard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/security-scorecard-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/security-scorecard/deprecation/security-scorecard-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/security-scorecard-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/security-scorecard/eligibility/security-scorecard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/security-scorecard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/security-scorecard/ai-preferences/security-scorecard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/security-scorecard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/security-scorecard/data-license/security-scorecard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/security-scorecard-data-license.yml
created: '2026-07-17'
description: 'SecurityScorecard is a cybersecurity ratings and third-party risk management platform that continuously rates the security posture of any company from the outside in, producing an A-F security score across ten risk factors. Its REST API (base https://api.securityscorecard.io) lets customers manage portfolios of monitored companies, pull scorecards, factor scores, historical trends, issues/findings, industry benchmarks, and generate reports, and react to changes through webhook-driven Rules. Authentication is a static API token ("Authorization: Token <key>"), and first-party npm SDK and CLI packages are published under the @securityscorecard organization. Originally surfaced as a GV (Google Ventures) portfolio company, this profile has been enriched from SecurityScorecard''s public developer documentation.'
finops:
- has_sources: true
  method: derived
  name: SecurityScorecard Finops
  primary_unit: ''
  service_category: ''
  slug: security-scorecard-finops
  template: true
image: https://securityscorecard.com/wp-content/uploads/2023/01/ssc-logo.png
json_schemas:
- name: ActionPlanList
  property_count: 3
  slug: security-scorecard-action-plan-list
- name: ActionPlansList
  property_count: 4
  slug: security-scorecard-action-plans-list
- name: AddCompaniesBulkResponse
  property_count: 9
  slug: security-scorecard-add-companies-bulk-response
- name: addScorecardTagToCompanySchemaResponse
  property_count: 8
  slug: security-scorecard-add-scorecard-tag-to-company-schema-response
- name: AddVendorDomainsResult
  property_count: 6
  slug: security-scorecard-add-vendor-domains-result
- name: AllCompaniesBulkUpdate
  property_count: 9
  slug: security-scorecard-all-companies-bulk-update
- name: AllCompaniesResponse
  property_count: 4
  slug: security-scorecard-all-companies-response
- name: AllIpsFromParentDomainResponseSchema
  property_count: 2
  slug: security-scorecard-all-ips-from-parent-domain-response-schema
- name: asiSearchRequest
  property_count: 8
  slug: security-scorecard-asi-search-request
- name: asiSearchResponse
  property_count: 8
  slug: security-scorecard-asi-search-response
- name: BreachesList
  property_count: 4
  slug: security-scorecard-breaches-list
- name: CompaniesInScorecardTag
  property_count: 2
  slug: security-scorecard-companies-in-scorecard-tag
- name: CompanyActiveIssuesResponseSchema
  property_count: 2
  slug: security-scorecard-company-active-issues-response-schema
- name: CompanyByDomainResponse
  property_count: 18
  slug: security-scorecard-company-by-domain-response
- name: CompanyHistoricalBreachesEventsSchema
  property_count: 1
  slug: security-scorecard-company-historical-breaches-events-schema
- name: CompanyHistoricalEventsSchema
  property_count: 1
  slug: security-scorecard-company-historical-events-schema
- name: CompanySummary
  property_count: 17
  slug: security-scorecard-company-summary
- name: complianceFrameworkResponseSchema
  property_count: 2
  slug: security-scorecard-compliance-framework-response-schema
- name: complianceResponseSchema
  property_count: 1
  slug: security-scorecard-compliance-response-schema
- name: createAppJobResponse
  property_count: 4
  slug: security-scorecard-create-app-job-response
- name: createAppJob
  property_count: 2
  slug: security-scorecard-create-app-job
- name: createCustomScorecardRequest
  property_count: 8
  slug: security-scorecard-create-custom-scorecard-request
- name: createInvitationRequestSchema
  property_count: 13
  slug: security-scorecard-create-invitation-request-schema
- name: CreateReportDetailed
  property_count: 2
  slug: security-scorecard-create-report-detailed
- name: CreateReportScorecardFootprintDetailed
  property_count: 5
  slug: security-scorecard-create-report-scorecard-footprint-detailed
- name: CreateReportSummary
  property_count: 2
  slug: security-scorecard-create-report-summary
- name: customScorecardSchema
  property_count: 20
  slug: security-scorecard-custom-scorecard-schema
- name: deleteCustomScorecardFilters
  property_count: 1
  slug: security-scorecard-delete-custom-scorecard-filters
- name: DomainAssetsResponseSchema
  property_count: 2
  slug: security-scorecard-domain-assets-response-schema
- name: DomainsFiltersSchema
  property_count: 4
  slug: security-scorecard-domains-filters-schema
- name: EmptyEntriesSizeSchema
  property_count: 2
  slug: security-scorecard-empty-entries-size-schema
- name: FactorsResponseSchema
  property_count: 1
  slug: security-scorecard-factors-response-schema
- name: feedbackValidationRequestRequestResponse
  property_count: 1
  slug: security-scorecard-feedback-validation-request-request-response
- name: feedbackValidationRequestRequest
  property_count: 3
  slug: security-scorecard-feedback-validation-request-request
- name: FiltersAndPaginationSchema
  property_count: 4
  slug: security-scorecard-filters-and-pagination-schema
- name: FindingsList
  property_count: 4
  slug: security-scorecard-findings-list
- name: getActionPlanByIdSchemaResponse
  property_count: 31
  slug: security-scorecard-get-action-plan-by-id-schema-response
- name: getAsiActiveInfectionFamilyResponse
  property_count: 6
  slug: security-scorecard-get-asi-active-infection-family-response
- name: getAsiAssetIpResponse
  property_count: 9
  slug: security-scorecard-get-asi-asset-ip-response
- name: getAsiAssetPortResponse
  property_count: 11
  slug: security-scorecard-get-asi-asset-port-response
- name: getAsiRansomwareResponse
  property_count: 6
  slug: security-scorecard-get-asi-ransomware-response
- name: getAsiThreatActorsResponse
  property_count: 8
  slug: security-scorecard-get-asi-threat-actors-response
- name: getAttributionLogByParentDomainResponseSchema
  property_count: 1
  slug: security-scorecard-get-attribution-log-by-parent-domain-response-schema
- name: getCveResponse
  property_count: 8
  slug: security-scorecard-get-cve-response
- name: getNotificationsLatest7daysSchemaResponse
  property_count: 5
  slug: security-scorecard-get-notifications-latest7days-schema-response
- name: GetPortfolioCompanies
  property_count: 2
  slug: security-scorecard-get-portfolio-companies
- name: GetPortfolioCompaniesV2
  property_count: 4
  slug: security-scorecard-get-portfolio-companies-v2
- name: getPortfolio
  property_count: 3
  slug: security-scorecard-get-portfolio
- name: InvitationReponseSchema
  property_count: 1
  slug: security-scorecard-invitation-reponse-schema
- name: IpDomainsTagGroupsResponse
  property_count: 1
  slug: security-scorecard-ip-domains-tag-groups-response
- name: IssueContext
  property_count: 2
  slug: security-scorecard-issue-context
- name: LikelihoodAssessmentV2GetResponse
  property_count: 9
  slug: security-scorecard-likelihood-assessment-v2-get-response
- name: MetadataIssueTypeDetailedResponseSchema
  property_count: 7
  slug: security-scorecard-metadata-issue-type-detailed-response-schema
- name: MetadataIssueTypeResponseSchema
  property_count: 1
  slug: security-scorecard-metadata-issue-type-response-schema
- name: MultiscorePaginatedResponse
  property_count: 4
  slug: security-scorecard-multiscore-paginated-response
- name: Note
  property_count: 6
  slug: security-scorecard-note
- name: PortfolioBatchRequest
  property_count: 8
  slug: security-scorecard-portfolio-batch-request
- name: PortfolioBatchResponse
  property_count: 6
  slug: security-scorecard-portfolio-batch-response
- name: PortfolioCompany
  property_count: 8
  slug: security-scorecard-portfolio-company
- name: PortfolioCreate
  property_count: 4
  slug: security-scorecard-portfolio-create
- name: PortfolioVendors
  property_count: 4
  slug: security-scorecard-portfolio-vendors
- name: ProductsResponseSchema
  property_count: 4
  slug: security-scorecard-products-response-schema
- name: ReportCreatedIssuesResponseSchema
  property_count: 7
  slug: security-scorecard-report-created-issues-response-schema
- name: ReportEventJsonResponseSchema
  property_count: 7
  slug: security-scorecard-report-event-json-response-schema
- name: ReportRecentResponseSchema
  property_count: 1
  slug: security-scorecard-report-recent-response-schema
- name: ReportsSchema
  property_count: 3
  slug: security-scorecard-reports-schema
- name: ScorecardMultiscoresResponse
  property_count: 2
  slug: security-scorecard-scorecard-multiscores-response
- name: ScorecardTagGroupsResponse
  property_count: 1
  slug: security-scorecard-scorecard-tag-groups-response
- name: ScorecardTagRequest
  property_count: 4
  slug: security-scorecard-scorecard-tag-request
- name: ScorecardTagResponse
  property_count: 3
  slug: security-scorecard-scorecard-tag-response
- name: ScorecardTagsResponse
  property_count: 2
  slug: security-scorecard-scorecard-tags-response
- name: SupplyChainRiskResponseSchema
  property_count: 1
  slug: security-scorecard-supply-chain-risk-response-schema
- name: tagSchema
  property_count: 1
  slug: security-scorecard-tag-schema
- name: updateAppJobResponse
  property_count: 7
  slug: security-scorecard-update-app-job-response
- name: updateAppJob
  property_count: 3
  slug: security-scorecard-update-app-job
- name: updateCompanyFieldsByDomain
  property_count: 9
  slug: security-scorecard-update-company-fields-by-domain
- name: updateCompanyFields
  property_count: 9
  slug: security-scorecard-update-company-fields
- name: VendorsResponseSchema
  property_count: 4
  slug: security-scorecard-vendors-response-schema
jsonld:
- class_count: 120
  name: Security Scorecard Context
  property_count: 225
  slug: security-scorecard-context
layout: provider
mcp_servers:
- description: A community-built MCP server that wraps the SecurityScorecard API. It is NOT affiliated with or published by SecurityScorecard, Inc. No first-party SecurityScorecard-hosted or -published MCP server wa
  name: SecurityScorecard MCP Server
  slug: securityscorecard-mcp
modified: '2026-10-06'
name: SecurityScorecard
nav: Providers
network: true
overview: 'SecurityScorecard publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Scorecard Multiscores API, action plans API, active findings API, and 29 more. Tagged areas include Company, Enterprise, Cybersecurity, Security Ratings, and Third-Party Risk Management.


  The SecurityScorecard catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SecurityScorecard''s developer surface includes support, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 42 more developer resources.'
plans:
- name: SecurityScorecard Plans Pricing
  plan_count: 5
  slug: security-scorecard-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: SecurityScorecard Rate Limits
  slug: security-scorecard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: SecurityScorecard API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: security-scorecard-rules
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 68.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.46
  coverage:
    artifact_dirs: 42
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 67.4
    discoverability: 80.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/security-scorecard/security-scorecard-2026-08-17T081750.png
security:
- kind: authentication
  name: SecurityScorecard Authentication
  slug: security-scorecard-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SecurityScorecard Domain Security
  slug: security-scorecard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SecurityScorecard Trust Center
  slug: security-scorecard-trust-center
  summary_line: ISO 27001, PCI DSS, HIPAA, GDPR
slug: security-scorecard
tags:
- Company
- Enterprise
- Cybersecurity
- Security Ratings
- Third-Party Risk Management
- Risk Management
- Attack Surface
- Compliance
website: https://securityscorecard.com
---
