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
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: GreyNoise Intelligence Agentic Access
  operation_count: 27
  slug: greynoise-agentic-access
  summary_line: 27 operations · 4 acting
api_count: 3
apis:
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: The Callback API from GreyNoise Intelligence — 4 operation(s) for callback.
  name: GreyNoise Intelligence Callback API
  phrasing_intents:
  - id: CallbackExportIPs
    intent: Export callback IPs as text
    question: How do I get callback IPs as a plain text list?
  - id: CallbackGetIP
    intent: Look up a callback IP
    question: What stage is a callback IP at and which scanner is it linked to?
  - id: CallbackListIPs
    intent: List callback IPs
    question: Which callback IPs downloaded files from a given scanner?
  - id: CallbackOverview
    intent: Summarize callback IPs
    question: How many callback IPs are at stage 1 versus stage 2?
  phrasing_ops: 4
  slug: greynoise-callback-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoints for the community level users
  name: GreyNoise Intelligence Community API
  phrasing_intents:
  - id: getCommunityIP
    intent: Look up an IP in the community dataset
    question: Is this IP address in the GreyNoise community dataset?
  phrasing_ops: 1
  slug: greynoise-community-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoints that are used for retrieving information about Common Vulnerabilities and Exposures (CVEs).
  name: GreyNoise Intelligence CVE API
  phrasing_intents:
  - id: getCVE
    intent: Look up a CVE
    question: What does a specific CVE mean?
  - id: bulkCVELookup
    intent: Look up many CVEs at once
    question: Can I fetch information for thousands of CVEs in one request?
  phrasing_ops: 2
  slug: greynoise-cve-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Calls to interface with GNQL (GreyNoise Query Language).
  name: GreyNoise Intelligence GNQL API
  phrasing_intents:
  - id: gnqlV3Query
    intent: Query IPs with GreyNoise GNQL
    question: How do I run a GNQL query to find IPs that look like scans?
  - id: gnqlV3MetadataQuery
    intent: Query IP metadata without raw data
    question: Can I get IP intelligence without the raw scan data?
  - id: gnqlV3Stats
    intent: Get aggregate stats for a GNQL query
    question: What are the top organizations and ASNs behind the IPs in my GNQL query?
  phrasing_ops: 3
  slug: greynoise-gnql-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Calls to identify whether or not an IP address is noise, or get more information about a given IP address.
  name: GreyNoise Intelligence IP Lookup API
  phrasing_intents:
  - id: V3MultiIP
    intent: Look up many IP addresses at once
    question: Can I check a whole list of IPs for scanner or business service activity in one request?
  - id: V3IP
    intent: Look up one IP address
    question: What does GreyNoise know about a single IP address?
  phrasing_ops: 2
  slug: greynoise-ip-lookup-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: 'Noise data captures internet scanning activity against GreyNoise sensors deployed globally. The IP Timeline APIs allow temporal analysis and presents the user with a view of how this data has changed '
  name: GreyNoise Intelligence IP Timeline API
  phrasing_intents:
  - id: getIPTimelineFieldSummary
    intent: Summarize an IP's noise activity over a field
    question: How noisy has a given IP address been over a specific field?
  phrasing_ops: 1
  slug: greynoise-ip-timeline-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoint that are used for retrieving GNQL data over time. Allows users to view hourly snapshots of IP activity for IPs that return for any GNQL query.
  name: GreyNoise Intelligence Recall API
  phrasing_intents:
  - id: gnqlTimeSeries
    intent: Get hourly GNQL records for a time range
    question: How do I pull hourly GNQL records for a time range?
  - id: gnqlTimeSeriesStats
    intent: Count unique IPs per hour or day for a query
    question: How many unique IPs matched my GNQL query each hour?
  phrasing_ops: 2
  slug: greynoise-recall-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoints for querying, analyzing, and exporting raw network session (PCAP) data captured by GreyNoise sensors. Use the `scope` parameter to control data access (workspace or demo). Required entitleme
  name: GreyNoise Intelligence Sessions API
  phrasing_intents:
  - id: getSessions
    intent: List network sessions over a time range
    question: Which IP addresses connected to my network between two dates?
  - id: getSessionConnections
    intent: Show source-to-destination connections
    question: Which source IPs talk to which destination IPs in a time window?
  - id: getSessionCounts
    intent: Count sessions grouped by fields
    question: How many sessions happened each day in a time range?
  - id: exportSessionsPcap
    intent: Export PCAP for sessions
    question: Can I download a PCAP file of network sessions for a time range?
  - id: getSessionFields
    intent: List session fields available for queries
    question: What fields can I query or aggregate on for sessions?
  - id: getSessionTimeseries
    intent: Get session volume over time
    question: How has session volume changed day by day?
  - id: getSessionUniqueValues
    intent: Extract unique field values
    question: What unique IP addresses or ports appear in sessions?
  - id: getSessionById
    intent: Get one session by ID
    question: What full details are stored for a single session?
  phrasing_ops: 10
  slug: greynoise-sessions-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoints for retrieving tag information, metadata, and associated activity data.
  name: GreyNoise Intelligence Tags API
  phrasing_intents:
  - id: listTags
    intent: List GreyNoise tags
    question: What tags are available in GreyNoise?
  phrasing_ops: 1
  slug: greynoise-tags-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoints that are used for checking status or retrieving basic metadata
  name: GreyNoise Intelligence Utility API
  phrasing_intents:
  - id: ping
    intent: Check the GreyNoise API is reachable
    question: Is the GreyNoise API up and accessible right now?
  phrasing_ops: 1
  slug: greynoise-utility-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: The App Greynoise Settings API from GreyNoise Intelligence, for app greynoise settings.
  name: GreyNoise Intelligence App Greynoise Settings API
  slug: greynoise-app-greynoise-settings-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoints for managing enterprise blocklists. Blocklists are workspace-scoped GNQL-driven IP lists that automatically refresh. Requires the Blocklists entitlement.
  name: GreyNoise Intelligence Blocklists API
  slug: greynoise-blocklists-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoints that surface aggregate statistics for the GreyNoise Business Service Intelligence catalog (formerly RIOT). Use `date=now` for current information or `date=YYYY-MM-DD` for historical informat
  name: GreyNoise Intelligence Business Service Intelligence API
  slug: greynoise-business-service-intelligence-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: The Psychic API from GreyNoise Intelligence, for psychic.
  name: GreyNoise Intelligence Psychic API
  slug: greynoise-psychic-api
