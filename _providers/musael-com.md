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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Musael Agentic Access
  operation_count: 1
  slug: musael-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://musael.com
  baseurl_source: declared
  description: The Public API from Musael — 1 operation(s) for public.
  name: Musael Public API
  slug: musael-com-public-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/musael-com/agentic-access/musael-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/musael-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/musael-com/plans/musael-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musael-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/musael-com/rules/musael-com-rules.yml
  title: ''
  type: Spectral
  url: rules/musael-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/musael-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/musael-com/errors/musael-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/musael-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/musael-com/conformance/musael-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musael-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/musael-com/llms/musael-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musael-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/musael-com/well-known/musael-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musael-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/musael-com/hosts/musael-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musael-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/musael-com/vendors/musael-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musael-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.musael.com/account/register?lang=en
- group: auth
  title: ''
  type: Security
  url: https://musael.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://musael.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://musael.com/docs/api
- group: auth
  href: https://artifacts.apis.io/musael-com/security/musael-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musael-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musael.com/
- group: docs
  title: ''
  type: Documentation
  url: https://musael.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://musael.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://musael.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://musael.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musael.com/privacy
created: '2026-11-18'
description: Musael is a creative writing and world‑building platform that offers a suite of AI‑powered tools for authors, game designers, and storytellers. Users can generate book titles, character profiles, fantasy names, and full‑scene drafts, as well as manage manuscripts, outlines, and continuity across devices. The service provides free generators, paid plans for teams, and enterprise features, with cross‑platform apps for Windows, macOS, Linux, Android, and web access. It emphasizes privacy, data ownership, and a community of writers.
image: https://musael.com/site-assets/hero-scene-BZncd_gv.webp
layout: provider
modified: '2026-11-18'
name: Musael
nav: Providers
network: true
overview: 'Musael publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Author Tools and Name Generators.


  The Musael catalog on APIs.io includes 1 Spectral governance ruleset.


  Musael''s developer surface includes signup flow, changelog, API reference, documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Musael Plans Pricing
  plan_count: 9
  slug: musael-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Musael API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: musael-com-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 41.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 50.0
    developer_ergonomics: 24.9
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Musael Domain Security
  slug: musael-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: names
  slug: musael-com-names-skill
  url: https://artifacts.apis.io/musael-com/skills/musael-com-names-skill.md
slug: musael-com
tags:
- Author Tools
- Name Generators
website: https://musael.com/
---
