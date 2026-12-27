---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 182
  human_in_the_loop: 2
  name: GetMattered Agentic Access
  operation_count: 302
  slug: getmattered-agentic-access
  summary_line: 302 operations · 182 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: 'The public developer API: run a job search end to end for the account that owns the key -- profile, job preferences and resume, job search and matches, applying with the employer''s confirmation, appro'
  name: GetMattered Developer API
  slug: getmattered-developer-api
- description: Hosted remote MCP server (streamable HTTP, with a legacy SSE endpoint; OAuth 2.1 with PKCE, dynamic client registration and Client ID Metadata Documents), version 1.8.0, exposing 17 tools, 4 prompts a
  name: GetMattered MCP Server
  slug: getmattered-mcp-server
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The achievements API from GetMattered — 1 operation(s) for achievements.
  name: GetMattered Achievements API
  phrasing_intents:
  - id: getAchievements
    intent: List my achievements
    question: Which achievements have I unlocked in my job search?
  phrasing_ops: 1
  slug: getmattered-achievements-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The ai API from GetMattered — 6 operation(s) for ai.
  name: GetMattered AI API
  phrasing_intents:
  - id: getAiStatus
    intent: Check my AI auto-apply status and stats
    question: Is the AI applying to jobs for me, and how many has it handled?
  - id: postAiActivate
    intent: Turn on the AI job-application agent
    question: How do I switch on AI applying for my account?
  - id: postAiQualityCheck
    intent: Check if a job passes the quality gate
    question: Would the AI consider a given job good enough to apply to?
  - id: getAiQualityStats
    intent: Get quality gate statistics
    question: How many jobs has the quality gate passed or blocked for me?
  - id: postAiRun
    intent: Run AI on my eligible job matches
    question: Can I make the AI process my eligible matches right now?
  - id: getAiQuota
    intent: Check my AI application quota
    question: How many AI applications do I have left today?
  phrasing_ops: 6
  slug: getmattered-ai-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The ai-persona API from GetMattered — 5 operation(s) for ai-persona.
  name: GetMattered AI Persona API
  phrasing_intents:
  - id: getAiPersona
    intent: Get my voice and tone settings
    question: What voice and tone is the AI using when it writes for me?
  - id: putAiPersona
    intent: Set my voice, tone and auto-apply rules
    question: How do I change the tone the AI uses in my cover letters?
  - id: patchAiPersonaScoringWeights
    intent: Adjust my match scoring weights
    question: Can I make salary count more than location when jobs are scored for me?
  - id: postAiPersonaSuggestTone
    intent: Recommend a voice preset from my resume
    question: Which voice and tone preset fits my resume best?
  - id: postAiPersonaSuggestNarrative
    intent: Draft a background narrative from my resume
    question: Can AI write a short background story about me from my resume?
  - id: postAiPersonaDeriveCustomTone
    intent: Build a custom voice from my own writing
    question: Can the AI learn my personal writing voice from my resume and cover letter?
  phrasing_ops: 6
  slug: getmattered-ai-persona-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The analytics API from GetMattered — 3 operation(s) for analytics.
  name: GetMattered Analytics API
  phrasing_intents:
  - id: getAnalytics
    intent: Get my application analytics dashboard
    question: How are my job applications performing overall?
  - id: getAnalyticsPatterns
    intent: Get strategic insights from my applications
    question: What's blocking my applications from converting to interviews?
  - id: postAnalyticsRecommendationsApply
    intent: Apply a pattern-analyzer recommendation
    question: Can I act on one of the recommendations from my application insights?
  phrasing_ops: 3
  slug: getmattered-analytics-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The application-profile API from GetMattered — 2 operation(s) for application-profile.
  name: GetMattered Application Profile API
  phrasing_intents:
  - id: getApplicationProfile
    intent: Get my job application profile
    question: What details will be used to fill in job applications for me?
  - id: putApplicationProfile
    intent: Update my job application profile
    question: How do I add my LinkedIn and GitHub links to my application profile?
  - id: postApplicationProfileSuggest
    intent: Suggest application fields from my resume
    question: Can my current employer and years of experience be suggested from my resume?
  phrasing_ops: 3
  slug: getmattered-application-profile-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The applications API from GetMattered — 39 operation(s) for applications.
  name: GetMattered Applications API
  phrasing_intents:
  - id: getApplications
    intent: List my job application results
    question: Which of my auto-applied job applications are still pending review?
  - id: getApplicationsUsage
    intent: Check my rolling 30-day auto-apply cap
    question: How many auto-applies do I have left in my 30-day cap?
  - id: postApplicationsPrepare
    intent: Prepare a tailored resume and cover letter
    question: Can the AI tailor my resume and write a cover letter for one job match?
  - id: postApplicationsResultsApproveBatch
    intent: Bulk approve pending applications
    question: Can I approve a whole batch of pending-review applications at once?
  - id: getApplicationsByIdByResultId
    intent: Get one application result
    question: Where can I see the full details of a single application result?
  - id: postApplicationsByResultIdApprove
    intent: Approve a pending application in copilot mode
    question: How do I approve one application that's waiting for my review in copilot mode?
  - id: postApplicationsByResultIdReject
    intent: Reject a pending application in copilot mode
    question: Can I skip an application the copilot prepared instead of submitting it?
  - id: postApplicationsByResultIdRetry
    intent: Retry a failed submission (admin only)
    question: Can an admin re-queue an application whose submission failed?
  phrasing_ops: 40
  slug: getmattered-applications-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The ats API from GetMattered — 2 operation(s) for ats.
  name: GetMattered Ats API
  phrasing_intents:
  - id: postAtsScore
    intent: ATS-score pasted resume text
    question: Can I paste plain resume text and get an ATS score back immediately?
  - id: postAtsOptimize
    intent: Rewrite pasted resume text for ATS
    question: Can AI rewrite resume text I paste in so it passes applicant tracking systems?
  phrasing_ops: 2
  slug: getmattered-ats-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: Authentication and authorization
  name: GetMattered Auth API
  phrasing_intents:
  - id: postAuthTestLogin
    intent: Sign in as a local test user
    question: Can I sign in as a test account locally without OAuth?
  phrasing_ops: 1
  slug: getmattered-auth-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: Subscription and billing management
  name: GetMattered Billing API
  phrasing_intents:
  - id: postBillingCreateCheckoutSession
    intent: Start a checkout for a plan or token pack
    question: How do I subscribe or buy a token pack with a card?
  - id: postBillingCreatePortalSession
    intent: Open the billing portal
    question: Where can I update my payment method or manage my subscription?
  - id: postBillingSyncAfterCheckout
    intent: Sync my subscription after checkout
    question: My payment went through but my plan hasn't updated, what can refresh it?
  - id: getBillingSubscription
    intent: Get my subscription and token balance
    question: What plan am I on and how many tokens do I have left?
  - id: postBillingCancelSubscription
    intent: Cancel my subscription
    question: Can I cancel my subscription at the end of the billing period instead of right away?
  - id: postBillingSubscriptionSwitch
    intent: Switch to a different plan
    question: Can I upgrade my plan and pay the prorated difference?
  - id: getBillingInvoices
    intent: List my invoices
    question: Where can I find my past invoices?
  - id: getBillingUsage
    intent: Check per-action usage and limits
    question: How much of each action's quota have I used?
  phrasing_ops: 12
  slug: getmattered-billing-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The blog API from GetMattered — 8 operation(s) for blog.
  name: GetMattered Blog API
  phrasing_intents:
  - id: getBlogAllContent
    intent: Get every blog post with full content
    question: Can I download every published blog post with its full text at once?
  - id: getBlogPosts
    intent: List blog posts
    question: What are the latest blog posts about job hunting?
  - id: getBlogFeatured
    intent: List featured blog posts
    question: Which blog posts are featured right now?
  - id: getBlogTags
    intent: List blog categories
    question: What categories does the blog cover?
  - id: getBlogTagByTag
    intent: List blog posts in a category
    question: Which blog posts are about resumes?
  - id: getBlogAuthorsBySlug
    intent: Get a blog author and their posts
    question: Who writes the blog and what have they published?
  - id: getBlogPostsBySlug
    intent: Read a blog post
    question: Can I read a single blog article by its slug?
  - id: getBlogPostsBySlugRelated
    intent: Find posts related to a blog post
    question: What other posts are similar to the article I just read?
  phrasing_ops: 8
  slug: getmattered-blog-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The companies API from GetMattered — 2 operation(s) for companies.
  name: GetMattered Companies API
  phrasing_intents:
  - id: getCompaniesLookup
    intent: Find a company by name
    question: Can I look up a company just by typing its name?
  - id: getCompaniesById
    intent: Get a company profile
    question: What information is on a company's profile?
  phrasing_ops: 2
  slug: getmattered-companies-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The dashboard API from GetMattered — 1 operation(s) for dashboard.
  name: GetMattered Dashboard API
  phrasing_intents:
  - id: getDashboardBootstrap
    intent: Load everything for my dashboard at once
    question: Can I get my matches, documents, analytics and agent settings in a single call?
  phrasing_ops: 1
  slug: getmattered-dashboard-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The email-preferences API from GetMattered — 3 operation(s) for email-preferences.
  name: GetMattered Email Preferences API
  phrasing_intents:
  - id: getEmailPreferences
    intent: Get my email subscription settings
    question: Which emails am I currently subscribed to?
  - id: putEmailPreferences
    intent: Change my email subscription settings
    question: How do I stop getting product update emails while signed in?
  - id: getEmailPreferencesByToken
    intent: View email settings from an email link
    question: Can I see my email settings from a link in an email without logging in?
  - id: putEmailPreferencesByToken
    intent: Change email settings from an email link
    question: Can I change which emails I get from the email link without signing in?
  - id: postEmailPreferencesOneClick
    intent: One-click unsubscribe from emails
    question: Does the unsubscribe button in my mail client stop all emails in one click?
  phrasing_ops: 5
  slug: getmattered-email-preferences-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The follow-ups API from GetMattered — 5 operation(s) for follow-ups.
  name: GetMattered Follow Ups API
  phrasing_intents:
  - id: getFollowUpsHistory
    intent: List follow-ups I've already sent
    question: Which follow-up emails have I sent so far?
  - id: getFollowUps
    intent: List applications due a follow-up
    question: Which applications should I follow up on now?
  - id: getFollowUpsByApplicationIdDraft
    intent: Draft a follow-up email for an application
    question: Can AI write a follow-up email for one of my applications?
  - id: postFollowUpsByApplicationIdSent
    intent: Record a follow-up I sent myself
    question: How do I log a follow-up I sent outside the app?
  - id: postFollowUpsByApplicationIdSendGmail
    intent: Send a follow-up through my Gmail
    question: Can the app send my follow-up email from my connected Gmail?
  phrasing_ops: 5
  slug: getmattered-follow-ups-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The integrations API from GetMattered — 4 operation(s) for integrations.
  name: GetMattered Integrations API
  phrasing_intents:
  - id: getIntegrationsGoogleConnect
    intent: Start connecting Gmail or Google Calendar
    question: How do I connect my Gmail so replies from employers are tracked?
  - id: getIntegrationsGoogleCallback
    intent: Complete the Google authorization callback
    question: What happens after I approve access on the Google consent screen?
  - id: getIntegrationsGoogleStatus
    intent: Check my Google integration status
    question: Is my Gmail still connected?
  - id: postIntegrationsGoogleDisconnect
    intent: Disconnect Gmail or Google Calendar
    question: How do I unlink my Gmail?
  phrasing_ops: 4
  slug: getmattered-integrations-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The job-matches API from GetMattered — 15 operation(s) for job-matches.
  name: GetMattered Job Matches API
  phrasing_intents:
  - id: getJobMatchesPreferences
    intent: Get my job match preferences
    question: What roles, locations and salary range are my job matches based on?
  - id: putJobMatchesPreferences
    intent: Update my job match preferences
    question: How do I change the roles and locations I get matched to?
  - id: getJobMatches
    intent: List today's job matches
    question: What jobs has AI matched me with today?
  - id: getJobMatchesWorkStyleSupply
    intent: See how many jobs my work-style choice allows
    question: Why am I seeing so few matches with remote-only selected?
  - id: getJobMatchesById
    intent: Get one job match
    question: Can I pull up the details of a single job match?
  - id: postJobMatchesByIdSave
    intent: Save a job match to my listings
    question: How do I save a job match so it becomes a tracked listing?
  - id: postJobMatchesByIdDismiss
    intent: Dismiss a job match
    question: How do I hide a job match I'm not interested in?
  - id: postJobMatchesSubscribeCell
    intent: Get notified when a role opens in a country
    question: Can I be emailed when jobs for a role family start showing up in my country?
  phrasing_ops: 16
  slug: getmattered-job-matches-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The jobs API from GetMattered — 15 operation(s) for jobs.
  name: GetMattered Jobs API
  phrasing_intents:
  - id: postJobsExtractKeywords
    intent: Extract ATS keywords from a job description
    question: Which skills and keywords does an ATS look for in a job description?
  - id: postJobsCompare
    intent: Compare several job offers side by side
    question: Can I compare two to five job listings side by side?
  - id: postJobsParseUrl
    intent: Parse a job posting URL into structured data
    question: Can I turn a job posting link into structured job details without saving it?
  - id: postJobsImportUrl
    intent: Import a job into my feed from its apply URL
    question: How do I add a job to my feed from a company's application page link?
  - id: getJobsAtsScoresByAtsScoreId
    intent: Get one ATS score result
    question: Is my ATS score analysis finished yet?
  - id: getJobsStats
    intent: Get my job tracking stats
    question: How many jobs did I apply to today and this week?
  - id: getJobs
    intent: List my tracked job listings
    question: Which jobs am I currently tracking?
  - id: postJobs
    intent: Save a new job listing to track
    question: How do I add a job I found myself so I can track it and score my resume?
  phrasing_ops: 18
  slug: getmattered-jobs-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The locations API from GetMattered — 4 operation(s) for locations.
  name: GetMattered Locations API
  phrasing_intents:
  - id: getLocationsSearch
    intent: Search cities and places by name
    question: Which cities match what I type into the location box?
  - id: getLocationsPopular
    intent: Browse popular cities by population
    question: What are the biggest cities I can browse when picking locations?
  - id: getLocationsCountries
    intent: Browse countries ranked by population
    question: Which countries can I pick from before drilling into cities?
  - id: getLocationsInitialSuggestions
    intent: Get starter location suggestions
    question: Can the location picker guess my country before I type anything?
  phrasing_ops: 4
  slug: getmattered-locations-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The mcp API from GetMattered — 1 operation(s) for mcp.
  name: GetMattered MCP API
  phrasing_intents:
  - id: postMcpSession
    intent: Mint a session for an MCP tool user
    question: How does the MCP server get a session token for a user?
  phrasing_ops: 1
  slug: getmattered-mcp-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The notifications API from GetMattered — 5 operation(s) for notifications.
  name: GetMattered Notifications API
  phrasing_intents:
  - id: postNotificationsPushToken
    intent: Register a device for push notifications
    question: How do I get push notifications on my phone?
  - id: postNotificationsPushTokenUnregister
    intent: Stop push notifications to a device
    question: Should the push token be removed when I sign out on my phone?
  - id: getNotifications
    intent: List my notifications
    question: How many unread notifications do I have?
  - id: patchNotificationsRead
    intent: Mark notifications as read
    question: Can I mark several notifications read at once?
  - id: patchNotificationsDismiss
    intent: Dismiss notifications
    question: Can I dismiss notifications so they leave my feed?
  phrasing_ops: 5
  slug: getmattered-notifications-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The observability API from GetMattered — 1 operation(s) for observability.
  name: GetMattered Observability API
  phrasing_intents:
  - id: postCspReport
    intent: Report a Content-Security-Policy violation
    question: Where should the browser send Content-Security-Policy violation reports?
  phrasing_ops: 1
  slug: getmattered-observability-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The onboarding API from GetMattered — 8 operation(s) for onboarding.
  name: GetMattered Onboarding API
  phrasing_intents:
  - id: postOnboardingParseResume
    intent: Parse a resume to start my profile
    question: Can I upload my resume during sign-up and have my profile filled from it?
  - id: postOnboardingAutoSetup
    intent: Set up my account and matches from my resume
    question: Can onboarding create my job preferences and kick off job searches in one step?
  - id: getOnboardingDiscoverStatus
    intent: Check first-time match discovery progress
    question: Is the initial job search after setup still running or did it fail?
  - id: postOnboardingProfile
    intent: Save answers from the onboarding wizard
    question: Can I save my wizard answers one screen at a time?
  - id: getOnboardingProfile
    intent: Get my onboarding wizard answers
    question: What answers did I give in the onboarding wizard?
  - id: getOnboardingResumePrefill
    intent: See which fields came from my resume
    question: Which of my profile fields are still using what was read from my resume?
  - id: postOnboardingComplete
    intent: Finish onboarding
    question: What happens when I complete the setup wizard?
  - id: postOnboardingEscrow
    intent: Hold anonymous setup answers before sign-in
    question: Will my answers survive if I open the magic sign-in link in a different browser?
  phrasing_ops: 9
  slug: getmattered-onboarding-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The outreach API from GetMattered — 4 operation(s) for outreach.
  name: GetMattered Outreach API
  phrasing_intents:
  - id: getOutreachJobByJobIdContacts
    intent: Get hiring contacts for a saved job
    question: Who should I reach out to at a company for a job I saved but haven't applied to?
  - id: postOutreachJobByJobIdDraft
    intent: Draft an outreach message for a saved job
    question: Can it write a message to a hiring contact for a job I only saved so far?
  - id: getOutreachByApplicationResultIdContacts
    intent: Get hiring contacts for an application
    question: Who are the recruiters at the company I applied to?
  - id: postOutreachByApplicationResultIdDraft
    intent: Draft an outreach message for an application
    question: Can I get a pre-filled email to a recruiter after I've applied?
  phrasing_ops: 4
  slug: getmattered-outreach-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The overview API from GetMattered — 2 operation(s) for overview.
  name: GetMattered Overview API
  phrasing_intents:
  - id: getOverview
    intent: Get my dashboard overview
    question: What do my dashboard stats look like today?
  - id: getOverviewSuggestions
    intent: Get suggested next steps
    question: What should I do next in my job search?
  phrasing_ops: 2
  slug: getmattered-overview-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The pricing API from GetMattered — 2 operation(s) for pricing.
  name: GetMattered Pricing API
  phrasing_intents:
  - id: getPricing
    intent: Get all pricing options
    question: How much does GetMattered cost?
  - id: getPricingSubscriptions
    intent: List subscription plans
    question: Which subscription plans can I sign up for?
  phrasing_ops: 2
  slug: getmattered-pricing-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The proof-points API from GetMattered — 3 operation(s) for proof-points.
  name: GetMattered Proof Points API
  phrasing_intents:
  - id: getProofPoints
    intent: List my proof points
    question: What achievements do I have in my evidence bank?
  - id: postProofPoints
    intent: Add a proof point to my evidence bank
    question: How do I add an accomplishment with a headline metric to my evidence bank?
  - id: postProofPointsSuggest
    intent: Generate proof points from my resume
    question: Can AI pull accomplishments out of my resume into my evidence bank?
  - id: patchProofPointsById
    intent: Edit a proof point
    question: How do I change the title or metric on an existing proof point?
  - id: deleteProofPointsById
    intent: Delete a proof point
    question: Can I remove a proof point, and is it recoverable afterward?
  phrasing_ops: 5
  slug: getmattered-proof-points-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The public-ats-score API from GetMattered — 2 operation(s) for public-ats-score.
  name: GetMattered Public Ats Score API
  phrasing_intents:
  - id: postPublicAtsScore
    intent: Get a free ATS score from pasted resume text
    question: Can I check my resume's ATS score for free without signing up?
  - id: postPublicAtsScoreUpload
    intent: Get a free ATS score from an uploaded resume file
    question: Can I upload a PDF or DOCX resume for a free ATS check?
  phrasing_ops: 2
  slug: getmattered-public-ats-score-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The public-cancellation API from GetMattered — 2 operation(s) for public-cancellation.
  name: GetMattered Public Cancellation API
  phrasing_intents:
  - id: postPublicCancellationRequest
    intent: Email me a one-click cancellation link
    question: How do I cancel my subscription without logging in?
  - id: postPublicCancellationConfirm
    intent: Confirm subscription cancellation
    question: When does my subscription actually end after I confirm cancellation?
  phrasing_ops: 2
  slug: getmattered-public-cancellation-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The public-competitors API from GetMattered — 3 operation(s) for public-competitors.
  name: GetMattered Public Competitors API
  phrasing_intents:
  - id: getPublicCompetitors
    intent: List published comparison pages
    question: Which tools does GetMattered publish comparison pages for?
  - id: getPublicCompetitorsBySlug
    intent: Get a comparison page by slug
    question: What does the full head-to-head comparison page for one tool contain?
  - id: getPublicCompetitorsBySlugAlternatives
    intent: List alternatives to a compared tool
    question: What alternatives are listed for a given compared tool, with pros and cons?
  phrasing_ops: 3
  slug: getmattered-public-competitors-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The public-deletion API from GetMattered — 2 operation(s) for public-deletion.
  name: GetMattered Public Deletion API
  phrasing_intents:
  - id: postPublicDeletionRequest
    intent: Request an account deletion link by email
    question: How do I delete my account if I can't sign in?
  - id: postPublicDeletionConfirm
    intent: Confirm account deletion from the email link
    question: What happens when I click the confirmation link to delete my account?
  phrasing_ops: 2
  slug: getmattered-public-deletion-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The public-reviews API from GetMattered — 1 operation(s) for public-reviews.
  name: GetMattered Public Reviews API
  phrasing_intents:
  - id: getPublicReviews
    intent: List published customer reviews
    question: What do users say about GetMattered?
  phrasing_ops: 1
  slug: getmattered-public-reviews-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The referrals API from GetMattered — 3 operation(s) for referrals.
  name: GetMattered Referrals API
  phrasing_intents:
  - id: getReferralsStats
    intent: Get my referral program stats
    question: How many people signed up through my referral link?
  - id: postReferralsTrack
    intent: Record a click on a referral link
    question: What gets recorded when someone opens a referral link?
  - id: postReferralsConvert
    intent: Credit a signup to a referral
    question: How does a new signup get linked to the person who referred them?
  phrasing_ops: 3
  slug: getmattered-referrals-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The relay-inbox API from GetMattered — 12 operation(s) for relay-inbox.
  name: GetMattered Relay Inbox API
  phrasing_intents:
  - id: getRelayInbox
    intent: List emails in my job inbox
    question: What recruiter emails have come into my inbox recently?
  - id: getRelayInboxCounts
    intent: Get unread and category counts for my inbox
    question: How many unread emails do I have?
  - id: postRelayInboxBulk
    intent: Apply one action to many inbox emails
    question: Can I archive or mark read a bunch of emails at once?
  - id: getRelayInboxById
    intent: Read one inbox email in full
    question: Can I read the full body of a recruiter's email, including the sender's real address?
  - id: getRelayInboxByIdThread
    intent: View the full conversation for an email
    question: Can I see the whole back-and-forth with a recruiter, including my replies?
  - id: getRelayInboxByIdAttachmentsByPartId
    intent: Download an attachment from an inbox email
    question: How do I download a file a recruiter attached to an email?
  - id: patchRelayInboxByIdCategory
    intent: Correct the category of an inbox email
    question: The classifier marked an interview invite as a rejection — can I fix it?
  - id: patchRelayInboxByIdRead
    intent: Mark an inbox email read or unread
    question: How do I mark one email as unread again?
  phrasing_ops: 13
  slug: getmattered-relay-inbox-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The resume-builder API from GetMattered — 17 operation(s) for resume-builder.
  name: GetMattered Resume Builder API
  phrasing_intents:
  - id: getResumeBuilder
    intent: List my resume builds
    question: Which resumes have I built so far in the resume builder?
  - id: postResumeBuilder
    intent: Create a new resume build
    question: How do I start a new resume from scratch in the builder?
  - id: getResumeBuilderTemplates
    intent: List available resume templates
    question: What resume templates can I choose from?
  - id: postResumeBuilderImport
    intent: Turn an uploaded document into a resume build
    question: Can AI convert a resume document I already uploaded into an editable structured resume?
  - id: postResumeBuilderByIdImportInline
    intent: Fill an existing resume build from a file
    question: Can I upload a file straight into a resume build I already started and have it filled in?
  - id: getResumeBuilderById
    intent: Get one resume build
    question: What's currently in a specific resume build of mine?
  - id: putResumeBuilderById
    intent: Edit an existing resume build
    question: How do I change the summary or skills on a resume I already built?
  - id: deleteResumeBuilderById
    intent: Delete a resume build
    question: How do I get rid of a resume build I no longer need?
  phrasing_ops: 21
  slug: getmattered-resume-builder-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The reviews API from GetMattered — 1 operation(s) for reviews.
  name: GetMattered Reviews API
  phrasing_intents:
  - id: getReviewsMe
    intent: Get the review I wrote
    question: Have I already left a review, and has it been approved?
  - id: postReviewsMe
    intent: Write or update my review
    question: How do I leave a star rating and review?
  phrasing_ops: 2
  slug: getmattered-reviews-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The saved-searches API from GetMattered — 2 operation(s) for saved-searches.
  name: GetMattered Saved Searches API
  phrasing_intents:
  - id: getSavedSearches
    intent: List my saved job searches
    question: Which job alerts have I saved?
  - id: postSavedSearches
    intent: Save a job search with optional alerts
    question: Can I save my current match filters as a named search?
  - id: patchSavedSearchesById
    intent: Rename or change a saved search
    question: Can I turn off email alerts on a saved search without deleting it?
  - id: deleteSavedSearchesById
    intent: Delete a saved search
    question: How do I remove a job alert I no longer want?
  phrasing_ops: 4
  slug: getmattered-saved-searches-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The search API from GetMattered — 2 operation(s) for search.
  name: GetMattered Search API
  phrasing_intents:
  - id: postSearchDescribe
    intent: Turn a plain-language job search into settings
    question: Can I describe the jobs I want in my own words and get search settings?
  - id: postSearchDescribeFromResume
    intent: Derive job search settings from my resume
    question: Can my job search be set up automatically from my resume?
  phrasing_ops: 2
  slug: getmattered-search-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The star-stories API from GetMattered — 5 operation(s) for star-stories.
  name: GetMattered Star Stories API
  phrasing_intents:
  - id: getStarStories
    intent: List my STAR interview stories
    question: Which STAR stories have I saved for interviews?
  - id: postStarStories
    intent: Add a STAR story to my bank
    question: How do I save a STAR story I wrote myself for reuse in interviews?
  - id: postStarStoriesDraft
    intent: AI-draft a STAR story for an interview question
    question: Can AI draft a STAR answer to a specific interview question from my resume?
  - id: postStarStoriesGenerateFromResume
    intent: Generate STAR stories from my resume
    question: Can I generate a set of STAR stories from my resume in one click?
  - id: postStarStoriesExtractFromInterviewPrepByJobId
    intent: Extract new STAR stories from interview prep
    question: Which stories from my interview prep for a job aren't in my bank yet?
  - id: patchStarStoriesById
    intent: Edit a STAR story
    question: How do I change the result section of a saved STAR story?
  - id: deleteStarStoriesById
    intent: Delete a STAR story
    question: Can I permanently remove a story from my bank?
  phrasing_ops: 7
  slug: getmattered-star-stories-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The support API from GetMattered — 2 operation(s) for support.
  name: GetMattered Support API
  phrasing_intents:
  - id: postSupportPublicContentReport
    intent: Report an abusive shared resume or document
    question: How can I report a publicly shared resume that contains my personal info?
  - id: postSupport
    intent: Submit a support ticket or feedback
    question: Where do I file a bug report or feature request?
  phrasing_ops: 2
  slug: getmattered-support-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: System health and diagnostics
  name: GetMattered System API
  phrasing_intents:
  - id: getHealth
    intent: Check that the service is up
    question: Is the API up right now?
  - id: getAuthHealth
    intent: Check my session and plan limits
    question: Is my login session valid, and what plan limits apply to me?
  - id: getAuthCapabilities
    intent: See which sign-in methods are available
    question: Which sign-in options can this deployment actually complete?
  phrasing_ops: 3
  slug: getmattered-system-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The tracking API from GetMattered — 3 operation(s) for tracking.
  name: GetMattered Tracking API
  phrasing_intents:
  - id: getTrackingActivityFeed
    intent: Get my activity feed across all jobs
    question: What's happened recently across all the jobs I'm tracking?
  - id: getTrackingActivitySummary
    intent: Summarize my last 7 days of activity
    question: How much job search activity did I have this past week?
  - id: getTrackingActivityByJobListingId
    intent: Get the activity timeline for one job
    question: What has happened with one specific job, in order?
  phrasing_ops: 3
  slug: getmattered-tracking-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The user-documents API from GetMattered — 16 operation(s) for user-documents.
  name: GetMattered User Documents API
  phrasing_intents:
  - id: getUserDocuments
    intent: List my saved documents
    question: Which resumes and cover letters have I uploaded?
  - id: postUserDocuments
    intent: Create a document record
    question: How do I create a new document entry before uploading its file?
  - id: postUserDocumentsTranslatePreview
    intent: Preview a file translation without saving
    question: Can I see what my resume looks like translated before I save anything?
  - id: postUserDocumentsSaveTranslation
    intent: Save a translation preview as a document
    question: How do I keep a translation preview I liked as a real document?
  - id: postUserDocumentsAtsScorePreview
    intent: ATS-score an uploaded file without saving
    question: Can I get an ATS score for a resume file without adding it to my documents?
  - id: postUserDocumentsAtsOptimizePreview
    intent: Preview ATS-optimized content for an upload
    question: Can I see an ATS-optimized version of a resume file before committing to it?
  - id: getUserDocumentsByIdParseStatus
    intent: Check whether a resume has finished parsing
    question: Has the AI finished reading the resume I just uploaded?
  - id: getUserDocumentsById
    intent: Get one saved document
    question: Can I look up the details of a single saved document?
  phrasing_ops: 19
  slug: getmattered-user-documents-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The user-preferences API from GetMattered — 1 operation(s) for user-preferences.
  name: GetMattered User Preferences API
  phrasing_intents:
  - id: getUserPreferences
    intent: Get my application profile, match prefs and persona
    question: What are my job match preferences and AI persona set to?
  - id: patchUserPreferences
    intent: Update my preferences bundle
    question: Can I update my job match preferences and AI persona in one save?
  phrasing_ops: 2
  slug: getmattered-user-preferences-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: The account API from GetMattered — 5 operation(s) for account.
  name: GetMattered Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account details
    question: What name and phone number are on my account?
  - id: putAccount
    intent: Update my account details
    question: How do I change my name or phone number on my account?
  - id: deleteAccount
    intent: Delete my account permanently
    question: Can I delete my account and all of its data while signed in?
  - id: getAccountExport
    intent: Download an export of my account data
    question: Can I download a copy of all my data?
  - id: postAccountAppleAuthorization
    intent: Store an Apple sign-in authorization
    question: What does the app store after I sign in with Apple?
  phrasing_ops: 5
  slug: getmattered-account-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: Anonymous "Was this article helpful?" votes on blog posts.
  name: GetMattered Public Blog Votes API
  slug: getmattered-public-blog-votes-api