- baseURL: https://api.greynoise.io
  baseurl_source: declared
  description: Endpoints for browsing GreyNoise research articles (Threat Briefs) and subscribing to them as RSS feeds. Browsing requires workspace-level authentication and appropriate entitlements; the community RS
  name: GreyNoise Intelligence Threat Briefs API
  slug: greynoise-threat-briefs-api
arazzos:
- description: Quick-lookup a batch of IPs, then deep-context the first flagged one.
  name: GreyNoise Bulk IP Triage
  slug: greynoise-bulk-ip-triage-workflow
- description: Community-check an IP and route malicious vs benign to different lookups.
  name: GreyNoise Community Classification Router
  slug: greynoise-community-classification-router-workflow
- description: Check an IP against the free Community API, then escalate to full context.
  name: GreyNoise Community Deep Dive
  slug: greynoise-community-deep-dive-workflow
- description: Community-check an IP, escalate noisy ones to context, then chart activity.
  name: GreyNoise Community To Timeline
  slug: greynoise-community-to-timeline-workflow
- description: Look up a CVE, then aggregate and sample the IPs exploiting it.
  name: GreyNoise CVE Exposure Scan
  slug: greynoise-cve-exposure-scan-workflow
- description: Run a GNQL query, then pull full context for the first matching IP.
  name: GreyNoise GNQL Investigate Top Result
  slug: greynoise-gnql-investigate-top-result-workflow
- description: Aggregate a GNQL query, confirm volume, then sample and context an IP.
  name: GreyNoise GNQL Stats Then Sample
  slug: greynoise-gnql-stats-then-sample-workflow
- description: Pull an IP's full context, then chart its activity timeline if observed.
  name: GreyNoise IP Context Timeline
  slug: greynoise-ip-context-timeline-workflow
- description: Quickly classify an IP, then pull full context only when it is worth it.
  name: GreyNoise IP Quick Triage
  slug: greynoise-ip-quick-triage-workflow
- description: Resolve an activity tag, hunt IPs carrying it, then context the top hit.
  name: GreyNoise Tag Hunt To Context
  slug: greynoise-tag-hunt-to-context-workflow
artifact_total: 305
collections:
- collection_type: postman
  name: GreyNoise API
  slug: postman-greynoise
- collection_type: open
  name: GreyNoise Callback API
  slug: open-greynoise-callback-api
- collection_type: open
  name: GreyNoise Callback Community API
  slug: open-greynoise-community-api
- collection_type: open
  name: GreyNoise Callback CVE API
  slug: open-greynoise-cve-api
- collection_type: open
  name: GreyNoise Callback GNQL API
  slug: open-greynoise-gnql-api
- collection_type: open
  name: GreyNoise Callback IP Lookup API
  slug: open-greynoise-ip-lookup-api
- collection_type: open
  name: GreyNoise Callback IP Timeline API
  slug: open-greynoise-ip-timeline-api
- collection_type: open
  name: GreyNoise Callback Recall API
  slug: open-greynoise-recall-api
- collection_type: open
  name: GreyNoise Callback Sessions API
  slug: open-greynoise-sessions-api
- collection_type: open
  name: GreyNoise Callback Tags API
  slug: open-greynoise-tags-api
- collection_type: open
  name: GreyNoise Callback Utility API
  slug: open-greynoise-utility-api
- collection_type: open
  name: GreyNoise API
  slug: open-greynoise
common:
- group: design
  href: https://artifacts.apis.io/greynoise/rules/greynoise-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/greynoise-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/greynoise/rules/greynoise-rules.yml
  title: ''
  type: Spectral
  url: rules/greynoise-rules.yml
- group: design
  href: https://artifacts.apis.io/greynoise/rules/greynoise-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/greynoise-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/greynoise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/greynoise/data-model/greynoise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/greynoise-data-model.yml
- group: build
  href: https://artifacts.apis.io/greynoise/cli/greynoise-cli.yml
  title: ''
  type: CLI
  url: cli/greynoise-cli.yml
- group: design
  href: https://artifacts.apis.io/greynoise/errors/greynoise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/greynoise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/greynoise/conformance/greynoise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greynoise-conformance.yml
- group: other
  href: https://artifacts.apis.io/greynoise/overlays/greynoise-callback-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/greynoise-callback-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/greynoise/llms/greynoise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greynoise-llms.txt
- group: auth
  href: https://artifacts.apis.io/greynoise/well-known/greynoise-viz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greynoise-viz-security.txt
- group: agent
  href: https://artifacts.apis.io/greynoise/well-known/greynoise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greynoise-well-known.yml
- group: other
  href: https://artifacts.apis.io/greynoise/hosts/greynoise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greynoise-hosts.yml
- group: build
  href: https://artifacts.apis.io/greynoise/integrations/greynoise-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/greynoise-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/greynoise/vendors/greynoise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greynoise-vendors.yml
- group: build
  href: https://artifacts.apis.io/greynoise/packages/greynoise-packages.yml
  title: ''
  type: Packages
  url: packages/greynoise-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.greynoise.io/news
- group: docs
  title: ''
  type: Documentation
  url: https://docs.greynoise.io/
- group: commercial
  href: https://artifacts.apis.io/greynoise/finops/greynoise-finops.yml
  title: ''
  type: FinOps
  url: finops/greynoise-finops.yml
- group: other
  href: https://artifacts.apis.io/greynoise/capabilities/greynoise-capability-edges.yml
  title: GreyNoise Intelligence Business Capability Map
  type: CapabilityMap
  url: capabilities/greynoise-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/GreyNoise-Intelligence/api.greynoise.io/issues
