---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Use the AI Assistant to ask questions of your feedback, connect the MCP server to Claude or another AI client, and work with the API.
  name: FeedbackRobot API
  slug: feedbackrobot-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/feedbackrobot-com/plans/feedbackrobot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedbackrobot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feedbackrobot-com/conformance/feedbackrobot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedbackrobot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedbackrobot-com/llms/feedbackrobot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedbackrobot-com-llms.txt
- group: other
  href: https://artifacts.apis.io/feedbackrobot-com/hosts/feedbackrobot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedbackrobot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedbackrobot-com/vendors/feedbackrobot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedbackrobot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feedbackrobot.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.feedbackrobot.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feedbackrobot.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.feedbackrobot.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.feedbackrobot.com/auth/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.feedbackrobot.com/help/category/developer
- group: company
  title: ''
  type: Blog
  url: https://www.feedbackrobot.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.feedbackrobot.com/help/category/getting-started
- group: auth
  href: https://artifacts.apis.io/feedbackrobot-com/security/feedbackrobot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedbackrobot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedbackrobot.com/
coverage:
  checked: '2026-11-07'
  detail: Developer portal provides only HTML docs with no OpenAPI or other machine-readable spec.
  evidence:
  - status: 200
    url: https://www.feedbackrobot.com/help/category/developer
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FeedbackRobot provides AI‑driven customer feedback automation, monitoring reviews, resolving complaints, and managing online reputation 24/7. Their platform collects feedback across channels, uses an AI agent to analyze sentiment, and offers tools for businesses to improve reputation and grow.
image: https://www.feedbackrobot.com/images/og-default.png
layout: provider
modified: '2026-11-07'
name: FeedbackRobot
nav: Providers
network: true
overview: 'FeedbackRobot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Feedback, Reputation Management, Automation, and Software-as-a-Service.


  FeedbackRobot''s developer surface includes support, pricing, engineering blog, getting-started guide, and 11 more developer resources.'
plans:
- name: FeedbackRobot Plans Pricing
  plan_count: 3
  slug: feedbackrobot-com-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 26.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 26.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FeedbackRobot Domain Security
  slug: feedbackrobot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feedbackrobot-com
tags:
- Artificial Intelligence
- Customer Feedback
- Reputation Management
- Automation
- Software-as-a-Service
website: https://feedbackrobot.com/
---
