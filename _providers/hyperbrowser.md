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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 11
  name: Hyperbrowser Agentic Access
  operation_count: 111
  slug: hyperbrowser-agentic-access
  summary_line: 111 operations · 56 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: 'Manage cloud Chromium browser sessions: create, list, inspect, update, and stop sessions; retrieve recording, video, and downloads URLs; and run manual CAPTCHA evaluation. Sessions expose a WebSocket '
  name: Hyperbrowser Sessions API
  phrasing_intents:
  - id: getApiSessions
    intent: List browser sessions
    question: Which browser sessions are currently active?
  phrasing_ops: 1
  slug: sessions-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: Create, list, fetch, and delete persistent browser profiles that retain cookies, local storage, and authenticated state across sessions.
  name: Hyperbrowser Profiles API
  phrasing_intents:
  - id: getApiProfiles
    intent: List saved browser profiles
    question: Which saved browser profiles do I have?
  phrasing_ops: 1
  slug: profiles-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: Single-page and batch scrape jobs returning HTML, Markdown, links, and screenshots with asynchronous status polling.
  name: Hyperbrowser Scrape API
  phrasing_intents:
  - id: postApiScrape
    intent: Start a single URL scrape
    question: How do I scrape one web page through Hyperbrowser?
  - id: getApiScrapeById
    intent: Get a single scrape job's result
    question: Did my single scrape job finish and what did it return?
  - id: getApiScrapeByIdStatus
    intent: Check a single scrape job's status
    question: Is my single scrape job done yet?
  - id: postApiScrapeBatch
    intent: Start a batch of URL scrapes
    question: Can I scrape many URLs in one batch?
  - id: getApiScrapeBatchById
    intent: Get a batch scrape job's results
    question: Did my batch of scrapes finish and what did each page return?
  - id: getApiScrapeBatchByIdStatus
    intent: Check a batch scrape job's status
    question: Is my batch of scrapes done yet?
  phrasing_ops: 6
  slug: scrape-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: Recursive crawl jobs across many pages with structured page-by-page results and status polling.
  name: Hyperbrowser Crawl API
  phrasing_intents:
  - id: postApiCrawl
    intent: Start a web crawl
    question: How do I crawl a website for its pages and links?
  - id: getApiCrawlById
    intent: Get a crawl's status and results
    question: Has my crawl finished, and what pages did it find?
  - id: getApiCrawlByIdStatus
    intent: Check a crawl's status
    question: Is my crawl still running?
  phrasing_ops: 3
  slug: crawl-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: Structured data extraction jobs that pull typed records from one or more pages using prompts and JSON schemas.
  name: Hyperbrowser Extract API
  phrasing_intents:
  - id: postApiExtract
    intent: Start a web data extraction job
    question: How do I pull structured data from a batch of URLs?
  - id: getApiExtractById
    intent: Get an extract job's status and results
    question: Has my extract job finished, and what did it return?
  - id: getApiExtractByIdStatus
    intent: Check an extract job's status
    question: Is my extract job still running or done?
  phrasing_ops: 3
  slug: extract-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: Upload and list custom Chrome extensions that can be attached to browser sessions for advanced automation, custom UI, or workflow tooling.
  name: Hyperbrowser Extensions API
  phrasing_intents:
  - id: postApiExtensionsAdd
    intent: Install a new extension
    question: How do I install a new browser extension from a file?
  - id: getApiExtensionsList
    intent: List installed extensions
    question: Which browser extensions are installed?
  phrasing_ops: 2
  slug: extensions-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: 'Stateless web utilities: fetch a single page, run a web search, or start a crawl. Includes `/x402` micropayment-gated variants of fetch and search for permissionless, pay-per-call usage.'
  name: Hyperbrowser Web API
  phrasing_intents:
  - id: postApiWebFetch
    intent: Fetch a web page and return it in a format
    question: How do I fetch a web page and get its content back as HTML or Markdown?
  - id: postApiWebSearch
    intent: Search the web and return results
    question: How do I perform a web search and get titles, URLs and descriptions back?
  - id: postApiWebCrawl
    intent: Start a web crawl job
    question: How do I start a crawl that follows links from a starting URL?
  - id: getApiWebCrawlById
    intent: Get the results of a web crawl job
    question: How do I retrieve the pages a web crawl job found?
  - id: getApiWebCrawlByIdStatus
    intent: Check a web crawl job's status
    question: Has my web crawl finished yet?
  phrasing_ops: 5
  slug: web-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The Profile API from Hyperbrowser — 2 operation(s) for profile.
  name: Hyperbrowser Profile API
  phrasing_intents:
  - id: postApiProfile
    intent: Create a profile
    question: How do I create a new user profile?
  - id: getApiProfileById
    intent: Get a profile
    question: How do I look up a profile by its ID?
  - id: deleteApiProfileById
    intent: Delete a profile
    question: How do I delete a user profile?
  phrasing_ops: 3
  slug: hyperbrowser-profile-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The Session API from Hyperbrowser — 8 operation(s) for session.
  name: Hyperbrowser Session API
  phrasing_intents:
  - id: postApiSession
    intent: Create a browser session
    question: How do I create a headless browser session with a proxy?
  - id: getApiSessionById
    intent: Get a browser session
    question: What settings does a particular session use?
  - id: putApiSessionByIdStop
    intent: Stop a browser session
    question: How do I shut down a browser session I no longer need?
  - id: putApiSessionByIdUpdate
    intent: Change settings on a running session
    question: How do I switch the browser profile on a running session?
  - id: postApiSessionByIdCaptchaEvaluate
    intent: Evaluate a CAPTCHA manually
    question: How do I manually solve a CAPTCHA that a running session hit?
  - id: getApiSessionByIdRecordingUrl
    intent: Get a session's recording URL
    question: Where is the session's video recording stored?
  - id: getApiSessionByIdVideoRecordingUrl
    intent: Get a session's video recording link
    question: Is there a playback link for what a session's browser did on screen?
  - id: getApiSessionByIdDownloadsUrl
    intent: Get a session's downloads URL
    question: Where are the files downloaded by a session stored?
  phrasing_ops: 14
  slug: hyperbrowser-session-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The Task API from Hyperbrowser — 20 operation(s) for task.
  name: Hyperbrowser Task API
  phrasing_intents:
  - id: postApiTaskHyperAgent
    intent: Start a HyperAgent task
    question: How do I kick off a HyperAgent task to browse and act for me?
  - id: getApiTaskHyperAgentById
    intent: Get a HyperAgent task's results
    question: What did my HyperAgent task actually do when it finished?
  - id: putApiTaskHyperAgentByIdStop
    intent: Stop a HyperAgent task
    question: How do I cancel a HyperAgent task that's still running?
  - id: getApiTaskHyperAgentByIdStatus
    intent: Check a HyperAgent task's status
    question: Is my HyperAgent task still running?
  - id: postApiTaskBrowserUse
    intent: Start a browser use task
    question: How do I have the agent browse a website and fill forms for me?
  - id: getApiTaskBrowserUseById
    intent: Get a browser use task's results
    question: What did my browser use task accomplish?
  - id: putApiTaskBrowserUseByIdStop
    intent: Stop a browser use task
    question: How do I halt a browser use task that's in progress?
  - id: getApiTaskBrowserUseByIdStatus
    intent: Check a browser use task's status
    question: Is my browser use task still running?
  phrasing_ops: 32
  slug: hyperbrowser-task-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The X402 API from Hyperbrowser — 2 operation(s) for x402.
  name: Hyperbrowser X402 API
  phrasing_intents:
  - id: postX402Session
    intent: Buy a browser session with X402
    question: How do I pay for a browser session without an account?
  - id: postX402WebFetch
    intent: Fetch a web page with X402 payment
    question: How do I fetch a web page through X402?
  - id: postX402WebSearch
    intent: Search the web with X402 payment
    question: How do I search the web through X402?
  - id: getX402SessionById
    intent: Check an X402 session
    question: Is my X402 browser session still running?
  - id: putX402SessionByIdStop
    intent: Stop an X402 session
    question: How do I stop a browser session early?
  phrasing_ops: 5
  slug: hyperbrowser-x402-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The Images API from Hyperbrowser — 6 operation(s) for images.
  name: Hyperbrowser Images API
  phrasing_intents:
  - id: getApiImages
    intent: List sandbox images
    question: Which sandbox images are available for testing?
  - id: deleteApiImagesByKey
    intent: Delete a sandbox image
    question: How do I delete a sandbox image?
  - id: postApiImagesBuilds
    intent: Start an image build
    question: How do I start building a new sandbox image?
  - id: getApiImagesBuilds
    intent: List image builds
    question: What image builds have been run?
  - id: getApiImagesBuildsByBuildId
    intent: Get an image build
    question: What is the status of a specific image build?
  - id: postApiImagesBuildsByBuildIdComplete
    intent: Complete an image build upload
    question: How do I finish uploading an image archive for a build?
  - id: postApiImagesBuildsByBuildIdCancel
    intent: Cancel an image build
    question: How do I cancel an image build that is still running?
  phrasing_ops: 7
  slug: hyperbrowser-images-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The Sandboxes API from Hyperbrowser — 9 operation(s) for sandboxes.
  name: Hyperbrowser Sandboxes API
  slug: hyperbrowser-sandboxes-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Secrets API from Hyperbrowser — 5 operation(s) for secrets.
  name: Hyperbrowser Secrets API
  phrasing_intents:
  - id: getSecretsPublicKey
    intent: Get the public key for encrypting secret values
    question: What RSA public key do I encrypt secret values to before uploading them?
  - id: listSecrets
    intent: List my team's secrets
    question: Which secrets does my team have stored?
  - id: createSecret
    intent: Create a secret without a value
    question: How do I create a secret that I'll upload the value to later?
  - id: getSecret
    intent: Get a secret and its versions
    question: What versions of a secret are stored?
  - id: updateSecret
    intent: Update a secret's description or metadata
    question: Can I change the allowed origins on a secret?
  - id: deleteSecret
    intent: Delete a secret and all its versions
    question: How do I permanently delete a secret and every version of it?
  - id: addSecretVersion
    intent: Upload a new encrypted secret value
    question: How do I upload the encrypted value of a secret?
  - id: deleteSecretVersion
    intent: Delete an older version of a secret
    question: Can I delete the latest version of a secret?
  phrasing_ops: 8
  slug: hyperbrowser-secrets-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The Snapshots API from Hyperbrowser — 2 operation(s) for snapshots.
  name: Hyperbrowser Snapshots API
  phrasing_intents:
  - id: getApiSnapshots
    intent: List sandbox snapshots
    question: Which sandbox snapshots have been taken?
  - id: getApiSnapshotsByKey
    intent: Get a sandbox snapshot
    question: How do I fetch one sandbox snapshot by name?
  - id: deleteApiSnapshotsByKey
    intent: Delete a sandbox snapshot
    question: How do I delete a sandbox snapshot?
  phrasing_ops: 3
  slug: hyperbrowser-snapshots-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The Vaults API from Hyperbrowser — 2 operation(s) for vaults.
  name: Hyperbrowser Vaults API
  phrasing_intents:
  - id: listVaults
    intent: List secret vaults
    question: Which secret vaults does my team have?
  - id: createVault
    intent: Create a secret vault
    question: How do I create a vault of environment variables pointing at secrets?
  - id: getVault
    intent: Get a secret vault
    question: What entries does a particular vault contain?
  - id: updateVault
    intent: Update a secret vault
    question: How do I change the entries in an existing vault?
  - id: deleteVault
    intent: Delete a secret vault
    question: How do I permanently delete a vault?
  phrasing_ops: 5
  slug: hyperbrowser-vaults-api
