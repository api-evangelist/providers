---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 3
  name: digitalpublic-com Agentic Access
  operation_count: 115
  slug: digitalpublic-com-agentic-access
  summary_line: 115 operations · 94 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The AEO API from digitalpublic-com — 2 operation(s) for aeo.
  name: digitalpublic-com AEO API
  phrasing_intents:
  - id: postApiAeoAgentQuery
    intent: Search AI search visibility
    question: How visible is my site in AI search?
  - id: postApiAeoAgentMutate
    intent: Configure AEO and prompts
    question: How do I change my AEO configuration?
  phrasing_ops: 2
  slug: digitalpublic-com-aeo-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Agent API from digitalpublic-com — 4 operation(s) for agent.
  name: digitalpublic-com Agent API
  phrasing_intents:
  - id: postApiAgentKnowledgeReviewAgentQuery
    intent: Review project knowledge with an agent
    question: Can an agent review knowledge within my project and vault?
  - id: postApiAgentKnowledgeReviewAgentMutate
    intent: Record human-attested knowledge decisions
    question: How do I record a knowledge decision an agent made?
  - id: postApiAgentKnowledgeClarificationsAgentQuery
    intent: Read private knowledge clarifications
    question: Where are private knowledge clarifications for participants?
  - id: postApiAgentKnowledgeClarificationsAgentMutate
    intent: Discuss private knowledge with a participant
    question: Can an agent discuss knowledge privately with a participant?
  phrasing_ops: 4
  slug: digitalpublic-com-agent-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Analytics API from digitalpublic-com — 2 operation(s) for analytics.
  name: digitalpublic-com Analytics API
  phrasing_intents:
  - id: postApiAnalyticsAgentQuery
    intent: Query Google Analytics 4 data
    question: How do I pull GA4 metrics and audiences for a linked property?
  - id: postApiAnalyticsAgentMutate
    intent: Link or change GA4 settings
    question: Can my agent link a Google Ads account to the project's GA4 property?
  phrasing_ops: 2
  slug: digitalpublic-com-analytics-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Apify API from digitalpublic-com — 2 operation(s) for apify.
  name: digitalpublic-com Apify API
  phrasing_intents:
  - id: postApiApifyAgentQuery
    intent: Query Apify actors and usage
    question: How do I see which Apify actors are available and how much each project uses?
  - id: postApiApifyAgentMutate
    intent: Request an Apify run
    question: How do I trigger an Apify actor run through the agent?
  phrasing_ops: 2
  slug: digitalpublic-com-apify-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Blog API from digitalpublic-com — 2 operation(s) for blog.
  name: digitalpublic-com Blog API
  phrasing_intents:
  - id: postApiBlogAgentQuery
    intent: Read the native blog
    question: How do I read the Markdown blog articles on my site?
  - id: postApiBlogAgentMutate
    intent: Create, publish or archive blog articles
    question: How do I write a blog post as Markdown through an agent?
  phrasing_ops: 2
  slug: digitalpublic-com-blog-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The ChatGPT Ads API from digitalpublic-com — 2 operation(s) for chatgpt ads.
  name: digitalpublic-com ChatGPT Ads API
  phrasing_intents:
  - id: postApiChatgptAdsAgentQuery
    intent: Query project-scoped ChatGPT Ads
    question: How do I read the OpenAI Ads account tied to my project?
  - id: postApiChatgptAdsAgentMutate
    intent: Prepare or mutate project-scoped ChatGPT Ads
    question: How do I create a new ChatGPT Ads resource for my project?
  phrasing_ops: 2
  slug: digitalpublic-com-chatgpt-ads-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Codex API from digitalpublic-com — 2 operation(s) for codex.
  name: digitalpublic-com Codex API
  phrasing_intents:
  - id: postApiCodexAgentQuery
    intent: Query the Codex execution host
    question: Which native automations are bound to my Codex host?
  - id: postApiCodexAgentMutate
    intent: Reconcile native Codex automations
    question: How do I reconcile native automations for my Codex host?
  phrasing_ops: 2
  slug: digitalpublic-com-codex-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Comments API from digitalpublic-com — 1 operation(s) for comments.
  name: digitalpublic-com Comments API
  phrasing_intents:
  - id: postApiCommentsAgentQuery
    intent: Read and write project comments
    question: Can an agent leave a comment on a project?
  phrasing_ops: 1
  slug: digitalpublic-com-comments-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Communications API from digitalpublic-com — 1 operation(s) for communications.
  name: digitalpublic-com Communications API
  phrasing_intents:
  - id: postApiAgentCommunications
    intent: Route a communication to a client or distributor
    question: How does an agent send a message to a verified client?
  phrasing_ops: 1
  slug: digitalpublic-com-communications-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Creatives API from digitalpublic-com — 11 operation(s) for creatives.
  name: digitalpublic-com Creatives API
  phrasing_intents:
  - id: getApiCreatives
    intent: List stored creative files
    question: Which images and videos have I already uploaded to a project?
  - id: postApiCreativesUpload
    intent: Upload an image or video creative
    question: How do I upload a JPG or MP4 file as a campaign creative?
  - id: postApiCreativesUploads
    intent: Prepare a temporary upload for a large creative
    question: How do I upload a video larger than 200 MB?
  - id: putApiCreativesUploadsBinary
    intent: Stream bytes to a temporary creative upload
    question: How do I send the bytes of a large creative file to a temporary upload?
  - id: getApiCreativesUploadsByUploadId
    intent: Check a temporary creative upload's progress
    question: How far along is my temporary creative upload?
  - id: postApiCreativesUploadsByUploadIdConfirm
    intent: Confirm a temporary creative upload
    question: How do I turn a temporary creative upload into a stored creative?
  - id: postApiCreativesUploadsByUploadIdRevoke
    intent: Cancel a pending creative upload
    question: How do I cancel a creative upload I no longer need?
  - id: postApiCreativesGenerate
    intent: Queue an AI image generation
    question: How do I generate an image with AI from a prompt?
  phrasing_ops: 11
  slug: digitalpublic-com-creatives-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The CRM API from digitalpublic-com — 2 operation(s) for crm.
  name: digitalpublic-com CRM API
  phrasing_intents:
  - id: postApiCrmAgentQuery
    intent: Read CRM leads and pipeline data
    question: How do I see the sales pipeline and lead interactions for a project?
  - id: postApiCrmAgentMutate
    intent: Manage CRM leads and interactions
    question: How do I create a new lead or progress an existing one through the sales pipeline?
  phrasing_ops: 2
  slug: digitalpublic-com-crm-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Discovery API from digitalpublic-com — 5 operation(s) for discovery.
  name: digitalpublic-com Discovery API
  phrasing_intents:
  - id: getApiMcp
    intent: Check the MCP event stream status
    question: Is the MCP event stream up right now?
  - id: postApiAgentDiscover
    intent: Discover a project's capabilities
    question: What tools and endpoints does a project expose?
  - id: getApiAgentProjects
    intent: List projects I can access
    question: Which projects can my agent token reach?
  - id: postApiAgentProjects
    intent: List accessible projects (POST)
    question: Is there a POST version of the accessible projects list?
  - id: getApiAgentOnboardingStatus
    intent: Check onboarding and entitlement status
    question: What plan is my agent on and when does it expire?
  - id: postApiAgentOnboardingDiagnosticCompleted
    intent: Record first diagnostic completion
    question: How do I confirm the first diagnostic was delivered?
  phrasing_ops: 6
  slug: digitalpublic-com-discovery-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Evidence API from digitalpublic-com — 1 operation(s) for evidence.
  name: digitalpublic-com Evidence API
  phrasing_intents:
  - id: postApiEvidenceAgentQuery
    intent: Read public and GitHub evidence
    question: Is there public evidence for a domain or GitHub issue?
  phrasing_ops: 1
  slug: digitalpublic-com-evidence-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Google Ads API from digitalpublic-com — 2 operation(s) for google ads.
  name: digitalpublic-com Google Ads API
  phrasing_intents:
  - id: postApiGoogleAdsAgentQuery
    intent: Query Google Ads metrics
    question: How do I pull Google Ads performance metrics for my linked account?
  - id: postApiGoogleAdsAgentMutate
    intent: Create, update or remove Google Ads changes
    question: How do I create a new ad or change an existing one through the agent?
  phrasing_ops: 2
  slug: digitalpublic-com-google-ads-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Google Business Profile API from digitalpublic-com — 2 operation(s) for google business profile.
  name: digitalpublic-com Google Business Profile API
  phrasing_intents:
  - id: postApiGoogleBusinessAgentQuery
    intent: Read Google Business Profile data
    question: Is my Google Business Profile connected and what locations does it have?
  - id: postApiGoogleBusinessAgentMutate
    intent: Prepare changes to a Google Business Profile
    question: How do I change my Google Business Profile details before a human approves them?
  phrasing_ops: 2
  slug: digitalpublic-com-google-business-profile-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Google Tag Manager API from digitalpublic-com — 2 operation(s) for google tag manager.
  name: digitalpublic-com Google Tag Manager API
  phrasing_intents:
  - id: postApiGoogleTagManagerAgentQuery
    intent: Query a project's Google Tag Manager container
    question: How do I audit the tags and triggers in a project's Google Tag Manager container?
  - id: postApiGoogleTagManagerAgentMutate
    intent: Link or change a project's Google Tag Manager container
    question: How do I link an existing Google Tag Manager container to a project?
  phrasing_ops: 2
  slug: digitalpublic-com-google-tag-manager-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Governance API from digitalpublic-com — 8 operation(s) for governance.
  name: digitalpublic-com Governance API
  phrasing_intents:
  - id: getApiAgentApprovals
    intent: List mutation proposals awaiting review
    question: Which agent mutation proposals are waiting for human review?
  - id: getApiAgentApprovalsByMutationId
    intent: Get one pending mutation proposal
    question: What does a specific pending mutation proposal contain?
  - id: postApiAgentApprovalsByMutationIdDecision
    intent: Approve or reject a pending mutation
    question: How do I approve a pending mutation proposal?
  - id: postApiAgentApprovalsByMutationIdPolicyProposal
    intent: Propose a 30-day approval policy
    question: Can I create a 30-day policy for a low-risk mutation?
  - id: getApiAgentApprovalGroupsByGroupId
    intent: Review a group of pending mutations
    question: Can I review a group of mutations together?
  - id: postApiAgentApprovalGroupsByGroupIdDecision
    intent: Approve a group of mutations
    question: How do I approve a group of mutations together?
  - id: getApiAgentApprovalPolicies
    intent: List granular approval policies
    question: Which granular approval policies are in place?
  - id: deleteApiAgentApprovalPoliciesById
    intent: Revoke an approval policy
    question: How do I revoke an approval policy?
  phrasing_ops: 8
  slug: digitalpublic-com-governance-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Knowledge API from digitalpublic-com — 6 operation(s) for knowledge.
  name: digitalpublic-com Knowledge API
  phrasing_intents:
  - id: postApiKnowledgeAgentQuery
    intent: Search a project's knowledge vault
    question: How do I search the knowledge vaults a project has access to?
  - id: postApiKnowledgeAgentMutate
    intent: Contribute to a project's knowledge vault
    question: Can an agent add immutable diaries to a project's knowledge vault?
  - id: postApiKnowledgeMaintenanceAgentQuery
    intent: Read assigned vault maintenance context
    question: What maintenance instructions are assigned to my vault?
  - id: postApiKnowledgeMaintenanceAgentMutate
    intent: Execute fenced vault maintenance
    question: How do I claim and complete a vault maintenance evaluation run?
  - id: postApiKnowledgeContributionsAgentQuery
    intent: Read human contribution intake for review
    question: How do I read human contributions waiting for review?
  - id: postApiKnowledgeContributionsAgentMutate
    intent: Register a human contribution
    question: Can an agent register a human contribution that needs personal confirmation?
  phrasing_ops: 6
  slug: digitalpublic-com-knowledge-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Landing Pages API from digitalpublic-com — 6 operation(s) for landing pages.
  name: digitalpublic-com Landing Pages API
  phrasing_intents:
  - id: postApiLandingPagesHtmlImportsUploads
    intent: Prepare an HTML or ZIP upload for a landing page
    question: How do I upload raw HTML or a ZIP file for a landing page before importing it?
  - id: putApiLandingPagesHtmlImportsUploadsBinary
    intent: Transfer raw HTML or ZIP bytes to an upload
    question: How do I transfer the actual HTML or ZIP file to the upload I prepared?
  - id: postApiLandingPagesHtmlImports
    intent: Import an HTML document into a landing page
    question: How do I import an HTML document into a landing page?
  - id: getApiLandingPagesHtmlImports
    intent: Read an imported HTML document for editing
    question: Can I read an imported HTML document back to edit it?
  - id: postApiLandingPagesArtifactsUploads
    intent: Prepare a site artifact upload
    question: How do I upload a large text file like llms.txt to my site without sending it over MCP?
  - id: putApiLandingPagesArtifactsUploadsBinary
    intent: Transfer raw artifact bytes to an upload
    question: How do I transfer the actual text artifact bytes to the upload I prepared?
  - id: getApiLandingPagesPublications
    intent: List proposed and published site versions
    question: What changes are waiting on approval across my site versions?
  - id: postApiLandingPagesPublications
    intent: Submit a publication for editorial review
    question: How do I submit a frozen release for editorial review?
  phrasing_ops: 8
  slug: digitalpublic-com-landing-pages-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The LandingPages API from digitalpublic-com — 3 operation(s) for landingpages.
  name: digitalpublic-com Landing Pages API
  phrasing_intents:
  - id: postApiLandingPagesAgentQuery
    intent: Read native landing pages data
    question: Where can I read the block-based content of a native landing page?
  - id: getApiLandingPagesReleasesByReleaseIdExport
    intent: Export an immutable landing page release
    question: Can I download a frozen ZIP of a landing page release?
  - id: postApiLandingPagesAgentMutate
    intent: Create or edit native landing pages
    question: How do I create a landing page with block content?
  phrasing_ops: 3
  slug: digitalpublic-com-landingpages-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The LinkedIn Ads API from digitalpublic-com — 2 operation(s) for linkedin ads.
  name: digitalpublic-com LinkedIn Ads API
  phrasing_intents:
  - id: postApiLinkedinAdsAgentQuery
    intent: Query LinkedIn Ads data and diagnostics
    question: How do I pull LinkedIn ad account data and diagnostics for my agent?
  - id: postApiLinkedinAdsAgentMutate
    intent: Run LinkedIn Ads actions through the agent
    question: Can my agent create or edit LinkedIn campaigns for me?
  phrasing_ops: 2
  slug: digitalpublic-com-linkedin-ads-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Mailings API from digitalpublic-com — 2 operation(s) for mailings.
  name: digitalpublic-com Mailings API
  phrasing_intents:
  - id: postApiMailingsAgentQuery
    intent: Read mailing campaigns and metrics
    question: What are my mailing campaigns and their metrics?
  - id: postApiMailingsAgentMutate
    intent: Create, design and send mailing campaigns
    question: How do I create a newsletter campaign backed by Brevo?
  phrasing_ops: 2
  slug: digitalpublic-com-mailings-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Meta Ads API from digitalpublic-com — 2 operation(s) for meta ads.
  name: digitalpublic-com Meta Ads API
  phrasing_intents:
  - id: postApiMetaAdsAgentQuery
    intent: Get Meta Ads data for a project
    question: Is my Meta Ads account connected and what campaigns exist?
  - id: postApiMetaAdsAgentMutate
    intent: Create or maintain Meta Ads campaigns
    question: How do I create a Meta Ads campaign through DigitalPublic?
  phrasing_ops: 2
  slug: digitalpublic-com-meta-ads-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Orchestrator API from digitalpublic-com — 2 operation(s) for orchestrator.
  name: digitalpublic-com Orchestrator API
  phrasing_intents:
  - id: postApiOrchestratorAgentQuery
    intent: Query the agent orchestrator host
    question: Which automations are bound to my agent identity?
  - id: postApiOrchestratorAgentMutate
    intent: Reconcile native orchestrator workloads
    question: How do I send a heartbeat and observed task IDs to the orchestrator?
  phrasing_ops: 2
  slug: digitalpublic-com-orchestrator-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Outbound Crawl API from digitalpublic-com — 2 operation(s) for outbound crawl.
  name: digitalpublic-com Outbound Crawl API
  phrasing_intents:
  - id: postApiOutboundCrawlAgentQuery
    intent: Query an outbound crawl
    question: Can my agent ask the outbound crawl for policy and observations?
  - id: postApiOutboundCrawlAgentMutate
    intent: Configure outbound crawl restrictions
    question: How do I restrict what an outbound crawl can fetch?
  phrasing_ops: 2
  slug: digitalpublic-com-outbound-crawl-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Platform Operations API from digitalpublic-com — 1 operation(s) for platform operations.
  name: digitalpublic-com Platform Operations API
  phrasing_intents:
  - id: postApiPlatformOperationsAgentQuery
    intent: Read persistent background operations
    question: What background operations has a domain tool created for my project?
  phrasing_ops: 1
  slug: digitalpublic-com-platform-operations-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Portfolio API from digitalpublic-com — 1 operation(s) for portfolio.
  name: digitalpublic-com Portfolio API
  phrasing_intents:
  - id: postApiPortfolioAgentQuery
    intent: Get pending work across all projects
    question: What work is waiting across every project in my portfolio?
  phrasing_ops: 1
  slug: digitalpublic-com-portfolio-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Process Designer API from digitalpublic-com — 1 operation(s) for process designer.
  name: digitalpublic-com Process Designer API
  phrasing_intents:
  - id: postApiAgentProcessDesigner
    intent: Design and publish a project workflow
    question: How do I design a graph workflow for a project?
  phrasing_ops: 1
  slug: digitalpublic-com-process-designer-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Processes API from digitalpublic-com — 1 operation(s) for processes.
  name: digitalpublic-com Processes API
  phrasing_intents:
  - id: postApiAgentProcesses
    intent: Queue verifiable process work
    question: How does an agent claim and submit nodes in a project workflow?
  phrasing_ops: 1
  slug: digitalpublic-com-processes-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Product feedback API from digitalpublic-com — 2 operation(s) for product feedback.
  name: digitalpublic-com Product feedback API
  phrasing_intents:
  - id: postApiAgentProductFeedbackAgentQuery
    intent: Read the product feedback queue
    question: What product feedback signals are waiting in the global queue?
  - id: postApiAgentProductFeedbackAgentMutate
    intent: Operate the product feedback queue
    question: How do I triage or resolve a product feedback signal?
  phrasing_ops: 2
  slug: digitalpublic-com-product-feedback-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Products API from digitalpublic-com — 1 operation(s) for products.
  name: digitalpublic-com Products API
  phrasing_intents:
  - id: postApiAgentProducts
    intent: Read or manage the product catalog
    question: How do I read the software product catalog?
  phrasing_ops: 1
  slug: digitalpublic-com-products-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Project API from digitalpublic-com — 1 operation(s) for project.
  name: digitalpublic-com Project API
  phrasing_intents:
  - id: postApiProjectsAgentQuery
    intent: Get project metadata and draft emails
    question: What project is my API key linked to?
  phrasing_ops: 1
  slug: digitalpublic-com-project-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Project Worker API from digitalpublic-com — 2 operation(s) for project worker.
  name: digitalpublic-com Project Worker API
  phrasing_intents:
  - id: postApiProjectWorkerAgentQuery
    intent: Read a project worker's fenced context
    question: What work is attached to the dispatch signed to my host?
  - id: postApiProjectWorkerAgentMutate
    intent: Run a project worker dispatch
    question: How do I claim, complete or fail a dispatch assigned to my host?
  phrasing_ops: 2
  slug: digitalpublic-com-project-worker-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The ProjectGroups API from digitalpublic-com — 2 operation(s) for projectgroups.
  name: digitalpublic-com Project Groups API
  phrasing_intents:
  - id: postApiProjectGroupsAgentQuery
    intent: Get project-group context and metrics
    question: Which project groups can my agent query?
  - id: postApiProjectGroupsAgentMutate
    intent: Refresh project-group metrics
    question: How do I refresh normalized snapshots for several projects?
  phrasing_ops: 2
  slug: digitalpublic-com-projectgroups-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Reports API from digitalpublic-com — 5 operation(s) for reports.
  name: digitalpublic-com Reports API
  phrasing_intents:
  - id: postApiReportsAgentQuery
    intent: Query structured reports and report artifacts
    question: Can my agent read the report schema and validation rules for a project?
  - id: postApiReportsAgentMutate
    intent: Create or update structured reports
    question: How do I generate a new structured report for a project?
  - id: postApiReportsUpload
    intent: Upload an external report file
    question: How do I upload a report my agency produced outside the agent?
  - id: postApiReportsOmitSendByReportId
    intent: Stop emailing a generated report
    question: How do I stop a generated report from being emailed?
  - id: getApiReportsFileByReportId
    intent: Download a report's PDF or file
    question: Can I download the current PDF of a report?
  phrasing_ops: 5
  slug: digitalpublic-com-reports-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Research Data API from digitalpublic-com — 3 operation(s) for research data.
  name: digitalpublic-com Research Data API
  phrasing_intents:
  - id: postApiResearchDataAgentQuery
    intent: Query the research data agent
    question: How do I read companies, contacts and collections from a research project?
  - id: postApiResearchDataImport
    intent: Preview a research workbook
    question: How do I preview a historical research workbook before importing it?
  - id: postApiResearchDataAgentMutate
    intent: Import research data or promote records
    question: How do I import research data from a workbook into a project?
  phrasing_ops: 3
  slug: digitalpublic-com-research-data-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Scheduled tasks API from digitalpublic-com — 1 operation(s) for scheduled tasks.
  name: digitalpublic-com Scheduled tasks API
  phrasing_intents:
  - id: postApiAgentTaskSupervision
    intent: Review completed scheduled tasks
    question: How do I mark scheduled task messages as reviewed?
  phrasing_ops: 1
  slug: digitalpublic-com-scheduled-tasks-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Scheduling API from digitalpublic-com — 1 operation(s) for scheduling.
  name: digitalpublic-com Scheduling API
  phrasing_intents:
  - id: postApiAgentSchedule
    intent: Schedule a task for an external agent
    question: How do I schedule a task for an external agent to run?
  phrasing_ops: 1
  slug: digitalpublic-com-scheduling-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Search Console API from digitalpublic-com — 2 operation(s) for search console.
  name: digitalpublic-com Search Console API
  phrasing_intents:
  - id: postApiSearchConsoleAgentQuery
    intent: Get Search Console performance data
    question: How has my site performed in Google Search Console this month?
  - id: postApiSearchConsoleAgentMutate
    intent: Link or mutate Search Console property
    question: How do I link my project's site to Search Console?
  phrasing_ops: 2
  slug: digitalpublic-com-search-console-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The SEO API from digitalpublic-com — 1 operation(s) for seo.
  name: digitalpublic-com SEO API
  phrasing_intents:
  - id: postApiSeoToolsAgentQuery
    intent: Run an SEO tool on the project's domain
    question: How do I get SEO metrics for the domain configured in my project?
  phrasing_ops: 1
  slug: digitalpublic-com-seo-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Social Organic API from digitalpublic-com — 3 operation(s) for social organic.
  name: digitalpublic-com Social Organic API
  phrasing_intents:
  - id: postApiSocialAgentQuery
    intent: Read organic social account data
    question: How do I read the organic X posts and engagement for a project?
  - id: postApiSocialAgentMutate
    intent: Queue or execute organic social actions
    question: How do I queue an organic X post or like through DigitalPublic?
  - id: postApiSocialAutomationAgent
    intent: Prepare social drafts for X, LinkedIn and Facebook
    question: How do I draft a social post for a Facebook Page or LinkedIn organization?
  phrasing_ops: 3
  slug: digitalpublic-com-social-organic-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Web Editorial API from digitalpublic-com — 1 operation(s) for web editorial.
  name: digitalpublic-com Web Editorial API
  phrasing_intents:
  - id: postApiWebEditorialAgent
    intent: Prepare web drafts for WordPress or a repo
    question: How do I create a web draft for a WordPress site?
  phrasing_ops: 1
  slug: digitalpublic-com-web-editorial-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The WordPress API from digitalpublic-com — 2 operation(s) for wordpress.
  name: digitalpublic-com Word Press API
  phrasing_intents:
  - id: postApiWordpressSeoAgentQuery
    intent: Read WordPress page and menu data
    question: How do I read the editable content of a WordPress page through the SEO agent?
  - id: postApiWordpressSeoAgentMutate
    intent: Publish or edit WordPress pages
    question: How do I publish a WordPress page through the SEO agent?
  phrasing_ops: 2
  slug: digitalpublic-com-wordpress-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Capabilities API from digitalpublic-com, for capabilities.
  name: digitalpublic-com Capabilities API
  phrasing_intents:
  - id: getCapabilityMatrix
    intent: Get the capability matrix
    question: Which read, preparation, write and approval capabilities does DigitalPublic offer?
  phrasing_ops: 1
  slug: digitalpublic-com-capabilities-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Catalog API from digitalpublic-com, for catalog.
  name: digitalpublic-com Catalog API
  phrasing_intents:
  - id: getCommercialCatalog
    intent: Get the EUR/USD commercial catalog
    question: What plans and connection requirements does DigitalPublic offer?
  phrasing_ops: 1
  slug: digitalpublic-com-catalog-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Catalog Validation API from digitalpublic-com, for catalog validation.
  name: digitalpublic-com Catalog Validation API
  phrasing_intents:
  - id: validateCommercialCatalogPricing
    intent: Check that catalog plan prices match Stripe
    question: Do the public catalog prices for my plans still match my active Stripe prices?
  phrasing_ops: 1
  slug: digitalpublic-com-catalog-validation-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Checkout Intents API from digitalpublic-com, for checkout intents.
  name: digitalpublic-com Checkout Intents API
  phrasing_intents:
  - id: startCommercialCheckout
    intent: Start a paid enrollment or Enterprise proposal
    question: How do I start a paid enrollment for my company?
  - id: getCommercialCheckoutStatus
    intent: Check a paid enrollment checkout status
    question: Has my paid enrollment checkout been claimed yet?
  - id: claimLegacyCommercialAgentCredential
    intent: Claim a legacy paid checkout intent
    question: How do I claim a still-valid historical paid checkout intent?
  phrasing_ops: 3
  slug: digitalpublic-com-checkout-intents-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Company API from digitalpublic-com, for company.
  name: digitalpublic-com Company API
  phrasing_intents:
  - id: getCompanyProfile
    intent: Get the company's verified legal identity
    question: What is the verified legal name and contact details of the company?
  phrasing_ops: 1
  slug: digitalpublic-com-company-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Fit Assessments API from digitalpublic-com, for fit assessments.
  name: digitalpublic-com Fit Assessments API
  phrasing_intents:
  - id: assessCommercialFit
    intent: Recommend a plan for a commercial fit assessment
    question: Which plan does a commercial fit assessment recommend?
  phrasing_ops: 1
  slug: digitalpublic-com-fit-assessments-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Projects API from digitalpublic-com, for projects.
  name: digitalpublic-com Projects API
  phrasing_intents:
  - id: listProjectApiKeys
    intent: List a project's API keys
    question: Which API keys exist for my project?
  - id: createProjectApiKey
    intent: Create a project API key
    question: How do I issue a new write key for a project?
  - id: revokeProjectApiKey
    intent: Revoke a project API key
    question: How do I revoke a leaked project API key?
  phrasing_ops: 3
  slug: digitalpublic-com-projects-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Readiness API from digitalpublic-com, for readiness.
  name: digitalpublic-com Readiness API
  phrasing_intents:
  - id: getCommercialReadiness
    intent: Check checkout and onboarding availability
    question: Is the checkout available in my region right now?
  phrasing_ops: 1
  slug: digitalpublic-com-readiness-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Roi API from digitalpublic-com, for roi.
  name: digitalpublic-com Roi API
  phrasing_intents:
  - id: estimateTimeValueRoi
    intent: Calculate time value and break-even hours for a plan
    question: How many hours would a given plan save me each month?
  phrasing_ops: 1
  slug: digitalpublic-com-roi-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Status API from digitalpublic-com, for status.
  name: digitalpublic-com Status API
  phrasing_intents:
  - id: getServiceStatus
    intent: Check the service status
    question: Is the service up right now?
  phrasing_ops: 1
  slug: digitalpublic-com-status-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Trials API from digitalpublic-com, for trials.
  name: digitalpublic-com Trials API
  phrasing_intents:
  - id: startLiveTrial
    intent: Start a 14-day live-data trial
    question: How do I start a real-data trial without a card?
  - id: getLiveTrialStatus
    intent: Check a live-trial's state
    question: Is my live trial ready to use?
  - id: upgradeLiveTrial
    intent: Upgrade a live trial to a paid plan
    question: How do I upgrade my live trial to a paid plan?
  phrasing_ops: 3
  slug: digitalpublic-com-trials-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Trust API from digitalpublic-com, for trust.
  name: digitalpublic-com Trust API
  phrasing_intents:
  - id: getTrustProfile
    intent: Read the security and data handling profile
    question: What does DigitalPublic say about its data handling and provider verification?
  phrasing_ops: 1
  slug: digitalpublic-com-trust-api
