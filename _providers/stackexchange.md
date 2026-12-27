---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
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
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Stack Exchange Agentic Access
  operation_count: 70
  slug: stackexchange-agentic-access
  summary_line: 70 operations
api_count: 1
apis:
- description: Newer REST API powering Stack Overflow for Teams (private/internal instances). Resource-oriented (questions, answers, articles, comments, tags, users, collections, communities) with full CRUD and bear
  name: Stack Overflow for Teams API v3
  slug: stack-overflow-for-teams-api-v3
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: OAuth access token introspection and invalidation.
  name: Stack Exchange Access Tokens API
  phrasing_intents:
  - id: invalidateAccessTokens
    intent: Invalidate access tokens
    question: How do I revoke a user's access tokens so they can't call the API anymore?
  - id: readAccessTokens
    intent: Inspect access tokens
    question: What scopes and expiry does a given access token have?
  - id: deauthenticateApp
    intent: De-authenticate an app for token holders
    question: How do I revoke an app's access for the users who hold certain tokens?
  phrasing_ops: 3
  slug: stackexchange-access-tokens-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Answer objects — list, fetch by id, and per-question answers.
  name: Stack Exchange Answers API
  phrasing_intents:
  - id: listAnswers
    intent: List answers on a Stack Exchange site
    question: What answers were posted on Stack Overflow in the last week?
  - id: getAnswersByIds
    intent: Fetch answers by their IDs
    question: Can I fetch several answers in one call by their IDs?
  - id: listCommentsOnAnswers
    intent: List comments on answers
    question: What comments have been left on a set of answers?
  - id: getQuestionsForAnswers
    intent: Get the questions behind answers
    question: Which questions do a set of answers belong to?
  phrasing_ops: 4
  slug: stackexchange-answers-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Badges defined on a site — by id, name, type, and recipients.
  name: Stack Exchange Badges API
  phrasing_intents:
  - id: listBadges
    intent: List all badges on a site
    question: What badges are defined on a Stack Exchange site?
  - id: getBadgesByIds
    intent: Fetch badges by ID
    question: Can I fetch several badges by their IDs at once?
  - id: listBadgeRecipients
    intent: List recent recipients of badges
    question: Who has recently earned a particular badge?
  - id: listNamedBadges
    intent: List non-tag badges
    question: Which badges are not awarded by tags?
  - id: listTagBasedBadges
    intent: List tag-based badges
    question: What badges are awarded for tagging content?
  phrasing_ops: 5
  slug: stackexchange-badges-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Comments attached to questions and answers across the network.
  name: Stack Exchange Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments across Stack Overflow
    question: How do I pull every comment posted on Stack Overflow?
  - id: getCommentsByIds
    intent: Fetch comments by id
    question: How do I fetch specific comments by their ids?
  phrasing_ops: 2
  slug: stackexchange-comments-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Recent network events (1.5 minute live window) for the authenticated user.
  name: Stack Exchange Events API
  phrasing_intents:
  - id: listEvents
    intent: List recent events for me
    question: What recent events happened on Stack Overflow?
  phrasing_ops: 1
  slug: stackexchange-events-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Custom response filter creation and inspection.
  name: Stack Exchange Filters API
  phrasing_intents:
  - id: createFilter
    intent: Create a custom response filter
    question: How do I build a custom filter that returns only the fields I want?
  - id: getFiltersByIds
    intent: Inspect existing filters
    question: How do I see the fields a saved filter returns?
  phrasing_ops: 2
  slug: stackexchange-filters-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Site-wide statistics, totals, and metadata.
  name: Stack Exchange Info API
  phrasing_intents:
  - id: getSiteInfo
    intent: Get aggregate totals and metadata for a site
    question: How many questions and answers does a Stack Exchange site have?
  phrasing_ops: 1
  slug: stackexchange-info-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Convenience surfaces that infer the user from the OAuth access token.
  name: Stack Exchange Me API
  phrasing_intents:
  - id: getMe
    intent: Get my own profile
    question: What is my own user profile across all Stack Exchange sites?
  - id: listMyQuestions
    intent: List my questions
    question: Which questions have I posted on Stack Overflow?
  - id: listMyAnswers
    intent: List my answers
    question: What answers have I posted across the network?
  - id: listMyComments
    intent: List my comments
    question: Which comments have I left on the network?
  - id: listMyTags
    intent: List tags I've used
    question: Which tags have I posted or answered in?
  - id: listMyBadges
    intent: List my badges
    question: What badges have I earned across the network?
  - id: getMyReputation
    intent: Get my reputation changes
    question: What reputation changes have I had recently?
  - id: listMyNotifications
    intent: List my notifications
    question: What notifications have I received across the network?
  phrasing_ops: 12
  slug: stackexchange-me-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Generic post surfaces covering both questions and answers as `post` objects.
  name: Stack Exchange Posts API
  phrasing_intents:
  - id: listPosts
    intent: List questions and answers on a site
    question: How do I pull all questions and answers from Stack Overflow?
  - id: getPostsByIds
    intent: Fetch posts by id
    question: How do I fetch a specific question and its answers by id?
  - id: listCommentsOnPosts
    intent: List comments on posts
    question: How do I read the comments on a question or answer?
  - id: listPostsRevisions
    intent: List revision history of posts
    question: How do I see the edit history of a question or answer?
  - id: listPostsSuggestedEdits
    intent: List suggested edits on posts
    question: How do I see suggested edits on a question?
  phrasing_ops: 5
  slug: stackexchange-posts-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Question objects across the network — list, fetch, related, linked, search-equivalents.
  name: Stack Exchange Questions API
  phrasing_intents:
  - id: listQuestions
    intent: List questions on a Stack Exchange site
    question: What questions are being asked on a given Stack Exchange site?
  - id: listFeaturedQuestions
    intent: List questions with active bounties
    question: Which questions on a site have active bounties?
  - id: listUnansweredQuestions
    intent: List questions still needing answers
    question: What questions on a site are still unanswered?
  - id: listQuestionsWithoutAnswers
    intent: List questions with zero answers
    question: Which questions have received no answers yet?
  - id: getQuestionsByIds
    intent: Fetch several questions by ID
    question: Can I fetch up to 100 questions in one call by their IDs?
  - id: listAnswersOnQuestions
    intent: List answers to specific questions
    question: Can I see all answers to a set of questions?
  - id: listCommentsOnQuestions
    intent: List comments on specific questions
    question: Can I read the comments left on certain questions?
  - id: listLinkedQuestions
    intent: List questions linked from a question's body
    question: Which questions are linked from a question's body?
  phrasing_ops: 9
  slug: stackexchange-questions-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Revision history for posts.
  name: Stack Exchange Revisions API
  phrasing_intents:
  - id: getRevisionsByGuids
    intent: Get revisions by GUID
    question: Can I fetch several revisions by their GUIDs at once?
  phrasing_ops: 1
  slug: stackexchange-revisions-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Question search — basic title-match, full-text excerpts, and advanced.
  name: Stack Exchange Search API
  phrasing_intents:
  - id: searchQuestions
    intent: Title-match search for questions
    question: How do I find questions on a Stack Exchange site that contain a keyword in the title?
  - id: searchQuestionsAdvanced
    intent: Advanced search across title, body and tags
    question: Can I search the full text of question bodies and answers for a keyword?
  - id: searchExcerpts
    intent: Full-text excerpt search across questions and answers
    question: Can I search the full text of answers for a keyword?
  - id: findSimilarQuestions
    intent: Find questions similar to a title
    question: How do I find existing questions that are similar to a title I'm about to ask?
  phrasing_ops: 4
  slug: stackexchange-search-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Enumeration and metadata for the 180+ Stack Exchange Q&A sites.
  name: Stack Exchange Sites API
  phrasing_intents:
  - id: listSites
    intent: List all Stack Exchange sites
    question: Which sites are in the Stack Exchange network?
  phrasing_ops: 1
  slug: stackexchange-sites-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Pending edits proposed by users awaiting review.
  name: Stack Exchange Suggested Edits API
  phrasing_intents:
  - id: listSuggestedEdits
    intent: List suggested edits across the network
    question: What edits have users suggested across all Stack Exchange sites?
  - id: getSuggestedEditsByIds
    intent: Fetch suggested edits by id
    question: How do I look up specific suggested edits by their ids?
  phrasing_ops: 2
  slug: stackexchange-suggested-edits-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Tag catalog, synonyms, wikis, top askers/answerers, and related tags.
  name: Stack Exchange Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags on a Stack Exchange site
    question: What tags are used on Stack Overflow?
  - id: listTagSynonyms
    intent: List tag synonyms on a site
    question: Which tag synonyms exist on a site?
  - id: getTagsInfo
    intent: Get metadata for tags
    question: What is the description and popularity of a tag?
  - id: listTopAskersInTags
    intent: List top askers in tags
    question: Who are the top askers in a tag over a period?
  - id: listTopAnswerersInTags
    intent: List top answerers in tags
    question: Who are the top answerers in a tag?
  - id: listRelatedTags
    intent: List tags co-occurring with others
    question: Which tags are often asked together with a tag?
  - id: getTagWikis
    intent: Get tag wiki content
    question: What does a tag's wiki explain?
  phrasing_ops: 7
  slug: stackexchange-tags-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Site users, their reputation, badges, tags, top posts, timeline, and write surfaces.
  name: Stack Exchange Users API
  phrasing_intents:
  - id: listUsers
    intent: List users on a site
    question: How do I find users on a Stack Exchange site whose display name contains a word?
  - id: getUsersByIds
    intent: Fetch users by ID
    question: How do I look up several users at once by their IDs?
  - id: listAnswersByUsers
    intent: List answers by users
    question: How do I see all answers a user has posted?
  - id: listQuestionsByUsers
    intent: List questions by users
    question: How do I see all questions a user has asked?
  - id: listCommentsByUsers
    intent: List comments by users
    question: How do I see all comments a user has left?
  - id: listBadgesEarnedByUsers
    intent: List badges earned by users
    question: Which badges has a user earned?
  - id: listTagsForUsers
    intent: List tags a user has activity in
    question: Which tags has a user posted in?
  - id: listTopAnswerTagsForUsers
    intent: List a user's top answer tags
    question: What are the top tags by answer score for a user?
  phrasing_ops: 11
  slug: stackexchange-users-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Answers - Main API from Stack Exchange, for answers - main.
  name: Stack Exchange Answers - Main API
  slug: stackexchange-answers-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Answers - Teams API from Stack Exchange, for answers - teams.
  name: Stack Exchange Answers - Teams API
  slug: stackexchange-answers-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Articles - Main API from Stack Exchange, for articles - main.
  name: Stack Exchange Articles - Main API
  slug: stackexchange-articles-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Articles - Teams API from Stack Exchange, for articles - teams.
  name: Stack Exchange Articles - Teams API
  slug: stackexchange-articles-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Collections - Main API from Stack Exchange, for collections - main.
  name: Stack Exchange Collections - Main API
  slug: stackexchange-collections-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Collections - Teams API from Stack Exchange, for collections - teams.
  name: Stack Exchange Collections - Teams API
  slug: stackexchange-collections-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Comments - Main API from Stack Exchange, for comments - main.
  name: Stack Exchange Comments - Main API
  slug: stackexchange-comments-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Comments - Teams API from Stack Exchange, for comments - teams.
  name: Stack Exchange Comments - Teams API
  slug: stackexchange-comments-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Communities - Main API from Stack Exchange, for communities - main.
  name: Stack Exchange Communities - Main API
  slug: stackexchange-communities-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Images - Main API from Stack Exchange, for images - main.
  name: Stack Exchange Images - Main API
  slug: stackexchange-images-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Images - Teams API from Stack Exchange, for images - teams.
  name: Stack Exchange Images - Teams API
  slug: stackexchange-images-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Questions - Main API from Stack Exchange, for questions - main.
  name: Stack Exchange Questions - Main API
  slug: stackexchange-questions-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Questions - Teams API from Stack Exchange, for questions - teams.
  name: Stack Exchange Questions - Teams API
  slug: stackexchange-questions-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Search - Main API from Stack Exchange, for search - main.
  name: Stack Exchange Search - Main API
  slug: stackexchange-search-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Search - Teams API from Stack Exchange, for search - teams.
  name: Stack Exchange Search - Teams API
  slug: stackexchange-search-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Stacky - Main API from Stack Exchange, for stacky - main.
  name: Stack Exchange Stacky - Main API
  slug: stackexchange-stacky-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Tags - Main API from Stack Exchange, for tags - main.
  name: Stack Exchange Tags - Main API
  slug: stackexchange-tags-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Tags - Teams API from Stack Exchange, for tags - teams.
  name: Stack Exchange Tags - Teams API
  slug: stackexchange-tags-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The UserGroups - Main API from Stack Exchange, for usergroups - main.
  name: Stack Exchange UserGroups - Main API
  slug: stackexchange-usergroups-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The UserGroups - Teams API from Stack Exchange, for usergroups - teams.
  name: Stack Exchange UserGroups - Teams API
  slug: stackexchange-usergroups-teams-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Users - Main API from Stack Exchange, for users - main.
  name: Stack Exchange Users - Main API
  slug: stackexchange-users-main-api