- baseURL: https://api.hyperbrowser.ai
  baseurl_source: declared
  description: The Volumes API from Hyperbrowser — 3 operation(s) for volumes.
  name: Hyperbrowser Volumes API
  phrasing_intents:
  - id: postApiVolume
    intent: Create a volume
    question: How do I create a new volume?
  - id: getApiVolume
    intent: List volumes
    question: Which volumes exist in my Hyperbrowser account?
  - id: getApiVolumeById
    intent: Get a volume
    question: How do I look up one volume by its ID?
  - id: deleteApiVolumeByKey
    intent: Delete a volume
    question: How do I delete a volume by its name?
  phrasing_ops: 4
  slug: hyperbrowser-volumes-api
arazzos:
- description: Start a Browser Use agent task, poll status, then fetch its final result.
  name: Hyperbrowser Browser Use Task Run
  slug: hyperbrowser-browser-use-task-run-workflow
- description: Start a crawl from a seed URL, poll status, then page through the results.
  name: Hyperbrowser Crawl Site and Retrieve
  slug: hyperbrowser-crawl-site-and-retrieve-workflow
- description: Start an extract job with a prompt and schema, poll status, then fetch data.
  name: Hyperbrowser Extract Structured Data
  slug: hyperbrowser-extract-structured-data-workflow
