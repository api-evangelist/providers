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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Library of Congress Agentic Access
  operation_count: 108
  slug: congress-gov-agentic-access
  summary_line: 108 operations
api_count: 2
apis:
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns committee meeting data from the API
  name: Congress.gov API Committee Meeting API
  slug: congress-gov-committee-meeting-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns committee print data from the API
  name: Congress.gov API Committee Print API
  slug: congress-gov-committee-print-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns committee report data from the API
  name: Congress.gov API Committee Report API
  slug: congress-gov-committee-report-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns congress and congressional sessions data from the API
  name: Congress.gov API Congress API
  slug: congress-gov-congress-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns Congressional Record data from the API
  name: Congress.gov API Congressional Record API
  slug: congress-gov-congressional-record-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns Congressional Research Service (CRS) report data from the API
  name: Congress.gov API Crsreport API
  slug: congress-gov-crsreport-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns daily Congressional Record data from the API
  name: Congress.gov API Daily Congressional Record API
  slug: congress-gov-daily-congressional-record-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns hearing data from the API
  name: Congress.gov API Hearing API
  slug: congress-gov-hearing-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns House communication data from the API
  name: Congress.gov API House Communication API
  slug: congress-gov-house-communication-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns House requirement data from the API
  name: Congress.gov API House Requirement API
  slug: congress-gov-house-requirement-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: '[BETA] Returns House of Representatives roll call vote data from the API'
  name: Congress.gov API House Vote API
  slug: congress-gov-house-vote-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns member data from the API
  name: Congress.gov API Member API
  slug: congress-gov-member-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns nomination data from the API
  name: Congress.gov API Nomination API
  slug: congress-gov-nomination-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns Senate communication data from the API
  name: Congress.gov API Senate Communication API
  slug: congress-gov-senate-communication-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns summaries data from the API
  name: Congress.gov API Summaries API
  slug: congress-gov-summaries-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns treaty data from the API
  name: Congress.gov API Treaty API
  slug: congress-gov-treaty-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns amendment data from the API
  name: Congress.gov API Amendments API
  slug: congress-gov-amendments-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns bill data from the API
  name: Congress.gov API Bill API
  slug: congress-gov-bill-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns bound Congressional Record data from the API
  name: Congress.gov API Bound Congressional Record API
  slug: congress-gov-bound-congressional-record-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: declared
  description: Returns committee data from the API
  name: Congress.gov API Committee API
  slug: congress-gov-committee-api
artifact_total: 237
collections:
- collection_type: open
  name: Congress.gov amendments API
  slug: open-congress-gov-amendments-api
- collection_type: open
  name: Congress.gov amendments bill API
  slug: open-congress-gov-bill-api
- collection_type: open
  name: Congress.gov amendments bound-congressional-record API
  slug: open-congress-gov-bound-congressional-record-api
- collection_type: open
  name: Congress.gov amendments committee API
  slug: open-congress-gov-committee-api
- collection_type: open
  name: Congress.gov amendments committee-meeting API
  slug: open-congress-gov-committee-meeting-api
- collection_type: open
  name: Congress.gov amendments committee-print API
  slug: open-congress-gov-committee-print-api
- collection_type: open
  name: Congress.gov amendments committee-report API
  slug: open-congress-gov-committee-report-api
- collection_type: open
  name: .gov amendments congress API
  slug: open-congress-gov-congress-api
- collection_type: open
  name: Congress.gov amendments congressional-record API
  slug: open-congress-gov-congressional-record-api
- collection_type: open
  name: Congress.gov amendments crsreport API
  slug: open-congress-gov-crsreport-api
- collection_type: open
  name: Congress.gov amendments daily-congressional-record API
  slug: open-congress-gov-daily-congressional-record-api
- collection_type: open
  name: Congress.gov amendments hearing API
  slug: open-congress-gov-hearing-api
- collection_type: open
  name: Congress.gov amendments house-communication API
  slug: open-congress-gov-house-communication-api
- collection_type: open
  name: Congress.gov amendments house-requirement API
  slug: open-congress-gov-house-requirement-api
- collection_type: open
  name: Congress.gov amendments house-vote API
  slug: open-congress-gov-house-vote-api
- collection_type: open
  name: Congress.gov amendments member API
  slug: open-congress-gov-member-api
- collection_type: open
  name: Congress.gov amendments nomination API
  slug: open-congress-gov-nomination-api