- baseURL: https://platform.digitalpublic.com/api/commercial
  baseurl_source: declared
  description: The Use Cases API from digitalpublic-com, for use cases.
  name: digitalpublic-com Use Cases API
  phrasing_intents:
  - id: listUseCases
    intent: List illustrative use cases
    question: What use cases are available for DigitalPublic?
  phrasing_ops: 1
  slug: digitalpublic-com-use-cases-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Connections API from digitalpublic-com, for connections.
  name: digitalpublic-com Connections API
  phrasing_intents:
  - id: postApiConnectionsAgentQuery
    intent: Discover provider connections
    question: Which provider connections are available to my agent?
  - id: postApiConnectionsAgentMutate
    intent: Start and supervise provider connections
    question: Can my agent start onboarding a provider connection?
  phrasing_ops: 2
  slug: digitalpublic-com-connections-api
- baseURL: https://platform.digitalpublic.com
  baseurl_source: declared
  description: The Navigator API from digitalpublic-com, for navigator.
  name: digitalpublic-com Navigator API
  phrasing_intents:
  - id: postApiAgentNavigator
    intent: Ask Navigator or report a product signal
    question: How do I ask Navigator a question about my project?
  - id: postApiAgentNavigatorHistoryAgentQuery
    intent: List Navigator query history
    question: What did Navigator queries look like in the past?
  - id: postApiAgentNavigatorHistoryAgentMutate
    intent: Record a Navigator history decision
    question: How do I mark a Navigator query as reviewed?
  phrasing_ops: 3
  slug: digitalpublic-com-navigator-api