- description: Start a HyperAgent task, poll status, then fetch its final result.
  name: Hyperbrowser HyperAgent Task Run
  slug: hyperbrowser-hyperagent-task-run-workflow
- description: Create a profile, launch a session bound to it, persist changes, then stop.
  name: Hyperbrowser Persistent Profile Session
  slug: hyperbrowser-persistent-profile-session-workflow
- description: Create a cloud browser session, inspect it, and stop it cleanly.
  name: Hyperbrowser Session Lifecycle
  slug: hyperbrowser-session-lifecycle-workflow
- description: Create a recorded browser session, stop it, then poll for the recording URL.
  name: Hyperbrowser Session Recording Retrieval
  slug: hyperbrowser-session-recording-retrieval-workflow
- description: Start a Web API crawl job, poll status, then page through the results.
  name: Hyperbrowser Web Crawl and Retrieve
  slug: hyperbrowser-web-crawl-and-retrieve-workflow
- description: Search the web, confirm results, then fetch the top result page as markdown.
  name: Hyperbrowser Web Search then Fetch
  slug: hyperbrowser-web-search-then-fetch-workflow
artifact_total: 68
collections:
- collection_type: postman
  name: Hyperbrowser Agents API
  slug: postman-hyperbrowser-agents-api
- collection_type: postman
  name: Hyperbrowser Crawl API
  slug: postman-hyperbrowser-crawl-api
