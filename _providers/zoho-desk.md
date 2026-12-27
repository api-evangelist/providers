---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 557
  human_in_the_loop: 12
  name: Zoho Desk Agentic Access
  operation_count: 1076
  slug: zoho-desk-agentic-access
  summary_line: 1076 operations · 557 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Account API from Zoho Desk — 13 operation(s) for account.
  name: Zoho Desk Account API
  slug: zoho-desk-account-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AccountAttachment API from Zoho Desk — 2 operation(s) for accountattachment.
  name: Zoho Desk Account Attachment API
  slug: zoho-desk-accountattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AccountComments API from Zoho Desk — 2 operation(s) for accountcomments.
  name: Zoho Desk Account Comments API
  slug: zoho-desk-accountcomments-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AccountContactMappingInfo API from Zoho Desk — 1 operation(s) for accountcontactmappinginfo.
  name: Zoho Desk Account Contact Mapping Info API
  slug: zoho-desk-accountcontactmappinginfo-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AccountDeduplication API from Zoho Desk — 3 operation(s) for accountdeduplication.
  name: Zoho Desk Account Deduplication API
  slug: zoho-desk-accountdeduplication-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AccountFollowers API from Zoho Desk — 3 operation(s) for accountfollowers.
  name: Zoho Desk Account Followers API
  slug: zoho-desk-accountfollowers-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AccountSla API from Zoho Desk — 2 operation(s) for accountsla.
  name: Zoho Desk Account Sla API
  slug: zoho-desk-accountsla-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AccountTimeEntry API from Zoho Desk — 2 operation(s) for accounttimeentry.
  name: Zoho Desk Account Time Entry API
  slug: zoho-desk-accounttimeentry-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Activity API from Zoho Desk — 3 operation(s) for activity.
  name: Zoho Desk Activity API
  slug: zoho-desk-activity-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ActorsAPI API from Zoho Desk — 2 operation(s) for actorsapi.
  name: Zoho Desk Actors API
  slug: zoho-desk-actorsapi-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Agent API from Zoho Desk — 20 operation(s) for agent.
  name: Zoho Desk Agent API
  slug: zoho-desk-agent-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AgentPresence API from Zoho Desk — 4 operation(s) for agentpresence.
  name: Zoho Desk Agent Presence API
  slug: zoho-desk-agentpresence-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AgentSignatures API from Zoho Desk — 2 operation(s) for agentsignatures.
  name: Zoho Desk Agent Signatures API
  slug: zoho-desk-agentsignatures-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AgentTimeEntry API from Zoho Desk — 3 operation(s) for agenttimeentry.
  name: Zoho Desk Agent Time Entry API
  slug: zoho-desk-agenttimeentry-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Article API from Zoho Desk — 17 operation(s) for article.
  name: Zoho Desk Article API
  slug: zoho-desk-article-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ArticleAttachment API from Zoho Desk — 6 operation(s) for articleattachment.
  name: Zoho Desk Article Attachment API
  slug: zoho-desk-articleattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ArticleComment API from Zoho Desk — 7 operation(s) for articlecomment.
  name: Zoho Desk Article Comment API
  slug: zoho-desk-articlecomment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ArticleFeedback API from Zoho Desk — 6 operation(s) for articlefeedback.
  name: Zoho Desk Article Feedback API
  slug: zoho-desk-articlefeedback-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ArticleFeedbackResolution API from Zoho Desk — 1 operation(s) for articlefeedbackresolution.
  name: Zoho Desk Article Feedback Resolution API
  slug: zoho-desk-articlefeedbackresolution-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ArticleStatistics API from Zoho Desk — 13 operation(s) for articlestatistics.
  name: Zoho Desk Article Statistics API
  slug: zoho-desk-articlestatistics-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ArticleTranslation API from Zoho Desk — 29 operation(s) for articletranslation.
  name: Zoho Desk Article Translation API
  slug: zoho-desk-articletranslation-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ArticleVersion API from Zoho Desk — 1 operation(s) for articleversion.
  name: Zoho Desk Article Version API
  slug: zoho-desk-articleversion-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ArticleViews API from Zoho Desk — 1 operation(s) for articleviews.
  name: Zoho Desk Article Views API
  slug: zoho-desk-articleviews-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The AutomationFeatureCount API from Zoho Desk — 1 operation(s) for automationfeaturecount.
  name: Zoho Desk Automation Feature Count API
  slug: zoho-desk-automationfeaturecount-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Backup API from Zoho Desk — 3 operation(s) for backup.
  name: Zoho Desk Backup API
  slug: zoho-desk-backup-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Badge API from Zoho Desk — 18 operation(s) for badge.
  name: Zoho Desk Badge API
  slug: zoho-desk-badge-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Blueprint API from Zoho Desk — 3 operation(s) for blueprint.
  name: Zoho Desk Blueprint API
  slug: zoho-desk-blueprint-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The blueprintDrafts API from Zoho Desk — 3 operation(s) for blueprintdrafts.
  name: Zoho Desk Blueprint Drafts API
  slug: zoho-desk-blueprintdrafts-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The blueprints API from Zoho Desk — 8 operation(s) for blueprints.
  name: Zoho Desk Blueprints API
  slug: zoho-desk-blueprints-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The blueprintTransitions API from Zoho Desk — 4 operation(s) for blueprinttransitions.
  name: Zoho Desk Blueprint Transitions API
  slug: zoho-desk-blueprinttransitions-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The BugInteg API from Zoho Desk — 2 operation(s) for buginteg.
  name: Zoho Desk Bug Integ API
  slug: zoho-desk-buginteg-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Call API from Zoho Desk — 8 operation(s) for call.
  name: Zoho Desk Call API
  slug: zoho-desk-call-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CallAttachment API from Zoho Desk — 2 operation(s) for callattachment.
  name: Zoho Desk Call Attachment API
  slug: zoho-desk-callattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CallComments API from Zoho Desk — 2 operation(s) for callcomments.
  name: Zoho Desk Call Comments API
  slug: zoho-desk-callcomments-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CallTimer API from Zoho Desk — 1 operation(s) for calltimer.
  name: Zoho Desk Call Timer API
  slug: zoho-desk-calltimer-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Channel API from Zoho Desk — 3 operation(s) for channel.
  name: Zoho Desk Channel API
  slug: zoho-desk-channel-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Community API from Zoho Desk — 6 operation(s) for community.
  name: Zoho Desk Community API
  slug: zoho-desk-community-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CommunityAttachment API from Zoho Desk — 2 operation(s) for communityattachment.
  name: Zoho Desk Community Attachment API
  slug: zoho-desk-communityattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CommunityCategory API from Zoho Desk — 13 operation(s) for communitycategory.
  name: Zoho Desk Community Category API
  slug: zoho-desk-communitycategory-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CommunityCategoryLogo API from Zoho Desk — 2 operation(s) for communitycategorylogo.
  name: Zoho Desk Community Category Logo API
  slug: zoho-desk-communitycategorylogo-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CommunityComment API from Zoho Desk — 15 operation(s) for communitycomment.
  name: Zoho Desk Community Comment API
  slug: zoho-desk-communitycomment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CommunityPreferences API from Zoho Desk — 2 operation(s) for communitypreferences.
  name: Zoho Desk Community Preferences API
  slug: zoho-desk-communitypreferences-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CommunityTopic API from Zoho Desk — 38 operation(s) for communitytopic.
  name: Zoho Desk Community Topic API
  slug: zoho-desk-communitytopic-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CommunityTopicTypes API from Zoho Desk — 1 operation(s) for communitytopictypes.
  name: Zoho Desk Community Topic Types API
  slug: zoho-desk-communitytopictypes-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CommunityUser API from Zoho Desk — 6 operation(s) for communityuser.
  name: Zoho Desk Community User API
  slug: zoho-desk-communityuser-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Contact API from Zoho Desk — 25 operation(s) for contact.
  name: Zoho Desk Contact API
  slug: zoho-desk-contact-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ContactAttachment API from Zoho Desk — 2 operation(s) for contactattachment.
  name: Zoho Desk Contact Attachment API
  slug: zoho-desk-contactattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ContactComments API from Zoho Desk — 2 operation(s) for contactcomments.
  name: Zoho Desk Contact Comments API
  slug: zoho-desk-contactcomments-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ContactDeduplication API from Zoho Desk — 3 operation(s) for contactdeduplication.
  name: Zoho Desk Contact Deduplication API
  slug: zoho-desk-contactdeduplication-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ContactFollowers API from Zoho Desk — 3 operation(s) for contactfollowers.
  name: Zoho Desk Contact Followers API
  slug: zoho-desk-contactfollowers-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ContactProfile API from Zoho Desk — 1 operation(s) for contactprofile.
  name: Zoho Desk Contact Profile API
  slug: zoho-desk-contactprofile-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Contacts API from Zoho Desk — 1 operation(s) for contacts.
  name: Zoho Desk Contacts API
  slug: zoho-desk-contacts-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ContactTimeEntry API from Zoho Desk — 2 operation(s) for contacttimeentry.
  name: Zoho Desk Contact Time Entry API
  slug: zoho-desk-contacttimeentry-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Contract API from Zoho Desk — 4 operation(s) for contract.
  name: Zoho Desk Contract API
  slug: zoho-desk-contract-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ContractComments API from Zoho Desk — 3 operation(s) for contractcomments.
  name: Zoho Desk Contract Comments API
  slug: zoho-desk-contractcomments-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CountriesAndLanguages API from Zoho Desk — 3 operation(s) for countriesandlanguages.
  name: Zoho Desk Countries And Languages API
  slug: zoho-desk-countriesandlanguages-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CustomerHappiness API from Zoho Desk — 2 operation(s) for customerhappiness.
  name: Zoho Desk Customer Happiness API
  slug: zoho-desk-customerhappiness-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CustomTheme API from Zoho Desk — 5 operation(s) for customtheme.
  name: Zoho Desk Custom Theme API
  slug: zoho-desk-customtheme-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The CustomView API from Zoho Desk — 3 operation(s) for customview.
  name: Zoho Desk Custom View API
  slug: zoho-desk-customview-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The DashboardMetrics API from Zoho Desk — 8 operation(s) for dashboardmetrics.
  name: Zoho Desk Dashboard Metrics API
  slug: zoho-desk-dashboardmetrics-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Department API from Zoho Desk — 13 operation(s) for department.
  name: Zoho Desk Department API
  slug: zoho-desk-department-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The DependencyMappings API from Zoho Desk — 5 operation(s) for dependencymappings.
  name: Zoho Desk Dependency Mappings API
  slug: zoho-desk-dependencymappings-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The DirectAssignmentRules API from Zoho Desk — 7 operation(s) for directassignmentrules.
  name: Zoho Desk Direct Assignment Rules API
  slug: zoho-desk-directassignmentrules-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The DirectAssignRuleTarget API from Zoho Desk — 1 operation(s) for directassignruletarget.
  name: Zoho Desk Direct Assign Rule Target API
  slug: zoho-desk-directassignruletarget-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The DisplayEntity API from Zoho Desk — 1 operation(s) for displayentity.
  name: Zoho Desk Display Entity API
  slug: zoho-desk-displayentity-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The DomainMapping API from Zoho Desk — 5 operation(s) for domainmapping.
  name: Zoho Desk Domain Mapping API
  slug: zoho-desk-domainmapping-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The EmailFailureAlert API from Zoho Desk — 1 operation(s) for emailfailurealert.
  name: Zoho Desk Email Failure Alert API
  slug: zoho-desk-emailfailurealert-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The EntityBlueprints API from Zoho Desk — 2 operation(s) for entityblueprints.
  name: Zoho Desk Entity Blueprints API
  slug: zoho-desk-entityblueprints-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Event API from Zoho Desk — 7 operation(s) for event.
  name: Zoho Desk Event API
  slug: zoho-desk-event-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The EventAttachment API from Zoho Desk — 3 operation(s) for eventattachment.
  name: Zoho Desk Event Attachment API
  slug: zoho-desk-eventattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The EventComments API from Zoho Desk — 2 operation(s) for eventcomments.
  name: Zoho Desk Event Comments API
  slug: zoho-desk-eventcomments-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The EventTimer API from Zoho Desk — 1 operation(s) for eventtimer.
  name: Zoho Desk Event Timer API
  slug: zoho-desk-eventtimer-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The FederatedLogin API from Zoho Desk — 2 operation(s) for federatedlogin.
  name: Zoho Desk Federated Login API
  slug: zoho-desk-federatedlogin-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Field API from Zoho Desk — 2 operation(s) for field.
  name: Zoho Desk Field API
  slug: zoho-desk-field-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The FieldOld API from Zoho Desk — 3 operation(s) for fieldold.
  name: Zoho Desk Field Old API
  slug: zoho-desk-fieldold-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The FieldPermissions API from Zoho Desk — 1 operation(s) for fieldpermissions.
  name: Zoho Desk Field Permissions API
  slug: zoho-desk-fieldpermissions-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Finance API from Zoho Desk — 6 operation(s) for finance.
  name: Zoho Desk Finance API
  slug: zoho-desk-finance-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Followers API from Zoho Desk — 5 operation(s) for followers.
  name: Zoho Desk Followers API
  slug: zoho-desk-followers-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The GenericAction API from Zoho Desk — 1 operation(s) for genericaction.
  name: Zoho Desk Generic Action API
  slug: zoho-desk-genericaction-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Help_Center_MFAPolicy API from Zoho Desk — 1 operation(s) for help_center_mfapolicy.
  name: Zoho Desk Help Center MFA Policy API
  slug: zoho-desk-help-center-mfapolicy-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Help_Center_OIDC_Authentication API from Zoho Desk — 3 operation(s) for help_center_oidc_authentication.
  name: Zoho Desk Help Center OIDC Authentication API
  slug: zoho-desk-help-center-oidc-authentication-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The HelpCenterApp API from Zoho Desk — 4 operation(s) for helpcenterapp.
  name: Zoho Desk Help Center App API
  slug: zoho-desk-helpcenterapp-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The HelpcenterGroups API from Zoho Desk — 5 operation(s) for helpcentergroups.
  name: Zoho Desk Helpcenter Groups API
  slug: zoho-desk-helpcentergroups-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The HelpCenterPages API from Zoho Desk — 2 operation(s) for helpcenterpages.
  name: Zoho Desk Help Center Pages API
  slug: zoho-desk-helpcenterpages-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The HelpcenterUpload API from Zoho Desk — 1 operation(s) for helpcenterupload.
  name: Zoho Desk Helpcenter Upload API
  slug: zoho-desk-helpcenterupload-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_AddOn API from Zoho Desk — 2 operation(s) for im_addon.
  name: Zoho Desk IM Add On API
  slug: zoho-desk-im-addon-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_Bot API from Zoho Desk — 2 operation(s) for im_bot.
  name: Zoho Desk IM Bot API
  slug: zoho-desk-im-bot-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_Channel API from Zoho Desk — 2 operation(s) for im_channel.
  name: Zoho Desk IM Channel API
  slug: zoho-desk-im-channel-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_Integration API from Zoho Desk — 7 operation(s) for im_integration.
  name: Zoho Desk IM Integration API
  slug: zoho-desk-im-integration-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_IntegrationService API from Zoho Desk — 3 operation(s) for im_integrationservice.
  name: Zoho Desk IM Integration Service API
  slug: zoho-desk-im-integrationservice-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_Message API from Zoho Desk — 8 operation(s) for im_message.
  name: Zoho Desk IM Message API
  slug: zoho-desk-im-message-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_Metrics API from Zoho Desk — 2 operation(s) for im_metrics.
  name: Zoho Desk IM Metrics API
  slug: zoho-desk-im-metrics-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_Search API from Zoho Desk — 1 operation(s) for im_search.
  name: Zoho Desk IM Search API
  slug: zoho-desk-im-search-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_Session API from Zoho Desk — 4 operation(s) for im_session.
  name: Zoho Desk IM Session API
  slug: zoho-desk-im-session-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IM_TimeSeriesMetrics API from Zoho Desk — 3 operation(s) for im_timeseriesmetrics.
  name: Zoho Desk IM Time Series Metrics API
  slug: zoho-desk-im-timeseriesmetrics-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The IMCannedMessage API from Zoho Desk — 3 operation(s) for imcannedmessage.
  name: Zoho Desk IM Canned Message API
  slug: zoho-desk-imcannedmessage-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Import API from Zoho Desk — 3 operation(s) for import.
  name: Zoho Desk Import API
  slug: zoho-desk-import-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The JiraInteg API from Zoho Desk — 1 operation(s) for jirainteg.
  name: Zoho Desk Jira Integ API
  slug: zoho-desk-jirainteg-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The JWT API from Zoho Desk — 2 operation(s) for jwt.
  name: Zoho Desk JWT API
  slug: zoho-desk-jwt-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The KBCategory API from Zoho Desk — 2 operation(s) for kbcategory.
  name: Zoho Desk KB Category API
  slug: zoho-desk-kbcategory-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The KbCategoryLogo API from Zoho Desk — 1 operation(s) for kbcategorylogo.
  name: Zoho Desk Kb Category Logo API
  slug: zoho-desk-kbcategorylogo-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The KBRecycleBin API from Zoho Desk — 10 operation(s) for kbrecyclebin.
  name: Zoho Desk KB Recycle Bin API
  slug: zoho-desk-kbrecyclebin-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The KBRootCategory API from Zoho Desk — 13 operation(s) for kbrootcategory.
  name: Zoho Desk KB Root Category API
  slug: zoho-desk-kbrootcategory-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The KBRootCategoryTranslation API from Zoho Desk — 1 operation(s) for kbrootcategorytranslation.
  name: Zoho Desk KB Root Category Translation API
  slug: zoho-desk-kbrootcategorytranslation-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The KBSection API from Zoho Desk — 9 operation(s) for kbsection.
  name: Zoho Desk KB Section API
  slug: zoho-desk-kbsection-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Label API from Zoho Desk — 5 operation(s) for label.
  name: Zoho Desk Label API
  slug: zoho-desk-label-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Layout API from Zoho Desk — 13 operation(s) for layout.
  name: Zoho Desk Layout API
  slug: zoho-desk-layout-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The LayoutRuleCriteria API from Zoho Desk — 1 operation(s) for layoutrulecriteria.
  name: Zoho Desk Layout Rule Criteria API
  slug: zoho-desk-layoutrulecriteria-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The LayoutRules API from Zoho Desk — 3 operation(s) for layoutrules.
  name: Zoho Desk Layout Rules API
  slug: zoho-desk-layoutrules-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Level API from Zoho Desk — 2 operation(s) for level.
  name: Zoho Desk Level API
  slug: zoho-desk-level-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: These APIs work with licensing in Zoho Desk.
  name: Zoho Desk License API
  slug: zoho-desk-license-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The MailConfigurations API from Zoho Desk — 2 operation(s) for mailconfigurations.
  name: Zoho Desk Mail Configurations API
  slug: zoho-desk-mailconfigurations-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The MailReplyAddress API from Zoho Desk — 3 operation(s) for mailreplyaddress.
  name: Zoho Desk Mail Reply Address API
  slug: zoho-desk-mailreplyaddress-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Module API from Zoho Desk — 4 operation(s) for module.
  name: Zoho Desk Module API
  slug: zoho-desk-module-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The NewTicketHistory API from Zoho Desk — 1 operation(s) for newtickethistory.
  name: Zoho Desk New Ticket History API
  slug: zoho-desk-newtickethistory-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Organization API from Zoho Desk — 6 operation(s) for organization.
  name: Zoho Desk Organization API
  slug: zoho-desk-organization-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Organization Usage Stats API from Zoho Desk — 1 operation(s) for organization usage stats.
  name: Zoho Desk Organization Usage Stats API
  slug: zoho-desk-organization-usage-stats-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The PendingApproval API from Zoho Desk — 1 operation(s) for pendingapproval.
  name: Zoho Desk Pending Approval API
  slug: zoho-desk-pendingapproval-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Permalink API from Zoho Desk — 2 operation(s) for permalink.
  name: Zoho Desk Permalink API
  slug: zoho-desk-permalink-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The PinnedConversation API from Zoho Desk — 2 operation(s) for pinnedconversation.
  name: Zoho Desk Pinned Conversation API
  slug: zoho-desk-pinnedconversation-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The PortalUser API from Zoho Desk — 1 operation(s) for portaluser.
  name: Zoho Desk Portal User API
  slug: zoho-desk-portaluser-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Product API from Zoho Desk — 8 operation(s) for product.
  name: Zoho Desk Product API
  slug: zoho-desk-product-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ProductAttachment API from Zoho Desk — 2 operation(s) for productattachment.
  name: Zoho Desk Product Attachment API
  slug: zoho-desk-productattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Profile API from Zoho Desk — 9 operation(s) for profile.
  name: Zoho Desk Profile API
  slug: zoho-desk-profile-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The RecentItem API from Zoho Desk — 2 operation(s) for recentitem.
  name: Zoho Desk Recent Item API
  slug: zoho-desk-recentitem-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Records API from Zoho Desk — 5 operation(s) for records.
  name: Zoho Desk Records API
  slug: zoho-desk-records-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Role API from Zoho Desk — 7 operation(s) for role.
  name: Zoho Desk Role API
  slug: zoho-desk-role-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The RoundRobin API from Zoho Desk — 7 operation(s) for roundrobin.
  name: Zoho Desk Round Robin API
  slug: zoho-desk-roundrobin-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The RoundRobinTarget API from Zoho Desk — 2 operation(s) for roundrobintarget.
  name: Zoho Desk Round Robin Target API
  slug: zoho-desk-roundrobintarget-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The RoutingPreference API from Zoho Desk — 1 operation(s) for routingpreference.
  name: Zoho Desk Routing Preference API
  slug: zoho-desk-routingpreference-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The RuleGroup API from Zoho Desk — 3 operation(s) for rulegroup.
  name: Zoho Desk Rule Group API
  slug: zoho-desk-rulegroup-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The RuleGroupExecutionLog API from Zoho Desk — 2 operation(s) for rulegroupexecutionlog.
  name: Zoho Desk Rule Group Execution Log API
  slug: zoho-desk-rulegroupexecutionlog-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Saml API from Zoho Desk — 4 operation(s) for saml.
  name: Zoho Desk SAML API
  slug: zoho-desk-saml-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Sandbox API from Zoho Desk — 3 operation(s) for sandbox.
  name: Zoho Desk Sandbox API
  slug: zoho-desk-sandbox-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SandboxChangeset API from Zoho Desk — 2 operation(s) for sandboxchangeset.
  name: Zoho Desk Sandbox Changeset API
  slug: zoho-desk-sandboxchangeset-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SandboxDeployment API from Zoho Desk — 2 operation(s) for sandboxdeployment.
  name: Zoho Desk Sandbox Deployment API
  slug: zoho-desk-sandboxdeployment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SandboxDeploymentLogs API from Zoho Desk — 1 operation(s) for sandboxdeploymentlogs.
  name: Zoho Desk Sandbox Deployment Logs API
  slug: zoho-desk-sandboxdeploymentlogs-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Search API from Zoho Desk — 12 operation(s) for search.
  name: Zoho Desk Search API
  slug: zoho-desk-search-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SharingRule API from Zoho Desk — 1 operation(s) for sharingrule.
  name: Zoho Desk Sharing Rule API
  slug: zoho-desk-sharingrule-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Skill API from Zoho Desk — 9 operation(s) for skill.
  name: Zoho Desk Skill API
  slug: zoho-desk-skill-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SkillConfiguration API from Zoho Desk — 1 operation(s) for skillconfiguration.
  name: Zoho Desk Skill Configuration API
  slug: zoho-desk-skillconfiguration-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SkillType API from Zoho Desk — 2 operation(s) for skilltype.
  name: Zoho Desk Skill Type API
  slug: zoho-desk-skilltype-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SLA API from Zoho Desk — 7 operation(s) for sla.
  name: Zoho Desk SLA API
  slug: zoho-desk-sla-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The StarredView API from Zoho Desk — 4 operation(s) for starredview.
  name: Zoho Desk Starred View API
  slug: zoho-desk-starredview-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SubjectAccessRequest API from Zoho Desk — 9 operation(s) for subjectaccessrequest.
  name: Zoho Desk Subject Access Request API
  slug: zoho-desk-subjectaccessrequest-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SupportEmailDomain API from Zoho Desk — 1 operation(s) for supportemaildomain.
  name: Zoho Desk Support Email Domain API
  slug: zoho-desk-supportemaildomain-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The SupportPlan API from Zoho Desk — 2 operation(s) for supportplan.
  name: Zoho Desk Support Plan API
  slug: zoho-desk-supportplan-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Task API from Zoho Desk — 8 operation(s) for task.
  name: Zoho Desk Task API
  slug: zoho-desk-task-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TaskAttachment API from Zoho Desk — 3 operation(s) for taskattachment.
  name: Zoho Desk Task Attachment API
  slug: zoho-desk-taskattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TaskTimeEntry API from Zoho Desk — 3 operation(s) for tasktimeentry.
  name: Zoho Desk Task Time Entry API
  slug: zoho-desk-tasktimeentry-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TaskTimer API from Zoho Desk — 2 operation(s) for tasktimer.
  name: Zoho Desk Task Timer API
  slug: zoho-desk-tasktimer-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Team API from Zoho Desk — 9 operation(s) for team.
  name: Zoho Desk Team API
  slug: zoho-desk-team-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Theme API from Zoho Desk — 2 operation(s) for theme.
  name: Zoho Desk Theme API
  slug: zoho-desk-theme-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Thread API from Zoho Desk — 14 operation(s) for thread.
  name: Zoho Desk Thread API
  slug: zoho-desk-thread-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Ticket API from Zoho Desk — 23 operation(s) for ticket.
  name: Zoho Desk Ticket API
  slug: zoho-desk-ticket-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketApprovals API from Zoho Desk — 2 operation(s) for ticketapprovals.
  name: Zoho Desk Ticket Approvals API
  slug: zoho-desk-ticketapprovals-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketAttachment API from Zoho Desk — 2 operation(s) for ticketattachment.
  name: Zoho Desk Ticket Attachment API
  slug: zoho-desk-ticketattachment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketComment API from Zoho Desk — 3 operation(s) for ticketcomment.
  name: Zoho Desk Ticket Comment API
  slug: zoho-desk-ticketcomment-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketCount API from Zoho Desk — 2 operation(s) for ticketcount.
  name: Zoho Desk Ticket Count API
  slug: zoho-desk-ticketcount-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketFollowers API from Zoho Desk — 3 operation(s) for ticketfollowers.
  name: Zoho Desk Ticket Followers API
  slug: zoho-desk-ticketfollowers-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketTag API from Zoho Desk — 11 operation(s) for tickettag.
  name: Zoho Desk Ticket Tag API
  slug: zoho-desk-tickettag-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketTemplate API from Zoho Desk — 3 operation(s) for tickettemplate.
  name: Zoho Desk Ticket Template API
  slug: zoho-desk-tickettemplate-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketTimeEntry API from Zoho Desk — 6 operation(s) for tickettimeentry.
  name: Zoho Desk Ticket Time Entry API
  slug: zoho-desk-tickettimeentry-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The TicketTimer API from Zoho Desk — 4 operation(s) for tickettimer.
  name: Zoho Desk Ticket Timer API
  slug: zoho-desk-tickettimer-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Upload API from Zoho Desk — 1 operation(s) for upload.
  name: Zoho Desk Upload API
  slug: zoho-desk-upload-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The User API from Zoho Desk — 11 operation(s) for user.
  name: Zoho Desk User API
  slug: zoho-desk-user-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The UserAuthentication API from Zoho Desk — 2 operation(s) for userauthentication.
  name: Zoho Desk User Authentication API
  slug: zoho-desk-userauthentication-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The UserPresence API from Zoho Desk — 4 operation(s) for userpresence.
  name: Zoho Desk User Presence API
  slug: zoho-desk-userpresence-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The ValidationRuleCriteria API from Zoho Desk — 1 operation(s) for validationrulecriteria.
  name: Zoho Desk Validation Rule Criteria API
  slug: zoho-desk-validationrulecriteria-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Webhook API from Zoho Desk — 2 operation(s) for webhook.
  name: Zoho Desk Webhook API
  slug: zoho-desk-webhook-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Widget API from Zoho Desk — 6 operation(s) for widget.
  name: Zoho Desk Widget API
  slug: zoho-desk-widget-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Business Hour API from Zoho Desk — 3 operation(s) for business hour.
  name: Zoho Desk Business Hour API
  slug: zoho-desk-business-hour-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Email Templates API from Zoho Desk — 5 operation(s) for email templates.
  name: Zoho Desk Email Templates API
  slug: zoho-desk-email-templates-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Help Center API from Zoho Desk — 4 operation(s) for help center.
  name: Zoho Desk Help Center API
  slug: zoho-desk-help-center-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Holiday List API from Zoho Desk — 2 operation(s) for holiday list.
  name: Zoho Desk Holiday List API
  slug: zoho-desk-holiday-list-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Organization Fields API from Zoho Desk — 1 operation(s) for organization fields.
  name: Zoho Desk Organization Fields API
  slug: zoho-desk-organization-fields-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The recycle bin API from Zoho Desk — 5 operation(s) for recycle bin.
  name: Zoho Desk recycle bin API
  slug: zoho-desk-recycle-bin-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Task Comments API from Zoho Desk — 2 operation(s) for task comments.
  name: Zoho Desk Task Comments API
  slug: zoho-desk-task-comments-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Template Folders API from Zoho Desk — 2 operation(s) for template folders.
  name: Zoho Desk Template Folders API
  slug: zoho-desk-template-folders-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Time Tracking API from Zoho Desk — 2 operation(s) for time tracking.
  name: Zoho Desk Time Tracking API
  slug: zoho-desk-time-tracking-api
