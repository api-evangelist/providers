---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/liftaven-com/plans/liftaven-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liftaven-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/liftaven-com/llms/liftaven-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liftaven-com-llms.txt
- group: other
  href: https://artifacts.apis.io/liftaven-com/hosts/liftaven-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liftaven-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/liftaven-com/vendors/liftaven-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liftaven-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/liftaven-com/packages/liftaven-com-packages.yml
  title: ''
  type: SDKs
  url: packages/liftaven-com-packages.yml
- group: build
  href: https://artifacts.apis.io/liftaven-com/packages/liftaven-com-packages.yml
  title: ''
  type: Packages
  url: packages/liftaven-com-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://liftseo.app/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liftaven
- group: auth
  href: https://artifacts.apis.io/liftaven-com/security/liftaven-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liftaven-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liftseo.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liftseo.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liftseo.app/terms
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liftaven/agent-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liftaven/plugin
coverage:
  checked: '2026-11-15'
  detail: API endpoints require authentication and return 401 Unauthorized.
  evidence:
  - status: 401
    url: https://api.liftaven.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-15'
description: LiftSEO provides an AI-powered SEO assistant and website monitoring platform. It analyzes your site, Google Search Console, and Analytics data to recommend the most impactful changes, drafts implementation plans, and lets you review before going live. The service offers integrations, pricing tiers, and tools for SEO automation, helping users improve search visibility efficiently.
image: https://liftseo.app/assets/social.png
layout: provider
modified: '2026-11-15'
name: LiftSEO
nav: Providers
network: true
overview: 'LiftSEO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Artificial Intelligence, Marketing, and Analytics.


  LiftSEO''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: LiftSEO Plans Pricing
  plan_count: 4
  slug: liftaven-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liftaven-com/liftaven-com-2026-12-08T224640.png
security:
- kind: domain-security
  name: LiftSEO Domain Security
  slug: liftaven-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liftaven-com
tags:
- Company
- SEO
- Artificial Intelligence
- Marketing
- Analytics
- Automation
website: https://liftseo.app/
---
