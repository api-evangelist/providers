---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: proweblook-com Agentic Access
  operation_count: 29
  slug: proweblook-com-agentic-access
  summary_line: 29 operations · 4 acting
api_count: 1
apis:
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  description: Account management and balance
  name: proweblook-com Account API
  phrasing_intents:
  - id: checkBalance
    intent: Check my API credit balance
    question: How many WhatsApp verification credits do I have left?
  phrasing_ops: 1
  slug: proweblook-com-account-api
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  description: AI/LLM brand visibility auditing
  name: proweblook-com AI Audit API
  phrasing_intents:
  - id: runAudit
    intent: Run an AI visibility audit
    question: How do I see how AI models like ChatGPT and Claude recommend my brand?
  - id: getAudit
    intent: Get full AI visibility audit results
    question: Where can I read the full AI visibility audit results?
  - id: getAuditSummary
    intent: Get an AI visibility audit summary
    question: Can I get a quick summary of my AI visibility audit?
  phrasing_ops: 3
  slug: proweblook-com-ai-audit-api
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  description: Email address verification
  name: proweblook-com Email API
  phrasing_intents:
  - id: verifyEmailLookup
    intent: Check an email address for deliverability
    question: Is this email address valid and deliverable?
  - id: verifyEmail
    intent: Legacy email deliverability check
    question: Is there a legacy endpoint for checking an email address?
  - id: verifyEmailCronCompatible
    intent: Cron-compatible email verification
    question: Is there a cron-friendly version of the email check?
  phrasing_ops: 3
  slug: proweblook-com-email-api
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  description: IP address geolocation
  name: proweblook-com IP API
  phrasing_intents:
  - id: checkGeoIP
    intent: Look up geolocation for an IP address
    question: What country, ISP and timezone is an IP address in?
  - id: checkGeoIPCompatible
    intent: Look up geolocation via the legacy path
    question: Is there an older compatible endpoint for Geo IP lookups?
  phrasing_ops: 2
  slug: proweblook-com-ip-api
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  description: Phone number validation and caller identification
  name: proweblook-com Phone API
  phrasing_intents:
  - id: validatePhoneNumberGet
    intent: Validate and enrich a phone number
    question: How do I check whether a phone number is valid and get its country and carrier?
  - id: validatePhoneNumberPost
    intent: Validate a phone number with a JSON body
    question: Can I send a phone number validation request in a JSON body instead of the query string?
  - id: callerIdLookup
    intent: Look up a caller ID by phone number
    question: How do I find out who owns a phone number?
  phrasing_ops: 3
  slug: proweblook-com-phone-api
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  description: Social media scraping (Reddit, X/Twitter, LinkedIn), Google SERP, and URL scrape
  name: proweblook-com Scraping API
  phrasing_intents:
  - id: searchReddit
    intent: Search public Reddit, X or LinkedIn posts
    question: How do I search a subreddit for a keyword?
  - id: scrapeRedditPost
    intent: Extract a Reddit, X or LinkedIn post
    question: How do I pull the full text and comments from a Reddit post?
  - id: searchTwitter
    intent: Search posts on X (Twitter)
    question: Can I search posts on X for a keyword and get engagement metrics?
  - id: scrapeTwitterPost
    intent: Extract a full X (Twitter) post
    question: How do I get the full text, author and engagement metrics of a single X post?
  - id: scrapeTwitterComments
    intent: Extract comments on an X (Twitter) post
    question: How do I get the replies to a specific X post?
  - id: scrapeUrl
    intent: Scrape a URL for content and a screenshot
    question: How do I scrape a webpage and get its markdown, HTML and links in one call?
  - id: googleSerp
    intent: Get Google Search results
    question: How do I get Google's organic search results for a keyword?
  phrasing_ops: 7
  slug: proweblook-com-scraping-api
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  description: Blacklist and spam scoring
  name: proweblook-com Security API
  phrasing_intents:
  - id: checkBlacklistMonolith
    intent: Check an IP, domain or URL against spam sources
    question: Is this IP address on any spam blacklists?
  - id: checkBlacklist
    intent: Check if a phone or email is on a blacklist
    question: Is this phone number on any blacklists?
  - id: checkSpam
    intent: Score an email subject or body for spam
    question: How spammy is an email subject or body on a 0-100 scale?
  phrasing_ops: 3
  slug: proweblook-com-security-api
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: System health and status
  name: proweblook-com System API
  phrasing_intents:
  - id: getStatus
    intent: Check whether the ProWebLook API is up
    question: Is the ProWebLook API currently running?
  phrasing_ops: 1
  slug: proweblook-com-system-api