- baseURL: https://desk.zoho.com
  baseurl_source: declared
  description: The Validation Rules API from Zoho Desk — 3 operation(s) for validation rules.
  name: Zoho Desk Validation Rules API
  slug: zoho-desk-validation-rules-api
- baseURL: https://desk.zoho.com/api/v1
  baseurl_source: declared
  description: The Agents API from Zoho Desk, for agents.
  name: Zoho Desk Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents
    question: Who are the agents in my Zoho Desk account?
  - id: createAgent
    intent: Add an agent
    question: How do I add a new agent to my support team?
  - id: getAgent
    intent: Get an agent
    question: What are the details of one agent?
  - id: updateAgent
    intent: Update an agent
    question: How do I change an agent's email or role?
  - id: deleteAgent
    intent: Remove an agent
    question: How do I remove an agent from the account?
  phrasing_ops: 5
  slug: zoho-desk-agents-api
- baseURL: https://desk.zoho.com/api/v1
  baseurl_source: declared
  description: The Tickets API from Zoho Desk, for tickets.
  name: Zoho Desk Tickets API
  phrasing_intents:
  - id: listTickets
    intent: List support tickets
    question: What tickets have come in since a certain date?
  - id: createTicket
    intent: Create a support ticket
    question: How do I open a new support ticket for a customer?
  - id: getTicket
    intent: Get a support ticket
    question: What are the details of one support ticket?
  - id: updateTicket
    intent: Update a support ticket
    question: How do I change the status of an existing ticket?
  - id: deleteTicket
    intent: Delete a support ticket
    question: Can I delete a support ticket that was opened by mistake?
  phrasing_ops: 5
  slug: zoho-desk-tickets-api
