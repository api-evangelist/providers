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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WebforJ provides a Java UI framework with a RESTful API for component management and server interactions.
  name: WebforJ API
  slug: webforj-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/webforj-com/plans/webforj-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webforj-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/webforj-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/webforj-com/llms/webforj-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webforj-com-llms.txt
- group: other
  href: https://artifacts.apis.io/webforj-com/hosts/webforj-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webforj-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webforj.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/webforj/webforj/releases/latest
- group: company
  title: ''
  type: Blog
  url: https://webforj.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.webforj.com/docs/configuration/bbjship/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webforj
- group: auth
  href: https://artifacts.apis.io/webforj-com/security/webforj-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webforj-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webforj.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webforj.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://webforj.com/pricing/
coverage:
  checked: '2026-11-28'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found despite probing known hosts.
  evidence:
  - status: 200
    url: https://docs.webforj.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: webforJ provides a Java-based framework that enables organizations to convert legacy Java applications into modern web user interfaces. The framework allows a single Java development team to build both front‑end and back‑end components, integrating with common Java technologies such as Spring and Hibernate. It is marketed to CIOs, CTOs, heads of IT, and software solution providers seeking to reduce development costs and deployment complexity.
image: https://webforj.com/wp-content/uploads/2024/09/dukejava-grey.png
layout: provider
modified: '2026-11-28'
name: webforJ
nav: Providers
network: true
overview: 'webforJ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Java, Web Framework, and UI Development.


  webforJ''s developer surface includes changelog, engineering blog, getting-started guide, documentation, pricing, and 8 more developer resources.'
plans:
- name: webforJ Plans Pricing
  plan_count: 3
  slug: webforj-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: webforJ Domain Security
  slug: webforj-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: webforj-com
tags:
- Java
- Web Framework
- UI Development
website: https://webforj.com/
---