- baseURL: https://support-autotest.stackenterprise.co/api/v3
  baseurl_source: declared
  description: The Users - Teams API from Stack Exchange, for users - teams.
  name: Stack Exchange Users - Teams API
  slug: stackexchange-users-teams-api
artifact_total: 168
collections:
- collection_type: postman
  name: Stack Exchange Access Tokens API
  slug: postman-stackexchange-access-tokens-api
- collection_type: postman
  name: Stack Exchange Access Tokens Answers API
  slug: postman-stackexchange-answers-api
- collection_type: postman
  name: Stack Exchange Access Tokens Badges API
  slug: postman-stackexchange-badges-api
- collection_type: postman
  name: Stack Exchange Access Tokens Comments API
  slug: postman-stackexchange-comments-api
- collection_type: postman
  name: Stack Exchange Access Tokens Events API
  slug: postman-stackexchange-events-api
- collection_type: postman
  name: Stack Exchange Access Tokens Filters API
  slug: postman-stackexchange-filters-api
- collection_type: postman
  name: Stack Exchange Access Tokens Info API
  slug: postman-stackexchange-info-api
- collection_type: postman
  name: Stack Exchange Access Tokens Me API
  slug: postman-stackexchange-me-api
- collection_type: postman
  name: Stack Exchange Access Tokens Posts API
  slug: postman-stackexchange-posts-api