- group: agent
  href: https://artifacts.apis.io/greynoise/agentic-access/greynoise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/greynoise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/greynoise/security/greynoise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greynoise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/greynoise/authentication/greynoise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/greynoise-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/greynoise-intelligence/overview
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-bulk-ip-triage-workflow.yml
  title: GreyNoise Bulk IP Triage
  type: Arazzo
  url: arazzo/greynoise-bulk-ip-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-community-classification-router-workflow.yml
  title: GreyNoise Community Classification Router
  type: Arazzo
  url: arazzo/greynoise-community-classification-router-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-community-deep-dive-workflow.yml
  title: GreyNoise Community Deep Dive
  type: Arazzo
  url: arazzo/greynoise-community-deep-dive-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-community-to-timeline-workflow.yml
  title: GreyNoise Community To Timeline
  type: Arazzo
  url: arazzo/greynoise-community-to-timeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-cve-exposure-scan-workflow.yml
  title: GreyNoise CVE Exposure Scan
  type: Arazzo
  url: arazzo/greynoise-cve-exposure-scan-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-gnql-investigate-top-result-workflow.yml
  title: GreyNoise GNQL Investigate Top Result
  type: Arazzo
  url: arazzo/greynoise-gnql-investigate-top-result-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-gnql-stats-then-sample-workflow.yml
  title: GreyNoise GNQL Stats Then Sample
  type: Arazzo
  url: arazzo/greynoise-gnql-stats-then-sample-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-ip-context-timeline-workflow.yml
  title: GreyNoise IP Context Timeline
  type: Arazzo
  url: arazzo/greynoise-ip-context-timeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-ip-quick-triage-workflow.yml
  title: GreyNoise IP Quick Triage
  type: Arazzo
  url: arazzo/greynoise-ip-quick-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/greynoise/arazzo/greynoise-tag-hunt-to-context-workflow.yml
  title: GreyNoise Tag Hunt To Context
  type: Arazzo
  url: arazzo/greynoise-tag-hunt-to-context-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.greynoise.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.greynoise.io
- group: start
  title: ''
  type: Console
  url: https://viz.greynoise.io
- group: start
  title: ''
  type: Signup
  url: https://viz.greynoise.io/signup
- group: start
  title: ''
  type: Login
  url: https://viz.greynoise.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greynoise.io/pricing
- group: commercial
  href: https://artifacts.apis.io/greynoise/plans/greynoise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greynoise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/greynoise/rate-limits/greynoise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/greynoise-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://support.greynoise.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.greynoise.io
- group: operate
  title: ''
  type: Contact
  url: https://www.greynoise.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://docs.greynoise.io/docs/vulnerability-prioritization-faq
- group: other
  title: ''
  type: Glossary
  url: https://docs.greynoise.io/docs/swarm-glossary
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greynoise.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greynoise.io/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.greynoise.io
- group: company
  title: ''
  type: Blog
  url: https://www.greynoise.io/blog
- group: learn
  title: ''
  type: Training
  url: https://docs.greynoise.io/docs/greynoise-university-series-list
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.greynoise.io/docs/api-and-cli-training-modules
- group: learn
  title: ''
  type: Webinars
  url: https://docs.greynoise.io/docs/community-resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GreyNoise-Intelligence
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/GreyNoise-Intelligence/api.greynoise.io
- group: other
  title: ''
  type: X
  url: https://x.com/GreyNoiseIO
- group: build
  title: pygreynoise (Python SDK + CLI)
  type: SDKs
  url: https://github.com/GreyNoise-Intelligence/pygreynoise
- group: build
  title: GreyNoisePS (PowerShell module)
  type: SDKs
  url: https://github.com/GreyNoise-Intelligence/GreyNoisePS
- group: build
  title: greynoiselabs (Python client for the Labs GraphQL API)
  type: SDKs
  url: https://github.com/GreyNoise-Intelligence/greynoiselabs
- group: build
  title: greynoise (bundled with pygreynoise)
  type: CLI
  url: https://github.com/GreyNoise-Intelligence/pygreynoise
- group: design
  href: https://artifacts.apis.io/greynoise/rules/greynoise-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/greynoise-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/greynoise/vocabulary/greynoise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/greynoise-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/greynoise/json-ld/greynoise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/greynoise-context.jsonld
- group: build
  title: GreyNoise MCP Server
  type: Tools
  url: https://github.com/GreyNoise-Intelligence/greynoise-mcp-server
- group: build
  title: Terraform Provider for GreyNoise
  type: Tools
  url: https://github.com/GreyNoise-Intelligence/terraform-provider-greynoise
- group: build
  title: GreyNoise Splunk App (SA-GreyNoise)
  type: Tools
  url: https://github.com/GreyNoise-Intelligence/SA-GreyNoise
- group: commercial
  href: https://artifacts.apis.io/greynoise/terms/greynoise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greynoise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greynoise/privacy/greynoise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greynoise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greynoise/eligibility/greynoise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greynoise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/greynoise/ai-preferences/greynoise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/greynoise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/greynoise/data-license/greynoise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/greynoise-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/greynoise-intelligence/skill-templates
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/greynoise-intelligence/2026-labs-unprompted
created: '2026-05-28'
description: GreyNoise Intelligence collects and analyzes Internet-wide scan and attack traffic from a global network of sensors. Use GreyNoise to contextualize alerts, filter false positives, identify compromised devices, prioritize vulnerabilities by in-the-wild exploitation, and track emerging threats. The platform exposes a free Community API and a paid Enterprise API surface (IP Lookup, GNQL, RIOT/Business Services, Tags, CVE, Sessions, Callback, Recall, IP Timeline, Utility) plus an MCP server for AI workflows.
examples:
- key_count: 8
  name: GreyNoise Intelligence Business Service Intelligence Example
  slug: greynoise-business-service-intelligence-example
- key_count: 9
  name: GreyNoise Intelligence Callback File Response Example
  slug: greynoise-callback-file-response-example
- key_count: 5
  name: GreyNoise Intelligence Callback File Summary Example
  slug: greynoise-callback-file-summary-example
- key_count: 12
  name: GreyNoise Intelligence Callback Filter Fields Example
  slug: greynoise-callback-filter-fields-example
- key_count: 10
  name: GreyNoise Intelligence Callback Ip Detail Response Example
  slug: greynoise-callback-ip-detail-response-example
- key_count: 10
  name: GreyNoise Intelligence Callback Ip Summary Example
  slug: greynoise-callback-ip-summary-example
- key_count: 4
  name: GreyNoise Intelligence Callback List I Ps Response Example
  slug: greynoise-callback-list-i-ps-response-example
- key_count: 14
  name: GreyNoise Intelligence Callback Overview Response Example
  slug: greynoise-callback-overview-response-example
- key_count: 3
  name: GreyNoise Intelligence Callback Threat Name Stat Example
  slug: greynoise-callback-threat-name-stat-example
