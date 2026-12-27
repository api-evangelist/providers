---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API suite for AI plugins including Claim, Continuity, Deposit, Desk, Invoice, Milestone, Papers, Patent, Rank, and Scope. Documentation at https://ouroborosapps.com/docs/. No public machine‑readable c
  name: Ouroboros Apps API
  slug: ouroboros-apps-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ouroborosapps-com/llms/ouroborosapps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ouroborosapps-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ouroborosapps-com/well-known/ouroborosapps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ouroborosapps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ouroborosapps-com/hosts/ouroborosapps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ouroborosapps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ouroborosapps-com/vendors/ouroborosapps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ouroborosapps-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ouroborosapps.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://ouroborosapps.com/docs
- group: auth
  href: https://artifacts.apis.io/ouroborosapps-com/security/ouroborosapps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ouroborosapps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ouroborosapps.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ouroborosapps.com/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ouroborosapps.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ouroborosapps.com/terms
- group: operate
  title: ''
  type: Support
  url: https://ouroborosapps.com/support
- group: agent
  title: ''
  type: llms.txt
  url: https://ouroborosapps.com/llms.txt
created: '2026-11-20'
description: Ouroboros Apps provides a suite of AI-powered plugins for ChatGPT, Claude, Grok, and Cursor, enabling users to automate tasks, manage continuity, claim branding, handle deposits, and more. The platform offers a control plugin that lets AI interact with the user's computer, as well as specialized tools for writers, freelancers, and support teams. Pricing starts at $7.50 per month per PC with free trials available. The company emphasizes privacy, providing dedicated privacy pages for each plugin, and offers support via email and a help center.
image: https://ouroborosapps.com/og.png
layout: provider
modified: '2026-11-20'
name: Ouroboros Apps
nav: Providers
network: true
overview: 'Ouroboros Apps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Plugins, Automation, Productivity, and ChatGPT.


  Ouroboros Apps'' developer surface includes getting-started guide, documentation, support, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 16.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ouroboros Apps Domain Security
  slug: ouroborosapps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ouroborosapps-com
tags:
- Artificial Intelligence
- Plugins
- Automation
- Productivity
- ChatGPT
website: https://ouroborosapps.com/
---
