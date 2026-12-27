---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP (Model Context Protocol) server that lets Claude and ChatGPT read a user''s CoSchedule calendars, projects, campaigns, tasks and social results. CoSchedule''s support docs say the connection '
  name: CoSchedule MCP Server
  slug: coschedule-mcp-server
- description: Per-calendar outbound webhooks (Suite plan, depending on the agreement) that fire item.create, item.update and item.delete events for content, comments, events, marketing_campaigns, messages, notes, t
  name: CoSchedule Webhooks
  slug: coschedule-webhooks
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/coschedule-com/plans/coschedule-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coschedule-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coschedule-com/conventions/coschedule-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coschedule-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coschedule-com/authentication/coschedule-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coschedule-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coschedule-com/scopes/coschedule-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coschedule-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/coschedule-com/lifecycle/coschedule-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coschedule-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coschedule-com/conformance/coschedule-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coschedule-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coschedule-com/llms/coschedule-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coschedule-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/coschedule-com/mcp/coschedule-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coschedule-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coschedule-com/well-known/coschedule-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coschedule-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coschedule-com/hosts/coschedule-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coschedule-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coschedule-com/integrations/coschedule-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coschedule-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coschedule-com/vendors/coschedule-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coschedule-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://coschedule.com/guide/getting-started-with-requeue
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoSchedule
- group: auth
  href: https://artifacts.apis.io/coschedule-com/security/coschedule-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coschedule-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coschedule.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coschedule.com/support/integrations/ai-chat-apps/connect-claude-to-coschedule
- group: operate
  title: ''
  type: Support
  url: https://coschedule.com/support
- group: company
  title: ''
  type: Blog
  url: https://coschedule.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://coschedule.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://coschedule.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://coschedule.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.coschedule.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coschedule.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coschedule.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coschedule.com/terms#privacy
- group: company
  title: ''
  type: About
  url: https://coschedule.com/about
- group: company
  title: ''
  type: Careers
  url: https://coschedule.bamboohr.com/jobs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coschedule
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/coschedule
- group: commercial
  href: https://artifacts.apis.io/coschedule-com/terms/coschedule-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coschedule-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coschedule-com/privacy/coschedule-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coschedule-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coschedule-com/eligibility/coschedule-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coschedule-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coschedule-com/ai-preferences/coschedule-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coschedule-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coschedule-com/data-license/coschedule-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coschedule-com-data-license.yml
created: '2026-11-04'
description: 'CoSchedule (CoSchedule LLC) makes marketing software built around a shared calendar: social media management that plans campaigns, publishes to 11 social networks, handles replies in a social inbox and measures results in the same tool. Its products include the Marketing Calendar, Headline Studio, and the Actionable Marketing Institute. CoSchedule publishes a remote MCP server (https://platform.coschedule.com/mcp) that lets Claude and ChatGPT read a user''s calendar. Its support docs say how to connect it. The company also offers a Zapier integration.'
image: https://coschedule.com/img/meta/coschedule-meta.png
layout: provider
mcp_servers:
- description: Remote MCP server at platform.coschedule.com over streamable HTTP requiring OAuth.
  name: CoSchedule MCP Server
  slug: coschedule-mcp-server
modified: '2026-11-04'
name: CoSchedule
nav: Providers
network: true
overview: 'CoSchedule is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Social Media Management, Content Calendar, and Marketing Automation.


  CoSchedule''s developer surface includes authentication, getting-started guide, documentation, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: CoSchedule Plans Pricing
  plan_count: 5
  slug: coschedule-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: CoSchedule Rate Limits
  slug: coschedule-com-rate-limits
scopes:
- name: CoSchedule Scopes
  scope_count: 1
  slug: coschedule-com-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoSchedule Authentication
  slug: coschedule-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CoSchedule Domain Security
  slug: coschedule-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coschedule-com
tags:
- Company
- Marketing
- Social Media Management
- Content Calendar
- Marketing Automation
- Scheduling
- MCP
website: https://coschedule.com/
---