artifact_total: 68
common:
- group: other
  href: https://artifacts.apis.io/digitalpublic-com/capabilities/digitalpublic-com-capability-edges.yml
  title: digitalpublic-com Business Capability Map
  type: CapabilityMap
  url: capabilities/digitalpublic-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/digitalpublic-com/mcp/digitalpublic-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/digitalpublic-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/digitalpublic-com/agentic-access/digitalpublic-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/digitalpublic-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/digitalpublic-com/plans/digitalpublic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digitalpublic-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/digitalpublic-com/rules/digitalpublic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/digitalpublic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/digitalpublic-com/json-ld/digitalpublic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/digitalpublic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/digitalpublic-com/vocabulary/digitalpublic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/digitalpublic-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/digitalpublic-com/data-model/digitalpublic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digitalpublic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/digitalpublic-com/conventions/digitalpublic-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/digitalpublic-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/digitalpublic-com/conventions/digitalpublic-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digitalpublic-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/digitalpublic-com/authentication/digitalpublic-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digitalpublic-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/digitalpublic-com/errors/digitalpublic-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digitalpublic-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digitalpublic-com/conformance/digitalpublic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digitalpublic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/digitalpublic-com/llms/digitalpublic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digitalpublic-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/digitalpublic-com/well-known/digitalpublic-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/digitalpublic-com-security.txt