- collection_type: postman
  name: Hyperbrowser Extensions API
  slug: postman-hyperbrowser-extensions-api
- collection_type: postman
  name: Hyperbrowser Extract API
  slug: postman-hyperbrowser-extract-api
- collection_type: postman
  name: Hyperbrowser Profiles API
  slug: postman-hyperbrowser-profiles-api
- collection_type: postman
  name: Hyperbrowser Scrape API
  slug: postman-hyperbrowser-scrape-api
- collection_type: postman
  name: Hyperbrowser Sessions API
  slug: postman-hyperbrowser-sessions-api
- collection_type: postman
  name: Hyperbrowser Web API
  slug: postman-hyperbrowser-web-api
- collection_type: open
  name: Hyperbrowser Agents API
  slug: open-hyperbrowser-agents-api
- collection_type: open
  name: Hyperbrowser Agents Crawl API
  slug: open-hyperbrowser-crawl-api
- collection_type: open
  name: Hyperbrowser Agents Extensions API
  slug: open-hyperbrowser-extensions-api
- collection_type: open
  name: Hyperbrowser Agents Extract API
  slug: open-hyperbrowser-extract-api
- collection_type: open
  name: Hyperbrowser Agents Profile API
  slug: open-hyperbrowser-profile-api
- collection_type: open
  name: Hyperbrowser Agents Profiles API
  slug: open-hyperbrowser-profiles-api
- collection_type: open
  name: Hyperbrowser Agents Scrape API
  slug: open-hyperbrowser-scrape-api
- collection_type: open
  name: Hyperbrowser Agents Session API
  slug: open-hyperbrowser-session-api
- collection_type: open
  name: Hyperbrowser Agents Sessions API
  slug: open-hyperbrowser-sessions-api
- collection_type: open
  name: Hyperbrowser Agents Task API
  slug: open-hyperbrowser-task-api
- collection_type: open
  name: Hyperbrowser Agents Web API
  slug: open-hyperbrowser-web-api
- collection_type: open
  name: Hyperbrowser Agents X402 API
  slug: open-hyperbrowser-x402-api
- collection_type: open
  name: Hyperbrowser API
  slug: open-hyperbrowser
