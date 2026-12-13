---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 52
  human_in_the_loop: 2
  name: LotsBlog Agentic Access
  operation_count: 80
  slug: lots-blog-agentic-access
  summary_line: 80 operations · 52 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lots.blog
  baseurl_source: declared
  description: The Lots.Blog API from LotsBlog — 57 operation(s) for lots.blog.
  name: LotsBlog Lots.Blog API
  slug: lots-blog-lots-blog-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-blog-www-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-blog/agentic-access/lots-blog-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lots-blog-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lots-blog/plans/lots-blog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-blog-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-blog/rules/lots-blog-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-blog-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-blog/vocabulary/lots-blog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-blog-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lots-blog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lots-blog/changelog/lots-blog-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lots-blog-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lots-blog/errors/lots-blog-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-blog-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lots-blog/conformance/lots-blog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-blog-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-blog/llms/lots-blog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-blog-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-blog-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-blog-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-blog/hosts/lots-blog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-blog-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-blog/vendors/lots-blog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-blog-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://lots.blog/help
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.blog/pricing
- group: start
  title: ''
  type: Login
  url: https://api.lots.blog/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.blog/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.lots.blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lots.blog/
- group: auth
  href: https://artifacts.apis.io/lots-blog/authentication/lots-blog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-blog-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lots-blog/security/lots-blog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-blog-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-blog/security/lots-blog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-blog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.blog/
created: '2026-11-17'
description: LotsBlog is an AI‑native blogging platform that lets founders, marketers and agencies publish content directly from large language model agents such as ChatGPT or Claude. The service provides private Markdown blog guides, image handling, topic management, scheduling, hosting, technical SEO, AEO, analytics, and optional email sign‑up, all without requiring coding. Users can connect their own domains, manage teams, and integrate the platform via a RESTful MCP API for automated content creation and management.
image: https://lots.blog/logo.png
layout: provider
modified: '2026-11-17'
name: LotsBlog
nav: Providers
network: true
overview: 'LotsBlog publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Lots.Blog API. Tagged areas include Company, Artificial Intelligence, Blogging, Content Creation, and Automation.


  The LotsBlog catalog on APIs.io includes 1 Spectral governance ruleset.


  LotsBlog''s developer surface includes changelog, support, pricing, engineering blog, documentation, authentication, and 20 more developer resources.'
plans:
- name: LotsBlog Plans Pricing
  plan_count: 4
  slug: lots-blog-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: LotsBlog API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: lots-blog-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 49.3
    developer_ergonomics: 20.3
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lots-blog/lots-blog-2026-12-08T225343.png
security:
- kind: authentication
  name: LotsBlog Authentication
  slug: lots-blog-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LotsBlog Domain Security
  slug: lots-blog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsBlog Vulnerability Disclosure
  slug: lots-blog-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-blog-create-update-get-blog
  slug: lots-blog-create-update-get-blog
slug: lots-blog
tags:
- Company
- Artificial Intelligence
- Blogging
- Content Creation
- Automation
website: https://lots.blog/
---