- baseURL: https://api.getmattered.com/api/v1
  baseurl_source: declared
  description: Import your LinkedIn profile.
  name: GetMattered Linked In API
  phrasing_intents:
  - id: postLinkedinImportExport
    intent: Import my LinkedIn profile from a PDF or export
    question: Can I import my LinkedIn profile from the Save to PDF file?
  - id: postLinkedinImportProfile
    intent: Import a LinkedIn profile from its public URL
    question: Can I import my profile just by pasting my LinkedIn URL?
  - id: postLinkedinImportProfileHtml
    intent: Import LinkedIn profile HTML from the extension
    question: How does the Chrome extension import my LinkedIn profile page?
  phrasing_ops: 3
  slug: getmattered-linked-in-api
artifact_total: 241
asyncapis:
- description: ''
  name: Getmattered Webhooks
  slug: getmattered-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/getmattered/rate-limits/getmattered-developer-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getmattered-developer-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getmattered/plans/getmattered-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getmattered-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getmattered/asyncapi/getmattered-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getmattered-webhooks.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getmattered.com/developers
- group: commercial
  href: https://artifacts.apis.io/getmattered/finops/getmattered-finops.yml
  title: ''
  type: FinOps
  url: finops/getmattered-finops.yml
- group: auth
  href: https://artifacts.apis.io/getmattered/well-known/getmattered-getmattered-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getmattered-getmattered-security.txt