- collection_type: postman
  name: Stack Exchange Access Tokens Questions API
  slug: postman-stackexchange-questions-api
- collection_type: postman
  name: Stack Exchange Access Tokens Revisions API
  slug: postman-stackexchange-revisions-api
- collection_type: postman
  name: Stack Exchange Access Tokens Search API
  slug: postman-stackexchange-search-api
- collection_type: postman
  name: Stack Exchange Access Tokens Sites API
  slug: postman-stackexchange-sites-api
- collection_type: postman
  name: Stack Exchange Access Tokens Suggested Edits API
  slug: postman-stackexchange-suggested-edits-api
- collection_type: postman
  name: Stack Exchange Access Tokens Tags API
  slug: postman-stackexchange-tags-api
- collection_type: postman
  name: Stack Exchange Access Tokens Users API
  slug: postman-stackexchange-users-api
- collection_type: open
  name: Stack Exchange Access Tokens API
  slug: open-stackexchange-access-tokens-api
- collection_type: open
  name: Stack Exchange Access Tokens Answers API
  slug: open-stackexchange-answers-api
- collection_type: open
  name: Stack Exchange Access Tokens Badges API
  slug: open-stackexchange-badges-api
- collection_type: open
  name: Stack Exchange Access Tokens Comments API
  slug: open-stackexchange-comments-api