artifact_total: 205
asyncapis:
- description: ''
  name: Zoho Desk Webhooks
  slug: zoho-desk-webhooks
collections:
- collection_type: open
  name: Zoho Desk Agents API
  slug: open-zoho-desk-agents-api
- collection_type: open
  name: Zoho Desk Contacts API
  slug: open-zoho-desk-contacts-api
- collection_type: open
  name: Zoho Desk Tickets API
  slug: open-zoho-desk-tickets-api
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com/
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: agent
  href: https://artifacts.apis.io/zoho-desk/agentic-access/zoho-desk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-desk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zoho-desk/rate-limits/zoho-desk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-desk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-desk/plans/zoho-desk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-desk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zoho-desk/rules/zoho-desk-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-desk-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-desk/json-ld/zoho-desk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-desk-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-desk/vocabulary/zoho-desk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-desk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zoho-desk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-desk/asyncapi/zoho-desk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zoho-desk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zoho-desk/data-model/zoho-desk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-desk-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoho-desk/conventions/zoho-desk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-desk-conventions.yml
- group: start
  href: https://artifacts.apis.io/zoho-desk/sandbox/zoho-desk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zoho-desk-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: operate
  title: ''
  type: Deprecation
  url: https://desk.zoho.com/DeskAPIDocument