- group: build
  href: https://artifacts.apis.io/getmattered/integrations/getmattered-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getmattered-integration-edges.yml
- group: other
  title: ''
  type: ContentSignal
  url: https://getmattered.com/robots.txt
- group: other
  title: ''
  type: APICatalog
  url: https://getmattered.com/.well-known/api-catalog
- group: agent
  title: ''
  type: AgentSkill
  url: https://getmattered.com/.well-known/agent-skills/index.json
- group: auth
  title: ''
  type: Security
  url: https://getmattered.com/.well-known/security.txt
- group: start
  title: ''
  type: Console
  url: https://api.getmattered.com/api/v1/scalar
- group: agent
  title: ''
  type: LLMsTxt
  url: https://getmattered.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://getmattered.com/mcps
- group: operate
  title: ''
  type: ChangeLog
  url: https://getmattered.com/mcps/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://getmattered.com/status
- group: other
  href: https://artifacts.apis.io/getmattered/capabilities/getmattered-capability-edges.yml
  title: GetMattered Business Capability Map
  type: CapabilityMap
  url: capabilities/getmattered-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getmattered/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/getmattered/well-known/getmattered-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getmattered-security.txt
- group: auth
  href: https://artifacts.apis.io/getmattered/well-known/getmattered-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getmattered-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/getmattered/well-known/getmattered-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getmattered-api-security.txt