- collection_type: open
  name: Stack Exchange Access Tokens Events API
  slug: open-stackexchange-events-api
- collection_type: open
  name: Stack Exchange Access Tokens Filters API
  slug: open-stackexchange-filters-api
- collection_type: open
  name: Stack Exchange Access Tokens Info API
  slug: open-stackexchange-info-api
- collection_type: open
  name: Stack Exchange Access Tokens Me API
  slug: open-stackexchange-me-api
- collection_type: open
  name: Stack Exchange Access Tokens Posts API
  slug: open-stackexchange-posts-api
- collection_type: open
  name: Stack Exchange Access Tokens Questions API
  slug: open-stackexchange-questions-api
- collection_type: open
  name: Stack Exchange Access Tokens Revisions API
  slug: open-stackexchange-revisions-api
- collection_type: open
  name: Stack Exchange Access Tokens Search API
  slug: open-stackexchange-search-api
- collection_type: open
  name: Stack Exchange Access Tokens Sites API
  slug: open-stackexchange-sites-api
- collection_type: open
  name: Stack Exchange Access Tokens Suggested Edits API
  slug: open-stackexchange-suggested-edits-api
- collection_type: open
  name: Stack Exchange Access Tokens Tags API
  slug: open-stackexchange-tags-api
- collection_type: open
  name: Stack Exchange Access Tokens Users API
  slug: open-stackexchange-users-api
