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
    agent_skills: verified
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-12-26'
api_count: 18
apis:
- description: Hosted, remote Model Context Protocol server exposing the Feedly Real-Time Threat Graph to AI agents. Feedly documents 16 tools covering threat actors, malware, vulnerabilities, TTPs, IoCs and cyberat
  name: Feedly Threat Graph MCP Server
  slug: feedly-threat-graph-mcp-server
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Alerts API API from Feedly — 1 operation(s) for alerts api.
  name: Feedly Alerts API
  phrasing_intents:
  - id: get-list-of-ai-feeds
    intent: List AI feeds from the enterprise team
    question: Which AI feeds are available to my enterprise team?
  phrasing_ops: 1
  slug: feedly-alerts-api-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Annotations API API from Feedly — 1 operation(s) for annotations api.
  name: Feedly Annotations API
  phrasing_intents:
  - id: annotate-articles
    intent: Add annotations to articles
    question: How do I add a comment or highlight to an article in Feedly?
  phrasing_ops: 1
  slug: feedly-annotations-api-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Contents API from Feedly — 2 operation(s) for contents.
  name: Feedly Contents API
  phrasing_intents:
  - id: trend-analysis-card
    intent: Get a trend analysis card for a meme
    question: How do I get the trend analysis card for a meme?
  - id: search
    intent: Search articles across streams
    question: How do I search articles across my streams?
  - id: collect-articles
    intent: Collect articles from a stream
    question: How do I pull articles from a stream?
  phrasing_ops: 3
  slug: feedly-contents-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: '> 🚧 Alpha: Custom Agents is a new capability and still under active development. Endpoints, fields, and behavior may change without notice. Custom Agents let enterprise teams stand up their own tables'
  name: Feedly Custom Agents API
  phrasing_intents:
  - id: get-custom-agent
    intent: Get the tracked entities of a custom agent
    question: What data is each tracked entity returning for my custom agent?
  - id: get-agents
    intent: List Threat Intelligence Agents
    question: Which Threat Intelligence Agents does my team have, including Custom Agents?
  phrasing_ops: 2
  slug: feedly-custom-agents-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Detection Rules API from Feedly — 1 operation(s) for detection rules.
  name: Feedly Detection Rules API
  phrasing_intents:
  - id: get-malware-detection-rules
    intent: Get a malware detection rule
    question: What does a particular malware family's detection rule look for?
  phrasing_ops: 1
  slug: feedly-detection-rules-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Entities API API from Feedly — 5 operation(s) for entities api.
  name: Feedly Entities API
  phrasing_intents:
  - id: cve-insights-card
    intent: Get CVE metadata with articles
    question: Can I see the references and chatter articles for a CVE?
  - id: get-malware-metadata
    intent: Get malware family metadata
    question: What aliases and malware type does a malware family have?
  - id: entity-lookup
    intent: Look up a threat intelligence entity
    question: Can I look up any entity by its ID?
  - id: get-threat-actor-metadata
    intent: Get threat actor metadata
    question: What details are stored about a threat actor?
  - id: company-metadata
    intent: Get company metadata
    question: What details are available about a company?
  phrasing_ops: 5
  slug: feedly-entities-api-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Entities API from Feedly — 2 operation(s) for entities.
  name: Feedly Entities API
  phrasing_intents:
  - id: getEntityDetails
    intent: Get IoC metadata and articles
    question: Can I get the statistics and articles for an IOC?
  - id: autocomplete-entities
    intent: Suggest entities for a keyword
    question: Which indicators of compromise match a keyword?
  phrasing_ops: 2
  slug: feedly-entities-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: Manage and retrieve enterprise entity lists
  name: Feedly Entity Lists API
  phrasing_intents:
  - id: getEntityLists
    intent: List intel profiles (entity lists)
    question: Which entity lists are available in my enterprise account?
  phrasing_ops: 1
  slug: feedly-entity-lists-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Entries API from Feedly — 1 operation(s) for entries.
  name: Feedly Entries API
  phrasing_intents:
  - id: get-article-metadata
    intent: Get metadata for one article
    question: Can I fetch the metadata for a single article by its entry ID?
  phrasing_ops: 1
  slug: feedly-entries-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Folders API from Feedly — 1 operation(s) for folders.
  name: Feedly Folders API
  phrasing_intents:
  - id: getTeamFolders
    intent: List team folders and feeds
    question: Which team folders exist and what feeds are in each?
  phrasing_ops: 1
  slug: feedly-folders-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Insight Cards API from Feedly — 1 operation(s) for insight cards.
  name: Feedly Insight Cards API
  phrasing_intents:
  - id: key-metrics
    intent: Get key metrics for a company
    question: What are the key data points for a company over the last 365 days?
  phrasing_ops: 1
  slug: feedly-insight-cards-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Ioc? API from Feedly — 1 operation(s) for ioc?.
  name: Feedly Ioc? API
  phrasing_intents:
  - id: collect-iocs
    intent: Export indicators of compromise from a feed
    question: How do I pull all threat indicators referenced in articles of an AI feed?
  phrasing_ops: 1
  slug: feedly-ioc-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Memes API from Feedly — 2 operation(s) for memes.
  name: Feedly Memes API
  phrasing_intents:
  - id: get-malware-article-graph
    intent: Get malware article counts over time
    question: How has malware activity for a family changed over time?
  - id: article-counts
    intent: Get article counts by category
    question: How many articles have been posted in each category for a malware family?
  - id: top-stories
    intent: Get trending news about a company
    question: What are the top trending news stories about a company?
  phrasing_ops: 3
  slug: feedly-memes-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The .mget API from Feedly — 1 operation(s) for .mget.
  name: Feedly .mget API
  phrasing_intents:
  - id: get-multiple-cves
    intent: Get CVE metadata for several CVEs
    question: Can I fetch the metadata for a batch of CVEs in one call?
  phrasing_ops: 1
  slug: feedly-mget-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Ner Gazetteer API from Feedly — 1 operation(s) for ner gazetteer.
  name: Feedly Ner Gazetteer API
  phrasing_intents:
  - id: resource-counts
    intent: Get gazetteer resource counts
    question: How many gazetteer resources does a company have?
  phrasing_ops: 1
  slug: feedly-ner-gazetteer-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The New Malwares API from Feedly — 1 operation(s) for new malwares.
  name: Feedly New Malwares API
  phrasing_intents:
  - id: trending-new-malware
    intent: List trending new malware
    question: What new malware is trending on the threat landscape dashboard?
  phrasing_ops: 1
  slug: feedly-new-malwares-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Prediction API from Feedly — 1 operation(s) for prediction.
  name: Feedly Prediction API
  phrasing_intents:
  - id: ai-actions-experimental
    intent: Ask AI to summarize or answer questions about articles
    question: Can I ask an AI to summarize a set of articles?
  phrasing_ops: 1
  slug: feedly-prediction-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Rag API from Feedly — 1 operation(s) for rag.
  name: Feedly Rag API
  phrasing_intents:
  - id: search-ask-ai
    intent: Ask AI over articles
    question: Can I ask an AI agent to summarize recent cyber threat articles?
  phrasing_ops: 1
  slug: feedly-rag-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Relationships API from Feedly — 5 operation(s) for relationships.
  name: Feedly Relationships API
  phrasing_intents:
  - id: get-malware-relationships
    intent: Get relationships for a malware family
    question: Which threat actors and IoCs are linked to a malware family?
  - id: get-threat-actor-relationships
    intent: Get relationships for a threat actor
    question: What IoCs and TTPs are associated with a threat actor?
  - id: get-cyber-attacks-agent
    intent: Query the cyberattacks dashboard table
    question: How do I pull structured cyber attack data from the cyberattacks dashboard?
  - id: get-cyber-attacks-statistics
    intent: Get cyberattack statistics
    question: What are the top cyberattack types and victim industries?
  - id: get-individual-cyber-attack-details
    intent: Get details of one cyberattack
    question: What happened in a specific cyberattack and when?
  phrasing_ops: 5
  slug: feedly-relationships-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Tags API API from Feedly — 2 operation(s) for tags api.
  name: Feedly Tags API
  phrasing_intents:
  - id: add-articles-to-board
    intent: Add articles to a team board
    question: How do I save articles to a team board?
  - id: delete-article-from-board
    intent: Remove an article from a team board
    question: How do I remove an article from a team board?
  phrasing_ops: 2
  slug: feedly-tags-api-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Tags API from Feedly — 1 operation(s) for tags.
  name: Feedly Tags API
  phrasing_intents:
  - id: get-list-of-team-boards
    intent: List team board stream IDs
    question: Which team boards exist in our Feedly account?
  phrasing_ops: 1
  slug: feedly-tags-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Threat Actors API from Feedly — 1 operation(s) for threat actors.
  name: Feedly Threat Actors API
  phrasing_intents:
  - id: trending-attackers
    intent: List trending threat actors
    question: Which threat actors are trending on the threat landscape dashboard?
  phrasing_ops: 1
  slug: feedly-threat-actors-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Threats API from Feedly — 1 operation(s) for threats.
  name: Feedly Threats API
  phrasing_intents:
  - id: trending-articles
    intent: Get trending cybersecurity threat articles
    question: What are the most trending cybersecurity threat articles right now?
  phrasing_ops: 1
  slug: feedly-threats-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Trend Discovery API from Feedly — 1 operation(s) for trend discovery.
  name: Feedly Trend Discovery API
  phrasing_intents:
  - id: emerging-trends
    intent: Discover emerging trends for an industry
    question: What emerging trends are showing up in a given industry?
  phrasing_ops: 1
  slug: feedly-trend-discovery-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Triggers API from Feedly — 2 operation(s) for triggers.
  name: Feedly Triggers API
  phrasing_intents:
  - id: get-the-list-of-webhooks
    intent: List webhooks
    question: Which webhooks are configured on my Feedly account?
  - id: create-or-update-a-webhook
    intent: Create or update a webhook
    question: How do I register a new webhook to receive Feedly events?
  - id: delete-a-webhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 3
  slug: feedly-triggers-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Ttp Dashboard API from Feedly — 2 operation(s) for ttp dashboard.
  name: Feedly Ttp Dashboard API
  phrasing_intents:
  - id: list-ttps
    intent: List TTPs from the TTP agent
    question: Which TTPs does the TTP agent know about?
  - id: collect-procedures
    intent: Collect procedures and articles for a TTP
    question: What procedures and articles are linked to a given TTP?
  phrasing_ops: 2
  slug: feedly-ttp-dashboard-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Users API from Feedly — 1 operation(s) for users.
  name: Feedly Users API
  phrasing_intents:
  - id: listEnterpriseUsers
    intent: List enterprise users with activity metrics
    question: Which users are in my enterprise account and how active are they?
  phrasing_ops: 1
  slug: feedly-users-api