- group: agent
  href: https://artifacts.apis.io/getmattered/agentic-access/getmattered-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getmattered-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getmattered/rate-limits/getmattered-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getmattered-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getmattered/plans/getmattered-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getmattered-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getmattered/rules/getmattered-rules.yml
  title: ''
  type: Spectral
  url: rules/getmattered-rules.yml
- group: design
  href: https://artifacts.apis.io/getmattered/json-ld/getmattered-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getmattered-context.jsonld
- group: design
  href: https://artifacts.apis.io/getmattered/vocabulary/getmattered-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getmattered-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getmattered/data-model/getmattered-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getmattered-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getmattered/changelog/getmattered-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getmattered-changelog.yml
- group: design
  href: https://artifacts.apis.io/getmattered/conventions/getmattered-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getmattered-conventions.yml
- group: design
  href: https://artifacts.apis.io/getmattered/conventions/getmattered-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getmattered-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getmattered/authentication/getmattered-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getmattered-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getmattered/scopes/getmattered-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getmattered-scopes.yml
- group: design
  href: https://artifacts.apis.io/getmattered/lifecycle/getmattered-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getmattered-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getmattered/errors/getmattered-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getmattered-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getmattered/conformance/getmattered-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getmattered-conformance.yml
- group: other
  href: https://artifacts.apis.io/getmattered/overlays/getmattered-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getmattered-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getmattered/llms/getmattered-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmattered-llms.txt