common:
- group: design
  href: https://artifacts.apis.io/stackexchange/rules/stackexchange-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/stackexchange-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/rules/stackexchange-rules.yml
  title: ''
  type: Spectral
  url: rules/stackexchange-rules.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/rules/stackexchange-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/stackexchange-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/json-ld/stackexchange-api-v2-3-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackexchange-api-v2-3-context.jsonld
- group: agent
  href: https://artifacts.apis.io/stackexchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/data-model/stackexchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackexchange-data-model.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/conventions/stackexchange-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stackexchange-conventions.yml
- group: start
  href: https://artifacts.apis.io/stackexchange/sandbox/stackexchange-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stackexchange-sandbox.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/errors/stackexchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stackexchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/conformance/stackexchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackexchange-conformance.yml
- group: other
  href: https://artifacts.apis.io/stackexchange/overlays/stackexchange-access-tokens-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stackexchange-access-tokens-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/stackexchange/well-known/stackexchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackexchange-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackexchange/hosts/stackexchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackexchange-hosts.yml
- group: build
  href: https://artifacts.apis.io/stackexchange/integrations/stackexchange-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/stackexchange-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stackexchange/vendors/stackexchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackexchange-vendors.yml
- group: build
  href: https://artifacts.apis.io/stackexchange/packages/stackexchange-packages.yml
  title: ''
  type: Packages
  url: packages/stackexchange-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://stackexchange.com/about/security
- group: start
  title: ''
  type: Login
  url: https://stackexchange.com/users/login
- group: other
  href: https://artifacts.apis.io/stackexchange/capabilities/stackexchange-capability-edges.yml
  title: Stack Exchange Business Capability Map
  type: CapabilityMap
  url: capabilities/stackexchange-capability-edges.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stack-exchange
- group: start
  title: ''
  type: Signup
  url: http://stackapps.com/apps/oauth/register
- group: other
  title: ''
  type: Applications
  url: http://stackapps.com/apps/oauth
- group: build
  title: ''
  type: GitHub Topics
  url: https://github.com/topics/stackexchange-api
- group: design
  href: https://artifacts.apis.io/stackexchange/json-ld/stackexchange-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackexchange-context.jsonld
- group: docs
  href: https://artifacts.apis.io/stackexchange/json-schema/stackexchange-question-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stackexchange-question-schema.json
- group: design
  href: https://artifacts.apis.io/stackexchange/rules/stackexchange-rules.yml
  title: ''
  type: SpectralRules
  url: rules/stackexchange-rules.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/stack-exchange/overview
- group: agent
  href: https://artifacts.apis.io/stackexchange/agentic-access/stackexchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackexchange-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stackexchange/security/stackexchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackexchange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stackexchange/authentication/stackexchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackexchange-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stackexchange/scopes/stackexchange-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stackexchange-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://stackexchange.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.stackexchange.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stackapps.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StackExchange
- group: company
  title: ''
  type: Blog
  url: https://stackoverflow.blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackoverflow.com/legal/api-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackoverflow.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://stackstatus.tumblr.com/
- group: other
  title: ''
  type: ApplicationRegistration
  url: https://stackapps.com/apps/oauth/register
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: MCP Server (Stack Overflow)
  type: Tools
  url: https://github.com/StackExchange/Stack-MCP
- group: build
  title: MCP Server Documentation
  type: Tools
  url: https://api.stackexchange.com/docs/mcp-server
- group: build
  title: Stack Exchange Data Explorer
  type: Tools
  url: https://github.com/StackExchange/StackExchange.DataExplorer
- group: build
  title: Stacks Design System
  type: Tools
  url: https://github.com/StackExchange/Stacks
- group: commercial
  href: https://artifacts.apis.io/stackexchange/plans/stackexchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackexchange-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stackexchange/rate-limits/stackexchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackexchange-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/rules/stackexchange-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/stackexchange-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/stackexchange/vocabulary/stackexchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackexchange-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/stackexchange/terms/stackexchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stackexchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stackexchange/privacy/stackexchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stackexchange-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/stackexchange/data-license/stackexchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stackexchange-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackexchange/stack-internal-plugin
