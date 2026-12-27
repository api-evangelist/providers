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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WP Fusion Agentic Access
  operation_count: 4
  slug: wp-fusion-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Discovery document for public WP Fusion site and WordPress REST endpoints.
  name: WP Fusion Public API
  slug: wp-fusion-public-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/wp-fusion/agentic-access/wp-fusion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wp-fusion-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wp-fusion/plans/wp-fusion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wp-fusion-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wp-fusion/rules/wp-fusion-rules.yml
  title: ''
  type: Spectral
  url: rules/wp-fusion-rules.yml
- group: agent
  href: https://artifacts.apis.io/wp-fusion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/wp-fusion/changelog/wp-fusion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wp-fusion-changelog.yml
- group: design
  href: https://artifacts.apis.io/wp-fusion/errors/wp-fusion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wp-fusion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wp-fusion/conformance/wp-fusion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wp-fusion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wp-fusion/llms/wp-fusion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wp-fusion-llms.txt
- group: agent
  href: https://artifacts.apis.io/wp-fusion/well-known/wp-fusion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wp-fusion-well-known.yml
- group: other
  href: https://artifacts.apis.io/wp-fusion/hosts/wp-fusion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wp-fusion-hosts.yml
- group: other
  href: https://artifacts.apis.io/wp-fusion/vendors/wp-fusion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wp-fusion-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wpfusion.com/terms-conditions/
- group: operate
  title: ''
  type: Roadmap
  url: https://wpfusion.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wpfusion.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://wpfusion.com/news/mailchimp/
- group: start
  title: ''
  type: Login
  url: https://wpfusion.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://wpfusion.com/documentation/faq/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://wpfusion.com/documentation/getting-started/installation-guide/
- group: auth
  href: https://artifacts.apis.io/wp-fusion/security/wp-fusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wp-fusion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wpfusion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wpfusion.com/documentation/
- group: company
  title: ''
  type: Blog
  url: https://wpfusion.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://wpfusion.com/pricing/
created: '2026-11-16'
description: WP Fusion provides marketing automation integration for WordPress sites, connecting over 50 CRMs and 150 plugins. Founded in 2014 as InfuserPro, it offers open‑source plugins, add‑ons, and extensive documentation to sync contacts, tags, and e‑commerce data across platforms.
image: https://wpfusion.com/wp-content/uploads/2019/09/OG-Image.png
layout: provider
modified: '2026-11-16'
name: WP Fusion
nav: Providers
network: true
overview: 'WP Fusion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing Automation, WordPress, CRM Integration, Open Source, and Plugins.


  The WP Fusion catalog on APIs.io includes 1 Spectral governance ruleset.


  WP Fusion''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: WP Fusion Plans Pricing
  plan_count: 6
  slug: wp-fusion-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: WP Fusion API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: wp-fusion-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 31.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 85.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WP Fusion Domain Security
  slug: wp-fusion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wp-fusion
tags:
- Marketing Automation
- WordPress
- CRM Integration
- Open Source
- Plugins
website: https://wpfusion.com/
---