- collection_type: open
  name: Congress.gov amendments senate-communication API
  slug: open-congress-gov-senate-communication-api
- collection_type: open
  name: Congress.gov amendments summaries API
  slug: open-congress-gov-summaries-api
- collection_type: open
  name: Congress.gov amendments treaty API
  slug: open-congress-gov-treaty-api
common:
- group: agent
  href: https://artifacts.apis.io/congress-gov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/congress-gov/rules/congress-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/congress-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/congress-gov/rules/congress-gov-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/congress-gov-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/congress-gov/json-ld/congress-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/congress-gov-context.jsonld
- group: design
  href: https://artifacts.apis.io/congress-gov/vocabulary/congress-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/congress-gov-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/congress-gov/data-model/congress-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/congress-gov-data-model.yml
- group: design
  href: https://artifacts.apis.io/congress-gov/errors/congress-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/congress-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/congress-gov/conformance/congress-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/congress-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/congress-gov/hosts/congress-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/congress-gov-hosts.yml
- group: build
  href: https://artifacts.apis.io/congress-gov/integrations/congress-gov-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/congress-gov-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/congress-gov/vendors/congress-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/congress-gov-vendors.yml
- group: build
  href: https://artifacts.apis.io/congress-gov/packages/congress-gov-packages.yml
  title: ''
  type: SDKs
  url: packages/congress-gov-packages.yml
- group: build
  href: https://artifacts.apis.io/congress-gov/packages/congress-gov-packages.yml
  title: ''
  type: Packages
  url: packages/congress-gov-packages.yml
- group: other
  href: https://artifacts.apis.io/congress-gov/capabilities/congress-gov-capability-edges.yml
  title: Congress.gov API Business Capability Map
  type: CapabilityMap
  url: capabilities/congress-gov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/congress-gov/agentic-access/congress-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/congress-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/congress-gov/security/congress-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/congress-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/congress-gov/authentication/congress-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/congress-gov-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.congress.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/LibraryOfCongress/api.congress.gov
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/LibraryOfCongress
- group: company
  title: ''
  type: Blog
  url: https://blogs.loc.gov/law/
- group: commercial
  title: ''
  type: Pricing
  url: https://api.congress.gov/sign-up/
- group: start
  title: ''
  type: Signup
  url: https://api.congress.gov/sign-up/
- group: build
  title: ''
  type: PostmanCollection
  url: https://documenter.getpostman.com/view/6803158/VV56LCkZ
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/LibraryOfCongress/api.congress.gov/blob/main/ChangeLog.md
- group: commercial
  href: https://artifacts.apis.io/congress-gov/plans/congress-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/congress-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/congress-gov/rate-limits/congress-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/congress-gov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/congress-gov/finops/congress-gov-finops.yml
  title: ''
  type: FinOps
  url: finops/congress-gov-finops.yml
created: '2026-06-13'
description: The Library of Congress provides the Congress.gov REST API, a free public service that delivers machine‑readable legislative data from the United States Congress. The API gives developers programmatic access to detailed information on bills, amendments, laws, committee reports, the Congressional Record, nominations, treaties, CRS reports, House votes, hearings, and member biographies. Data is available in JSON and XML formats, with the current version 3 (v3) endpoint. Access requires an API key that can be obtained through the Data.gov registration process, enabling transparent and open use of federal legislative information for research, civic tech, and public‑policy applications.
examples:
- key_count: 3
  name: Library of Congress Amendment List Example
  slug: congress-gov-amendment-list-example
- key_count: 2
  name: Library of Congress Bill Detail Example
  slug: congress-gov-bill-detail-example
- key_count: 3
  name: Library of Congress Bill List Example
  slug: congress-gov-bill-list-example
- key_count: 3
  name: Library of Congress Committee List Example
  slug: congress-gov-committee-list-example
- key_count: 1
  name: Library of Congress Congressional Record Example
  slug: congress-gov-congressional-record-example
- key_count: 3
  name: Library of Congress Member List Example
  slug: congress-gov-member-list-example
- key_count: 3
  name: Library of Congress Nomination List Example
  slug: congress-gov-nomination-list-example
- key_count: 3
  name: Library of Congress Treaty List Example
  slug: congress-gov-treaty-list-example
finops:
- has_sources: false
  method: generated
  name: Library of Congress Finops
  primary_unit: ''
  service_category: ''
  slug: congress-gov-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/congress-gov.png