- baseURL: https://api.feedly.com/v3
  baseurl_source: declared
  description: The Vulnerabilities API from Feedly — 1 operation(s) for vulnerabilities.
  name: Feedly Vulnerabilities API
  phrasing_intents:
  - id: trending-cves
    intent: Get trending vulnerabilities
    question: What vulnerabilities are trending on the threat landscape dashboard?
  phrasing_ops: 1
  slug: feedly-vulnerabilities-api
- baseURL: https://mcp.feedly.com/mcp
  baseurl_source: declared
  description: The CVEs API from Feedly — 2 operation(s) for cves.
  name: Feedly CV Es API
  phrasing_intents:
  - id: getCveTimeline
    intent: Get the timeline of events for a CVE
    question: What has happened to a given CVE over time?
  - id: getVulnerabilityAgent
    intent: Query the Vulnerability Agent
    question: How do I get the results of a Vulnerability Agent search programmatically?
  phrasing_ops: 2
  slug: feedly-cves-api
artifact_total: 62
asyncapis:
- description: ''
  name: Feedly Webhooks
  slug: feedly-webhooks
collections:
- collection_type: open
  name: Feedly API
  slug: open-feedly-agents
- collection_type: open
  name: Alerts API
  slug: open-feedly-alerts
- collection_type: open
  name: Annotations API
  slug: open-feedly-annotations