- group: build
  href: https://artifacts.apis.io/getmattered/mcp/getmattered-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getmattered-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getmattered/mcp/getmattered-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getmattered-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getmattered/well-known/getmattered-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmattered-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmattered/hosts/getmattered-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmattered-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmattered/vendors/getmattered-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmattered-vendors.yml
- group: build
  href: https://artifacts.apis.io/getmattered/packages/getmattered-packages.yml
  title: ''
  type: SDKs
  url: packages/getmattered-packages.yml
- group: build
  href: https://artifacts.apis.io/getmattered/packages/getmattered-packages.yml
  title: ''
  type: Packages
  url: packages/getmattered-packages.yml
- group: auth
  href: https://artifacts.apis.io/getmattered/security/getmattered-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getmattered-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getmattered/security/getmattered-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmattered-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmattered.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getmattered.com/mcps
- group: docs
  title: ''
  type: APIReference
  url: https://api.getmattered.com/api/v1/scalar
- group: start
  title: ''
  type: GettingStarted
  url: https://getmattered.com/mcps
- group: commercial
  title: ''
  type: Pricing
  url: https://getmattered.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://getmattered.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://getmattered.com/faq
- group: company
  title: ''
  type: Blog
  url: https://getmattered.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getmattered
- group: start
  title: ''
  type: SignUp
  url: https://getmattered.com/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmattered.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmattered.com/legal/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://getmattered.com/legal/security
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getmattered/getmattered-skills
created: '2026-09-23'
description: 'GetMattered is a job-application automation platform for candidates: it scores a resume against a posting for ATS compatibility, rewrites the resume and writes a cover letter per role, prepares interview material, matches new postings to a profile, and fills and submits applications on the employer''s own hiring system across 30+ hiring systems (Greenhouse, Lever, Ashby, Workday, Personio and more), counting an application as sent only when the employer''s system confirms it. Developers use its public Developer API (OpenAPI 3.1 at getmattered.com/docs/openapi.json, Bearer gm_live_ keys, paid from prepaid API token packs starting at $100 with free tokens on the first key) to run profiles, resumes, job matches, applications and signed webhooks, and agents reach it through a hosted remote MCP server at mcp.getmattered.com/mcp (OAuth 2.1).'
finops:
- has_sources: true
  method: derived
  name: GetMattered Finops
  primary_unit: ''
  service_category: ''
  slug: getmattered-finops
  template: true