json_schemas:
- name: Actions
  property_count: 5
  slug: congress-gov-actions
- name: Activity
  property_count: 2
  slug: congress-gov-activity
- name: amendedBill
  property_count: 8
  slug: congress-gov-amendedbill
- name: AmendmentActions
  property_count: 0
  slug: congress-gov-amendment-actions
- name: AmendmentAmendments
  property_count: 0
  slug: congress-gov-amendment-amendments
- name: AmendmentCosponsors
  property_count: 0
  slug: congress-gov-amendment-cosponsors
- name: AmendmentNumber
  property_count: 10
  slug: congress-gov-amendment-number
- name: Amendment
  property_count: 8
  slug: congress-gov-amendment
- name: AmendmentText
  property_count: 0
  slug: congress-gov-amendment-text
- name: AmendmentActions
  property_count: 0
  slug: congress-gov-amendmentactions
- name: AmendmentAmendments
  property_count: 0
  slug: congress-gov-amendmentamendments
- name: AmendmentCosponsors
  property_count: 0
  slug: congress-gov-amendmentcosponsors
- name: AmendmentNumber
  property_count: 10
  slug: congress-gov-amendmentnumber
- name: Amendments
  property_count: 7
  slug: congress-gov-amendments
- name: AmendmentText
  property_count: 0
  slug: congress-gov-amendmenttext
- name: article
  property_count: 2
  slug: congress-gov-article
- name: associatedBill
  property_count: 4
  slug: congress-gov-associatedbill
- name: associatedMeeting
  property_count: 2
  slug: congress-gov-associatedmeeting
- name: author
  property_count: 1
  slug: congress-gov-author
- name: Bill
  property_count: 10
  slug: congress-gov-bill
- name: BillDetail
  property_count: 12
  slug: congress-gov-billdetail
- name: BillSummaries
  property_count: 0
  slug: congress-gov-billsummaries
- name: billSummariesArray
  property_count: 5
  slug: congress-gov-billsummariesarray
- name: BoundCongressionalRecord
  property_count: 1
  slug: congress-gov-bound-congressional-record
- name: BoundCongressionalRecord
  property_count: 1
  slug: congress-gov-boundcongressionalrecord
- name: cboCost
  property_count: 4
  slug: congress-gov-cbocost
- name: CommitteeBills
  property_count: 3
  slug: congress-gov-committee-bills
- name: CommitteeDetail
  property_count: 9
  slug: congress-gov-committee-detail
- name: CommitteeHouseCommunication
  property_count: 7
  slug: congress-gov-committee-house-communication
- name: CommitteeMeetingDetail
  property_count: 16
  slug: congress-gov-committee-meeting-detail
- name: CommitteeMeeting
  property_count: 0
  slug: congress-gov-committee-meeting
- name: CommitteeNominations
  property_count: 0
  slug: congress-gov-committee-nominations
- name: CommitteePrintDetail
  property_count: 10
  slug: congress-gov-committee-print-detail
- name: CommitteePrintDetailText
  property_count: 0
  slug: congress-gov-committee-print-detail-text
- name: CommitteePrint
  property_count: 0
  slug: congress-gov-committee-print
- name: CommitteeReportsNumber
  property_count: 0
  slug: congress-gov-committee-reports-number
- name: CommitteeReports
  property_count: 0
  slug: congress-gov-committee-reports
- name: CommitteeReportsText
  property_count: 0
  slug: congress-gov-committee-reports-text
- name: Committee
  property_count: 6
  slug: congress-gov-committee
- name: CommitteeSenateCommunication
  property_count: 7
  slug: congress-gov-committee-senate-communication
- name: committeeBill
  property_count: 7
  slug: congress-gov-committeebill
- name: CommitteeBills
  property_count: 3
  slug: congress-gov-committeebills
- name: CommitteeCommunication
  property_count: 5
  slug: congress-gov-committeecommunication
- name: CommitteeDetail
  property_count: 9
  slug: congress-gov-committeedetail
- name: committeeHistory
  property_count: 5
  slug: congress-gov-committeehistory
- name: CommitteeHouseCommunication
  property_count: 2
  slug: congress-gov-committeehousecommunication
- name: CommitteeMeeting
  property_count: 0
  slug: congress-gov-committeemeeting
- name: CommitteeMeetingDetail
  property_count: 16
  slug: congress-gov-committeemeetingdetail
