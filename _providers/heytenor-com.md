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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://heytenor.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/heytenor-com/llms/heytenor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heytenor-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/heytenor-com/well-known/heytenor-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heytenor-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/heytenor-com/well-known/heytenor-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heytenor-com-security.txt
- group: agent
  href: https://artifacts.apis.io/heytenor-com/well-known/heytenor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heytenor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/heytenor-com/hosts/heytenor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heytenor-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/heytenor-com/integrations/heytenor-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heytenor-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heytenor-com/vendors/heytenor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heytenor-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://heytenor.com/
- group: company
  title: ''
  type: Blog
  url: https://heytenor.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.heytenor.com/support/
- group: start
  title: ''
  type: Login
  url: https://app.heytenor.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heytenor.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heytenor.com/privacy/
- group: auth
  href: https://artifacts.apis.io/heytenor-com/security/heytenor-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heytenor-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heytenor-com/security/heytenor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heytenor-com-domain-security.yml
created: '2026-12-16'
description: Tenor (Tenor Technologies, San Francisco, California; Y Combinator-backed) builds AI infrastructure that it says "makes expertise scale like software", working with industry experts to turn what makes a company exceptional into something that can scale. Its product is delivered as a Slack app installed by a workspace administrator, which replies to messages and takes actions in Slack channels and direct messages, with a sign-in web application at app.heytenor.com. Tenor does not publish a public developer API or API documentation.
image: https://heytenor.com/favicon.svg
layout: provider
modified: '2026-12-16'
name: Tenor
nav: Providers
network: true
overview: 'Tenor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Slack, and Automation.


  Tenor''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: Tenor Plans Pricing
  plan_count: 0
  slug: heytenor-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Tenor Rate Limits
  slug: heytenor-com-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 14.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: derived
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
  name: Tenor Domain Security
  slug: heytenor-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tenor Vulnerability Disclosure
  slug: heytenor-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: heytenor-com
tags:
- Company
- Artificial Intelligence
- AI Agents
- Slack
- Automation
- Enterprise Software
- Y Combinator
website: https://heytenor.com/
---
