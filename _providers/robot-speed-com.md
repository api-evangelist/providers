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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for RobotSpeed platform providing SEO automation endpoints. Documentation is at the API Docs page. No public machine‑readable contract was found.
  name: RobotSpeed API
  slug: robotspeed-api
- baseURL: https://robot-speed.com
  baseurl_source: declared
  description: 'RobotSpeed API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: RobotSpeed API
  slug: robot-speed-com-api
artifact_total: 5
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.robot-speed.com/tos
- group: docs
  title: ''
  type: Documentation
  url: https://www.robot-speed.com/docs
- group: commercial
  href: https://artifacts.apis.io/robot-speed-com/plans/robot-speed-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/robot-speed-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/robot-speed-com/rules/robot-speed-com-rules.yml
  title: ''
  type: Spectral
  url: rules/robot-speed-com-rules.yml
- group: design
  href: https://artifacts.apis.io/robot-speed-com/vocabulary/robot-speed-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/robot-speed-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/robot-speed-com/conformance/robot-speed-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/robot-speed-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/robot-speed-com/llms/robot-speed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robot-speed-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/robot-speed-com/well-known/robot-speed-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robot-speed-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/robot-speed-com/hosts/robot-speed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robot-speed-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/robot-speed-com/vendors/robot-speed-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robot-speed-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.robot-speed.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/robot-speed
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.robot-speed.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.robot-speed.com/docs/crawler-logs
- group: auth
  href: https://artifacts.apis.io/robot-speed-com/security/robot-speed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robot-speed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.robot-speed.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.robot-speed.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.robot-speed.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.robot-speed.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.robot-speed.com/blog
coverage:
  checked: '2026-11-23'
  detail: The provider's API reference page redirects but contains no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.robot-speed.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RobotSpeed provides AI‑driven SEO automation for businesses, publishing optimized pages that attract Google and AI‑generated traffic. Their platform connects to Google Search Console, analyzes competitor keywords, and creates content with built‑in backlink strategies. Clients see increased visibility, with case studies showing thousands of new visits within months. RobotSpeed aims to simplify SEO for non‑technical users, offering a one‑click solution for content creation, link building, and performance tracking.
image: https://www.robot-speed.com/api/og?title=RobotSpeed+%7C+More+customers+from+Google+and+AI&description=RobotSpeed+helps+you+gain+Google+positions%2C+get+cited+by+AI+engines%2C+and+bring+potential+customers+to+your+site.+Free+analysis.&variant=default
layout: provider
modified: '2026-11-23'
name: RobotSpeed
nav: Providers
network: true
overview: 'RobotSpeed is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Content Automation, Backlink, and E-Commerce.


  The RobotSpeed catalog on APIs.io includes 1 Spectral governance ruleset.


  RobotSpeed''s developer surface includes documentation, changelog, getting-started guide, API reference, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: RobotSpeed Plans Pricing
  plan_count: 3
  slug: robot-speed-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: RobotSpeed API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: robot-speed-com-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 33.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.64
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RobotSpeed Domain Security
  slug: robot-speed-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: robot-speed-com
tags:
- SEO
- Artificial Intelligence
- Content Automation
- Backlink
- E-Commerce
- Software-as-a-Service
- Web Agencies
website: https://www.robot-speed.com/
---