- name: committeeMeetings
  property_count: 5
  slug: congress-gov-committeemeetings
- name: CommitteeNominations
  property_count: 0
  slug: congress-gov-committeenominations
- name: CommitteePrint
  property_count: 0
  slug: congress-gov-committeeprint
- name: committeePrintCommittees
  property_count: 3
  slug: congress-gov-committeeprintcommittees
- name: CommitteePrintDetail
  property_count: 10
  slug: congress-gov-committeeprintdetail
- name: CommitteePrintDetailText
  property_count: 0
  slug: congress-gov-committeeprintdetailtext
- name: committeePrints
  property_count: 5
  slug: congress-gov-committeeprints
- name: committeePrintText
  property_count: 2
  slug: congress-gov-committeeprinttext
- name: committeeReport
  property_count: 2
  slug: congress-gov-committeereport
- name: CommitteeReports
  property_count: 0
  slug: congress-gov-committeereports
- name: committeereportsformats
  property_count: 3
  slug: congress-gov-committeereportsformats
- name: CommitteeReportsNumber
  property_count: 0
  slug: congress-gov-committeereportsnumber
- name: CommitteeReportsText
  property_count: 0
  slug: congress-gov-committeereportstext
- name: Committees
  property_count: 8
  slug: congress-gov-committees
- name: CommitteeSenateCommunication
  property_count: 2
  slug: congress-gov-committeesenatecommunication
- name: communicationType
  property_count: 2
  slug: congress-gov-communicationtype
- name: Congress
  property_count: 4
  slug: congress-gov-congress
- name: Congresses
  property_count: 0
  slug: congress-gov-congresses
- name: CongressionalRecord
  property_count: 2
  slug: congress-gov-congressional-record
- name: CongressionalRecord
  property_count: 2
  slug: congress-gov-congressionalrecord
- name: CoSponsor
  property_count: 10
  slug: congress-gov-cosponsor
- name: CrsReportDetail
  property_count: 13
  slug: congress-gov-crs-report-detail
- name: CrsReport
  property_count: 1
  slug: congress-gov-crs-report
- name: CrsReport
  property_count: 1
  slug: congress-gov-crsreport
- name: CrsReportDetail
  property_count: 13
  slug: congress-gov-crsreportdetail
- name: DailyCongressionalRecordArticles
  property_count: 1
  slug: congress-gov-daily-congressional-record-articles
- name: DailyCongressionalRecordIssue
  property_count: 1
  slug: congress-gov-daily-congressional-record-issue
- name: DailyCongressionalRecord
  property_count: 0
  slug: congress-gov-daily-congressional-record
- name: DailyCongressionalRecord
  property_count: 0
  slug: congress-gov-dailycongressionalrecord
- name: DailyCongressionalRecordArticles
  property_count: 1
  slug: congress-gov-dailycongressionalrecordarticles
- name: DailyCongressionalRecordIssue
  property_count: 1
  slug: congress-gov-dailycongressionalrecordissue
- name: format
  property_count: 1
  slug: congress-gov-format
- name: formats
  property_count: 2
  slug: congress-gov-formats
- name: fullIssue
  property_count: 3
  slug: congress-gov-fullissue
- name: HearingDetail
  property_count: 11
  slug: congress-gov-hearing-detail
- name: hearing
  property_count: 5
  slug: congress-gov-hearing
- name: HearingDetail
  property_count: 11
  slug: congress-gov-hearingdetail
- name: Hearings
  property_count: 0
  slug: congress-gov-hearings
- name: HouseCommunicationTypeNumber
  property_count: 15
  slug: congress-gov-house-communication-type-number
- name: HouseCommunications
  property_count: 1
  slug: congress-gov-house-communications
- name: HouseRequirement
  property_count: 1
  slug: congress-gov-house-requirement
- name: HouseRequirements
  property_count: 1
  slug: congress-gov-house-requirements
- name: HouseVoteMembers
  property_count: 14
  slug: congress-gov-house-vote-members
- name: HouseVoteNumber
  property_count: 14
  slug: congress-gov-house-vote-number
- name: HouseVote
  property_count: 13
  slug: congress-gov-house-vote
- name: houseCommunication
  property_count: 6
  slug: congress-gov-housecommunication
- name: HouseCommunications
  property_count: 1
  slug: congress-gov-housecommunications