- collection_type: open
  name: Enterprise Collections
  slug: open-feedly-enterprise-collections
- collection_type: open
  name: Enterprise Users API
  slug: open-feedly-enterprise-users
- collection_type: open
  name: Enterprise API
  slug: open-feedly-enterprise
- collection_type: open
  name: Entities API
  slug: open-feedly-entities
- collection_type: open
  name: Entries
  slug: open-feedly-entries
- collection_type: open
  name: Get Intel Profiles
  slug: open-feedly-intel-profiles
- collection_type: open
  name: IoCs
  slug: open-feedly-iocs
- collection_type: open
  name: Memes API
  slug: open-feedly-memes
- collection_type: open
  name: ML Endpoint
  slug: open-feedly-ml
- collection_type: open
  name: Search API
  slug: open-feedly-search
- collection_type: open
  name: Streams API
  slug: open-feedly-streams
- collection_type: open
  name: Tags API
  slug: open-feedly-tags
- collection_type: open
  name: TI Endpoints
  slug: open-feedly-ti-endpoints
- collection_type: open
  name: Trends API
  slug: open-feedly-trends
- collection_type: open
  name: Feedly Vulnerability Agent API
  slug: open-feedly-vulnerability-agent
common:
- group: other
  href: https://artifacts.apis.io/feedly/capabilities/feedly-capability-edges.yml
  title: Feedly Business Capability Map
  type: CapabilityMap
  url: capabilities/feedly-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/feedly/security/feedly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/feedly/authentication/feedly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedly-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://feedly.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.feedly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.feedly.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.feedly.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.feedly.com/reference/building-your-first-ti-integration