- group: design
  href: https://artifacts.apis.io/zoho-desk/lifecycle/zoho-desk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-desk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-desk/errors/zoho-desk-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-desk-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoho-desk/errors/zoho-desk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-desk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-desk/conformance/zoho-desk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-desk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-desk/llms/zoho-desk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-desk-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-desk/well-known/zoho-desk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-desk-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-desk/well-known/zoho-desk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-desk-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-desk/hosts/zoho-desk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-desk-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-desk/integrations/zoho-desk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-desk-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-desk/vendors/zoho-desk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-desk-vendors.yml
- group: build
  href: https://artifacts.apis.io/zoho-desk/packages/zoho-desk-packages.yml
  title: ''
  type: SDKs
  url: packages/zoho-desk-packages.yml
- group: build
  href: https://artifacts.apis.io/zoho-desk/packages/zoho-desk-packages.yml
  title: ''
  type: Packages
  url: packages/zoho-desk-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: auth
  href: https://artifacts.apis.io/zoho-desk/authentication/zoho-desk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-desk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-desk/scopes/zoho-desk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-desk-scopes.yml
- group: other
  href: https://artifacts.apis.io/zoho-desk/capabilities/zoho-desk-capability-edges.yml
  title: Zoho Desk Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-desk-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-desk/vendor-facets/zoho-desk-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/zoho-desk-vendor-facets.yml