- baseURL: https://proweblook.com/api/v1
  baseurl_source: declared
  description: WhatsApp number verification, including lookup-host validation and batch
  name: proweblook-com Whats App API
  phrasing_intents:
  - id: checkWhatsAppNumber
    intent: Check WhatsApp presence without messaging
    question: Does a WhatsApp number exist without sending it a message?
  - id: sendWhatsAppMessage
    intent: Send a WhatsApp message
    question: How do I send a text message to a WhatsApp number?
  - id: validateWhatsApp
    intent: Check WhatsApp presence and business status
    question: Is a phone number a WhatsApp user and does it have a business profile?
  - id: validateWhatsAppPost
    intent: Validate WhatsApp number with a POST body
    question: Can I send a WhatsApp validation request in a JSON body?
  - id: submitWhatsAppBatch
    intent: Submit a batch of WhatsApp numbers for validation
    question: How do I validate up to 1,000 WhatsApp numbers at once?
  - id: pollWhatsAppBatch
    intent: Poll a WhatsApp batch validation
    question: How do I check the results of a WhatsApp batch validation?
  phrasing_ops: 6
  slug: proweblook-com-whats-app-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/proweblook-com/capabilities/proweblook-com-capability-edges.yml
  title: proweblook-com Business Capability Map
  type: CapabilityMap
  url: capabilities/proweblook-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/proweblook-com/agentic-access/proweblook-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proweblook-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/proweblook-com/rules/proweblook-com-rules.yml
  title: ''
  type: Spectral
  url: rules/proweblook-com-rules.yml
- group: design
  href: https://artifacts.apis.io/proweblook-com/json-ld/proweblook-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proweblook-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/proweblook-com/vocabulary/proweblook-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proweblook-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/proweblook-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/proweblook-com/data-model/proweblook-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proweblook-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/proweblook-com/authentication/proweblook-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proweblook-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/proweblook-com/errors/proweblook-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proweblook-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proweblook-com/conformance/proweblook-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proweblook-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proweblook-com/llms/proweblook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proweblook-com-llms.txt
- group: other
  href: https://artifacts.apis.io/proweblook-com/a2a/proweblook-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/proweblook-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/proweblook-com/mcp/proweblook-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proweblook-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/proweblook-com/well-known/proweblook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proweblook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/proweblook-com/hosts/proweblook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proweblook-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/proweblook-com/packages/proweblook-com-packages.yml
  title: ''
  type: SDKs
  url: packages/proweblook-com-packages.yml
- group: build
  href: https://artifacts.apis.io/proweblook-com/packages/proweblook-com-packages.yml
  title: ''
  type: Packages
  url: packages/proweblook-com-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://proweblook.com/playground
- group: start
  title: ''
  type: Login
  url: https://proweblook.com/auth/signin
- group: auth
  href: https://artifacts.apis.io/proweblook-com/security/proweblook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proweblook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proweblook.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://proweblook.com/tools/
- group: docs
  title: ''
  type: Documentation
  url: https://proweblook.com/tools/
- group: docs
  title: ''
  type: APIReference
  url: https://proweblook.com/whatsapp-number-checker
- group: start
  title: ''
  type: GettingStarted
  url: https://proweblook.com/tools/
- group: operate
  title: ''
  type: Support
  url: https://proweblook.com/contact
- group: company
  title: ''
  type: Blog
  url: https://proweblook.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proweblook
- group: commercial
  title: ''
  type: Pricing
  url: https://proweblook.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proweblook.com/generic/terms_conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proweblook.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/proweblook-com/terms/proweblook-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/proweblook-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/proweblook-com/privacy/proweblook-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proweblook-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/proweblook-com/ai-preferences/proweblook-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/proweblook-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/proweblook-com/data-license/proweblook-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/proweblook-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.proweblook.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.proweblook.com/.well-known/skills/index.json
created: '2026-10-31'
description: ProWebLook provides a versatile API toolkit for real-time verification of phone numbers, WhatsApp contacts, caller ID, email addresses, and IP/geolocation data. Their platform offers flexible pricing, extensive documentation, and developer tools to enhance communication security and user experience across global markets.
image: https://proweblook.com/upload/7c772ed5ff95dc565c4a884ff0173b2e.png
json_schemas:
- name: AuditRunRequest
  property_count: 3
  slug: proweblook-com-audit-run-request
- name: BalanceResponse
  property_count: 5
  slug: proweblook-com-balance-response
- name: EmailCheckResponse
  property_count: 8
  slug: proweblook-com-email-check-response
- name: GeoIPResponse
  property_count: 16
  slug: proweblook-com-geo-ipresponse
- name: PhoneNumberInput
  property_count: 0
  slug: proweblook-com-phone-number-input
- name: StatusResponse
  property_count: 2
  slug: proweblook-com-status-response
- name: WhatsAppCheckResponse
  property_count: 5
  slug: proweblook-com-whats-app-check-response
jsonld:
- class_count: 11
  name: Proweblook Com Context
  property_count: 50
  slug: proweblook-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.proweblook.com.
  name: proweblook-com MCP Server
  slug: proweblook-com-mcp-yml
modified: '2026-10-31'
name: proweblook-com
nav: Providers
network: true
overview: 'proweblook-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, AI Audit API, Email API, and 6 more. Tagged areas include Verification, Communications, Security, and Data.


  The proweblook-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  proweblook-com''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 0
  name: proweblook-com Rate Limits
  slug: proweblook-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: proweblook-com API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 7
  slug: proweblook-com-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.04
  coverage:
    artifact_dirs: 43
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 76.0
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/proweblook-com/proweblook-com-2026-11-03T141653.png
security:
- kind: authentication
  name: proweblook-com Authentication
  slug: proweblook-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: proweblook-com Domain Security
  slug: proweblook-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: proweblook
  slug: proweblook-com-proweblook
  url: https://artifacts.apis.io/proweblook-com/skills/proweblook-com-proweblook.md
slug: proweblook-com
tags:
- Verification
- Communications
- Security
- Data
website: https://proweblook.com/
---