- group: operate
  title: ''
  type: Support
  url: https://docs.feedly.com/
- group: company
  title: ''
  type: Blog
  url: https://feedly.com/new-features
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/feedly
- group: commercial
  title: ''
  type: Pricing
  url: https://feedly.com/threat-intelligence/pricing
- group: start
  title: ''
  type: SignUp
  url: https://feedly.com/i/team/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedly.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedly.com/legal/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.feedly.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.feedly.com/
- group: agent
  href: https://artifacts.apis.io/feedly/well-known/feedly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedly-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedly/well-known/feedly-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/feedly-api-catalog.json
- group: build
  href: https://artifacts.apis.io/feedly/packages/feedly-packages.yml
  title: ''
  type: Packages
  url: packages/feedly-packages.yml
- group: build
  href: https://artifacts.apis.io/feedly/packages/feedly-packages.yml
  title: ''
  type: SDKs
  url: packages/feedly-packages.yml
- group: agent
  href: https://artifacts.apis.io/feedly/llms/feedly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedly-llms.txt
- group: design
  href: https://artifacts.apis.io/feedly/conformance/feedly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedly-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.feedly.com/
- group: design
  href: https://artifacts.apis.io/feedly/errors/feedly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/feedly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/feedly/lifecycle/feedly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/feedly-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/feedly/lifecycle/feedly-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/feedly-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://feedly.com/legal/security
- group: design
  href: https://artifacts.apis.io/feedly/conventions/feedly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/feedly-conventions.yml
- group: operate
  href: https://artifacts.apis.io/feedly/changelog/feedly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/feedly-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.feedly.com/changelog/
- group: design
  href: https://artifacts.apis.io/feedly/data-model/feedly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feedly-data-model.yml
- group: design
  href: https://artifacts.apis.io/feedly/asyncapi/feedly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/feedly-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/feedly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/feedly/plans/feedly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/feedly/rate-limits/feedly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/feedly-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/feedly/security/feedly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/feedly-trust-center.yml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-streams-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-streams-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-entries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-entries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-entities-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-entities-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-ml-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-ml-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-trends-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-trends-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-enterprise-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-enterprise-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-enterprise-users-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-enterprise-users-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-enterprise-collections-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-enterprise-collections-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-intel-profiles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-intel-profiles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-iocs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-iocs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-ti-endpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-ti-endpoints-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-agents-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-alerts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-alerts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-annotations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-annotations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-tags-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-tags-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-memes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-memes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/feedly/overlays/feedly-vulnerability-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feedly-vulnerability-agent-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/feedly/terms/feedly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feedly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/feedly/privacy/feedly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feedly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/feedly/eligibility/feedly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/feedly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/feedly/data-license/feedly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feedly-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/feedly/skills