- group: auth
  href: https://artifacts.apis.io/zoho-desk/security/zoho-desk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-desk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-desk/security/zoho-desk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-desk-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/zohodesk
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/desk/
- group: docs
  title: ''
  type: Documentation
  url: https://desk.zoho.com/DeskAPIDocument
- group: start
  title: ''
  type: Signup
  url: https://www.zoho.com/desk/signup.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/desk/zoho-desk-pricing.html
- group: start
  title: ''
  type: Login
  url: https://accounts.zoho.com/signin
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/desk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoho
- group: docs
  title: ''
  type: APIReference
  url: https://desk.zoho.com/DeskAPIDocument
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zoho/zohodesk-antigravity-plugin
created: '2026-05-11'
description: Zoho Desk is a cloud-based customer support and help desk platform that helps businesses manage tickets, contacts, accounts, knowledge base articles, and community forums across multiple support channels. The Zoho Desk REST API provides programmatic access to tickets, threads, contacts, agents, departments, tasks, and knowledge base content using OAuth 2.0 authentication scoped per organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-desk.png
json_schemas:
- name: emailThreadResponseJson
  property_count: 33
  slug: zoho-desk-email-thread-response-json
- name: faceBookThreadResponse
  property_count: 25
  slug: zoho-desk-face-book-thread-response