image: https://getmattered.com/static/images/logos/logo-round.png
json_schemas:
- name: AccountDeletedResponse
  property_count: 3
  slug: getmattered-account-deleted-response
- name: AccountUpdatedResponse
  property_count: 3
  slug: getmattered-account-updated-response
- name: AchievementsResponse
  property_count: 3
  slug: getmattered-achievements-response
- name: ActivityFeedResponse
  property_count: 3
  slug: getmattered-activity-feed-response
- name: ActivitySummaryResponse
  property_count: 3
  slug: getmattered-activity-summary-response
- name: ActivityTimelineResponse
  property_count: 3
  slug: getmattered-activity-timeline-response
- name: AiProcessingConsentRecordedResponse
  property_count: 3
  slug: getmattered-ai-processing-consent-recorded-response
- name: AllPostsWithContentResponse
  property_count: 3
  slug: getmattered-all-posts-with-content-response
- name: AnalyticsResponse
  property_count: 3
  slug: getmattered-analytics-response
- name: AnonymousAtsScoreRequest
  property_count: 2
  slug: getmattered-anonymous-ats-score-request
- name: AnonymousAtsScoreResponse
  property_count: 3
  slug: getmattered-anonymous-ats-score-response
- name: AppleAuthorizationStoredResponse
  property_count: 3
  slug: getmattered-apple-authorization-stored-response
- name: ApplicantAddressChoice
  property_count: 0
  slug: getmattered-applicant-address-choice
- name: ApplicationQuotaResponse
  property_count: 3
  slug: getmattered-application-quota-response
- name: ApplicationResultItemResponse
  property_count: 3
  slug: getmattered-application-result-item-response
- name: ApplicationResultListResponse
  property_count: 3
  slug: getmattered-application-result-list-response
- name: ApplicationsUsageResponse
  property_count: 3
  slug: getmattered-applications-usage-response
- name: ApplyDocumentPatchRequest
  property_count: 4
  slug: getmattered-apply-document-patch-request
- name: ApplyDocumentPatchResponse
  property_count: 3
  slug: getmattered-apply-document-patch-response
- name: ApplyIntentResponse
  property_count: 3
  slug: getmattered-apply-intent-response
- name: ApplyRecommendationRequest
  property_count: 0
  slug: getmattered-apply-recommendation-request
- name: ApplyRecommendationResponse
  property_count: 3
  slug: getmattered-apply-recommendation-response
- name: ArticleVoteCountsResponse
  property_count: 3
  slug: getmattered-article-vote-counts-response
- name: AtsOptimizeTextResponse
  property_count: 3
  slug: getmattered-ats-optimize-text-response
- name: AtsScoreTextResponse
  property_count: 3
  slug: getmattered-ats-score-text-response
- name: AtsTextRequest
  property_count: 2
  slug: getmattered-ats-text-request
- name: AuthCapabilitiesResponse
  property_count: 3
  slug: getmattered-auth-capabilities-response
- name: AuthHealthResponse
  property_count: 3
  slug: getmattered-auth-health-response
- name: AutoSetupRequest
  property_count: 23
  slug: getmattered-auto-setup-request
- name: BlogAuthorWithPostsResponse
  property_count: 3
  slug: getmattered-blog-author-with-posts-response
- name: BlogPostsListResponse
  property_count: 3
  slug: getmattered-blog-posts-list-response
- name: CancelSubscriptionRequest
  property_count: 4
  slug: getmattered-cancel-subscription-request
- name: CategoriesListResponse
  property_count: 3
  slug: getmattered-categories-list-response
- name: CompIntelligenceResponse
  property_count: 3
  slug: getmattered-comp-intelligence-response
- name: CompanyProfileResponse
  property_count: 3
  slug: getmattered-company-profile-response
- name: CompetitorAlternativesResponse
  property_count: 3
  slug: getmattered-competitor-alternatives-response
- name: CompetitorDetailResponse
  property_count: 3
  slug: getmattered-competitor-detail-response
- name: CompetitorListResponse
  property_count: 3
  slug: getmattered-competitor-list-response
- name: ConfigListResponse
  property_count: 3
  slug: getmattered-config-list-response
- name: ConfirmCancellationResponse
  property_count: 3
  slug: getmattered-confirm-cancellation-response
- name: ConfirmDeletionResponse
  property_count: 3
  slug: getmattered-confirm-deletion-response
- name: ConvertReferralBody
  property_count: 1
  slug: getmattered-convert-referral-body
- name: ConvertReferralResponse
  property_count: 3
  slug: getmattered-convert-referral-response
- name: CreateCheckoutSessionRequest
  property_count: 5
  slug: getmattered-create-checkout-session-request
- name: CreateProofPoint
  property_count: 7
  slug: getmattered-create-proof-point
- name: CreateResumeBuildRequest
  property_count: 15
  slug: getmattered-create-resume-build-request
- name: CreateSavedSearch
  property_count: 3
  slug: getmattered-create-saved-search
- name: CreateStarStory
  property_count: 8
  slug: getmattered-create-star-story
- name: CreateUserDocumentRequest
  property_count: 3
  slug: getmattered-create-user-document-request
- name: CreatorLinkClaimResponse
  property_count: 3
  slug: getmattered-creator-link-claim-response
- name: DashboardBootstrapResponse
  property_count: 3
  slug: getmattered-dashboard-bootstrap-response
- name: DeletePushTokenRequest
  property_count: 1
  slug: getmattered-delete-push-token-request
- name: DeleteWebPushSubscriptionRequest
  property_count: 1
  slug: getmattered-delete-web-push-subscription-request
- name: DeriveCustomToneResponse
  property_count: 3
  slug: getmattered-derive-custom-tone-response
- name: DeveloperApplicationListResponse
  property_count: 3
  slug: getmattered-developer-application-list-response
- name: DeveloperApplicationResponse
  property_count: 3
  slug: getmattered-developer-application-response
