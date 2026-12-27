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
  band: agent-aware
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
    error_semantics: derived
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Richpanel Agentic Access
  operation_count: 35
  slug: richpanel-agentic-access
  summary_line: 35 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Channel API from Richpanel — 2 operation(s) for channel.
  name: Richpanel Channel API
  slug: richpanel-channel-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Customers API from Richpanel — 2 operation(s) for customers.
  name: Richpanel Customers API
  slug: richpanel-customers-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The File API from Richpanel — 2 operation(s) for file.
  name: Richpanel File API
  slug: richpanel-file-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Order API from Richpanel — 3 operation(s) for order.
  name: Richpanel Order API
  slug: richpanel-order-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Reports API from Richpanel — 2 operation(s) for reports.
  name: Richpanel Reports API
  slug: richpanel-reports-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Subscription API from Richpanel — 1 operation(s) for subscription.
  name: Richpanel Subscription API
  slug: richpanel-subscription-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Tags API from Richpanel — 1 operation(s) for tags.
  name: Richpanel Tags API
  slug: richpanel-tags-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Tasks API from Richpanel — 3 operation(s) for tasks.
  name: Richpanel Tasks API
  slug: richpanel-tasks-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Teams API from Richpanel — 1 operation(s) for teams.
  name: Richpanel Teams API
  slug: richpanel-teams-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Tickets API from Richpanel — 9 operation(s) for tickets.
  name: Richpanel Tickets API
  slug: richpanel-tickets-api
- baseURL: https://api.richpanel.com/v1
  baseurl_source: declared
  description: The Users API from Richpanel — 2 operation(s) for users.
  name: Richpanel Users API
  slug: richpanel-users-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/richpanel/capabilities/richpanel-capability-edges.yml
  title: Richpanel Business Capability Map
  type: CapabilityMap
  url: capabilities/richpanel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/richpanel/agentic-access/richpanel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/richpanel-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/richpanel/plans/richpanel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/richpanel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/richpanel/rules/richpanel-rules.yml
  title: ''
  type: Spectral
  url: rules/richpanel-rules.yml
- group: agent
  href: https://artifacts.apis.io/richpanel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/richpanel/conventions/richpanel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/richpanel-conventions.yml
- group: auth
  href: https://artifacts.apis.io/richpanel/authentication/richpanel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/richpanel-authentication.yml
- group: design
  href: https://artifacts.apis.io/richpanel/errors/richpanel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/richpanel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/richpanel/conformance/richpanel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/richpanel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/richpanel/llms/richpanel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/richpanel-llms.txt
- group: other
  href: https://artifacts.apis.io/richpanel/hosts/richpanel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/richpanel-hosts.yml
- group: other
  href: https://artifacts.apis.io/richpanel/vendors/richpanel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/richpanel-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.richpanel.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/richpanel
- group: auth
  href: https://artifacts.apis.io/richpanel/security/richpanel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/richpanel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://richpanel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.richpanel.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.richpanel.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.richpanel.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.richpanel.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.richpanel.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.richpanel.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.richpanel.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://richpanel.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.richpanel.com/trust/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.richpanel.com/trust/terms-of-service
created: '2026-11-15'
description: Richpanel provides an AI‑powered customer service platform for ecommerce businesses, offering multichannel help desk tools, AI agents, automation, analytics, and integrations with major support platforms. The solution enables brands to deliver personalized support, automate repetitive tasks, and scale their support operations with AI‑driven insights and workflow automation.
image: https://www.richpanel.com/marketing/homepage/2026-10-16/assets/ascent-hero.webp
layout: provider
modified: '2026-11-15'
name: Richpanel
nav: Providers
network: true
overview: 'Richpanel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Channel API, Customers API, File API, and 8 more. Tagged areas include Help Desk, AI Support, E-Commerce, and Automation.


  The Richpanel catalog on APIs.io includes 1 Spectral governance ruleset.


  Richpanel''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: Richpanel Plans Pricing
  plan_count: 7
  slug: richpanel-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Richpanel API Rules
  rule_count: 36
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 5
  slug: richpanel-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 43.5
    catalog_earned_first_party: 12.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 63.0
    developer_ergonomics: 36.6
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Richpanel Authentication
  slug: richpanel-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Richpanel Domain Security
  slug: richpanel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: richpanel-manage-tags
  slug: richpanel-manage-tags
  url: https://artifacts.apis.io/richpanel/skills/richpanel-manage-tags.md
slug: richpanel
tags:
- Help Desk
- AI Support
- E-Commerce
- Automation
website: https://richpanel.com/
---