- key_count: 8
  name: GreyNoise Intelligence Community Response Example
  slug: greynoise-community-response-example
- key_count: 6
  name: GreyNoise Intelligence Cve Advanced Response Example
  slug: greynoise-cve-advanced-response-example
- key_count: 4
  name: GreyNoise Intelligence Cve Basic Response Example
  slug: greynoise-cve-basic-response-example
- key_count: 6
  name: GreyNoise Intelligence Cve Details Example
  slug: greynoise-cve-details-example
- key_count: 7
  name: GreyNoise Intelligence Cve Exploitation Activity Example
  slug: greynoise-cve-exploitation-activity-example
- key_count: 4
  name: GreyNoise Intelligence Cve Exploitation Details Example
  slug: greynoise-cve-exploitation-details-example
- key_count: 3
  name: GreyNoise Intelligence Cve Exploitation Stats Example
  slug: greynoise-cve-exploitation-stats-example
- key_count: 2
  name: GreyNoise Intelligence Cve Minimal Response Example
  slug: greynoise-cve-minimal-response-example
- key_count: 4
  name: GreyNoise Intelligence Cve Timeline Example
  slug: greynoise-cve-timeline-example
- key_count: 4
  name: GreyNoise Intelligence Gnql Stats Example
  slug: greynoise-gnql-stats-example
- key_count: 3
  name: GreyNoise Intelligence Gnqlip Context V3 Example
  slug: greynoise-gnqlip-context-v3-example
- key_count: 2
  name: GreyNoise Intelligence Gnqlv3 Response Example
  slug: greynoise-gnqlv3-response-example
- key_count: 7
  name: GreyNoise Intelligence Gnqlv3 Response Metadata Example
  slug: greynoise-gnqlv3-response-metadata-example
- key_count: 16
  name: GreyNoise Intelligence Internet Scanner Intelligence Example
  slug: greynoise-internet-scanner-intelligence-example
- key_count: 3
  name: GreyNoise Intelligence Ip Response Metadata V3 Example
  slug: greynoise-ip-response-metadata-v3-example
- key_count: 4
  name: GreyNoise Intelligence Ip Response V3 Example
  slug: greynoise-ip-response-v3-example
- key_count: 11
  name: GreyNoise Intelligence Ip Response V3 Tags Example
  slug: greynoise-ip-response-v3-tags-example
- key_count: 2
  name: GreyNoise Intelligence Ip Timeline Response Example
  slug: greynoise-ip-timeline-response-example
- key_count: 24
  name: GreyNoise Intelligence Metadata V3 Example
  slug: greynoise-metadata-v3-example
- key_count: 1
  name: GreyNoise Intelligence Multi Ip Request Example
  slug: greynoise-multi-ip-request-example
- key_count: 2
  name: GreyNoise Intelligence Multi Ip Response V3 Example
  slug: greynoise-multi-ip-response-v3-example
- key_count: 2
  name: GreyNoise Intelligence Quick Business Service Intelligence Example
  slug: greynoise-quick-business-service-intelligence-example
- key_count: 2
  name: GreyNoise Intelligence Quick Gnqlv3 Response Example
  slug: greynoise-quick-gnqlv3-response-example
- key_count: 2
  name: GreyNoise Intelligence Quick Internet Scanner Intelligence Example
  slug: greynoise-quick-internet-scanner-intelligence-example
- key_count: 3
  name: GreyNoise Intelligence Quick Ip Profile Example
  slug: greynoise-quick-ip-profile-example
- key_count: 2
  name: GreyNoise Intelligence Quick Multi Ip Response V3 Example
  slug: greynoise-quick-multi-ip-response-v3-example
- key_count: 3
  name: GreyNoise Intelligence Session Connection Link Example
  slug: greynoise-session-connection-link-example
- key_count: 2
  name: GreyNoise Intelligence Session Connection Node Example
  slug: greynoise-session-connection-node-example
- key_count: 4
  name: GreyNoise Intelligence Session Connections Response Example
  slug: greynoise-session-connections-response-example
- key_count: 3
  name: GreyNoise Intelligence Session Count Item Example
  slug: greynoise-session-count-item-example
- key_count: 3
  name: GreyNoise Intelligence Session Counts Response Example
  slug: greynoise-session-counts-response-example
- key_count: 12
  name: GreyNoise Intelligence Session Example
  slug: greynoise-session-example
- key_count: 6
  name: GreyNoise Intelligence Session Field Example
  slug: greynoise-session-field-example
- key_count: 1
  name: GreyNoise Intelligence Session Fields Response Example
  slug: greynoise-session-fields-response-example
- key_count: 4
  name: GreyNoise Intelligence Session Pagination Example
  slug: greynoise-session-pagination-example
- key_count: 3
  name: GreyNoise Intelligence Session Request Metadata Example
  slug: greynoise-session-request-metadata-example
- key_count: 3
  name: GreyNoise Intelligence Session Timeseries Item Example
  slug: greynoise-session-timeseries-item-example
- key_count: 2
  name: GreyNoise Intelligence Session Timeseries Point Example
  slug: greynoise-session-timeseries-point-example
- key_count: 4
  name: GreyNoise Intelligence Session Timeseries Response Example
  slug: greynoise-session-timeseries-response-example
- key_count: 4
  name: GreyNoise Intelligence Sessions Response Example
  slug: greynoise-sessions-response-example
- key_count: 1
  name: GreyNoise Intelligence Tags Metadata Example
  slug: greynoise-tags-metadata-example
- key_count: 2
  name: GreyNoise Intelligence Time Series Hassh Entry Example
  slug: greynoise-time-series-hassh-entry-example
- key_count: 10
  name: GreyNoise Intelligence Time Series Http Data Example
  slug: greynoise-time-series-http-data-example
- key_count: 14
  name: GreyNoise Intelligence Time Series Intelligence Example
  slug: greynoise-time-series-intelligence-example
- key_count: 2
  name: GreyNoise Intelligence Time Series Ja3 Entry Example
  slug: greynoise-time-series-ja3-entry-example
- key_count: 8
  name: GreyNoise Intelligence Time Series Raw Data Example
  slug: greynoise-time-series-raw-data-example
- key_count: 2
  name: GreyNoise Intelligence Time Series Record Example
  slug: greynoise-time-series-record-example
- key_count: 0
  name: GreyNoise Intelligence Time Series Response Example
  slug: greynoise-time-series-response-example