created: '2026-05-28'
description: Stack Exchange is the network of Q&A communities founded by Joel Spolsky and Jeff Atwood and headlined by Stack Overflow, the largest community of software developers on the web. The Stack Exchange API v2.3 (api.stackexchange.com) is a single, read-mostly HTTP/JSON interface that spans 180+ Q&A sites — Stack Overflow, Server Fault, Super User, Ask Ubuntu, Stats, Math Overflow, and the long tail of topical communities — and exposes the entire Q&A graph (questions, answers, comments, users, tags, badges, reputation, revisions, notifications, inbox, suggested-edits, network sites) under a uniform method surface. Stack Exchange also operates Stack Overflow for Teams (private knowledge bases with its own v3 REST API) and ships an official Stack Overflow MCP server that grounds AI agents in community-verified content.
examples:
- key_count: 4
  name: Stack Exchange Api V2 3 Access Token Example
  slug: stackexchange-api-v2-3-access-token-example
- key_count: 22
  name: Stack Exchange Api V2 3 Answer Example
  slug: stackexchange-api-v2-3-answer-example
- key_count: 3
  name: Stack Exchange Api V2 3 Badge Count Example
  slug: stackexchange-api-v2-3-badge-count-example
- key_count: 8
  name: Stack Exchange Api V2 3 Badge Example
  slug: stackexchange-api-v2-3-badge-example
- key_count: 12
  name: Stack Exchange Api V2 3 Comment Example
  slug: stackexchange-api-v2-3-comment-example
- key_count: 5
  name: Stack Exchange Api V2 3 Event Example
  slug: stackexchange-api-v2-3-event-example
- key_count: 3
  name: Stack Exchange Api V2 3 Filter Example
  slug: stackexchange-api-v2-3-filter-example
- key_count: 10
  name: Stack Exchange Api V2 3 Inbox Item Example
  slug: stackexchange-api-v2-3-inbox-item-example
- key_count: 14
  name: Stack Exchange Api V2 3 Info Example
  slug: stackexchange-api-v2-3-info-example
- key_count: 6
  name: Stack Exchange Api V2 3 Notification Example
  slug: stackexchange-api-v2-3-notification-example
- key_count: 10
  name: Stack Exchange Api V2 3 Post Example
  slug: stackexchange-api-v2-3-post-example
- key_count: 3
  name: Stack Exchange Api V2 3 Privilege Item Example
  slug: stackexchange-api-v2-3-privilege-item-example
- key_count: 24
  name: Stack Exchange Api V2 3 Question Example
  slug: stackexchange-api-v2-3-question-example
- key_count: 6
  name: Stack Exchange Api V2 3 Reputation Change Example
  slug: stackexchange-api-v2-3-reputation-change-example
- key_count: 16
  name: Stack Exchange Api V2 3 Revision Example
  slug: stackexchange-api-v2-3-revision-example
- key_count: 7
  name: Stack Exchange Api V2 3 Shallow User Example
  slug: stackexchange-api-v2-3-shallow-user-example
- key_count: 13
  name: Stack Exchange Api V2 3 Site Example
  slug: stackexchange-api-v2-3-site-example
- key_count: 11
  name: Stack Exchange Api V2 3 Suggested Edit Example
  slug: stackexchange-api-v2-3-suggested-edit-example
- key_count: 7
  name: Stack Exchange Api V2 3 Tag Example
  slug: stackexchange-api-v2-3-tag-example
- key_count: 3
  name: Stack Exchange Api V2 3 Tag Score Example
  slug: stackexchange-api-v2-3-tag-score-example
- key_count: 5
  name: Stack Exchange Api V2 3 Tag Synonym Example
  slug: stackexchange-api-v2-3-tag-synonym-example
- key_count: 25
  name: Stack Exchange Api V2 3 User Example
  slug: stackexchange-api-v2-3-user-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stackexchange.png
json_schemas:
- name: AccessTokensResponse
  property_count: 12
  slug: stackexchange-access-tokens-response
- name: AnswersResponse
  property_count: 12
  slug: stackexchange-answers-response
- name: AccessToken
  property_count: 4
  slug: stackexchange-api-v2-3-access-token