common:
- group: other
  href: https://artifacts.apis.io/hyperbrowser/capabilities/hyperbrowser-capability-edges.yml
  title: Hyperbrowser Business Capability Map
  type: CapabilityMap
  url: capabilities/hyperbrowser-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hyperbrowser/agentic-access/hyperbrowser-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperbrowser-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hyperbrowser/security/hyperbrowser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperbrowser-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hyperbrowser/authentication/hyperbrowser-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperbrowser-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hyperbrowser/overview
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-browser-use-task-run-workflow.yml
  title: Hyperbrowser Browser Use Task Run
  type: Arazzo
  url: arazzo/hyperbrowser-browser-use-task-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-crawl-site-and-retrieve-workflow.yml
  title: Hyperbrowser Crawl Site and Retrieve
  type: Arazzo
  url: arazzo/hyperbrowser-crawl-site-and-retrieve-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-extract-structured-data-workflow.yml
  title: Hyperbrowser Extract Structured Data
  type: Arazzo
  url: arazzo/hyperbrowser-extract-structured-data-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-hyperagent-task-run-workflow.yml
  title: Hyperbrowser HyperAgent Task Run
  type: Arazzo
  url: arazzo/hyperbrowser-hyperagent-task-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-persistent-profile-session-workflow.yml
  title: Hyperbrowser Persistent Profile Session
  type: Arazzo
  url: arazzo/hyperbrowser-persistent-profile-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-session-lifecycle-workflow.yml
  title: Hyperbrowser Session Lifecycle
  type: Arazzo
  url: arazzo/hyperbrowser-session-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-session-recording-retrieval-workflow.yml
  title: Hyperbrowser Session Recording Retrieval
  type: Arazzo
  url: arazzo/hyperbrowser-session-recording-retrieval-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-web-crawl-and-retrieve-workflow.yml
  title: Hyperbrowser Web Crawl and Retrieve
  type: Arazzo
  url: arazzo/hyperbrowser-web-crawl-and-retrieve-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/arazzo/hyperbrowser-web-search-then-fetch-workflow.yml
  title: Hyperbrowser Web Search then Fetch
  type: Arazzo
  url: arazzo/hyperbrowser-web-search-then-fetch-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://hyperbrowser.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hyperbrowser.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hyperbrowser.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hyperbrowser.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://hyperbrowser.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyperbrowserai
- group: commercial
  title: ''
  type: Pricing
  url: https://hyperbrowser.ai/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.hyperbrowser.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hyperbrowser.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hyperbrowser.ai/privacy
- group: agent
  title: ''
  type: LlmsText
  url: https://hyperbrowser.ai/llms.txt
- group: build
  title: ''
  type: SDKs
  url: https://github.com/hyperbrowserai/python-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/hyperbrowserai/node-sdk
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/hyperbrowser/
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@hyperbrowser/sdk
- group: build
  title: ''
  type: Tools
  url: https://github.com/hyperbrowserai/mcp
- group: build
  title: ''
  type: Tools
  url: https://github.com/hyperbrowserai/HyperAgent
- group: build
  title: ''
  type: Tools
  url: https://github.com/hyperbrowserai/n8n-node
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/hyperbrowserai/examples
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/hyperbrowserai/hyperbrowser-app-examples
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/hyperbrowserai/cua-as-a-tool
- group: commercial
  href: https://artifacts.apis.io/hyperbrowser/plans/hyperbrowser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperbrowser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperbrowser/rate-limits/hyperbrowser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperbrowser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperbrowser/finops/hyperbrowser-finops.yml
  title: ''
  type: FinOps
  url: finops/hyperbrowser-finops.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/vocabulary/hyperbrowser-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperbrowser-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hyperbrowser/json-ld/hyperbrowser-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hyperbrowser-context.jsonld
- group: design
  href: https://artifacts.apis.io/hyperbrowser/rules/hyperbrowser-rules.yml
  title: ''
  type: SpectralRules
  url: rules/hyperbrowser-rules.yml