- key_count: 2
  name: GreyNoise Intelligence Time Series Scan Entry Example
  slug: greynoise-time-series-scan-entry-example
- key_count: 1
  name: GreyNoise Intelligence Time Series Source Data Example
  slug: greynoise-time-series-source-data-example
- key_count: 2
  name: GreyNoise Intelligence Time Series Ssh Data Example
  slug: greynoise-time-series-ssh-data-example
- key_count: 2
  name: GreyNoise Intelligence Time Series Stats Record Example
  slug: greynoise-time-series-stats-record-example
- key_count: 4
  name: GreyNoise Intelligence Time Series Stats Response Example
  slug: greynoise-time-series-stats-response-example
- key_count: 2
  name: GreyNoise Intelligence Time Series Tcp Data Example
  slug: greynoise-time-series-tcp-data-example
- key_count: 2
  name: GreyNoise Intelligence Time Series Tls Data Example
  slug: greynoise-time-series-tls-data-example
features:
- description: Fast IP enrichment with classification, RIOT trust, ASN, geo, tags, and raw scan/web telemetry.
  name: IP Lookup (Quick + Context)
- description: Bulk IP enrichment up to 10,000 IPs per request.
  name: Multi-IP Lookup
- description: Lucene-style query language across the GreyNoise dataset with rich facets and time-window operators.
  name: GNQL (GreyNoise Query Language)
- description: Aggregate statistics and hourly/daily time-series over a GNQL query window.
  name: GNQL Stats + Recall
- description: Session-level packet capture, connection graphs, time-series, and PCAP export from GreyNoise sensors.
  name: Sessions & PCAP
- description: Per-CVE in-the-wild exploitation evidence; bulk CVE lookup.
  name: CVE Exploitation Telemetry
- description: Post-exploit / C2 callback IP enrichment and aggregate statistics.
  name: Callback IP Intelligence
- description: Trending, anomalous, most-active, and most-recent behavior tags over the GreyNoise dataset.
  name: Tag Trends
- description: Identify benign business-operated traffic to filter false positives.
  name: Business Service Intelligence (RIOT)
- description: Identify command-and-control infrastructure.
  name: C2 Detection
- description: Prioritize CVE remediation by observed in-the-wild exploitation.
  name: Vulnerability Prioritization
- description: Schedule alerts, generate query-based blocklists, and consume GreyNoise feeds.
  name: Alerts, Feeds, and Blocklists
- description: Deploy GreyNoise sensors on owned networks for tailored intelligence.
  name: Project Swarm (sensor program)
- description: Expose GreyNoise enterprise capabilities to LLM agents via Model Context Protocol.
  name: MCP Server for AI Agents
finops:
- has_sources: true
  method: derived
  name: GreyNoise Intelligence Finops
  primary_unit: ''
  service_category: ''
  slug: greynoise-finops
  template: true
image: https://www.greynoise.io/hubfs/Greynoise%20Logo.svg
integrations:
- description: SIEM enrichment via the GreyNoise Splunk app (SA-GreyNoise).
  name: Splunk
- description: TI Feed integration documented for Azure Sentinel.
  name: Microsoft Sentinel
- description: SIEM + SOAR integration via the greynoise-google-secops repository.
  name: Google SecOps (Chronicle) / SecOps SOAR
- description: Native enrichment integration.
  name: CrowdStrike NG-SIEM
- description: GreyNoise enrichment pipeline in Cribl Stream.
  name: Cribl
- description: SOAR playbook content for incident enrichment.
  name: Cortex XSOAR (Demisto)
- description: SOAR integration and playbooks via greynoise-splunk-soar.
  name: Splunk SOAR (Phantom)
- description: SOAR connector via connector-greynoise.
  name: FortiSOAR
- description: SOAR integration via greynoise-swimlane.
  name: Swimlane
- description: SOAR integration documented for Tines.
  name: Tines
- description: TIP integration via greynoise-anomali.
  name: Anomali ThreatStream
- description: TIP integration via misp-modules.
  name: MISP
- description: TIP integration documented.
  name: Recorded Future
- description: TIP integration documented.
  name: ThreatQ
- description: TIP connector via the OpenCTI connectors repo.
  name: OpenCTI
- description: Analyst transforms via greynoise-maltego.
  name: Maltego
- description: Analyst overlay integration.
  name: Polarity
- description: GreyNoise blocklists consumable as External Dynamic Lists (EDLs).
  name: Palo Alto Networks PAN-OS
- description: Open-source enrichment plugin (greynoise-fail2ban).
  name: fail2ban
- description: AI/ML integration plug-in for Copilot for Security.
  name: Microsoft Copilot for Security
- description: Native MCP server for LLM agent integration.
  name: Model Context Protocol (MCP)
- description: Manage alerts and blocklists declaratively (terraform-provider-greynoise).
  name: Terraform
json_schemas:
- name: BusinessServiceIntelligence
  property_count: 8
  slug: greynoise-business-service-intelligence
- name: callback_feed_configuration
  property_count: 14
  slug: greynoise-callback-feed-configuration
- name: callback_feed_configuration_without_name
  property_count: 14
  slug: greynoise-callback-feed-configuration-without-name
- name: CallbackFileResponse
  property_count: 9
  slug: greynoise-callback-file-response
- name: CallbackFileSummary
  property_count: 5
  slug: greynoise-callback-file-summary
- name: CallbackFilterFields
  property_count: 12
  slug: greynoise-callback-filter-fields
- name: CallbackIPDetailResponse
  property_count: 10
  slug: greynoise-callback-ip-detail-response
- name: CallbackIPSummary
  property_count: 10
  slug: greynoise-callback-ip-summary
- name: CallbackIPDetailResponse
  property_count: 10
  slug: greynoise-callback-ipdetail-response
- name: CallbackListIPsRequest
  property_count: 2
  slug: greynoise-callback-list-i-ps-request
- name: CallbackListIPsResponse
  property_count: 4
  slug: greynoise-callback-list-i-ps-response
- name: CallbackListIPsRequest
  property_count: 14
  slug: greynoise-callback-list-ips-request
- name: CallbackListIPsResponse
  property_count: 4
  slug: greynoise-callback-list-ips-response
- name: CallbackOverviewResponse
  property_count: 14
  slug: greynoise-callback-overview-response
