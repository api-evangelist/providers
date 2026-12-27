---
access_model:
  confidence: high
  label: Paid plans with a 14-day free trial
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://www.callrail.com/pricing
  - plans/callrail-plans-pricing.yml
  - authentication
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CallRail Agentic Access
  operation_count: 8
  slug: callrail-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- description: REST API providing programmatic access to CallRail accounts, companies, tracking numbers, calls, text messages, form submissions, users, tags, and integrations. Requests authenticate via the HTTP head
  name: CallRail v3 API
  slug: v3-api
- description: CallRail's hosted Model Context Protocol server. Connects a CallRail account directly to AI assistants (Claude.ai, Claude Desktop, ChatGPT) over OAuth 2.0, exposing 36 tools — 22 read tools across acc
  name: CallRail MCP Server
  slug: mcp
- baseURL: https://api.callrail.com/v3/
  baseurl_source: declared
  description: The Accounts API from CallRail — 2 operation(s) for accounts.
  name: CallRail Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts
    question: Which CallRail accounts can my API key access?
  - id: getAccount
    intent: Retrieve an account
    question: What are the details of one account?
  phrasing_ops: 2
  slug: callrail-accounts-api
- baseURL: https://api.callrail.com/v3/
  baseurl_source: declared
  description: The Calls API from CallRail — 6 operation(s) for calls, including summary and time series reporting.
  name: CallRail Calls API
  phrasing_intents:
  - id: listCalls
    intent: List calls in an account
    question: How do I pull all the calls into an account?
  - id: createCall
    intent: Make an outbound call
    question: How do I make an outbound call from a business number?
  - id: getCall
    intent: Retrieve a call
    question: How do I read the details of one call?
  - id: updateCall
    intent: Update a call's notes, tags or lead status
    question: How do I mark a call as spam or change its lead status?
  - id: getCallSummary
    intent: Summarize calls by source, keyword or campaign
    question: How many calls came in from each keyword or campaign?
  - id: getCallTimeseries
    intent: Get call counts over time
    question: How have call volumes trended over time?
  phrasing_ops: 6
  slug: callrail-calls-api
artifact_total: 22
asyncapis:
- description: ''
  name: Callrail Webhooks
  slug: callrail-webhooks
collections:
- collection_type: open
  name: CallRail v3 Accounts API
  slug: open-callrail-accounts-api
- collection_type: open
  name: CallRail v3 Accounts Calls API
  slug: open-callrail-calls-api
- collection_type: open
  name: CallRail v3 API
  slug: open-callrail
common:
- group: auth
  href: https://artifacts.apis.io/callrail/security/callrail-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/callrail-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.callrail.com/security
- group: design
  href: https://artifacts.apis.io/callrail/conformance/callrail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callrail-conformance.yml
- group: auth
  href: https://artifacts.apis.io/callrail/security/callrail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callrail-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.callrail.com/security/disclosure
- group: agent
  href: https://artifacts.apis.io/callrail/agentic-access/callrail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/callrail-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/callrail/security/callrail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callrail-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/callrail/authentication/callrail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callrail-authentication.yml
- group: design
  href: https://artifacts.apis.io/callrail/conventions/callrail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callrail-conventions.yml
- group: design
  href: https://artifacts.apis.io/callrail/errors/callrail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callrail-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/callrail/rate-limits/callrail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callrail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callrail/plans/callrail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callrail-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callrail/data-model/callrail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callrail-data-model.yml
- group: design
  href: https://artifacts.apis.io/callrail/lifecycle/callrail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callrail-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.callrail.com/
- group: operate
  href: https://artifacts.apis.io/callrail/changelog/callrail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/callrail-changelog.yml
- group: design
  href: https://artifacts.apis.io/callrail/asyncapi/callrail-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/callrail-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/callrail/mcp/callrail-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callrail-mcp.yml
- group: build
  href: https://artifacts.apis.io/callrail/mcp/callrail-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/callrail-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/callrail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/callrail/llms/callrail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callrail-llms.txt
