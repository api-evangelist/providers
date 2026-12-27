---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 43.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sms.cresclab.com/api
  baseurl_source: declared
  description: Bulk (1-to-many) SMS. Small batches dispatch inline; >30 recipients queue asynchronously.
  name: Crescendo Lab Broadcast API
  phrasing_intents:
  - id: createBroadcast
    intent: Send a 1-to-many SMS broadcast
    question: How do I send the same text to many recipients at once?
  - id: listBroadcasts
    intent: List SMS broadcasts with delivery stats
    question: Which SMS broadcasts have I sent and how many were delivered or failed?
  phrasing_ops: 2
  slug: crescendo-lab-broadcast-api
- baseURL: https://sms.cresclab.com/api
  baseurl_source: declared
  description: Address book with NCC-consent tracking.
  name: Crescendo Lab Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: How do I find a contact by phone number?
  - id: createContact
    intent: Add a contact
    question: How do I add a single contact with consent?
  phrasing_ops: 2
  slug: crescendo-lab-contacts-api
- baseURL: https://sms.cresclab.com/api
  baseurl_source: declared
  description: Transactional (1-to-1) SMS send + status.
  name: Crescendo Lab SMS API
  phrasing_intents:
  - id: sendSms
    intent: Send a transactional SMS
    question: How do I send a one-off OTP or order reminder to a customer by SMS?
  - id: getSms
    intent: Check a transactional SMS status
    question: Has a transactional SMS I sent been delivered or failed?
  - id: listSms
    intent: List recent transactional SMS messages
    question: What transactional SMS messages did I send recently?
  - id: smsByTeam
    intent: Report SMS volume and cost per team
    question: How much SMS volume and cost does each team in my account generate?
  - id: getMetrics
    intent: Get daily SMS volume and delivery metrics
    question: What is my daily SMS volume and delivery rate?
  phrasing_ops: 5
  slug: crescendo-lab-sms-api
- baseURL: https://sms.cresclab.com/api
  baseurl_source: declared
  description: Cost-attribution teams. Tag sends with a team to see which team sent/spent how much (shared wallet — reporting only, not a wallet split).
  name: Crescendo Lab Teams API
  phrasing_intents:
  - id: listTeams
    intent: List cost-attribution teams
    question: Which SMS cost-attribution teams exist in my account?
  - id: createTeam
    intent: Create a cost-attribution team
    question: How do I create a team for attributing SMS spend?
  - id: deleteTeam
    intent: Archive a cost-attribution team
    question: How do I archive a team without losing its usage history?
  phrasing_ops: 3
  slug: crescendo-lab-teams-api
- baseURL: https://sms.cresclab.com/api
  baseurl_source: declared
  description: The MAAC Go API API from Crescendo Lab — 0 operation(s) for maac go api.
  name: Crescendo Lab MAAC Go API
  slug: crescendo-lab-maac-go-api-api
artifact_total: 22
asyncapis:
- description: ''
  name: Crescendo Lab Maacgo Webhooks
  slug: crescendo-lab-maacgo-webhooks
collections:
- collection_type: open
  name: MAAC Go Broadcast API
  slug: open-crescendo-lab-broadcast-api
- collection_type: open
  name: MAAC Go Broadcast Contacts API
  slug: open-crescendo-lab-contacts-api
- collection_type: open
  name: MAAC Go Broadcast SMS API
  slug: open-crescendo-lab-sms-api
- collection_type: open
  name: MAAC Go Broadcast Teams API
  slug: open-crescendo-lab-teams-api
common:
- group: other
  href: https://artifacts.apis.io/crescendo-lab/capabilities/crescendo-lab-capability-edges.yml
  title: Crescendo Lab Business Capability Map
  type: CapabilityMap
  url: capabilities/crescendo-lab-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.cresclab.com/zh-tw/rss.xml
- group: other
  href: https://artifacts.apis.io/crescendo-lab/overlays/crescendo-lab-maacgo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crescendo-lab-maacgo-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cresclab.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sms.cresclab.com/developers.html
- group: docs
  title: ''
  type: Documentation
  url: https://sms.cresclab.com/developers.html#api
- group: company
  title: ''
  type: Blog
  url: https://blog.cresclab.com/zh-tw
- group: operate
  title: ''
  type: HelpCenter
  url: https://crescendolab.zendesk.com/hc/zh-tw
- group: commercial
  title: ''
  type: Pricing
  url: https://cresclab.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sms.cresclab.com/signup.html
- group: start
  title: ''
  type: Login
  url: https://sms.cresclab.com/app.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sms.cresclab.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sms.cresclab.com/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Crescendo-Lab
- group: agent
  href: https://artifacts.apis.io/crescendo-lab/llms/crescendo-lab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crescendo-lab-llms.txt
- group: build
  href: https://artifacts.apis.io/crescendo-lab/packages/crescendo-lab-packages.yml
  title: ''
  type: SDKs
  url: packages/crescendo-lab-packages.yml