- group: commercial
  href: https://artifacts.apis.io/hyperbrowser/terms/hyperbrowser-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hyperbrowser-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hyperbrowser/eligibility/hyperbrowser-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hyperbrowser-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hyperbrowser/ai-preferences/hyperbrowser-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hyperbrowser-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hyperbrowser/data-license/hyperbrowser-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hyperbrowser-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hyperbrowserai/skills
created: '2026-05-23'
description: Hyperbrowser provides cloud browser infrastructure tailored for AI agents, bundling managed Chromium sessions with web scraping, crawling, and data-extraction APIs. The platform ships the open-source HyperAgent framework and first-class integrations for Browser-Use, Claude Computer Use, Gemini Computer Use, and OpenAI's CUA, so teams can deploy general-purpose web agents quickly. Customers include AI startups, data teams, and enterprises that need stealthy, multi-region browsers with CAPTCHA solving, proxies, and session profiles. Python and Node SDKs cover sessions, scrape/crawl/extract jobs, agent task management, and an MCP server lets any Model Context Protocol client (Claude Desktop, Cursor, Windsurf, etc.) drive Hyperbrowser tools. Pricing is usage-based via the hyperbrowser.ai pricing page.
examples:
- key_count: 3
  name: Hyperbrowser Claude Computer Use Example
  slug: hyperbrowser-claude-computer-use-example
- key_count: 3
  name: Hyperbrowser Create Session Example
  slug: hyperbrowser-create-session-example
- key_count: 3
  name: Hyperbrowser Extract Example
  slug: hyperbrowser-extract-example
- key_count: 3
  name: Hyperbrowser Scrape Example
  slug: hyperbrowser-scrape-example
- key_count: 3
  name: Hyperbrowser Web Search Example
  slug: hyperbrowser-web-search-example
finops:
- has_sources: true
  method: derived
  name: Hyperbrowser Finops
  primary_unit: credits
  service_category: ''
  slug: hyperbrowser-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperbrowser.png
json_schemas:
- name: Hyperbrowser Agent Task
  property_count: 5
  slug: hyperbrowser-agent-task
- name: Hyperbrowser Crawl Job
  property_count: 1
  slug: hyperbrowser-crawl-job
- name: Hyperbrowser Extract Job
  property_count: 4
  slug: hyperbrowser-extract-job
- name: Hyperbrowser Scrape Job
  property_count: 4
  slug: hyperbrowser-scrape-job
- name: Hyperbrowser Session
  property_count: 15
  slug: hyperbrowser-session
json_structures:
- name: Hyperbrowser Session Structure
  property_count: 0
  slug: hyperbrowser-session-structure
jsonld:
- class_count: 0
  name: Hyperbrowser Context
  property_count: 10
  slug: hyperbrowser-context
layout: provider
modified: '2026-05-25'
name: Hyperbrowser
nav: Providers
network: true
overview: 'Hyperbrowser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Sessions API, Profiles API, Scrape API, and 14 more. Tagged areas include Browser Automation, Browser Infrastructure, Web Scraping, Web Crawling, and Data Extraction.


  The Hyperbrowser catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Hyperbrowser''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Hyperbrowser Plans Pricing
  plan_count: 16
  slug: hyperbrowser-plans-pricing
- name: Hyperbrowser Price Estimates
  plan_count: 0
  slug: hyperbrowser-price-estimates
random_paper: 4
rate_limits:
- limit_count: 2
  name: Hyperbrowser Rate Limits
  slug: hyperbrowser-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Hyperbrowser — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: hyperbrowser-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Hyperbrowser API Rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: hyperbrowser-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.65
  coverage:
    artifact_dirs: 33
    catalog_earned: 76.4
    catalog_earned_first_party: 12.0
    catalog_gap: 38.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 27.3
    contract_quality: 69.5
    developer_ergonomics: 65.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperbrowser/hyperbrowser-2026-06-20T183036.png
security:
- kind: authentication
  name: Hyperbrowser Authentication
  slug: hyperbrowser-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hyperbrowser Domain Security
  slug: hyperbrowser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyperbrowser
tags:
- Browser Automation
- Browser Infrastructure
- Web Scraping
- Web Crawling
- Data Extraction
- AI Agents
- Computer Use
- Stealth
- Proxies
- CAPTCHA Solving
- MCP
- Hyper Agent
- x402
website: https://hyperbrowser.ai
---