- name: DeveloperApplyResponse
  property_count: 3
  slug: getmattered-developer-apply-response
- name: DeveloperParseResponse
  property_count: 3
  slug: getmattered-developer-parse-response
- name: DeveloperProfileUpdate
  property_count: 14
  slug: getmattered-developer-profile-update
- name: DraftStarStoryRequest
  property_count: 2
  slug: getmattered-draft-star-story-request
- name: EmailPreferencesResponse
  property_count: 3
  slug: getmattered-email-preferences-response
- name: EmailPreferencesUpdatedResponse
  property_count: 3
  slug: getmattered-email-preferences-updated-response
- name: EnsureConfigResponse
  property_count: 3
  slug: getmattered-ensure-config-response
- name: FollowUpHistoryResponse
  property_count: 3
  slug: getmattered-follow-up-history-response
- name: FollowUpListResponse
  property_count: 3
  slug: getmattered-follow-up-list-response
- name: GenerateCoverLetterRequest
  property_count: 5
  slug: getmattered-generate-cover-letter-request
- name: GenerateStarStoriesFromResumeResponse
  property_count: 3
  slug: getmattered-generate-star-stories-from-resume-response
- name: GetSubscriptionResponse
  property_count: 3
  slug: getmattered-get-subscription-response
- name: GoogleDisconnectResponse
  property_count: 3
  slug: getmattered-google-disconnect-response
- name: HealthResponse
  property_count: 3
  slug: getmattered-health-response
- name: ImportFromDocumentRequest
  property_count: 3
  slug: getmattered-import-from-document-request
- name: IndeedConnectBody
  property_count: 2
  slug: getmattered-indeed-connect-body
- name: IndeedConnectionResponse
  property_count: 7
  slug: getmattered-indeed-connection-response
- name: IntegrationsAccess
  property_count: 3
  slug: getmattered-integrations-access
- name: LevelStrategyRequest
  property_count: 4
  slug: getmattered-level-strategy-request
- name: LinkedinImportExportForm
  property_count: 1
  slug: getmattered-linkedin-import-export-form
- name: LinkedinImportProfileHtmlRequest
  property_count: 2
  slug: getmattered-linkedin-import-profile-html-request
- name: LinkedinImportResponse
  property_count: 3
  slug: getmattered-linkedin-import-response
- name: LinkedinImportUrlRequest
  property_count: 1
  slug: getmattered-linkedin-import-url-request
- name: LocationInitialSuggestionsResponse
  property_count: 3
  slug: getmattered-location-initial-suggestions-response
- name: LocationSearchResponse
  property_count: 3
  slug: getmattered-location-search-response
- name: MailConnectionsResponse
  property_count: 5
  slug: getmattered-mail-connections-response
- name: MarkFollowUpSentBody
  property_count: 4
  slug: getmattered-mark-follow-up-sent-body
- name: MarkFollowUpSentResponse
  property_count: 3
  slug: getmattered-mark-follow-up-sent-response
- name: McpSessionBody
  property_count: 3
  slug: getmattered-mcp-session-body
- name: McpSessionResponse
  property_count: 3
  slug: getmattered-mcp-session-response
- name: NativeBillingVerifyRequest
  property_count: 0
  slug: getmattered-native-billing-verify-request
- name: NativeStoreConsumableVerifyRequest
  property_count: 0
  slug: getmattered-native-store-consumable-verify-request
- name: NotificationMutationResponse
  property_count: 3
  slug: getmattered-notification-mutation-response
- name: OneClickUnsubscribeResponse
  property_count: 3
  slug: getmattered-one-click-unsubscribe-response
- name: OutreachContactsResponse
  property_count: 3
  slug: getmattered-outreach-contacts-response
- name: OutreachDraftBody
  property_count: 1
  slug: getmattered-outreach-draft-body
- name: OutreachDraftResponse
  property_count: 3
  slug: getmattered-outreach-draft-response
- name: OverviewResponse
  property_count: 3
  slug: getmattered-overview-response
- name: OwnReviewResponse
  property_count: 3
  slug: getmattered-own-review-response
- name: PaginatedBlogPostsListResponse
  property_count: 3
  slug: getmattered-paginated-blog-posts-list-response
- name: PatchUserPreferences
  property_count: 3
  slug: getmattered-patch-user-preferences
- name: PatternAnalysisResponse
  property_count: 3
  slug: getmattered-pattern-analysis-response
- name: PopularCountriesResponse
  property_count: 3
  slug: getmattered-popular-countries-response
- name: PopularLocationsResponse
  property_count: 3
  slug: getmattered-popular-locations-response
- name: PricingResponse
  property_count: 3
  slug: getmattered-pricing-response
- name: ProofPointDeletedResponse
  property_count: 3
  slug: getmattered-proof-point-deleted-response
- name: ProofPointListResponse
  property_count: 3
  slug: getmattered-proof-point-list-response
- name: ProofPointResponse
  property_count: 3
  slug: getmattered-proof-point-response
- name: ProofPointSuggestionsResponse
  property_count: 3
  slug: getmattered-proof-point-suggestions-response
- name: PublicReviewsResponse
  property_count: 3
  slug: getmattered-public-reviews-response
- name: PushTokenResponse
  property_count: 3
  slug: getmattered-push-token-response
- name: QualityCheckRequest
  property_count: 2
  slug: getmattered-quality-check-request
- name: QualityCheckResponse
  property_count: 3
  slug: getmattered-quality-check-response
- name: RecordArticleVote
  property_count: 2
  slug: getmattered-record-article-vote
- name: RecordReviewPromptActionResponse
  property_count: 3
  slug: getmattered-record-review-prompt-action-response
- name: RecordReviewPromptAction
  property_count: 2
  slug: getmattered-record-review-prompt-action
- name: ReferralStatsResponse
  property_count: 3
  slug: getmattered-referral-stats-response
- name: RegisterPushTokenRequest
  property_count: 3
  slug: getmattered-register-push-token-request
- name: RegisterWebPushSubscriptionRequest
  property_count: 3
  slug: getmattered-register-web-push-subscription-request
- name: RelatedPostsResponse
  property_count: 3
  slug: getmattered-related-posts-response
- name: RelayBulkRequest
  property_count: 2
  slug: getmattered-relay-bulk-request
- name: RelayCategoryUpdateRequest
  property_count: 1
  slug: getmattered-relay-category-update-request
- name: RelayInboxListResponse
  property_count: 3
  slug: getmattered-relay-inbox-list-response
- name: RelayInboxThreadResponse
  property_count: 3
  slug: getmattered-relay-inbox-thread-response
- name: RelayReplyRequest
  property_count: 3
  slug: getmattered-relay-reply-request
- name: RelayReplySuggestionsResponse
  property_count: 3
  slug: getmattered-relay-reply-suggestions-response
- name: RequestCancellationResponse
  property_count: 3
  slug: getmattered-request-cancellation-response
- name: RequestCancellation
  property_count: 1
  slug: getmattered-request-cancellation
- name: RequestDeletionResponse
  property_count: 3
  slug: getmattered-request-deletion-response
- name: RequestDeletion
  property_count: 1
  slug: getmattered-request-deletion
- name: ResponseMetadata
  property_count: 5
  slug: getmattered-response-metadata
- name: ResumeBuildArtifactResponse
  property_count: 3
  slug: getmattered-resume-build-artifact-response