- name: CallbackThreatNameStat
  property_count: 3
  slug: greynoise-callback-threat-name-stat
- name: CommunityResponse
  property_count: 8
  slug: greynoise-community-response
- name: CVEAdvancedResponse
  property_count: 6
  slug: greynoise-cve-advanced-response
- name: CVEBasicResponse
  property_count: 4
  slug: greynoise-cve-basic-response
- name: CVEDetails
  property_count: 6
  slug: greynoise-cve-details
- name: CVEExploitationActivity
  property_count: 7
  slug: greynoise-cve-exploitation-activity
- name: CVEExploitationDetails
  property_count: 4
  slug: greynoise-cve-exploitation-details
- name: CVEExploitationStats
  property_count: 3
  slug: greynoise-cve-exploitation-stats
- name: CVEMinimalResponse
  property_count: 2
  slug: greynoise-cve-minimal-response
- name: CVETimeline
  property_count: 4
  slug: greynoise-cve-timeline
- name: CVEAdvancedResponse
  property_count: 6
  slug: greynoise-cveadvanced-response
- name: CVEBasicResponse
  property_count: 4
  slug: greynoise-cvebasic-response
- name: CVEMinimalResponse
  property_count: 2
  slug: greynoise-cveminimal-response
- name: feed_configuration
  property_count: 6
  slug: greynoise-feed-configuration
- name: feed_configuration_without_name
  property_count: 6
  slug: greynoise-feed-configuration-without-name
- name: GNQLStats
  property_count: 4
  slug: greynoise-gnql-stats
- name: GNQLIPContextV3
  property_count: 3
  slug: greynoise-gnqlip-context-v3
- name: GNQLStats
  property_count: 4
  slug: greynoise-gnqlstats
- name: GNQLV3ResponseMetadata
  property_count: 7
  slug: greynoise-gnqlv3-response-metadata
- name: GNQLV3Response
  property_count: 2
  slug: greynoise-gnqlv3-response
- name: InternetScannerIntelligence
  property_count: 16
  slug: greynoise-internet-scanner-intelligence
- name: IpResponseMetadataV3
  property_count: 3
  slug: greynoise-ip-response-metadata-v3
- name: IPResponseV3
  property_count: 4
  slug: greynoise-ip-response-v3
- name: IPResponseV3Tags
  property_count: 11
  slug: greynoise-ip-response-v3-tags
- name: IPTimelineResponse
  property_count: 2
  slug: greynoise-ip-timeline-response
- name: IPResponseV3
  property_count: 4
  slug: greynoise-ipresponse-v3
- name: IPTimelineResponse
  property_count: 2
  slug: greynoise-iptimeline-response
- name: MetadataV3
  property_count: 24
  slug: greynoise-metadata-v3
- name: MultiIpRequest
  property_count: 1
  slug: greynoise-multi-ip-request
- name: MultiIPResponseV3
  property_count: 2
  slug: greynoise-multi-ip-response-v3
- name: MultiIPResponseV3
  property_count: 2
  slug: greynoise-multi-ipresponse-v3
- name: QuickBusinessServiceIntelligence
  property_count: 2
  slug: greynoise-quick-business-service-intelligence
- name: QuickGNQLV3Response
  property_count: 2
  slug: greynoise-quick-gnqlv3-response
- name: QuickInternetScannerIntelligence
  property_count: 2
  slug: greynoise-quick-internet-scanner-intelligence
- name: QuickIpProfile
  property_count: 3
  slug: greynoise-quick-ip-profile
- name: QuickMultiIPResponseV3
  property_count: 2
  slug: greynoise-quick-multi-ip-response-v3
- name: QuickMultiIPResponseV3
  property_count: 2
  slug: greynoise-quick-multi-ipresponse-v3
- name: scan_deployment
  property_count: 11
  slug: greynoise-scan-deployment
- name: scan_deployment_without_name
  property_count: 11
  slug: greynoise-scan-deployment-without-name
- name: SessionConnectionLink
  property_count: 3
  slug: greynoise-session-connection-link
- name: SessionConnectionNode
  property_count: 2
  slug: greynoise-session-connection-node
- name: SessionConnectionsResponse
  property_count: 4
  slug: greynoise-session-connections-response
- name: SessionCountItem
  property_count: 3
  slug: greynoise-session-count-item
- name: SessionCountsResponse
  property_count: 3
  slug: greynoise-session-counts-response
- name: SessionField
  property_count: 6
  slug: greynoise-session-field
- name: SessionFieldsResponse
  property_count: 1
  slug: greynoise-session-fields-response
- name: SessionPagination
  property_count: 4
  slug: greynoise-session-pagination
- name: SessionRequestMetadata
  property_count: 3
  slug: greynoise-session-request-metadata
- name: Session
  property_count: 12
  slug: greynoise-session
- name: SessionTimeseriesItem
  property_count: 3
  slug: greynoise-session-timeseries-item
- name: SessionTimeseriesPoint
  property_count: 2
  slug: greynoise-session-timeseries-point
- name: SessionTimeseriesResponse
  property_count: 4
  slug: greynoise-session-timeseries-response
- name: SessionsResponse
  property_count: 4
  slug: greynoise-sessions-response
- name: TagsMetadata
  property_count: 1
  slug: greynoise-tags-metadata
- name: TimeSeriesHASSHEntry
  property_count: 2
  slug: greynoise-time-series-hassh-entry
- name: TimeSeriesHTTPData
  property_count: 10
  slug: greynoise-time-series-http-data
- name: TimeSeriesIntelligence
  property_count: 14
  slug: greynoise-time-series-intelligence
- name: TimeSeriesJA3Entry
  property_count: 2
  slug: greynoise-time-series-ja3-entry
- name: TimeSeriesRawData
  property_count: 8
  slug: greynoise-time-series-raw-data
- name: TimeSeriesRecord
  property_count: 2
  slug: greynoise-time-series-record
- name: TimeSeriesResponse
  property_count: 0
  slug: greynoise-time-series-response
- name: TimeSeriesScanEntry
  property_count: 2
  slug: greynoise-time-series-scan-entry
- name: TimeSeriesSourceData
  property_count: 1
  slug: greynoise-time-series-source-data
- name: TimeSeriesSSHData
  property_count: 2
  slug: greynoise-time-series-ssh-data