- name: fourmsThreadResponse
  property_count: 25
  slug: zoho-desk-fourms-thread-response
- name: RuleGroupCreateRequest
  property_count: 7
  slug: zoho-desk-rule-group-create-request
- name: RuleGroupResponse
  property_count: 13
  slug: zoho-desk-rule-group-response
- name: RuleGroupUpdateRequest
  property_count: 8
  slug: zoho-desk-rule-group-update-request
jsonld:
- class_count: 120
  name: Zoho Desk Context
  property_count: 236
  slug: zoho-desk-context
layout: provider
modified: '2026-05-11'
name: Zoho Desk
nav: Providers
network: true
overview: 'Zoho Desk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 183 APIs, including Account API, Account Attachment API, Account Comments API, and 180 more. Tagged areas include Customer Service, Help Desk, Ticketing, Knowledge Base, and Zoho.


  The Zoho Desk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zoho Desk''s developer surface includes support, sandbox, getting-started guide, authentication, documentation, signup flow, pricing, and 40 more developer resources.'
plans:
- name: Zoho Desk Plans Pricing
  plan_count: 5
  slug: zoho-desk-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 11
  name: Zoho Desk Rate Limits
  slug: zoho-desk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Zoho Desk API Rules
  rule_count: 57
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 16
  slug: zoho-desk-rules