- group: build
  href: https://artifacts.apis.io/callrail/packages/callrail-packages.yml
  title: ''
  type: Packages
  url: packages/callrail-packages.yml
- group: design
  href: https://artifacts.apis.io/callrail/components/callrail-components.yml
  title: ''
  type: Components
  url: components/callrail-components.yml
- group: company
  title: ''
  type: Website
  url: https://www.callrail.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.callrail.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.callrail.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.callrail.com/#api
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.callrail.com/#getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.callrail.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.callrail.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.callrail.com/authenticate
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.callrail.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.callrail.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.callrail.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://support.callrail.com/hc/en-us/community/topics
- group: company
  title: ''
  type: Blog
  url: https://www.callrail.com/learn
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CallRail
- group: build
  title: ''
  type: Integrations
  url: https://www.callrail.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/callrail
- group: commercial
  href: https://artifacts.apis.io/callrail/terms/callrail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callrail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callrail/privacy/callrail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callrail-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callrail/compliance/callrail-compliance.yml
  title: ''
  type: Attestations
  url: compliance/callrail-compliance.yml
- group: other
  href: https://artifacts.apis.io/callrail/eligibility/callrail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callrail-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/callrail/ai-preferences/callrail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/callrail-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/callrail/data-license/callrail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/callrail-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/callrail/callrail-agency-toolkit
created: '2026-05-11'
description: CallRail is a call tracking and conversation intelligence platform that attributes phone calls, texts, and form fills to marketing campaigns and applies AI-powered transcription, sentiment, and lead scoring to inbound conversations. The CallRail v3 API is a REST/JSON interface exposing accounts, companies, trackers, calls, texts, form submissions, and integrations. Authentication uses an account API key passed in the HTTP Authorization header against a base URL of https://api.callrail.com/v3/.
finops:
- has_sources: true
  method: derived
  name: CallRail Finops
  primary_unit: api calls
  service_category: ''
  slug: callrail-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/callrail.png
layout: provider
mcp_servers:
- description: 'CallRail publishes a hosted Model Context Protocol server documented in the MCP section of the v3 API reference. It is a read-only interface by default (a separate set of write tools is also exposed) '
  name: CallRail MCP Server
  slug: callrail
modified: '2026-08-14'
name: CallRail
nav: Providers
network: true
overview: 'CallRail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Calls API, and 2 more. Tagged areas include Call Tracking, Conversation Intelligence, Marketing Attribution, Lead Tracking, and Telephony.


  The CallRail catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CallRail''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, signup flow, and 39 more developer resources.'
plans:
- name: CallRail Plans Pricing
  plan_count: 8
  slug: callrail-plans-pricing
- name: CallRail Price Estimates
  plan_count: 0
  slug: callrail-price-estimates
random_paper: 36
rate_limits:
- limit_count: 6
  name: CallRail Rate Limits
  slug: callrail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: CallRail API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: callrail-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.5
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 45.9
    discoverability: 71.7
    operational_transparency: 61.9
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/callrail/callrail-2026-06-20T173850.png
security:
- kind: authentication
  name: CallRail Authentication
  slug: callrail-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: CallRail Domain Security
  slug: callrail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CallRail Vulnerability Disclosure
  slug: callrail-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: CallRail Trust Center
  slug: callrail-trust-center
  summary_line: ISO 42001, SOC 2 Type II, HIPAA/HITECH, PCI, GDPR, CCPA
skill_count: 3
skills:
- name: Build a CallRail call attribution report
  slug: callrail-attribution-report
  url: https://artifacts.apis.io/callrail/skills/callrail-attribution-report.md
- name: Place an outbound call through CallRail
  slug: callrail-place-outbound-call
  url: https://artifacts.apis.io/callrail/skills/callrail-place-outbound-call.md
- name: Triage and annotate CallRail calls
  slug: callrail-triage-calls
  url: https://artifacts.apis.io/callrail/skills/callrail-triage-calls.md
slug: callrail
tags:
- Call Tracking
- Conversation Intelligence
- Marketing Attribution
- Lead Tracking
- Telephony
- Analytics
- Form Tracking
- Attribution
website: https://www.callrail.com
---