- name: TimeSeriesStatsRecord
  property_count: 2
  slug: greynoise-time-series-stats-record
- name: TimeSeriesStatsResponse
  property_count: 4
  slug: greynoise-time-series-stats-response
- name: TimeSeriesTCPData
  property_count: 2
  slug: greynoise-time-series-tcp-data
- name: TimeSeriesTLSData
  property_count: 2
  slug: greynoise-time-series-tls-data
json_structures:
- name: GreyNoise Intelligence Business Service Intelligence Structure
  property_count: 8
  slug: greynoise-business-service-intelligence-structure
- name: GreyNoise Intelligence Callback File Response Structure
  property_count: 9
  slug: greynoise-callback-file-response-structure
- name: GreyNoise Intelligence Callback File Summary Structure
  property_count: 5
  slug: greynoise-callback-file-summary-structure
- name: GreyNoise Intelligence Callback Filter Fields Structure
  property_count: 12
  slug: greynoise-callback-filter-fields-structure
- name: GreyNoise Intelligence Callback Ip Detail Response Structure
  property_count: 10
  slug: greynoise-callback-ip-detail-response-structure
- name: GreyNoise Intelligence Callback Ip Summary Structure
  property_count: 10
  slug: greynoise-callback-ip-summary-structure
- name: GreyNoise Intelligence Callback List I Ps Request Structure
  property_count: 0
  slug: greynoise-callback-list-i-ps-request-structure
- name: GreyNoise Intelligence Callback List I Ps Response Structure
  property_count: 4
  slug: greynoise-callback-list-i-ps-response-structure
- name: GreyNoise Intelligence Callback Overview Response Structure
  property_count: 14
  slug: greynoise-callback-overview-response-structure
- name: GreyNoise Intelligence Callback Threat Name Stat Structure
  property_count: 3
  slug: greynoise-callback-threat-name-stat-structure
- name: GreyNoise Intelligence Community Response Structure
  property_count: 8
  slug: greynoise-community-response-structure
- name: GreyNoise Intelligence Cve Advanced Response Structure
  property_count: 6
  slug: greynoise-cve-advanced-response-structure
- name: GreyNoise Intelligence Cve Basic Response Structure
  property_count: 4
  slug: greynoise-cve-basic-response-structure
- name: GreyNoise Intelligence Cve Details Structure
  property_count: 6
  slug: greynoise-cve-details-structure
- name: GreyNoise Intelligence Cve Exploitation Activity Structure
  property_count: 7
  slug: greynoise-cve-exploitation-activity-structure
- name: GreyNoise Intelligence Cve Exploitation Details Structure
  property_count: 4
  slug: greynoise-cve-exploitation-details-structure
- name: GreyNoise Intelligence Cve Exploitation Stats Structure
  property_count: 3
  slug: greynoise-cve-exploitation-stats-structure
- name: GreyNoise Intelligence Cve Minimal Response Structure
  property_count: 2
  slug: greynoise-cve-minimal-response-structure
- name: GreyNoise Intelligence Cve Timeline Structure
  property_count: 4
  slug: greynoise-cve-timeline-structure
- name: GreyNoise Intelligence Gnql Stats Structure
  property_count: 4
  slug: greynoise-gnql-stats-structure
- name: GreyNoise Intelligence Gnqlip Context V3 Structure
  property_count: 3
  slug: greynoise-gnqlip-context-v3-structure
- name: GreyNoise Intelligence Gnqlv3 Response Metadata Structure
  property_count: 7
  slug: greynoise-gnqlv3-response-metadata-structure
- name: GreyNoise Intelligence Gnqlv3 Response Structure
  property_count: 2
  slug: greynoise-gnqlv3-response-structure
- name: GreyNoise Intelligence Internet Scanner Intelligence Structure
  property_count: 16
  slug: greynoise-internet-scanner-intelligence-structure
- name: GreyNoise Intelligence Ip Response Metadata V3 Structure
  property_count: 3
  slug: greynoise-ip-response-metadata-v3-structure
- name: GreyNoise Intelligence Ip Response V3 Structure
  property_count: 4
  slug: greynoise-ip-response-v3-structure
- name: GreyNoise Intelligence Ip Response V3 Tags Structure
  property_count: 11
  slug: greynoise-ip-response-v3-tags-structure
- name: GreyNoise Intelligence Ip Timeline Response Structure
  property_count: 2
  slug: greynoise-ip-timeline-response-structure
- name: GreyNoise Intelligence Metadata V3 Structure
  property_count: 24
  slug: greynoise-metadata-v3-structure
- name: GreyNoise Intelligence Multi Ip Request Structure
  property_count: 1
  slug: greynoise-multi-ip-request-structure
- name: GreyNoise Intelligence Multi Ip Response V3 Structure
  property_count: 2
  slug: greynoise-multi-ip-response-v3-structure
- name: GreyNoise Intelligence Quick Business Service Intelligence Structure
  property_count: 2
  slug: greynoise-quick-business-service-intelligence-structure
- name: GreyNoise Intelligence Quick Gnqlv3 Response Structure
  property_count: 2
  slug: greynoise-quick-gnqlv3-response-structure
- name: GreyNoise Intelligence Quick Internet Scanner Intelligence Structure
  property_count: 2
  slug: greynoise-quick-internet-scanner-intelligence-structure
- name: GreyNoise Intelligence Quick Ip Profile Structure
  property_count: 3
  slug: greynoise-quick-ip-profile-structure
- name: GreyNoise Intelligence Quick Multi Ip Response V3 Structure
  property_count: 2
  slug: greynoise-quick-multi-ip-response-v3-structure
- name: GreyNoise Intelligence Session Connection Link Structure
  property_count: 3
  slug: greynoise-session-connection-link-structure
- name: GreyNoise Intelligence Session Connection Node Structure
  property_count: 2
  slug: greynoise-session-connection-node-structure
- name: GreyNoise Intelligence Session Connections Response Structure
  property_count: 4
  slug: greynoise-session-connections-response-structure
- name: GreyNoise Intelligence Session Count Item Structure
  property_count: 3
  slug: greynoise-session-count-item-structure
- name: GreyNoise Intelligence Session Counts Response Structure
  property_count: 3
  slug: greynoise-session-counts-response-structure
- name: GreyNoise Intelligence Session Field Structure
  property_count: 6
  slug: greynoise-session-field-structure