- name: HouseCommunicationTypeNumber
  property_count: 15
  slug: congress-gov-housecommunicationtypenumber
- name: HouseRequirement
  property_count: 1
  slug: congress-gov-houserequirement
- name: HouseRequirements
  property_count: 1
  slug: congress-gov-houserequirements
- name: HouseVote
  property_count: 13
  slug: congress-gov-housevote
- name: HouseVoteMembers
  property_count: 2
  slug: congress-gov-housevotemembers
- name: HouseVoteNumber
  property_count: 2
  slug: congress-gov-housevotenumber
- name: HouseVoteNumberBase
  property_count: 12
  slug: congress-gov-housevotenumberbase
- name: houseVoteResults
  property_count: 6
  slug: congress-gov-housevoteresults
- name: issues
  property_count: 7
  slug: congress-gov-issues
- name: latestAction
  property_count: 2
  slug: congress-gov-latestaction
- name: latestNominationAction
  property_count: 2
  slug: congress-gov-latestnominationaction
- name: LawNumber
  property_count: 23
  slug: congress-gov-law-number
- name: Law
  property_count: 11
  slug: congress-gov-law
- name: LawNumber
  property_count: 23
  slug: congress-gov-lawnumber
- name: laws
  property_count: 2
  slug: congress-gov-laws
- name: leadership
  property_count: 2
  slug: congress-gov-leadership
- name: legislativeSubjects
  property_count: 2
  slug: congress-gov-legislativesubjects
- name: MatchCommunications
  property_count: 1
  slug: congress-gov-match-communications
- name: matchCommunication
  property_count: 2
  slug: congress-gov-matchcommunication
- name: MatchCommunications
  property_count: 1
  slug: congress-gov-matchcommunications
- name: meetingdocument
  property_count: 5
  slug: congress-gov-meetingdocument
- name: Member
  property_count: 15
  slug: congress-gov-member
- name: MemberSponsoredLegislation
  property_count: 0
  slug: congress-gov-member-sponsored-legislation
- name: memberDetailTerms
  property_count: 7
  slug: congress-gov-memberdetailterms
- name: Members
  property_count: 8
  slug: congress-gov-members
- name: MemberSponsoredLegislation
  property_count: 0
  slug: congress-gov-membersponsoredlegislation
- name: memberTerms
  property_count: 2
  slug: congress-gov-memberterms
- name: NominationActions
  property_count: 1
  slug: congress-gov-nomination-actions
- name: NominationCommittees
  property_count: 1
  slug: congress-gov-nomination-committees
- name: NominationHearing
  property_count: 1
  slug: congress-gov-nomination-hearing
- name: NominationNominee
  property_count: 1
  slug: congress-gov-nomination-nominee
- name: Nomination
  property_count: 1
  slug: congress-gov-nomination
- name: NominationActions
  property_count: 1
  slug: congress-gov-nominationactions
- name: nominationCommittee
  property_count: 6
  slug: congress-gov-nominationcommittee
- name: NominationCommittees
  property_count: 1
  slug: congress-gov-nominationcommittees
- name: NominationHearing
  property_count: 1
  slug: congress-gov-nominationhearing
- name: NominationNominee
  property_count: 1
  slug: congress-gov-nominationnominee
- name: Nominations
  property_count: 1
  slug: congress-gov-nominations
- name: nominationType
  property_count: 2
  slug: congress-gov-nominationtype
- name: nominee
  property_count: 5
  slug: congress-gov-nominee
- name: nomineeAction
  property_count: 5
  slug: congress-gov-nomineeaction
- name: parentcommittee
  property_count: 3
  slug: congress-gov-parentcommittee
- name: party
  property_count: 2
  slug: congress-gov-party
- name: partyHistory
  property_count: 3
  slug: congress-gov-partyhistory
- name: policyArea
  property_count: 1
  slug: congress-gov-policyarea
- name: recordedVote
  property_count: 6
  slug: congress-gov-recordedvote
- name: RelatedBills
  property_count: 4
  slug: congress-gov-relatedbills
- name: relatedItem
  property_count: 3
  slug: congress-gov-relateditem
- name: relatedMaterial
  property_count: 5
  slug: congress-gov-relatedmaterial
- name: relationshipDetails
  property_count: 2
  slug: congress-gov-relationshipdetails
- name: sectionArticle
  property_count: 4
  slug: congress-gov-sectionarticle
