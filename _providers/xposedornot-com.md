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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: XposedOrNot Agentic Access
  operation_count: 4
  slug: xposedornot-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.xposedornot.com
  baseurl_source: declared
  description: The analytics API from XposedOrNot — 1 operation(s) for analytics.
  name: XposedOrNot Analytics API
  slug: xposedornot-com-analytics-api
- baseURL: https://api.xposedornot.com
  baseurl_source: declared
  description: The breaches API from XposedOrNot — 2 operation(s) for breaches.
  name: XposedOrNot Breaches API
  slug: xposedornot-com-breaches-api
- baseURL: https://api.xposedornot.com
  baseurl_source: declared
  description: The domain_breaches API from XposedOrNot — 1 operation(s) for domain_breaches.
  name: XposedOrNot Domain Breaches API
  slug: xposedornot-com-domain-breaches-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/xposedornot-com/capabilities/xposedornot-com-capability-edges.yml
  title: XposedOrNot Business Capability Map
  type: CapabilityMap
  url: capabilities/xposedornot-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xposedornot-com/agentic-access/xposedornot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xposedornot-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xposedornot-com/plans/xposedornot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xposedornot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xposedornot-com/rules/xposedornot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xposedornot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xposedornot-com/vocabulary/xposedornot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xposedornot-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xposedornot-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://xposedornot.com/responsible-disclosure.html
- group: design
  href: https://artifacts.apis.io/xposedornot-com/errors/xposedornot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xposedornot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xposedornot-com/conformance/xposedornot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xposedornot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xposedornot-com/llms/xposedornot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xposedornot-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/xposedornot-com/well-known/xposedornot-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xposedornot-com-security.txt
- group: auth
  href: https://artifacts.apis.io/xposedornot-com/well-known/xposedornot-com-plus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xposedornot-com-plus-security.txt
- group: auth
  href: https://artifacts.apis.io/xposedornot-com/well-known/xposedornot-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xposedornot-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/xposedornot-com/well-known/xposedornot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xposedornot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xposedornot-com/hosts/xposedornot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xposedornot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xposedornot-com/vendors/xposedornot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xposedornot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xposedornot.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xposedornot.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xposedornot.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://plus.xposedornot.com/pricing
- group: start
  title: ''
  type: Login
  url: https://xposedornot.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XposedOrNot
- group: company
  title: ''
  type: Blog
  url: https://blog.xposedornot.com
- group: docs
  title: ''
  type: APIReference
  url: https://api.xposedornot.com/docs
- group: auth
  href: https://artifacts.apis.io/xposedornot-com/security/xposedornot-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xposedornot-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xposedornot-com/security/xposedornot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xposedornot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xposedornot.com/
created: '2026-11-28'
description: XposedOrNot provides a free data breach search service that lets users check if their email or domain has been exposed in known breaches. The platform indexes over 800 breaches, offers real‑time alerts, privacy‑focused tools, and open‑source code on GitHub. It supports multiple languages and offers business‑grade API access.
image: https://xposedornot.com/static/images/og/og-home.png
layout: provider
modified: '2026-11-28'
name: XposedOrNot
nav: Providers
network: true
overview: 'XposedOrNot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Analytics API, Breaches API, and Domain Breaches API. Tagged areas include Data Breaches, Email Security, Password Leak, Domain Monitoring, and Threat Intelligence.


  The XposedOrNot catalog on APIs.io includes 1 Spectral governance ruleset.


  XposedOrNot''s developer surface includes pricing, engineering blog, API reference, and 24 more developer resources.'
plans:
- name: XposedOrNot Plans Pricing
  plan_count: 14
  slug: xposedornot-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: XposedOrNot API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: xposedornot-com-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 15.6
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: XposedOrNot Domain Security
  slug: xposedornot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: XposedOrNot Vulnerability Disclosure
  slug: xposedornot-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xposedornot-com
tags:
- Data Breaches
- Email Security
- Password Leak
- Domain Monitoring
- Threat Intelligence
- Open Source
website: https://xposedornot.com/
---
