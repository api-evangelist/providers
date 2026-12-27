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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hivebrite/plans/hivebrite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hivebrite-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hivebrite/llms/hivebrite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hivebrite-llms.txt
- group: other
  href: https://artifacts.apis.io/hivebrite/hosts/hivebrite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hivebrite-hosts.yml
- group: other
  href: https://artifacts.apis.io/hivebrite/vendors/hivebrite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hivebrite-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hivebrite.io/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://hivebrite.io/downloads/member-onboarding-guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hivebrite
- group: auth
  href: https://artifacts.apis.io/hivebrite/security/hivebrite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hivebrite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hivebrite.io
- group: company
  title: ''
  type: Blog
  url: https://hivebrite.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://hivebrite.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hivebrite.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hivebrite.io/privacy-policy/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hivebrite/agent-skills
coverage:
  checked: '2026-12-03'
  detail: Hivebrite's developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://hivebrite.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Hivebrite provides a cloud‑based community engagement platform that enables organizations to build, grow, and manage online communities. The solution offers AI‑driven member matching, automation tools, integrations with popular services, and a Model Context Protocol (MCP) for connecting data to AI agents. Hivebrite serves associations, nonprofits, alumni groups, and commercial sectors, emphasizing security, compliance, and extensive customization options.
layout: provider
modified: '2026-12-03'
name: Hivebrite
nav: Providers
network: true
overview: 'Hivebrite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Community Platform, Artificial Intelligence, Integration, Mobile App, and Membership.


  Hivebrite''s developer surface includes getting-started guide, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Hivebrite Plans Pricing
  plan_count: 2
  slug: hivebrite-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 18.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hivebrite Domain Security
  slug: hivebrite-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hivebrite
tags:
- Community Platform
- Artificial Intelligence
- Integration
- Mobile App
- Membership
- Event
- Mentoring
- Analytics
website: https://hivebrite.io
---