created: '2026-08-12'
description: Feedly is a content aggregation and threat intelligence platform that reads millions of open sources and turns them into structured, machine-readable intelligence. Its consumer product is a feed reader built on RSS/Atom; its commercial product, Feedly Threat Intelligence, applies a family of AI models ("Leo") to build a Real-Time Threat Graph covering threat actors, malware families, CVEs, indicators of compromise, MITRE ATT&CK techniques, and cyberattacks. The Feedly API is a REST API over api.feedly.com/v3 that exposes those objects to security teams for SOAR/SIEM automation — collecting articles from AI Feeds, Folders and Boards, searching and asking questions of the corpus with LLMs, pulling CVE/malware/threat-actor insight cards and their relationships, exporting IoCs with context, and registering webhooks for saved-article and annotation events. Feedly also operates a hosted, OAuth-protected Model Context Protocol server over its Threat Graph, and publishes an open-source
  library of CTI Agent Skills and prompts for Claude.
finops:
- has_sources: true
  method: derived
  name: Feedly Finops
  primary_unit: ''
  service_category: ''
  slug: feedly-finops
  template: true
image: https://feedly.com/favicon.ico
layout: provider
mcp_servers:
- description: 'Feedly operates a hosted, remote Model Context Protocol server over its Real-Time Threat Graph, marketed as the "Threat Graph MCP Server" and bundled with the Advanced Threat Intelligence plan. It is '
  name: Feedly MCP Server
  slug: feedly-threat-graph
modified: '2026-08-12'
name: Feedly
nav: Providers
network: true
overview: 'Feedly publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Alerts API, Annotations API, Contents API, and 27 more. Tagged areas include Threat Intelligence, Cybersecurity, Content Aggregation, RSS, and News.


  The Feedly catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Feedly''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 53 more developer resources.'
plans:
- name: Feedly Plans Pricing
  plan_count: 2
  slug: feedly-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Feedly Rate Limits
  slug: feedly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Feedly API Rules
  rule_count: 59
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 14
  slug: feedly-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.42
  coverage:
    artifact_dirs: 37
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 60.0
    developer_ergonomics: 69.8
    discoverability: 90.0
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/feedly/feedly-2026-08-17T080410.png
security:
- kind: authentication
  name: Feedly Authentication
  slug: feedly-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Feedly Domain Security
  slug: feedly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Feedly Trust Center
  slug: feedly-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
skill_count: 5
skills:
- name: feedly-collect-articles-from-a-feed
  slug: feedly-collect-articles-from-a-feed
  url: https://artifacts.apis.io/feedly/skills/feedly-collect-articles-from-a-feed.md
- name: feedly-enrich-an-ioc
  slug: feedly-enrich-an-ioc
  url: https://artifacts.apis.io/feedly/skills/feedly-enrich-an-ioc.md
- name: intelligence-requirements-builder
  slug: feedly-intelligence-requirements-builder
  url: https://artifacts.apis.io/feedly/skills/feedly-intelligence-requirements-builder.md
- name: feedly-register-a-webhook
  slug: feedly-register-a-webhook
  url: https://artifacts.apis.io/feedly/skills/feedly-register-a-webhook.md
- name: feedly-triage-a-cve
  slug: feedly-triage-a-cve
  url: https://artifacts.apis.io/feedly/skills/feedly-triage-a-cve.md
slug: feedly
tags:
- Threat Intelligence
- Cybersecurity
- Content Aggregation
- RSS
- News
- Vulnerability Management
- Indicators of Compromise
- Malware
- Threat Actors
- Mitre Attack
- Security Automation
- Artificial Intelligence
- MCP
- Agent-Native
- Webhook
website: https://feedly.com/
---
