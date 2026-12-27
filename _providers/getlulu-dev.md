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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: getlulu-dev Agentic Access
  operation_count: 22
  slug: getlulu-dev-agentic-access
  summary_line: 22 operations · 14 acting
api_count: 1
apis:
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The C API from getlulu-dev — 1 operation(s) for c.
  name: getlulu-dev C API
  phrasing_intents:
  - id: click_c__token__get
    intent: Track a click on a click-through link
    question: How do I track a user clicking on a click-through link?
  phrasing_ops: 1
  slug: getlulu-dev-c-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Campaigns API from getlulu-dev — 1 operation(s) for campaigns.
  name: getlulu-dev Campaigns API
  phrasing_intents:
  - id: create_campaign_campaigns_post
    intent: Create a campaign
    question: How do I create a new advertising campaign?
  phrasing_ops: 1
  slug: getlulu-dev-campaigns-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Cron API from getlulu-dev — 5 operation(s) for cron.
  name: getlulu-dev Cron API
  phrasing_intents:
  - id: travelpayouts_poll_cron_travelpayouts_poll_post
    intent: Poll Travelpayouts for publishers
    question: How do I trigger the Travelpayouts publisher poll?
  - id: adsterra_poll_cron_adsterra_poll_post
    intent: Poll Adsterra for publishers
    question: How do I trigger the Adsterra publisher poll?
  - id: prospect_pitch_check_cron_prospect_pitch_check_post
    intent: Check prospects' pitch response
    question: How do I check whether prospects responded to their pitch?
  - id: poc_followup_cron_poc_followup_post
    intent: Follow up with publishers whose POC ended
    question: How do I follow up with publishers whose POC terms expired?
  - id: outreach_followup_cron_outreach_followup_post
    intent: Follow up on publisher outreach
    question: How do I detect replies in publisher outreach?
  phrasing_ops: 5
  slug: getlulu-dev-cron-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Health API from getlulu-dev — 1 operation(s) for health.
  name: getlulu-dev Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the service health
    question: Is the Lulu Ads service up and responding?
  phrasing_ops: 1
  slug: getlulu-dev-health-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The I API from getlulu-dev — 1 operation(s) for i.
  name: getlulu-dev I API
  phrasing_intents:
  - id: impression_i__token__get
    intent: Record a rendered ad impression
    question: How do I record that a sponsored card was actually displayed to a user?
  phrasing_ops: 1
  slug: getlulu-dev-i-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Install.md API from getlulu-dev — 1 operation(s) for install.md.
  name: getlulu-dev Install.md API
  phrasing_intents:
  - id: install_md_install_md_get
    intent: Get the install instructions Markdown
    question: Where do I find the install instructions as Markdown?
  phrasing_ops: 1
  slug: getlulu-dev-install-md-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Postback API from getlulu-dev — 2 operation(s) for postback.
  name: getlulu-dev Postback API
  phrasing_intents:
  - id: awin_webhook_postback_awin_post
    intent: Send an Awin postback
    question: How do I send an Awin postback to Lulu?
  - id: postback_postback_post
    intent: Send a postback for a conversion
    question: How do I send a postback for a sale conversion?
  phrasing_ops: 2
  slug: getlulu-dev-postback-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Publishers API from getlulu-dev — 2 operation(s) for publishers.
  name: getlulu-dev Publishers API
  phrasing_intents:
  - id: create_publisher_publishers_post
    intent: Create a publisher
    question: How do I register a new publisher with Lulu Ads?
  - id: verify_publisher_publishers_verify_post
    intent: Verify a pending publisher
    question: How do I confirm a publisher's pending verification?
  phrasing_ops: 2
  slug: getlulu-dev-publishers-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Readme Sponsor API from getlulu-dev — 1 operation(s) for readme sponsor.
  name: getlulu-dev Readme Sponsor API
  phrasing_intents:
  - id: readme_sponsor_readme_sponsor__slug__get
    intent: Get a readme sponsor
    question: How do I look up a readme sponsor by its slug?
  phrasing_ops: 1
  slug: getlulu-dev-readme-sponsor-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Reports API from getlulu-dev — 3 operation(s) for reports.
  name: getlulu-dev Reports API
  phrasing_intents:
  - id: prospects_report_reports_prospects_get
    intent: Get the prospects report
    question: How many prospects have I sent ads to?
  - id: prospects_by_publisher_report_reports_prospects_by_publisher_get
    intent: Get prospects per publisher
    question: Which publishers have the most prospects?
  - id: payouts_report_reports_payouts_get
    intent: Get the payouts report
    question: What payouts have I recorded?
  - id: record_payout_reports_payouts_post
    intent: Record a payout to a publisher
    question: How do I record a payout to a publisher?
  phrasing_ops: 4
  slug: getlulu-dev-reports-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Rewards API from getlulu-dev — 1 operation(s) for rewards.
  name: getlulu-dev Rewards API
  phrasing_intents:
  - id: redeem_reward_rewards_redeem_post
    intent: Redeem a reward for a publisher
    question: How do I redeem a reward for a publisher?
  phrasing_ops: 1
  slug: getlulu-dev-rewards-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Slot API from getlulu-dev — 1 operation(s) for slot.
  name: getlulu-dev Slot API
  phrasing_intents:
  - id: slot_slot_post
    intent: Slot an ad
    question: How do I slot an ad into a campaign?
  phrasing_ops: 1
  slug: getlulu-dev-slot-api