- name: GreyNoise Intelligence Session Fields Response Structure
  property_count: 1
  slug: greynoise-session-fields-response-structure
- name: GreyNoise Intelligence Session Pagination Structure
  property_count: 4
  slug: greynoise-session-pagination-structure
- name: GreyNoise Intelligence Session Request Metadata Structure
  property_count: 3
  slug: greynoise-session-request-metadata-structure
- name: GreyNoise Intelligence Session Structure
  property_count: 12
  slug: greynoise-session-structure
- name: GreyNoise Intelligence Session Timeseries Item Structure
  property_count: 3
  slug: greynoise-session-timeseries-item-structure
- name: GreyNoise Intelligence Session Timeseries Point Structure
  property_count: 2
  slug: greynoise-session-timeseries-point-structure
- name: GreyNoise Intelligence Session Timeseries Response Structure
  property_count: 4
  slug: greynoise-session-timeseries-response-structure
- name: GreyNoise Intelligence Sessions Response Structure
  property_count: 4
  slug: greynoise-sessions-response-structure
- name: GreyNoise Intelligence Tags Metadata Structure
  property_count: 1
  slug: greynoise-tags-metadata-structure
- name: GreyNoise Intelligence Time Series Hassh Entry Structure
  property_count: 2
  slug: greynoise-time-series-hassh-entry-structure
- name: GreyNoise Intelligence Time Series Http Data Structure
  property_count: 10
  slug: greynoise-time-series-http-data-structure
- name: GreyNoise Intelligence Time Series Intelligence Structure
  property_count: 14
  slug: greynoise-time-series-intelligence-structure
- name: GreyNoise Intelligence Time Series Ja3 Entry Structure
  property_count: 2
  slug: greynoise-time-series-ja3-entry-structure
- name: GreyNoise Intelligence Time Series Raw Data Structure
  property_count: 8
  slug: greynoise-time-series-raw-data-structure
- name: GreyNoise Intelligence Time Series Record Structure
  property_count: 2
  slug: greynoise-time-series-record-structure
- name: GreyNoise Intelligence Time Series Response Structure
  property_count: 0
  slug: greynoise-time-series-response-structure
- name: GreyNoise Intelligence Time Series Scan Entry Structure
  property_count: 2
  slug: greynoise-time-series-scan-entry-structure
- name: GreyNoise Intelligence Time Series Source Data Structure
  property_count: 1
  slug: greynoise-time-series-source-data-structure
- name: GreyNoise Intelligence Time Series Ssh Data Structure
  property_count: 2
  slug: greynoise-time-series-ssh-data-structure
- name: GreyNoise Intelligence Time Series Stats Record Structure
  property_count: 2
  slug: greynoise-time-series-stats-record-structure
- name: GreyNoise Intelligence Time Series Stats Response Structure
  property_count: 4
  slug: greynoise-time-series-stats-response-structure
- name: GreyNoise Intelligence Time Series Tcp Data Structure
  property_count: 2
  slug: greynoise-time-series-tcp-data-structure
- name: GreyNoise Intelligence Time Series Tls Data Structure
  property_count: 2
  slug: greynoise-time-series-tls-data-structure
jsonld:
- class_count: 81
  name: Greynoise Context
  property_count: 186
  slug: greynoise-context
layout: provider
modified: '2026-05-30'
name: GreyNoise Intelligence
nav: Providers
network: true
overview: 'GreyNoise Intelligence publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Callback API, Community API, CVE API, and 12 more. Tagged areas include Security, Threat Intelligence, Cybersecurity, IP Reputation, and Vulnerability Management.


  The GreyNoise Intelligence catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  GreyNoise Intelligence''s developer surface includes CLI, documentation, authentication, developer console, signup flow, pricing, support, and 68 more developer resources.'
plans:
- name: GreyNoise Intelligence Plans Pricing
  plan_count: 4
  slug: greynoise-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 6
  name: GreyNoise Intelligence Rate Limits
  slug: greynoise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: GreyNoise Intelligence — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: greynoise-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: GreyNoise Intelligence API Rules
  rule_count: 69
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 17
  slug: greynoise-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: GreyNoise Intelligence API Rules
  rule_count: 42
  severity_counts:
    error: 15
    hint: 0
    info: 3
    warn: 24
  slug: greynoise-spectral-rules
score:
  band: exemplar
  composite: 73.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 15.1
      score: 27.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.15
  coverage:
    artifact_dirs: 47
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 79.8
    contract_governance: 45.5
    contract_quality: 73.5
    developer_ergonomics: 89.0
    discoverability: 91.1
    operational_transparency: 40.5
  previous_composite: 73.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 6.7
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/greynoise/greynoise-2026-06-20T182405.png
security:
- kind: authentication
  name: GreyNoise Intelligence Authentication
  slug: greynoise-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GreyNoise Intelligence Domain Security
  slug: greynoise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: greynoise-ip-lookup
  slug: greynoise-ip-lookup
  url: https://artifacts.apis.io/greynoise/skills/greynoise-ip-lookup.md
slug: greynoise
solutions:
- description: Free tier for individual researchers; Community API only.
  name: Community (Free)
- description: Entry-level paid tier with Enterprise + GNQL API access.
  name: Standard
- description: Most-popular tier with 30-day lookback and 2-hour freshness.
  name: Advanced
- description: Premium tier with hourly freshness, 90-day lookback, and unlimited alerts/feeds/blocklists.
  name: Elite
tags:
- Security
- Threat Intelligence
- Cybersecurity
- IP Reputation
- Vulnerability Management
- Network Telemetry
- SOC Automation
- Public APIs
use_cases:
- description: Drop alerts on IPs known to be benign internet noise to reduce SOC workload.
  name: Alert triage
- description: Enrich indicators of compromise with classification, tags, and historical activity during investigations.
  name: Incident response enrichment
- description: Hunt across GreyNoise sensor telemetry for emerging campaigns or specific TTPs.
  name: Threat hunting
- description: Reorder remediation queues by which CVEs are actively exploited in the wild.
  name: Vulnerability prioritization
- description: Generate query-based blocklists to ingest into firewalls and edge platforms.
  name: Perimeter defense
- description: Let LLM agents call GreyNoise through the MCP server during automated triage and reporting.
  name: AI-assisted SOC
website: https://www.greynoise.io
---