scopes:
- name: Zoho Desk Scopes
  scope_count: 234
  slug: zoho-desk-scopes
  summary_line: 234 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.92
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 71.5
    discoverability: 83.9
    operational_transparency: 71.4
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 183
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/zoho-desk/zoho-desk-2026-06-20T201938.png
security:
- kind: authentication
  name: Zoho Desk Authentication
  slug: zoho-desk-authentication
  summary_line: apiKey/oauth2/unknown · 3 schemes
- kind: domain-security
  name: Zoho Desk Domain Security
  slug: zoho-desk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Desk Vulnerability Disclosure
  slug: zoho-desk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: zoho-desk-create-ticket-for-contact
  slug: zoho-desk-create-ticket-for-contact
  url: https://artifacts.apis.io/zoho-desk/skills/zoho-desk-create-ticket-for-contact.md
- name: zoho-desk-restore-deleted-records
  slug: zoho-desk-restore-deleted-records
  url: https://artifacts.apis.io/zoho-desk/skills/zoho-desk-restore-deleted-records.md
- name: zoho-desk-triage-and-reply
  slug: zoho-desk-triage-and-reply
  url: https://artifacts.apis.io/zoho-desk/skills/zoho-desk-triage-and-reply.md
slug: zoho-desk
tags:
- Customer Service
- Help Desk
- Ticketing
- Knowledge Base
- Zoho
website: https://www.zoho.com/desk/
---