- name: SenateCommunicationTypeNumber
  property_count: 8
  slug: congress-gov-senate-communication-type-number
- name: SenateCommunications
  property_count: 1
  slug: congress-gov-senate-communications
- name: senatecommittee
  property_count: 3
  slug: congress-gov-senatecommittee
- name: senateCommunication
  property_count: 6
  slug: congress-gov-senatecommunication
- name: SenateCommunications
  property_count: 1
  slug: congress-gov-senatecommunications
- name: SenateCommunicationTypeNumber
  property_count: 8
  slug: congress-gov-senatecommunicationtypenumber
- name: Sessions
  property_count: 4
  slug: congress-gov-sessions
- name: sourceSystem
  property_count: 2
  slug: congress-gov-sourcesystem
- name: Sponsor
  property_count: 9
  slug: congress-gov-sponsor
- name: sponsoredLegislation
  property_count: 8
  slug: congress-gov-sponsoredlegislation
- name: subcommittees
  property_count: 3
  slug: congress-gov-subcommittees
- name: Subjects
  property_count: 2
  slug: congress-gov-subjects
- name: Summaries
  property_count: 0
  slug: congress-gov-summaries
- name: summariesArray
  property_count: 9
  slug: congress-gov-summariesarray
- name: summaryBill
  property_count: 8
  slug: congress-gov-summarybill
- name: Text
  property_count: 0
  slug: congress-gov-text
- name: textVersion
  property_count: 2
  slug: congress-gov-textversion
- name: textVersions
  property_count: 3
  slug: congress-gov-textversions
- name: Titles
  property_count: 0
  slug: congress-gov-titles
- name: titlesArray
  property_count: 6
  slug: congress-gov-titlesarray
- name: topic
  property_count: 1
  slug: congress-gov-topic
- name: TreatyActions
  property_count: 1
  slug: congress-gov-treaty-actions
- name: TreatyCommittees
  property_count: 1
  slug: congress-gov-treaty-committees
- name: TreatyDetail
  property_count: 1
  slug: congress-gov-treaty-detail
- name: Treaty
  property_count: 1
  slug: congress-gov-treaty
- name: treatyAction
  property_count: 5
  slug: congress-gov-treatyaction
- name: TreatyActions
  property_count: 1
  slug: congress-gov-treatyactions
- name: treatyCommittee
  property_count: 7
  slug: congress-gov-treatycommittee
- name: TreatyCommittees
  property_count: 1
  slug: congress-gov-treatycommittees
- name: TreatyDetail
  property_count: 1
  slug: congress-gov-treatydetail
- name: video
  property_count: 2
  slug: congress-gov-video
- name: voteParty
  property_count: 6
  slug: congress-gov-voteparty
- name: witness
  property_count: 3
  slug: congress-gov-witness
- name: witnessDocument
  property_count: 3
  slug: congress-gov-witnessdocument
jsonld:
- class_count: 0
  name: Congress Gov Context
  property_count: 89
  slug: congress-gov-context
layout: provider
modified: '2026-06-13'
name: Library of Congress
nav: Providers
network: true
overview: 'Library of Congress publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Congress.gov API Committee Meeting API, Congress.gov API Committee Print API, Congress.gov API Committee Report API, and 17 more. Tagged areas include Government, Legislative, Congress, Bills, and Amendments.


  The Library of Congress catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Library of Congress'' developer surface includes authentication, documentation, engineering blog, pricing, signup flow, changelog, and 22 more developer resources.'
plans:
- name: Library of Congress Plans Pricing
  plan_count: 1
  slug: congress-gov-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Library of Congress Rate Limits
  slug: congress-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Library of Congress — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: congress-gov-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Library of Congress API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 10
  slug: congress-gov-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 13.3
      score: 13.5
      weight: 0.15
    base: 45.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.58
  coverage:
    artifact_dirs: 30
    catalog_earned: 73.0
    catalog_earned_first_party: 8.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 69.0
    developer_ergonomics: 41.2
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/congress-gov/congress-gov-2026-06-20T174909.png
security:
- kind: authentication
  name: Library of Congress Authentication
  slug: congress-gov-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Library of Congress Domain Security
  slug: congress-gov-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: congress-gov
tags:
- Government
- Legislative
- Congress
- Bills
- Amendments
- Members
- Treaties
- Nominations
- Congressional Record
- US Federal
- Government Data
website: https://www.congress.gov/
---
