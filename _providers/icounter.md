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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/icounter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://icounter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://icounter.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://icounter.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://icounter.com/guides/ai-threat-landscape-across-your-ecosystem
- group: company
  title: ''
  type: Blog
  url: https://icounter.com/blog
- group: other
  href: https://artifacts.apis.io/icounter/hosts/icounter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/icounter-hosts.yml
- group: other
  href: https://artifacts.apis.io/icounter/vendors/icounter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/icounter-vendors.yml
- group: auth
  href: https://artifacts.apis.io/icounter/security/icounter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icounter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icounter.com
coverage:
  checked: '2026-12-03'
  detail: The provider's website does not expose any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://icounter.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: iCOUNTER delivers proactive threat intelligence to outpace targeted cyber, fraud, and third‑party attacks. It detects campaigns early, reduces breach risk, and provides a competitive edge with AI‑driven, operator‑led defense. The platform offers real‑time monitoring, threat scoring, and actionable insights for enterprises seeking to stay ahead of cyber threats.
image: https://cdn.prod.website-files.com/69b5e71de8a1b256fc6f7040/6a424bf9000948e7e39ff325_home-new-graph.png
layout: provider
modified: '2026-12-03'
name: iCounter
nav: Providers
network: true
overview: 'iCounter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Threat Intelligence, Artificial Intelligence, Enterprise, and Security.


  iCounter''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icounter/icounter-2026-12-08T215825.png
security:
- kind: domain-security
  name: iCounter Domain Security
  slug: icounter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icounter
tags:
- Cybersecurity
- Threat Intelligence
- Artificial Intelligence
- Enterprise
- Security
website: https://icounter.com
---