- name: ReviewPromptStatusResponse
  property_count: 3
  slug: getmattered-review-prompt-status-response
- name: RunApplicationsResponse
  property_count: 3
  slug: getmattered-run-applications-response
- name: SavedSearchDeletedResponse
  property_count: 3
  slug: getmattered-saved-search-deleted-response
- name: SavedSearchListResponse
  property_count: 3
  slug: getmattered-saved-search-list-response
- name: SavedSearchResponse
  property_count: 3
  slug: getmattered-saved-search-response
- name: ScoringWeightsResponse
  property_count: 3
  slug: getmattered-scoring-weights-response
- name: SearchDescribeFromResumeRequest
  property_count: 1
  slug: getmattered-search-describe-from-resume-request
- name: SearchDescribeFromResumeResponse
  property_count: 3
  slug: getmattered-search-describe-from-resume-response
- name: SearchDescribeRequest
  property_count: 3
  slug: getmattered-search-describe-request
- name: SearchDescribeResponse
  property_count: 3
  slug: getmattered-search-describe-response
- name: SendFollowUpGmailBody
  property_count: 3
  slug: getmattered-send-follow-up-gmail-body
- name: SendFollowUpGmailResponse
  property_count: 3
  slug: getmattered-send-follow-up-gmail-response
- name: SetBaseDocumentResponse
  property_count: 3
  slug: getmattered-set-base-document-response
- name: StarStoryDeletedResponse
  property_count: 3
  slug: getmattered-star-story-deleted-response
- name: StarStoryListResponse
  property_count: 3
  slug: getmattered-star-story-list-response
- name: StoreAppleAuthorizationRequest
  property_count: 2
  slug: getmattered-store-apple-authorization-request
- name: SubmitPublicContentReportResponse
  property_count: 3
  slug: getmattered-submit-public-content-report-response
- name: SubmitPublicContentReport
  property_count: 6
  slug: getmattered-submit-public-content-report
- name: SubmitSupportRequest
  property_count: 9
  slug: getmattered-submit-support-request
- name: SubmitSupportResponse
  property_count: 3
  slug: getmattered-submit-support-response
- name: SubscriptionPlansResponse
  property_count: 3
  slug: getmattered-subscription-plans-response
- name: SuggestNarrativeResponse
  property_count: 3
  slug: getmattered-suggest-narrative-response
- name: SuggestResumeSectionRequest
  property_count: 2
  slug: getmattered-suggest-resume-section-request
- name: SuggestionsResponse
  property_count: 3
  slug: getmattered-suggestions-response
- name: SwitchSubscriptionRequest
  property_count: 2
  slug: getmattered-switch-subscription-request
- name: TestLoginBody
  property_count: 1
  slug: getmattered-test-login-body
- name: TestLoginResponse
  property_count: 3
  slug: getmattered-test-login-response
- name: TrackReferralBody
  property_count: 1
  slug: getmattered-track-referral-body
- name: TrackReferralResponse
  property_count: 3
  slug: getmattered-track-referral-response
- name: TranslateDocumentRequest
  property_count: 2
  slug: getmattered-translate-document-request
- name: TranslateDocumentResponse
  property_count: 3
  slug: getmattered-translate-document-response
- name: TranslatePreviewResponse
  property_count: 3
  slug: getmattered-translate-preview-response
- name: UpdateAccountRequest
  property_count: 5
  slug: getmattered-update-account-request
- name: UpdateContactEmail
  property_count: 1
  slug: getmattered-update-contact-email
- name: UpdateEmailPreferences
  property_count: 7
  slug: getmattered-update-email-preferences
- name: UpdatePreferencesRequest
  property_count: 19
  slug: getmattered-update-preferences-request
- name: UpdateProofPoint
  property_count: 7
  slug: getmattered-update-proof-point
- name: UpdateResumeBuildRequest
  property_count: 16
  slug: getmattered-update-resume-build-request
- name: UpdateSavedSearch
  property_count: 3
  slug: getmattered-update-saved-search
- name: UpdateScoringWeights
  property_count: 1
  slug: getmattered-update-scoring-weights
- name: UpdateStarStory
  property_count: 8
  slug: getmattered-update-star-story
- name: UpdateUserDocumentRequest
  property_count: 3
  slug: getmattered-update-user-document-request
- name: UpsertAIPersona
  property_count: 13
  slug: getmattered-upsert-aipersona
- name: UpsertApplicationProfile
  property_count: 34
  slug: getmattered-upsert-application-profile
- name: UpsertOwnReview
  property_count: 4
  slug: getmattered-upsert-own-review
jsonld:
- class_count: 120
  name: Getmattered Context
  property_count: 289
  slug: getmattered-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getmattered.com over streamable HTTP requiring OAuth; 17 tools listed.
  name: GetMattered
  slug: getmattered
modified: '2026-12-02'
name: GetMattered
nav: Providers
network: true
overview: 'GetMattered publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Developer API, Achievements API, AI API, and 45 more. Tagged areas include Job Search, Recruiting, Resume, Applicant Tracking Systems, and Careers.


  The GetMattered catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GetMattered''s developer surface includes developer console, documentation, changelog, authentication, API reference, getting-started guide, pricing, and 54 more developer resources.'
plans:
- name: GetMattered Api Plans Pricing
  plan_count: 5
  slug: getmattered-api-plans-pricing
- name: GetMattered Plans Pricing
  plan_count: 3
  slug: getmattered-plans-pricing
- name: GetMattered Price Estimates
  plan_count: 1
  slug: getmattered-price-estimates
random_paper: 14
rate_limits:
- limit_count: 7
  name: GetMattered Developer Api Rate Limits
  slug: getmattered-developer-api-rate-limits
- limit_count: 2
  name: GetMattered Rate Limits
  slug: getmattered-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: GetMattered API Rules
  rule_count: 71
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 20
  slug: getmattered-rules
scopes:
- name: GetMattered Scopes
  scope_count: 4
  slug: getmattered-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 79.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.81
      facet: regulatory
      mean: 15.1
      score: 40.5
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 68.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.06
  coverage:
    artifact_dirs: 46
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.6
    developer_ergonomics: 76.7
    discoverability: 91.7
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 79.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/getmattered/getmattered-2026-12-08T212126.png
security:
- kind: authentication
  name: GetMattered Authentication
  slug: getmattered-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: GetMattered Domain Security
  slug: getmattered-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GetMattered Vulnerability Disclosure
  slug: getmattered-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: apply-to-a-job
  slug: getmattered-apply-to-a-job
  url: https://artifacts.apis.io/getmattered/skills/getmattered-apply-to-a-job.md
- name: find-matching-jobs
  slug: getmattered-find-matching-jobs
  url: https://artifacts.apis.io/getmattered/skills/getmattered-find-matching-jobs.md
- name: review-and-send
  slug: getmattered-review-and-send
  url: https://artifacts.apis.io/getmattered/skills/getmattered-review-and-send.md
- name: tailor-for-a-job
  slug: getmattered-tailor-for-a-job
  url: https://artifacts.apis.io/getmattered/skills/getmattered-tailor-for-a-job.md
- name: track-applications
  slug: getmattered-track-applications
  url: https://artifacts.apis.io/getmattered/skills/getmattered-track-applications.md
slug: getmattered
tags:
- Job Search
- Recruiting
- Resume
- Applicant Tracking Systems
- Careers
- Artificial Intelligence
- MCP
- Automation
website: https://getmattered.com/
---