- group: agent
  href: https://artifacts.apis.io/digitalpublic-com/well-known/digitalpublic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digitalpublic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/digitalpublic-com/hosts/digitalpublic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digitalpublic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/digitalpublic-com/vendors/digitalpublic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digitalpublic-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://digitalpublic.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.digitalpublic.com/
- group: auth
  title: ''
  type: Security
  url: https://digitalpublic.com/security
- group: auth
  href: https://artifacts.apis.io/digitalpublic-com/security/digitalpublic-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/digitalpublic-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/digitalpublic-com/security/digitalpublic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitalpublic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://digitalpublic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://digitalpublic.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://digitalpublic.com/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://platform.digitalpublic.com/api/commercial/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://digitalpublic.com/trial
- group: operate
  title: ''
  type: Support
  url: https://digitalpublic.com/contacto
- group: company
  title: ''
  type: Blog
  url: https://digitalpublic.com/use-cases
- group: commercial
  title: ''
  type: Pricing
  url: https://digitalpublic.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://digitalpublic.com/subscribe
- group: commercial
  title: ''
  type: TermsOfService
  url: https://digitalpublic.com/terminos-servicio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://digitalpublic.com/politica-privacidad
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/digitalpublic/workspace
- group: commercial
  href: https://artifacts.apis.io/digitalpublic-com/terms/digitalpublic-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digitalpublic-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digitalpublic-com/privacy/digitalpublic-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digitalpublic-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/digitalpublic-com/ai-preferences/digitalpublic-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/digitalpublic-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/digitalpublic-com/data-license/digitalpublic-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digitalpublic-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://digitalpublic.com/openapi.json
  - status: 401
    url: https://platform.digitalpublic.com/mcp
  - status: 200
    url: https://digitalpublic.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: DigitalPublic.com is a technology company focused on providing public data APIs that enable developers to access a wide range of civic, demographic, and governmental information. Their platform aggregates data from multiple public sources, standardizes it, and offers it through RESTful endpoints, supporting use cases such as research, analytics, and application development. The company emphasizes transparency, open data principles, and easy integration for developers building public sector solutions.