- name: Answer
  property_count: 22
  slug: stackexchange-api-v2-3-answer
- name: BadgeCount
  property_count: 3
  slug: stackexchange-api-v2-3-badge-count
- name: Badge
  property_count: 8
  slug: stackexchange-api-v2-3-badge
- name: Comment
  property_count: 12
  slug: stackexchange-api-v2-3-comment
- name: Event
  property_count: 5
  slug: stackexchange-api-v2-3-event
- name: Filter
  property_count: 3
  slug: stackexchange-api-v2-3-filter
- name: InboxItem
  property_count: 10
  slug: stackexchange-api-v2-3-inbox-item
- name: Info
  property_count: 14
  slug: stackexchange-api-v2-3-info
- name: Notification
  property_count: 6
  slug: stackexchange-api-v2-3-notification
- name: Post
  property_count: 10
  slug: stackexchange-api-v2-3-post
- name: PrivilegeItem
  property_count: 3
  slug: stackexchange-api-v2-3-privilege-item
- name: Question
  property_count: 24
  slug: stackexchange-api-v2-3-question
- name: ReputationChange
  property_count: 6
  slug: stackexchange-api-v2-3-reputation-change
- name: Revision
  property_count: 16
  slug: stackexchange-api-v2-3-revision
- name: ShallowUser
  property_count: 7
  slug: stackexchange-api-v2-3-shallow-user
- name: Site
  property_count: 13
  slug: stackexchange-api-v2-3-site
- name: SuggestedEdit
  property_count: 11
  slug: stackexchange-api-v2-3-suggested-edit
- name: Tag
  property_count: 7
  slug: stackexchange-api-v2-3-tag
- name: TagScore
  property_count: 3
  slug: stackexchange-api-v2-3-tag-score
- name: TagSynonym
  property_count: 5
  slug: stackexchange-api-v2-3-tag-synonym
- name: User
  property_count: 25
  slug: stackexchange-api-v2-3-user
- name: BadgesResponse
  property_count: 12
  slug: stackexchange-badges-response
- name: CommentsResponse
  property_count: 12
  slug: stackexchange-comments-response
- name: EventsResponse
  property_count: 12
  slug: stackexchange-events-response
- name: FiltersResponse
  property_count: 12
  slug: stackexchange-filters-response
- name: InboxResponse
  property_count: 12
  slug: stackexchange-inbox-response
- name: InfoResponse
  property_count: 12
  slug: stackexchange-info-response
- name: NotificationsResponse
  property_count: 12
  slug: stackexchange-notifications-response
- name: PostsResponse
  property_count: 12
  slug: stackexchange-posts-response
- name: PrivilegesResponse
  property_count: 12
  slug: stackexchange-privileges-response
- name: Stack Exchange Question
  property_count: 20
  slug: stackexchange-question
- name: QuestionsResponse
  property_count: 12
  slug: stackexchange-questions-response
- name: ReputationResponse
  property_count: 12
  slug: stackexchange-reputation-response
- name: RevisionsResponse
  property_count: 12
  slug: stackexchange-revisions-response
- name: SitesResponse
  property_count: 12
  slug: stackexchange-sites-response
- name: SuggestedEditsResponse
  property_count: 12
  slug: stackexchange-suggested-edits-response
- name: TagScoresResponse
  property_count: 12
  slug: stackexchange-tag-scores-response
- name: TagSynonymsResponse
  property_count: 12
  slug: stackexchange-tag-synonyms-response
- name: TagsResponse
  property_count: 12
  slug: stackexchange-tags-response
json_structures:
- name: Stack Exchange Api V2 3 Access Token Structure
  property_count: 4
  slug: stackexchange-api-v2-3-access-token-structure
- name: Stack Exchange Api V2 3 Answer Structure
  property_count: 22
  slug: stackexchange-api-v2-3-answer-structure
- name: Stack Exchange Api V2 3 Badge Count Structure
  property_count: 3
  slug: stackexchange-api-v2-3-badge-count-structure
- name: Stack Exchange Api V2 3 Badge Structure
  property_count: 8
  slug: stackexchange-api-v2-3-badge-structure
- name: Stack Exchange Api V2 3 Comment Structure
  property_count: 12
  slug: stackexchange-api-v2-3-comment-structure
