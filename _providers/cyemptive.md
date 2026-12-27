---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cyemptive.com/feed/
- group: auth
  href: https://artifacts.apis.io/cyemptive/security/cyemptive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyemptive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cyemptive.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cyemptive_stock/
- group: agent
  href: https://artifacts.apis.io/cyemptive/llms/cyemptive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyemptive-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cyemptive/plans/cyemptive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyemptive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cyemptive/rate-limits/cyemptive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cyemptive-rate-limits.yml
coverage:
  checked: '2026-08-11'
  detail: Cyemptive ships ZeroStrike as a delivered end-user security product sold direct and through partners — api.cyemptive.com and developer.cyemptive.com do not exist in DNS, no Cyemptive GitHub organization exists, no first-party package is published on any registry, and the only two reachable technical hosts are logins (an ASP.NET partner portal at partner.cyemptive.com and a Hudu IT-documentation tenant at docs.cyemptive.com), neither of which is an API reference.
  evidence:
  - status: 404
    url: https://partner.cyemptive.com/openapi.json
  - status: 404
    url: https://partner.cyemptive.com/.well-known/agent-card.json
  - status: 404
    url: https://docs.cyemptive.com/openapi.json
  - status: 404
    url: https://api.github.com/orgs/cyemptive
  - status: 404
    url: https://pypi.org/pypi/cyemptive/json
  - status: 0
    url: https://www.cyemptive.com/
  reason: no-developer-program
  state: none
created: '2026-08-11'
description: Cyemptive Technologies is a cybersecurity vendor founded in 2014 by Rob Pike, headquartered in Washington State with additional offices in North Carolina, the United Kingdom, France and India. It sells preemptive, detection-independent security to enterprise and government buyers under the Cyemptive ZeroStrike brand — built on its patented CyberSlice technology — alongside ZeroStrike Cloud Command, ZeroStrike Blueprint professional services, Compliancy Cloud and a cyber-insurance offering. Cyemptive is sold as a delivered end-user security product through a direct and partner motion; it publishes no public developer program, API reference or machine-readable contract of any kind.
layout: provider
modified: '2026-10-06'
name: Cyemptive
nav: Providers
network: true
overview: Cyemptive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Ransomware, and Endpoint Security.
plans:
- name: Cyemptive Plans Pricing
  plan_count: 0
  slug: cyemptive-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Cyemptive Rate Limits
  slug: cyemptive-rate-limits
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyemptive/cyemptive-2026-09-02T145216.png
security:
- kind: domain-security
  name: Cyemptive Domain Security
  slug: cyemptive-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cyemptive
tags:
- Company
- Cybersecurity
- Security
- Ransomware
- Endpoint Security
- Cloud Security
- Threat Prevention
- Zero Trust
- Compliance
- Government
website: https://www.cyemptive.com/
---