- group: build
  href: https://artifacts.apis.io/crescendo-lab/packages/crescendo-lab-packages.yml
  title: ''
  type: Packages
  url: packages/crescendo-lab-packages.yml
- group: build
  href: https://artifacts.apis.io/crescendo-lab/cli/crescendo-lab-cli.yml
  title: ''
  type: CLI
  url: cli/crescendo-lab-cli.yml
- group: agent
  href: https://artifacts.apis.io/crescendo-lab/mcp/crescendo-lab-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crescendo-lab-mcp.yml
- group: build
  href: https://artifacts.apis.io/crescendo-lab/mcp/crescendo-lab-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crescendo-lab-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crescendo-lab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/crescendo-lab/plans/crescendo-lab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crescendo-lab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crescendo-lab/rate-limits/crescendo-lab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crescendo-lab-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://sms.cresclab.com/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://sms.cresclab.com/developers.html
- group: start
  href: https://artifacts.apis.io/crescendo-lab/sandbox/crescendo-lab-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crescendo-lab-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/crescendo-lab/authentication/crescendo-lab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crescendo-lab-authentication.yml
- group: design
  href: https://artifacts.apis.io/crescendo-lab/conventions/crescendo-lab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crescendo-lab-conventions.yml
- group: design
  href: https://artifacts.apis.io/crescendo-lab/conventions/crescendo-lab-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crescendo-lab-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crescendo-lab/security/crescendo-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crescendo-lab-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/crescendo-lab/terms/crescendo-lab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crescendo-lab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crescendo-lab/privacy/crescendo-lab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crescendo-lab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crescendo-lab/eligibility/crescendo-lab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crescendo-lab-eligibility.yml
created: '2026-07-17'
description: Crescendo Lab is a Taiwan-based, Asia-leading AI omnichannel customer communication software company (cresclab.com) serving 800+ global brands, and a LINE Biz-Solutions Gold Partner. Its platform spans MAAC (AI marketing automation), CAAC (conversational applications), and DAAC (data intelligence) across LINE, WhatsApp, SMS, email, and social channels. Its developer-facing surface is MAAC Go (sms.cresclab.com) — a self-serve, NCC-compliant Taiwan SMS API with a published OpenAPI spec, first-party Node/Python SDKs, a CLI, an official MCP server, and delivery webhooks. Surfaced as a 500 Global portfolio company and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: Crescendo Lab Finops
  primary_unit: sms segment
  service_category: ''
  slug: crescendo-lab-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crescendo-lab.png
layout: provider
mcp_servers:
- description: Official hosted + local MCP server for MAAC Go (Crescendo Lab's self-serve Taiwan SMS platform). Lets Claude / Cursor / Windsurf / Codex send SMS, run broadcasts, pull logs, and check wallet balance o
  name: MAAC Go MCP
  slug: maac-go-mcp
modified: '2026-10-06'
name: Crescendo Lab
nav: Providers
network: true
overview: 'Crescendo Lab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Broadcast API, Contacts API, SMS API, and 2 more. Tagged areas include Company, SMS, Messaging, Marketing Automation, and Customer Engagement.


  The Crescendo Lab catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Crescendo Lab''s developer surface includes documentation, engineering blog, pricing, signup flow, CLI, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: Crescendo Lab Plans Pricing
  plan_count: 8
  slug: crescendo-lab-plans-pricing
- name: Crescendo Lab Price Estimates
  plan_count: 0
  slug: crescendo-lab-price-estimates
random_paper: 18
rate_limits:
- limit_count: 2
  name: Crescendo Lab Rate Limits
  slug: crescendo-lab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Crescendo Lab API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: crescendo-lab-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.87
  coverage:
    artifact_dirs: 39
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 80.8
    discoverability: 71.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 57.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crescendo-lab/crescendo-lab-2026-07-25T210727.png
security:
- kind: authentication
  name: Crescendo Lab Authentication
  slug: crescendo-lab-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Crescendo Lab Domain Security
  slug: crescendo-lab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: send-broadcast-campaign
  slug: crescendo-lab-broadcast
  url: https://artifacts.apis.io/crescendo-lab/skills/crescendo-lab-broadcast.md
- name: manage-contacts
  slug: crescendo-lab-manage-contacts
  url: https://artifacts.apis.io/crescendo-lab/skills/crescendo-lab-manage-contacts.md
- name: send-transactional-sms
  slug: crescendo-lab-send-sms
  url: https://artifacts.apis.io/crescendo-lab/skills/crescendo-lab-send-sms.md
- name: attribute-sms-cost-by-team
  slug: crescendo-lab-team-cost-attribution
  url: https://artifacts.apis.io/crescendo-lab/skills/crescendo-lab-team-cost-attribution.md
slug: crescendo-lab
tags:
- Company
- SMS
- Messaging
- Marketing Automation
- Customer Engagement
- Taiwan
- Omnichannel
- MCP
website: https://cresclab.com
---