- name: Stack Exchange Api V2 3 Event Structure
  property_count: 5
  slug: stackexchange-api-v2-3-event-structure
- name: Stack Exchange Api V2 3 Filter Structure
  property_count: 3
  slug: stackexchange-api-v2-3-filter-structure
- name: Stack Exchange Api V2 3 Inbox Item Structure
  property_count: 10
  slug: stackexchange-api-v2-3-inbox-item-structure
- name: Stack Exchange Api V2 3 Info Structure
  property_count: 14
  slug: stackexchange-api-v2-3-info-structure
- name: Stack Exchange Api V2 3 Notification Structure
  property_count: 6
  slug: stackexchange-api-v2-3-notification-structure
- name: Stack Exchange Api V2 3 Post Structure
  property_count: 10
  slug: stackexchange-api-v2-3-post-structure
- name: Stack Exchange Api V2 3 Privilege Item Structure
  property_count: 3
  slug: stackexchange-api-v2-3-privilege-item-structure
- name: Stack Exchange Api V2 3 Question Structure
  property_count: 24
  slug: stackexchange-api-v2-3-question-structure
- name: Stack Exchange Api V2 3 Reputation Change Structure
  property_count: 6
  slug: stackexchange-api-v2-3-reputation-change-structure
- name: Stack Exchange Api V2 3 Revision Structure
  property_count: 16
  slug: stackexchange-api-v2-3-revision-structure
- name: Stack Exchange Api V2 3 Shallow User Structure
  property_count: 7
  slug: stackexchange-api-v2-3-shallow-user-structure
- name: Stack Exchange Api V2 3 Site Structure
  property_count: 13
  slug: stackexchange-api-v2-3-site-structure
- name: Stack Exchange Api V2 3 Suggested Edit Structure
  property_count: 11
  slug: stackexchange-api-v2-3-suggested-edit-structure
- name: Stack Exchange Api V2 3 Tag Score Structure
  property_count: 3
  slug: stackexchange-api-v2-3-tag-score-structure
- name: Stack Exchange Api V2 3 Tag Structure
  property_count: 7
  slug: stackexchange-api-v2-3-tag-structure
- name: Stack Exchange Api V2 3 Tag Synonym Structure
  property_count: 5
  slug: stackexchange-api-v2-3-tag-synonym-structure
- name: Stack Exchange Api V2 3 User Structure
  property_count: 25
  slug: stackexchange-api-v2-3-user-structure
jsonld:
- class_count: 22
  name: Stackexchange Api V2 3 Context
  property_count: 134
  slug: stackexchange-api-v2-3-context
- class_count: 32
  name: Stackexchange Context
  property_count: 4
  slug: stackexchange-context
layout: provider
modified: '2026-05-29'
name: Stack Exchange
nav: Providers
network: true
overview: 'Stack Exchange publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Access Tokens API, Answers API, Badges API, and 36 more. Tagged areas include Q&A, Developer Community, Knowledge Graph, Stack Overflow, and Stack Exchange.


  The Stack Exchange catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Stack Exchange''s developer surface includes sandbox, signup flow, authentication, documentation, engineering blog, tooling, and 47 more developer resources.'
plans:
- name: Stack Exchange Plans Pricing
  plan_count: 3
  slug: stackexchange-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 6
  name: Stack Exchange Rate Limits
  slug: stackexchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stack Exchange — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: stackexchange-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Stack Exchange API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 5
  slug: stackexchange-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Stack Exchange API Rules
  rule_count: 48
  severity_counts:
    error: 16
    hint: 0
    info: 8
    warn: 24
  slug: stackexchange-spectral-rules
scopes:
- name: Stack Exchange Scopes
  scope_count: 4
  slug: stackexchange-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 15.1
      score: 36.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.18
  coverage:
    artifact_dirs: 42
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 55.8
    developer_ergonomics: 63.3
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 17
      marker_coverage: 43.6
      total: 39
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stackexchange/stackexchange-2026-06-20T194445.png
security:
- kind: authentication
  name: Stack Exchange Authentication
  slug: stackexchange-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Stack Exchange Domain Security
  slug: stackexchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stackexchange
tags:
- Q&A
- Developer Community
- Knowledge Graph
- Stack Overflow
- Stack Exchange
- Reputation
- Tags
- Community
- MCP
- AI Grounding
website: https://stackexchange.com/
---