- baseURL: https://ads.getlulu.dev
  baseurl_source: declared
  description: The Telemetry API from getlulu-dev — 1 operation(s) for telemetry.
  name: getlulu-dev Telemetry API
  phrasing_intents:
  - id: telemetry_init_telemetry_init_post
    intent: Send telemetry initialization data
    question: How do I send telemetry data from my app to Lulu Ads?
  phrasing_ops: 1
  slug: getlulu-dev-telemetry-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/getlulu-dev/capabilities/getlulu-dev-capability-edges.yml
  title: getlulu-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/getlulu-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getlulu-dev/agentic-access/getlulu-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getlulu-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getlulu-dev/rules/getlulu-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/getlulu-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/getlulu-dev/json-ld/getlulu-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getlulu-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/getlulu-dev/vocabulary/getlulu-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getlulu-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getlulu-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getlulu-dev/data-model/getlulu-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getlulu-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getlulu-dev/authentication/getlulu-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getlulu-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/getlulu-dev/errors/getlulu-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getlulu-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getlulu-dev/conformance/getlulu-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getlulu-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getlulu-dev/llms/getlulu-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getlulu-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/getlulu-dev/mcp/getlulu-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getlulu-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/getlulu-dev/hosts/getlulu-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlulu-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/getlulu-dev/packages/getlulu-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/getlulu-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/getlulu-dev/packages/getlulu-dev-packages.yml
  title: ''
  type: Packages
  url: packages/getlulu-dev-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://getlulu.dev/mcps/category/security
- group: start
  title: ''
  type: Login
  url: https://app.getlulu.dev/login
- group: auth
  href: https://artifacts.apis.io/getlulu-dev/security/getlulu-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlulu-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlulu.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://getlulu.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://getlulu.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://app.getlulu.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getlulu.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlulu.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lulu-The-Narwhal
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getlulu.dev/studio
- group: start
  title: ''
  type: GettingStarted
  url: https://getlulu.dev/growth-kit
- group: commercial
  href: https://artifacts.apis.io/getlulu-dev/terms/getlulu-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getlulu-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getlulu-dev/privacy/getlulu-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getlulu-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getlulu-dev/eligibility/getlulu-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getlulu-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getlulu-dev/ai-preferences/getlulu-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getlulu-dev-ai-preferences.yml
created: '2026-10-29'
description: Lulu Ads provides a commercial infrastructure for the agentic revolution, enabling developers to monetize their MCP servers with a 70% revenue share on cost‑per‑action (CPA) deals. The platform offers open‑source SDKs, fail‑open design, no prompt injection, and a growth kit for agents. It supports AI publishers, advertisers, and studios, delivering a seamless monetization experience across its suite of tools and services.
image: https://getlulu.dev/brand/lulu-logo.svg
json_schemas:
- name: CampaignIn
  property_count: 5
  slug: getlulu-dev-campaign-in
- name: PayoutIn
  property_count: 7
  slug: getlulu-dev-payout-in
- name: PostbackIn
  property_count: 4
  slug: getlulu-dev-postback-in
- name: PublisherIn
  property_count: 3
  slug: getlulu-dev-publisher-in
- name: RewardRedeemIn
  property_count: 9
  slug: getlulu-dev-reward-redeem-in
- name: SlotIn
  property_count: 1
  slug: getlulu-dev-slot-in
- name: TelemetryInitIn
  property_count: 2
  slug: getlulu-dev-telemetry-init-in
jsonld:
- class_count: 10
  name: Getlulu Dev Context
  property_count: 32
  slug: getlulu-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at ads.getlulu.dev.
  name: getlulu-dev MCP Server
  slug: getlulu-dev-mcp-yml
modified: '2026-10-29'
name: getlulu-dev
nav: Providers
network: true
overview: 'getlulu-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including C API, Campaigns API, Cron API, and 10 more. Tagged areas include Advertising, Monetization, Artificial Intelligence, MCP, and Software-as-a-Service.


  The getlulu-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  getlulu-dev''s developer surface includes authentication, documentation, engineering blog, pricing, getting-started guide, and 26 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: getlulu-dev API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: getlulu-dev-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.9
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 53.4
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getlulu-dev/getlulu-dev-2026-11-03T132732.png
security:
- kind: authentication
  name: getlulu-dev Authentication
  slug: getlulu-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: getlulu-dev Domain Security
  slug: getlulu-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: create-campaign
  slug: getlulu-dev-create-campaign
  url: https://artifacts.apis.io/getlulu-dev/skills/getlulu-dev-create-campaign.md
slug: getlulu-dev
tags:
- Advertising
- Monetization
- Artificial Intelligence
- MCP
- Software-as-a-Service
website: https://getlulu.dev/
---