finops:
- has_sources: true
  method: derived
  name: digitalpublic-com Finops
  primary_unit: seat
  service_category: ''
  slug: digitalpublic-com-finops
  template: false
image: https://digitalpublic.com/social/digitalpublic-og-es-v3.png
json_schemas:
- name: AgentRequest
  property_count: 3
  slug: digitalpublic-com-agent-request
- name: AgentResponse
  property_count: 7
  slug: digitalpublic-com-agent-response
jsonld:
- class_count: 8
  name: Digitalpublic Com Context
  property_count: 43
  slug: digitalpublic-com-context
layout: provider
modified: '2026-10-30'
name: digitalpublic-com
nav: Providers
network: true
overview: 'digitalpublic-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including AEO API, Agent API, Analytics API, and 55 more. Tagged areas include Company, Data, Public, and Civic.


  The digitalpublic-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  digitalpublic-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: digitalpublic-com Plans Pricing
  plan_count: 4
  slug: digitalpublic-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: digitalpublic-com API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 1
  slug: digitalpublic-com-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.16
      facet: regulatory
      mean: 13.3
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.0
  coverage:
    artifact_dirs: 33
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 58.1
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 58
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/digitalpublic-com/digitalpublic-com-2026-11-03T130725.png
security:
- kind: authentication
  name: digitalpublic-com Authentication
  slug: digitalpublic-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: digitalpublic-com Domain Security
  slug: digitalpublic-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: digitalpublic-com Vulnerability Disclosure
  slug: digitalpublic-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: digitalpublic-com
tags:
- Company
- Data
- Public
- Civic
website: https://digitalpublic.com/
---
